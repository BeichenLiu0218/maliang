"""Mid-run input-budget guard + interruption-note echo defence.

Log evidence (2026-12-04): a GEELY research run reached Turn 11 with 108K input
tokens against a 102.4K budget — the gateway silently truncated the prompt and
the model echoed the restored-history interruption note verbatim as its "final
answer". The note was then persisted, and the next run's model read it as
genuine history and invented a "the system cut me off" story.
"""
import pytest

from agent.protocol import agent_stream as mod
from agent.protocol.agent_stream import _is_interruption_note_echo


NOTE = (
    "_(Interrupted: this reply stopped before it finished, and no answer was given.)_\n"
    "Tool calls already made (17 earlier ones not listed):\n"
    "- browser(action=navigate, url=https://example.com)\n"
    "These calls really ran; pick up from where they left off instead of starting over."
)


def test_note_echo_detected():
    assert _is_interruption_note_echo(NOTE)
    assert _is_interruption_note_echo("  " + NOTE)


def test_normal_answers_not_flagged():
    assert not _is_interruption_note_echo("")
    assert not _is_interruption_note_echo("吉利战略研判报告全文……")
    # Mentioning interruption in prose is fine — the marker prefix is unique.
    assert not _is_interruption_note_echo("上一轮没有被打断，我已完成全部检索。")


def _executor_with_budget(monkeypatch, history_tokens, budget_tokens, system_tokens=0):
    executor = mod.AgentStreamExecutor.__new__(mod.AgentStreamExecutor)
    executor.messages = [{"role": "user", "content": [{"type": "text", "text": "q"}]}]
    executor.system_prompt = ""
    executor.run_user_message = executor.messages[0]
    executor.compacted = False

    class _Agent:
        max_context_tokens = None

        def _get_model_context_window(self):
            return budget_tokens + 20  # output reserve 20% -> small input budget

        def _get_output_reserve_tokens(self):
            return 0

        def _estimate_message_tokens(self, m):
            # system prompt estimate uses the same hook; give the system its
            # own share so budget = max(2000, ceiling - system) stays positive.
            if m.get("role") == "system":
                return system_tokens
            return history_tokens

    executor.agent = _Agent()
    monkeypatch.setattr(executor, "_identify_complete_turns", lambda: [])
    monkeypatch.setattr(executor, "_validate_and_fix_messages", lambda: None)
    return executor


def test_guard_skips_when_under_budget(monkeypatch):
    executor = _executor_with_budget(monkeypatch, history_tokens=100, budget_tokens=10000)
    called = []
    monkeypatch.setattr(executor, "_smart_compact_to_budget",
                        lambda s: called.append(s) or False)
    executor._compact_if_over_budget()
    assert called == []


def test_guard_fires_compaction_when_over_budget(monkeypatch):
    # history 5000 vs budget 2000 (ceiling 3000 - system 1000, floor 2000): over.
    executor = _executor_with_budget(monkeypatch, history_tokens=5000,
                                     budget_tokens=3000, system_tokens=1000)
    called = []
    monkeypatch.setattr(executor, "_identify_complete_turns", lambda: [
        {"messages": executor.messages}])
    monkeypatch.setattr(executor, "_smart_compact_to_budget",
                        lambda s: called.append(s) or True)
    executor._compact_if_over_budget()
    assert len(called) == 1


def test_guard_never_raises(monkeypatch):
    executor = _executor_with_budget(monkeypatch, history_tokens=5000, budget_tokens=1000)

    def boom(_):
        raise RuntimeError("compact failed")
    monkeypatch.setattr(executor, "_smart_compact_to_budget", boom)
    executor._compact_if_over_budget()  # must not raise
