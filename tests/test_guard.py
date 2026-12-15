from paragraf.guard import RateLimiter, turnstile_passed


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


def test_turnstile_is_off_without_a_secret(monkeypatch):
    monkeypatch.delenv("TURNSTILE_SECRET_KEY", raising=False)
    assert turnstile_passed(None, "1.2.3.4")

    monkeypatch.setenv("TURNSTILE_SECRET_KEY", "secret")
    assert not turnstile_passed(None, "1.2.3.4")
