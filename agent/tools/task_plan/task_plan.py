"""Task timeline tool: the agent maintains a visible task list while working.

The frontend renders every update as a task axis (timeline): done / in-progress
/ pending, so a long multi-step run is legible instead of an opaque spinner.
The tool is deliberately tiny - it only records what the model declares - and
it never blocks the run: a failed update costs a hint, not the turn.
"""
from typing import Any, Dict, List, Optional

from agent.tools.base_tool import BaseTool, ToolResult
from common.log import logger

# Allowed status transitions are not enforced; the model owns the list.
_VALID_STATUS = ("pending", "in_progress", "completed")


class TaskPlanTool(BaseTool):
    """Maintain the visible task axis for the current run."""

    name: str = "task_plan"
    description: str = (
        "Maintain a visible task list (timeline) for the current task, shown live "
        "to the user while you work. Call it (1) before starting a multi-step task "
        "to lay out the steps, (2) every time you finish one step and start the "
        "next, and (3) when the whole task is done to mark everything completed. "
        "Statuses: pending / in_progress / completed. Each item keeps its id, so "
        "you update items in place instead of resending the full list every time."
    )

    params: dict = {
        "type": "object",
        "properties": {
            "action": {
                "type": "string",
                "enum": ["set", "update"],
                "description": (
                    "'set' replaces the whole task list (use once at the start, "
                    "or when the plan changes); 'update' changes the status of "
                    "one or more existing items by id."
                ),
            },
            "items": {
                "type": "array",
                "description": "For 'set': the full task list, in execution order.",
                "items": {
                    "type": "object",
                    "properties": {
                        "id": {
                            "type": "string",
                            "description": "Stable short id, e.g. '1', '2', '3'.",
                        },
                        "content": {
                            "type": "string",
                            "description": "What this step does, one concise line.",
                        },
                        "status": {
                            "type": "string",
                            "enum": ["pending", "in_progress", "completed"],
                            "description": "Initial status; defaults to pending.",
                        },
                    },
                    "required": ["id", "content"],
                },
            },
            "updates": {
                "type": "array",
                "description": "For 'update': status changes to existing items by id.",
                "items": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "string", "description": "Id of an existing item."},
                        "status": {
                            "type": "string",
                            "enum": ["pending", "in_progress", "completed"],
                        },
                        "content": {
                            "type": "string",
                            "description": "Optional: revise the item text.",
                        },
                    },
                    "required": ["id", "status"],
                },
            },
        },
        "required": ["action"],
    }

    def execute(self, args: dict) -> ToolResult:
        action = (args or {}).get("action", "")
        if action not in ("set", "update"):
            return ToolResult.fail("action must be 'set' or 'update'")

        state = getattr(self, "_task_state", None)
        if state is None:
            state = {"items": []}
            try:
                self._task_state = state
            except Exception:
                pass

        if action == "set":
            raw_items = (args or {}).get("items") or []
            if not isinstance(raw_items, list) or not raw_items:
                return ToolResult.fail("'set' requires a non-empty items array")
            items: List[Dict[str, Any]] = []
            seen = set()
            for raw in raw_items:
                if not isinstance(raw, dict):
                    continue
                item_id = str(raw.get("id", "")).strip()
                content = str(raw.get("content", "")).strip()
                if not item_id or not content or item_id in seen:
                    continue
                seen.add(item_id)
                status = str(raw.get("status") or "pending").strip()
                if status not in _VALID_STATUS:
                    status = "pending"
                items.append({"id": item_id, "content": content, "status": status})
            if not items:
                return ToolResult.fail("no valid items (each needs id and content)")
            state["items"] = items
        else:  # update
            raw_updates = (args or {}).get("updates") or []
            if not isinstance(raw_updates, list) or not raw_updates:
                return ToolResult.fail("'update' requires a non-empty updates array")
            by_id = {it["id"]: it for it in state.get("items", [])}
            if not by_id:
                return ToolResult.fail("no task list yet; call task_plan with action='set' first")
            applied = 0
            for upd in raw_updates:
                if not isinstance(upd, dict):
                    continue
                item = by_id.get(str(upd.get("id", "")).strip())
                if item is None:
                    continue
                status = str(upd.get("status") or "").strip()
                if status in _VALID_STATUS:
                    item["status"] = status
                    applied += 1
                content = str(upd.get("content") or "").strip()
                if content:
                    item["content"] = content
            if applied == 0:
                known = ", ".join(by_id.keys())
                return ToolResult.fail(f"no matching item id; known ids: {known}")

        snapshot = [dict(it) for it in state["items"]]
        # Tell the model what the axis now looks like, so the next update is
        # grounded without it re-reading anything.
        summary = "\n".join(
            f"[{it['status']}] {it['id']}. {it['content']}" for it in snapshot
        )
        self._publish_task_update(snapshot)
        return ToolResult.success(
            f"Task list updated:\n{summary}",
            display=None,
        )

    def _publish_task_update(self, items: List[Dict[str, Any]]) -> None:
        try:
            self.emit_event("task_update", {"items": items})
        except Exception as e:
            logger.debug(f"[task_plan] emit failed: {e}")
