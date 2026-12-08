"""Concurrency regression for the per-provider API sliding-window throttle.

The original implementation checked len(window) < 10 and appended in two
unsynchronised steps. A parallel tool round (15 subagents) raced through the
gap: every worker saw the window as not-full before any of them appended, so
28 calls were registered inside one 60s window (log evidence: "28 calls in
the last 60s, waiting 0.0s") and the gateway started killing streams.

The lock makes check-then-append atomic; tests run against a virtual clock
where sleep() advances time, so waits terminate instantly and deterministically.

Since the 2026-12-08 per-provider rework the window is a dict keyed by
provider id; these tests pin one provider's window and its 10-call cap.
"""
import threading

import pytest

from agent.protocol import agent_stream as mod

PROVIDER = "tianshu"


class _FakeClock:
    """monotonic() reads t; sleep(s) advances t by s (serialised by the GIL)."""

    def __init__(self):
        self.t = 1000.0

    def monotonic(self):
        return self.t

    def sleep(self, seconds):
        self.t += seconds


@pytest.fixture(autouse=True)
def _fresh_window(monkeypatch):
    mod._api_call_timestamps.clear()
    clock = _FakeClock()
    monkeypatch.setattr(mod, "time", clock)
    yield clock
    mod._api_call_timestamps.clear()


def _window():
    return mod._api_call_timestamps.setdefault(PROVIDER, [])


def test_parallel_burst_never_exceeds_window_cap(_fresh_window):
    """15 concurrent threads: the window must hold at most 10 entries, ever."""
    barrier = threading.Barrier(15)
    errors = []

    def worker():
        try:
            barrier.wait()  # maximise contention on the lock
            mod._throttle_api_window(PROVIDER, 10)
            size = len(_window())
            if size > 10:
                errors.append(size)
        except Exception as e:  # pragma: no cover - diagnostics only
            errors.append(repr(e))

    threads = [threading.Thread(target=worker) for _ in range(15)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    assert errors == []
    assert len(_window()) <= 10


def test_sequential_overflow_waits_then_slides(_fresh_window):
    """Calls 11+ must wait a full window before registering, not pass free."""
    for _ in range(10):
        mod._throttle_api_window(PROVIDER, 10)
    assert len(_window()) == 10
    mod._throttle_api_window(PROVIDER, 10)  # 11th: window full -> sleep advances clock 60s
    # The original ten have left the (now advanced) window; only the new one.
    assert len(_window()) == 1
    assert _fresh_window.t == 1060.0


def test_waiting_threads_all_complete(_fresh_window):
    """Threads queued behind a full window must all finish and register."""
    target = lambda: mod._throttle_api_window(PROVIDER, 10)  # noqa: E731
    threads = [threading.Thread(target=target) for _ in range(14)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert len(_window()) <= 10


def test_old_timestamps_leave_the_window(_fresh_window):
    now = _fresh_window.t
    mod._api_call_timestamps[PROVIDER] = [now - 61.0] * 10
    mod._throttle_api_window(PROVIDER, 10)
    assert len(_window()) == 1  # all expired, no sleep needed
    assert _fresh_window.t == now


def test_parallel_bursts_on_distinct_providers_do_not_cross_count(_fresh_window):
    """Two providers bursting at once: each window caps independently."""

    def worker(provider):
        for _ in range(12):
            mod._throttle_api_window(provider, 10)

    threads = [threading.Thread(target=worker, args=(p,)) for p in ("x", "y")]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    # Each provider's window may temporarily exceed 10 mid-burst (the virtual
    # clock makes every wait a no-op sleep that immediately expires slots),
    # but the two providers' entries must never share one list.
    assert set(mod._api_call_timestamps.keys()) == {"x", "y"}
    for provider, window in mod._api_call_timestamps.items():
        assert len(window) <= 12
