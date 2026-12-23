"""Protects the free-tier LLM quota behind the public demo: a limit per client, a daily cap
for everyone, and an optional Cloudflare Turnstile check."""

import json
import os
import threading
import time
import urllib.parse
import urllib.request
from collections import deque

TURNSTILE_VERIFY = "https://challenges.cloudflare.com/turnstile/v0/siteverify"


class RateLimiter:
    """In memory, so the counts reset on restart and hold for one process only. Enough
    for one container; a shared store (Redis, Postgres) is the upgrade for more."""

    def __init__(self, per_client: int, window: float, per_day: int, clock=time.time):
        self.per_client, self.window, self.per_day, self.clock = per_client, window, per_day, clock
        self.calls: dict[str, deque[float]] = {}
        self.day, self.today = -1, 0
        self.lock = threading.Lock()  # sync endpoints run in worker threads

    def refuse(self, client: str) -> str | None:
        """Count a request, or say why it is refused."""
        now = self.clock()
        with self.lock:
            if (day := int(now // 86400)) != self.day:
                self.day, self.today = day, 0
                # Clients with nothing left in their window, so the map does not grow for ever.
                for idle in [c for c, t in self.calls.items() if t[-1] <= now - self.window]:
                    del self.calls[idle]
            if self.today >= self.per_day:
                return "The demo has used up today's questions. Try again tomorrow."
            calls = self.calls.get(client, deque())
            while calls and calls[0] <= now - self.window:
                calls.popleft()
            if len(calls) >= self.per_client:
                minutes = max(1, round((calls[0] + self.window - now) / 60))
                return f"Too many questions from your address. Try again in {minutes} min."
            calls.append(now)
            self.calls[client] = calls
            self.today += 1
            return None


limiter = RateLimiter(
    per_client=int(os.environ.get("PARAGRAF_LIMIT_PER_HOUR", "10")),
    window=3600,
    per_day=int(os.environ.get("PARAGRAF_LIMIT_PER_DAY", "200")),
)


def turnstile_site_key() -> str | None:
    return os.environ.get("TURNSTILE_SITE_KEY") or None


def turnstile_passed(token: str | None, client: str) -> bool:
    """True when Turnstile is off (no TURNSTILE_SECRET_KEY) or Cloudflare accepts the token."""
    secret = os.environ.get("TURNSTILE_SECRET_KEY")
    if not secret:
        return True
    if not token:
        return False
    data = urllib.parse.urlencode({"secret": secret, "response": token, "remoteip": client})
    try:
        with urllib.request.urlopen(TURNSTILE_VERIFY, data.encode(), timeout=10) as response:
            return bool(json.load(response).get("success"))
    except OSError, ValueError:  # unreachable, or an answer that is not JSON
        return False
