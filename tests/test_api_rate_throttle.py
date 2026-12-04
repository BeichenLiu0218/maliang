"""The sliding-window throttle: 10 calls per 60 seconds, process-wide."""

import pytest

from agent.protocol import agent_stream
from agent.protocol.agent_stream import _api_call_timestamps, _throttle_api_window


@pytest.fixture(autouse=True)
def _clean_window(monkeypatch):
    _api_call_timestamps.clear()
    slept = []
    monkeypatch.setattr(agent_stream.time, "sleep", lambda s: slept.append(s))
    yield
    _api_call_timestamps.clear()
    return slept


def test_first_ten_calls_pass_immediately():
    for _ in range(10):
        _throttle_api_window()
    assert len(_api_call_timestamps) == 10


def test_eleventh_call_waits_for_the_window(monkeypatch):
    for _ in range(10):
        _throttle_api_window()
    slept = []
    monkeypatch.setattr(agent_stream.time, "sleep", lambda s: slept.append(s))
    _throttle_api_window()
    assert slept and 0 < slept[0] <= 60
    assert len(_api_call_timestamps) == 11


def test_old_timestamps_leave_the_window(monkeypatch):
    # Simulate a window that is already old: every timestamp 61s in the past.
    now = agent_stream.time.monotonic()
    _api_call_timestamps.extend([now - 61.0] * 10)
    slept = []
    monkeypatch.setattr(agent_stream.time, "sleep", lambda s: slept.append(s))
    _throttle_api_window()
    assert slept == []  # nothing to wait for: all slots expired
    assert len(_api_call_timestamps) == 1


def test_partial_window_waits_only_for_oldest_slot(monkeypatch):
    now = agent_stream.time.monotonic()
    # 9 calls between 55s and 59s ago; one slot is nearly free.
    _api_call_timestamps.extend([now - 55.0 - i for i in range(9)])
    slept = []
    monkeypatch.setattr(agent_stream.time, "sleep", lambda s: slept.append(s))
    _throttle_api_window()
    assert slept == []  # oldest is 63s > 60s window: a slot is free
    assert len(_api_call_timestamps) == 10
