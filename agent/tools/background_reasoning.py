from __future__ import annotations

from typing import Any

from ..llm_handler import LLMHandler
from ..state import AgentState
from ..prompting import render_prompt, load_prompt
from .base import BaseTool, ToolResult


class BackgroundReasoningTool(BaseTool):
    name = "background_reasoning"
    description = (
        "Runs background reasoning about the current stage progress. "
        "Use this every few questions to identify what's already answered and what's missing. "
        "Note: At the start of a new stage (except the very first one), this is triggered automatically by the system; "
        "the assistant should only call it during the conversation to keep track of progress."
    )
    parameters: dict[str, Any] = {
        "type": "object",
        "properties": {
            "mode": {
                "type": "string",
                "description": "Reasoning mode: 'stage_start' (use only summaries + checklist) or 'in_stage' (use current stage conversation).",
                "enum": ["stage_start", "in_stage"],
            },
            "focus": {
                "type": "string",
                "description": "Optional focus, e.g. 'identify missing answers' or 'summarize progress'.",
            }
        },
        "required": [],
        "additionalProperties": False,
    }

    def __init__(self, *, llm: LLMHandler, model: str, service_tier: str = "default"):
        self._llm = llm
        self._model = model
        self._service_tier = service_tier
        self._system_prompt = load_prompt("tools/background_reasoning_system.txt").strip()

    @staticmethod
    def _stage_questions_text(state: AgentState) -> str:
        return (getattr(state, "current_stage_questions_text", "") or "")[:8000]

    @staticmethod
    def _stage_requirements_text(state: AgentState) -> str:
        return (getattr(state, "current_stage_requirements_text", "") or "")[:8000]

    @staticmethod
    def _all_stage_summaries_text(state: AgentState) -> str:
        summaries = getattr(state, "stage_summaries", {}) or {}
        if not summaries:
            return "(no previous stage summaries)"
        # Preserve insertion order; keys are stage ids.
        parts: list[str] = []
        for stage_id, summary in summaries.items():
            parts.append(f"[{stage_id}]\n{summary}".rstrip())
        return "\n\n".join(parts)[:12000]

    @staticmethod
    def _current_stage_conversation_text(state: AgentState) -> str:
        # Provide only user/assistant/tool messages; avoid depending on system prompt parsing.
        lines: list[str] = []
        for m in state.current_conversation:
            role = m.get("role")
            if role not in ("user", "assistant", "tool"):
                continue
            content = str(m.get("content") or "").strip()
            if not content:
                continue
            lines.append(f"{role}: {content}")
        return "\n".join(lines)[:12000]

    def _run_sync(self, *, focus: str, stage_questions: str, stage_requirements: str, stage_summaries: str, conversation_text: str) -> str:
        prompt = render_prompt(
            "tools/background_reasoning_user.txt",
            focus=focus,
            stage_questions=stage_questions,
            stage_requirements=stage_requirements,
            stage_summaries=stage_summaries,
            conversation_text=conversation_text,
        )
        
        resp = self._llm.chat_completion(
            model=self._model,
            messages=[
                {"role": "system", "content": self._system_prompt},
                {"role": "user", "content": prompt},
            ],
            task_type="background_reasoning",
            service_tier=self._service_tier,
        )
        return resp.choices[0].message.content or ""

    def execute(self, *, state: AgentState, arguments: dict[str, Any]) -> ToolResult:
        mode = (arguments or {}).get("mode") or "in_stage"
        focus = (arguments or {}).get("focus") or "Identify what's answered vs. missing and propose next best questions."
        stage_questions = self._stage_questions_text(state)
        stage_requirements = self._stage_requirements_text(state)
        stage_summaries = self._all_stage_summaries_text(state)
        conversation_text = "" if mode == "stage_start" else self._current_stage_conversation_text(state)

        # Run synchronously and return the reasoning directly as the tool result.
        # This avoids deferred "re-injection" and makes the result immediately available to the model
        # as a normal tool message.
        result_text = self._run_sync(
            focus=focus,
            stage_questions=stage_questions,
            stage_requirements=stage_requirements,
            stage_summaries=stage_summaries,
            conversation_text=conversation_text,
        ).strip()

        if not result_text:
            return ToolResult(content="[Background Reasoning Ergebnis]\n(kein Ergebnis)")

        return ToolResult(content="[Background Reasoning Ergebnis]\n" + result_text)
