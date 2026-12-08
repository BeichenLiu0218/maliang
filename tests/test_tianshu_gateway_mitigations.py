"""Tianshu gateway mitigations: empty-response backoff, fallback on empty,
model-name pre-flight, and /models capability metadata.

The gateway intermittently answers HTTP 200 with a legal but empty SSE stream
(zero content, zero tool calls, missing finish_reason). Mitigations implemented
client-side (see deliverables/tianshu-gateway-issue-report-20261202.md):

- empty responses retry with exponential backoff (1s/3s/8s) instead of an
  immediate same-second retry that lands in the same outage window;
- when every backoff attempt comes back empty, a configured fallback chain
  gets one attempt per link before the turn fails;
- an empty/invalid model name fails locally, before the request is sent;
- GET /models capability metadata is parsed into catalog-compatible entries
  when a gateway serves it (OpenRouter pattern).
"""

import pytest

from agent.protocol.agent_stream import AgentStreamExecutor
from models.openai.openai_http_client import OpenAIHTTPClient
from models.openai_compatible_bot import OpenAICompatibleBot


# --------------------------------------------------------------------------- #
# Empty-response exponential backoff
# --------------------------------------------------------------------------- #

class _EmptyModel:
    """Returns an empty stream (no content, no tool calls) on every call."""

    def __init__(self):
        self.calls = 0

    def call_stream(self, request):
        self.calls += 1
        return iter([])


def _empty_executor(monkeypatch):
    executor = AgentStreamExecutor.__new__(AgentStreamExecutor)
    executor.model = _EmptyModel()
    executor.agent = None
    executor.messages = []
    executor.tools = {}
    executor.system_prompt = ""
    executor.allow_empty_response = False
    sleeps = []
    monkeypatch.setattr(executor, "_validate_and_fix_messages", lambda: None)
    monkeypatch.setattr(executor, "_prepare_messages", lambda: [])
    monkeypatch.setattr(executor, "_identify_complete_turns", lambda: [])
    monkeypatch.setattr(executor, "_emit_event", lambda *a, **k: None)
    monkeypatch.setattr(executor, "_is_thinking_enabled", lambda: False)
    monkeypatch.setattr(executor, "_filter_think_tags", lambda text: text)
    monkeypatch.setattr("agent.protocol.agent_stream.time.sleep",
                        lambda s: sleeps.append(s))
    return executor, sleeps


class TestEmptyResponseBackoff:
    def test_retries_three_times_with_backoff_then_gives_up(self, monkeypatch):
        executor, sleeps = _empty_executor(monkeypatch)
        text, tool_calls, _ = executor._call_llm_stream(retry_on_empty=True)

        assert text == ""
        assert tool_calls == []
        # 1044561a replaced the 1s/3s/8s curve with the rate-limit budget
        # (10 attempts) so the retries always outlast the gateway's 60s quota
        # window: a 1s/3s/8s ramp lands back inside the same outage. The
        # test model has no resolvable provider, so the uncapped pace (2s)
        # applies.
        assert sleeps == [2.0] * 10
        # 1 original attempt + 10 backoff retries.
        assert executor.model.calls == 11

    def test_a_disabled_retry_gets_a_single_attempt(self, monkeypatch):
        executor, sleeps = _empty_executor(monkeypatch)
        executor._call_llm_stream(retry_on_empty=False)

        assert sleeps == []
        assert executor.model.calls == 1

    def test_an_allowed_silence_is_kept_without_retries(self, monkeypatch):
        executor, sleeps = _empty_executor(monkeypatch)
        executor.allow_empty_response = True
        text, _, _ = executor._call_llm_stream(retry_on_empty=True)

        assert text == ""
        assert sleeps == []
        assert executor.model.calls == 1


# --------------------------------------------------------------------------- #
# Fallback engages after persistent empty responses
# --------------------------------------------------------------------------- #

class _EmptyThenFallbackModel:
    """Primary streams empty; the fallback link streams text."""

    def __init__(self):
        self.models = []
        self._depth = 0

    @property
    def model(self):
        return self.models[-1] if self.models else "primary-model"

    def fallback_available(self):
        return self._depth < 1

    def use_fallback(self):
        if self._depth >= 1:
            return False
        self._depth += 1
        self.models.append("backup-model")
        return True

    def call_stream(self, request):
        current = self.model
        self.models.append(current)
        if current == "primary-model":
            return iter([])  # empty stream on the primary, every time
        return iter([{"choices": [{"delta": {"content": "ok"}}]}])


class TestEmptyResponseFallsBack:
    def test_a_configured_backup_is_tried_after_empty_exhaustion(self, monkeypatch):
        executor = AgentStreamExecutor.__new__(AgentStreamExecutor)
        executor.model = _EmptyThenFallbackModel()
        executor.agent = None
        executor.messages = []
        executor.tools = {}
        executor.system_prompt = ""
        executor.allow_empty_response = False
        monkeypatch.setattr(executor, "_validate_and_fix_messages", lambda: None)
        monkeypatch.setattr(executor, "_prepare_messages", lambda: [])
        monkeypatch.setattr(executor, "_identify_complete_turns", lambda: [])
        monkeypatch.setattr(executor, "_emit_event", lambda *a, **k: None)
        monkeypatch.setattr(executor, "_is_thinking_enabled", lambda: False)
        monkeypatch.setattr(executor, "_filter_think_tags", lambda text: text)
        monkeypatch.setattr("agent.protocol.agent_stream.time.sleep", lambda s: None)

        text, tool_calls, _ = executor._call_llm_stream(retry_on_empty=True)

        assert text == "ok"
        assert tool_calls == []
        # 11 primary attempts (1 + the 6s x 10 rate-limit profile backoff),
        # then the backup answers.
        assert executor.model.models.count("primary-model") == 11
        assert executor.model.models[-1] == "backup-model"


# --------------------------------------------------------------------------- #
# Model-name pre-flight validation
# --------------------------------------------------------------------------- #

class TestModelNamePreflight:
    @pytest.mark.parametrize("bad", ["", "   ", None, 12345])
    def test_an_invalid_name_fails_before_sending(self, bad):
        with pytest.raises(ValueError, match="Model name is empty or invalid"):
            OpenAICompatibleBot._validate_model_name(bad)

    def test_a_numeric_access_point_id_passes(self):
        # Tianshu addresses models by numeric id — a valid shape here.
        assert OpenAICompatibleBot._validate_model_name("13741") == "13741"

    def test_whitespace_is_trimmed(self):
        assert OpenAICompatibleBot._validate_model_name("  glm-5.3  ") == "glm-5.3"


# --------------------------------------------------------------------------- #
# /models capability metadata extraction
# --------------------------------------------------------------------------- #

MODELS_RESPONSE = {
    "object": "list",
    "data": [
        {
            "id": "13741",
            "context_length": 262144,
            "modalities": ["text", "image"],
        },
        {
            "id": "9106",
            "architecture": {"input_modalities": ["text", "image"]},
            "context_size": 131072,
        },
        {
            "id": "1024",
            "supported_parameters": ["tool_calling"],  # no useful metadata
        },
    ],
}


class TestModelsMetadataExtraction:
    def test_openrouter_shape_is_mapped(self):
        meta = OpenAIHTTPClient.model_capabilities_from_models_response(
            MODELS_RESPONSE, "13741")
        assert meta == {
            "name": "13741",
            "capabilities": ["text", "vision"],
            "context_window": 262144,
        }

    def test_architecture_shape_is_mapped(self):
        meta = OpenAIHTTPClient.model_capabilities_from_models_response(
            MODELS_RESPONSE, "9106")
        assert meta["context_window"] == 131072
        assert meta["capabilities"] == ["text", "vision"]

    def test_an_entry_without_metadata_returns_none(self):
        assert OpenAIHTTPClient.model_capabilities_from_models_response(
            MODELS_RESPONSE, "1024") is None

    def test_an_unknown_model_returns_none(self):
        assert OpenAIHTTPClient.model_capabilities_from_models_response(
            MODELS_RESPONSE, "99999") is None

    def test_a_malformed_response_returns_none(self):
        for bad in (None, {}, {"data": "no"}, []):
            assert OpenAIHTTPClient.model_capabilities_from_models_response(
                bad, "13741") is None
