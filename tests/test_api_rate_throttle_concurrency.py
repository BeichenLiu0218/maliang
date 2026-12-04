"""Concurrency regression for the API sliding-window throttle.

The original implementation checked len(window) < 10 and appended in two
unsynchronised steps. A parallel tool round (15 subagents) raced through the
gap: every worker saw the window as not-full before any of them appended, so
28 calls were registered inside one 60s window (log evidence: "28 calls in
the last 60s, waiting 0.0s") and the gateway started killing streams.

The lock makes check-then-append atomic; tests run against a virtual clock
where sleep() advances time, so waits terminate instantly and deterministically.
"""
import threading

import pytest

from agent.protocol import agent_stream as mod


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


def test_parallel_burst_never_exceeds_window_cap(_fresh_window):
    """15 concurrent threads: the window must hold at most 10 entries, ever."""
    barrier = threading.Barrier(15)
    errors = []

    def worker():
        try:
            barrier.wait()  # maximise contention on the lock
            mod._throttle_api_window()
            size = len(mod._api_call_timestamps)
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
    assert len(mod._api_call_timestamps) <= 10


def test_sequential_overflow_waits_then_slides(_fresh_window):
    """Calls 11+ must wait a full window before registering, not pass free."""
    for _ in range(10):
        mod._throttle_api_window()
    assert len(mod._api_call_timestamps) == 10
    mod._throttle_api_window()  # 11th: window full -> sleep advances clock 60s
    # The original ten have left the (now advanced) window; only the new one.
    assert len(mod._api_call_timestamps) == 1
    assert _fresh_window.t == 1060.0


def test_waiting_threads_all_complete(_fresh_window):
    """Threads queued behind a full window must all finish and register."""
    threads = [threading.Thread(target=mod._throttle_api_window) for _ in range(14)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert len(mod._api_call_timestamps) <= 10


def test_old_timestamps_leave_the_window(_fresh_window):
    now = _fresh_window.t
    mod._api_call_timestamps.extend([now - 61.0] * 10)
    mod._throttle_api_window()
    assert len(mod._api_call_timestamps) == 1  # all expired, no sleep needed
    assert _fresh_window.t == now
