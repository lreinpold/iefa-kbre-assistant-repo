from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from ..llm_handler import LLMHandler
from ..state import AgentState
from ..prompting import load_prompt, render_prompt
from .base import BaseTool, ToolResult


class PersistStageSummaryTool(BaseTool):
    _MAX_GENERATION_ATTEMPTS = 3

    name = "persist_stage_summary"
    description = (
        "After the user agreed with the conclusion, generate a compact summary of the current stage "
        "and persist it in state (also marking the stage as completed). Does NOT transition to the next stage."
    )
    parameters: dict[str, Any] = {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False,
    }

    def __init__(
        self,
        *,
        llm: LLMHandler,
        model: str,
        requirements_catalog_file: Path,
        service_tier: str = "default",
    ):
        self._llm = llm
        self._model = model
        self._requirements_catalog_file = requirements_catalog_file
        self._service_tier = service_tier
        self._system_prompt = load_prompt("tools/stage_summary_system.txt").strip()

    def _stage_catalog_context(
        self,
        stage_id: str,
    ) -> tuple[str, list[str], str]:
        catalog = json.loads(
            self._requirements_catalog_file.read_text(encoding="utf-8")
        )
        stage = next(
            (
                item
                for item in catalog.get("stages", [])
                if item.get("stage_id") == stage_id
            ),
            None,
        )
        if stage is None:
            raise ValueError(
                f"Stage {stage_id!r} fehlt im Requirements-Katalog "
                f"{self._requirements_catalog_file}."
            )

        assessment_mode = str(stage.get("assessment_mode") or "")
        entries = list(stage.get("entries") or [])
        requirements = [
            entry for entry in entries if entry.get("kind") == "requirement"
        ]
        expected_ids = [str(entry["id"]) for entry in requirements]

        if requirements:
            catalog_context = "\n\n".join(
                f"Requirement-ID: {entry['id']}\n"
                f"Requirement-Text:\n{entry.get('text', '')}"
                for entry in requirements
            )
        elif stage_id == "benefit_strategy":
            strategies = [
                entry
                for entry in entries
                if entry.get("kind") == "strategy_definition"
            ]
            catalog_context = (
                "Diese Stage hat keine klassischen Einzelrequirements. "
                "Verwende für die final ausgewählte Strategie die passende ID:\n\n"
                + "\n\n".join(
                    f"Strategie-ID: {entry['id']}\n"
                    f"Strategie:\n{entry.get('text', '')}"
                    for entry in strategies
                )
            )
        else:
            catalog_context = (
                "Diese Stage ist eine reine Informations-Stage und hat keine "
                "zu bewertenden Requirements."
            )

        return catalog_context, expected_ids, assessment_mode

    def _generate(self, prompt: str) -> str:
        response = self._llm.chat_completion(
            model=self._model,
            messages=[
                {"role": "system", "content": self._system_prompt},
                {"role": "user", "content": prompt},
            ],
            task_type="summary",
            service_tier=self._service_tier,
        )
        return response.choices[0].message.content or ""

    def execute(self, *, state: AgentState, arguments: dict[str, Any]) -> ToolResult:
        stage_questions = getattr(state, "current_stage_questions_text", "") or ""
        conversation_text = "\n".join(
            f"{m.get('role')}: {m.get('content')}" for m in state.current_conversation if m.get("content")
        )
        (
            stage_catalog_entries,
            expected_requirement_ids,
            stage_assessment_mode,
        ) = self._stage_catalog_context(state.current_stage_id)
        prompt = render_prompt(
            "tools/stage_summary_user.txt",
            stage_questions=stage_questions,
            stage_catalog_entries=stage_catalog_entries,
            stage_assessment_mode=stage_assessment_mode,
            conversation_text=conversation_text,
        )

        summary = self._generate(prompt)
        missing_ids = [
            requirement_id
            for requirement_id in expected_requirement_ids
            if requirement_id not in summary
        ]
        attempts = 1
        while missing_ids and attempts < self._MAX_GENERATION_ATTEMPTS:
            reprompt = render_prompt(
                "tools/stage_summary_missing_ids_user.txt",
                original_prompt=prompt,
                previous_summary=summary,
                missing_requirement_ids="\n".join(
                    f"- {requirement_id}" for requirement_id in missing_ids
                ),
            )
            summary = self._generate(reprompt)
            missing_ids = [
                requirement_id
                for requirement_id in expected_requirement_ids
                if requirement_id not in summary
            ]
            attempts += 1

        if missing_ids:
            return ToolResult(
                content=(
                    "PersistStageSummary nicht persistiert: Auch nach gezielter "
                    "Neuerzeugung fehlen erwartete Requirement-IDs:\n"
                    + "\n".join(f"- {item}" for item in missing_ids)
                )
            )

        return ToolResult(
            content=("PersistStageSummary vorbereitet.\n\nsummary:\n" + summary),
            metadata={"summary": summary},
        )

