from __future__ import annotations

from typing import Any

from ..state import AgentState
from .base import BaseTool, ToolResult


class StageTransitionTool(BaseTool):
    name = "stage_transition"

    def __init__(self, *, allowed_stage_ids: tuple[str, ...]):
        if not allowed_stage_ids:
            raise ValueError("allowed_stage_ids darf nicht leer sein.")
        self.allowed_stage_ids = tuple(dict.fromkeys(allowed_stage_ids))
        valid_ids = ", ".join(self.allowed_stage_ids)
        self.description = (
            "Transitions to the user-confirmed next stage. "
            "Only one of the explicitly enumerated next_stage_id values is accepted. "
            "Reuses the already persisted stage summary from persist_stage_summary "
            f"(no LLM call). Valid stage ids: {valid_ids}."
        )
        self.parameters: dict[str, Any] = {
            "type": "object",
            "properties": {
                "next_stage_id": {
                    "type": "string",
                    "enum": list(self.allowed_stage_ids),
                    "description": (
                        "The user-confirmed next stage id. "
                        "It must be one of the enumerated values."
                    ),
                }
            },
            "required": ["next_stage_id"],
            "additionalProperties": False,
        }

    def execute(self, *, state: AgentState, arguments: dict[str, Any]) -> ToolResult:
        next_stage_id = (arguments or {}).get("next_stage_id")
        if not isinstance(next_stage_id, str) or not next_stage_id:
            return ToolResult(content="Fehler: next_stage_id fehlt. Keine Transition durchgeführt.")
        if next_stage_id not in self.allowed_stage_ids:
            valid_ids = ", ".join(self.allowed_stage_ids)
            return ToolResult(
                content=(
                    f"Fehler: Ungültige next_stage_id {next_stage_id!r}. "
                    f"Erlaubte Werte: {valid_ids}. Keine Transition durchgeführt."
                )
            )

        current_stage_id = getattr(state, "current_stage_id", None) or ""
        summary = ""
        if current_stage_id:
            summary = (getattr(state, "stage_summaries", {}) or {}).get(current_stage_id, "") or ""

        if not summary.strip():
            return ToolResult(
                content=(
                    "Fehler: Keine gespeicherte Stage-Summary gefunden. "
                    "Bitte zuerst persist_stage_summary ausführen (nach Zustimmung des Users zum Fazit), "
                    "dann erneut stage_transition aufrufen."
                )
            )

        return ToolResult(
            content=(
                "StageTransition vorbereitet.\n\n"
                f"next_stage_id: {next_stage_id}\n\n"
                "summary:\n"
                f"{summary}"
            ),
            metadata={"next_stage_id": next_stage_id, "summary": summary},
        )
