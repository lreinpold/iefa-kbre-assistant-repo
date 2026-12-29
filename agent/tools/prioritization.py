from __future__ import annotations

from typing import Any

from config import StageConfig

from ..llm_handler import LLMHandler
from ..state import AgentState
from ..prompting import load_prompt, render_prompt
from .base import BaseTool, ToolResult

# Pseudo-stage key under which the final prioritization is persisted in state.stage_summaries.
PRIORITIZATION_KEY = "prioritization"


def _format_summaries_for_prompt(
    stage_summaries: dict[str, str], stages: tuple[StageConfig, ...]
) -> str:
    name_by_id = {s.id: s.name for s in stages}
    parts: list[str] = []
    for stage_id, summary in stage_summaries.items():
        if stage_id == PRIORITIZATION_KEY:
            continue
        parts.append(f"### Stage: {name_by_id.get(stage_id, stage_id)}\n{summary}".rstrip())
    return "\n\n".join(parts) if parts else "(keine Stage-Summaries vorhanden)"


class GeneratePrioritizationTool(BaseTool):
    name = "generate_prioritization"
    description = (
        "Generates the prioritized list of measures from all persisted stage summaries "
        "(reasoning model call). Call it once at the start of the prioritization phase. "
        "If the user requests changes during the discussion, call it again with "
        "revision_notes describing the requested changes. The latest result is kept in "
        "state and is what persist_prioritization will persist."
    )
    parameters: dict[str, Any] = {
        "type": "object",
        "properties": {
            "revision_notes": {
                "type": "string",
                "description": (
                    "Optional: only for re-generation after user feedback. Concise description "
                    "of the changes the user requested (in German)."
                ),
            }
        },
        "required": [],
        "additionalProperties": False,
    }

    def __init__(
        self,
        *,
        llm: LLMHandler,
        model: str,
        stages: tuple[StageConfig, ...],
        service_tier: str = "default",
    ):
        self._llm = llm
        self._model = model
        self._stages = stages
        self._service_tier = service_tier
        self._system_prompt = load_prompt("tools/prioritization_system.txt").strip()

    def execute(self, *, state: AgentState, arguments: dict[str, Any]) -> ToolResult:
        revision_notes = str((arguments or {}).get("revision_notes") or "").strip()

        revision_block = ""
        if revision_notes:
            previous = (state.last_prioritization_proposal or "").strip()
            revision_block = (
                "## Überarbeitung angefordert\n"
                "Dies ist eine Überarbeitung eines bestehenden Vorschlags. "
                "Behalte alles bei, was nicht von den Änderungswünschen betroffen ist.\n\n"
                f"Änderungswünsche des Nutzers:\n{revision_notes}\n"
            )
            if previous:
                revision_block += f"\nBisheriger Vorschlag:\n{previous}\n"

        prompt = render_prompt(
            "tools/prioritization_user.txt",
            formatted_summaries=_format_summaries_for_prompt(
                state.stage_summaries or {}, self._stages
            ),
            revision_block=revision_block,
        )

        resp = self._llm.chat_completion(
            model=self._model,
            messages=[
                {"role": "system", "content": self._system_prompt},
                {"role": "user", "content": prompt},
            ],
            task_type="prioritization",
            service_tier=self._service_tier,
        )
        content = (resp.choices[0].message.content or "").strip()
        if not content:
            return ToolResult(content="Fehler: Das Modell hat keinen Priorisierungsvorschlag geliefert. Bitte erneut aufrufen.")

        state.last_prioritization_proposal = content
        return ToolResult(content=content)


class PersistPrioritizationTool(BaseTool):
    name = "persist_prioritization"
    description = (
        "After the user explicitly approved the presented prioritization, persists the latest "
        "generate_prioritization result as the final session outcome (no LLM call). "
        "If the user requested changes, call generate_prioritization with revision_notes first."
    )
    parameters: dict[str, Any] = {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False,
    }

    def execute(self, *, state: AgentState, arguments: dict[str, Any]) -> ToolResult:
        proposal = (state.last_prioritization_proposal or "").strip()
        if not proposal:
            return ToolResult(
                content=(
                    "Fehler: Kein Priorisierungsvorschlag vorhanden. "
                    "Bitte zuerst generate_prioritization aufrufen, den Vorschlag mit dem Nutzer "
                    "abstimmen und danach persist_prioritization erneut aufrufen."
                )
            )
        return ToolResult(
            content="Priorisierung persistiert. Die Session ist damit abgeschlossen.",
            metadata={"prioritization": proposal},
        )
