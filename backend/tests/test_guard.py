import io
from datetime import UTC, datetime

import pytest

from paragraf import guard
from paragraf.guard import RateLimiter, network, turnstile_passed


class Clock:
    def __init__(self):
        self.now = 1_000_000.0

    def __call__(self):
        return self.now


def test_limits_each_client_per_window():
    clock = Clock()
    limiter = RateLimiter(per_client=2, window=3600, per_day=100, clock=clock)

    assert limiter.refuse("a") is None
    assert limiter.refuse("a") is None
    assert "Try again in" in limiter.refuse("a")
    assert limiter.refuse("b") is None  # other clients are not affected

    clock.now += 3600
    assert limiter.refuse("a") is None


def test_daily_cap_covers_everyone_and_resets_next_day():
    clock = Clock()
    limiter = RateLimiter(per_client=10, window=3600, per_day=2, clock=clock)

    assert limiter.refuse("a") is None
    assert limiter.refuse("b") is None
    assert "today" in limiter.refuse("c")

    clock.now += 86400
    assert limiter.refuse("c") is None


@pytest.mark.parametrize(
    "midnight", [datetime(2027, 1, 5, 8, tzinfo=UTC), datetime(2027, 7, 5, 7, tzinfo=UTC)]
)
def test_the_day_ends_at_midnight_pacific_like_geminis(midnight):
    clock = Clock()
    clock.now = midnight.timestamp() - 60
    limiter = RateLimiter(per_client=10, window=3600, per_day=1, clock=clock)
    assert limiter.refuse("a") is None
    clock.now += 59
    assert "today" in limiter.refuse("b")
    clock.now += 1
    assert limiter.refuse("b") is None


def test_one_client_gets_a_share_of_the_day():
    clock = Clock()
    limiter = RateLimiter(per_client=10, window=60, per_day=10, clock=clock)

    answers = []
    for _ in range(3):
        answers.append(limiter.refuse("a"))
        clock.now += 61
    assert answers[:2] == [None, None]
    assert "Your address" in answers[2]
    assert limiter.refuse("b") is None  # the rest of the day is for others

    clock.now += 86400
    assert limiter.refuse("a") is None


def test_ipv6_addresses_of_one_network_share_a_limit():
    limiter = RateLimiter(per_client=1, window=3600, per_day=100, clock=Clock())
    assert limiter.refuse("2001:db8:1:2::1") is None
    assert limiter.refuse("2001:db8:1:2:ffff::9") is not None
    assert limiter.refuse("2001:db8:1:3::1") is None

    assert network("::ffff:192.0.2.1") == network("192.0.2.1") == "192.0.2.1"
    assert network("192.0.2.1") != network("192.0.2.2")


def test_idle_clients_are_forgotten_the_next_day():
    clock = Clock()
    limiter = RateLimiter(per_client=2, window=3600, per_day=100, clock=clock)
    limiter.refuse("a")

    clock.now += 86400
    limiter.refuse("b")
    assert list(limiter.calls) == ["b"]


def test_turnstile_fails_closed_on_a_broken_answer(monkeypatch):
    monkeypatch.setenv("TURNSTILE_SECRET_KEY", "secret")
    monkeypatch.setattr(guard.urllib.request, "urlopen", lambda *a, **k: io.BytesIO(b"<html>"))
    assert not turnstile_passed("token", "1.2.3.4")


def test_turnstile_is_off_without_a_secret(monkeypatch):
    monkeypatch.delenv("TURNSTILE_SECRET_KEY", raising=False)
    assert turnstile_passed(None, "1.2.3.4")

    monkeypatch.setenv("TURNSTILE_SECRET_KEY", "secret")
    assert not turnstile_passed(None, "1.2.3.4")
