"""The sliding-window throttle: per-provider RPM caps, unlimited = no-op."""

import pytest

from agent.protocol import agent_stream
from agent.protocol.agent_stream import _api_call_timestamps, _throttle_api_window

PROVIDER = "tianshu"


@pytest.fixture(autouse=True)
def _clean_window(monkeypatch):
    _api_call_timestamps.clear()
    slept = []
    monkeypatch.setattr(agent_stream.time, "sleep", lambda s: slept.append(s))
    yield
    _api_call_timestamps.clear()
    return slept


def test_unlimited_provider_is_a_no_op():
    # rpm=None (external vendors) and rpm=0 (user-set unlimited) never
    # allocate a window at all: external models have no company quota.
    _throttle_api_window("external", None)
    _throttle_api_window("external", 0)
    assert _api_call_timestamps == {}


def test_first_ten_calls_pass_immediately():
    for _ in range(10):
        _throttle_api_window(PROVIDER, 10)
    assert len(_api_call_timestamps[PROVIDER]) == 10


def test_eleventh_call_waits_for_the_window(monkeypatch):
    for _ in range(10):
        _throttle_api_window(PROVIDER, 10)
    slept = []
    monkeypatch.setattr(agent_stream.time, "sleep", lambda s: slept.append(s))
    _throttle_api_window(PROVIDER, 10)
    assert slept and 0 < slept[0] <= 60
    assert len(_api_call_timestamps[PROVIDER]) == 11


def test_old_timestamps_leave_the_window(monkeypatch):
    # Simulate a window that is already old: every timestamp 61s in the past.
    now = agent_stream.time.monotonic()
    _api_call_timestamps[PROVIDER] = [now - 61.0] * 10
    slept = []
    monkeypatch.setattr(agent_stream.time, "sleep", lambda s: slept.append(s))
    _throttle_api_window(PROVIDER, 10)
    assert slept == []  # nothing to wait for: all slots expired
    assert len(_api_call_timestamps[PROVIDER]) == 1


def test_partial_window_waits_only_for_oldest_slot(monkeypatch):
    now = agent_stream.time.monotonic()
    # 9 calls between 55s and 59s ago; one slot is nearly free.
    _api_call_timestamps[PROVIDER] = [now - 55.0 - i for i in range(9)]
    slept = []
    monkeypatch.setattr(agent_stream.time, "sleep", lambda s: slept.append(s))
    _throttle_api_window(PROVIDER, 10)
    assert slept == []  # oldest is 63s > 60s window: a slot is free
    assert len(_api_call_timestamps[PROVIDER]) == 10


def test_provider_windows_are_independent():
    # The whole point of the 2026-12-08 rework: one provider's burst must
    # never throttle another's, and each keeps its own cap.
    for _ in range(10):
        _throttle_api_window("a", 10)
    _throttle_api_window("b", 10)  # must pass instantly, no shared window
    assert len(_api_call_timestamps["a"]) == 10
    assert len(_api_call_timestamps["b"]) == 1
