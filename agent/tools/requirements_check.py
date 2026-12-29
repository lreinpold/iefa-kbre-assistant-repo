from __future__ import annotations

from pathlib import Path
from typing import Any, Optional

from ..llm_handler import LLMHandler
from ..state import AgentState
from ..prompting import load_prompt, render_prompt
from .base import BaseTool, ToolResult


class RequirementsCheckTool(BaseTool):
    name = "requirements_check"
    description = (
        "Runs a requirements check for the current stage (if a requirements file exists). "
        "Use this after you believe all stage questions were answered."
    )
    parameters: dict[str, Any] = {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False,
    }

    def __init__(self, *, llm: LLMHandler, model: str, requirements_file: Optional[Path], requirements_note: Optional[str] = None, service_tier: str = "default"):
        self._llm = llm
        self._model = model
        self._requirements_file = requirements_file
        self._requirements_note = requirements_note
        self._service_tier = service_tier
        self._system_prompt = load_prompt("tools/requirements_check_system.txt").strip()

    def execute(self, *, state: AgentState, arguments: dict[str, Any]) -> ToolResult:
        if not self._requirements_file:
            note = (self._requirements_note or "").strip()
            if note:
                return ToolResult(content=f"Für diese Stage gibt es bewusst keinen Requirements Check. Hinweis: {note}")
            return ToolResult(content="Für diese Stage gibt es bewusst keinen Requirements Check (info-only Stage).")

        requirements_text = self._requirements_file.read_text(encoding="utf-8")

        def _keep(m: dict[str, Any]) -> bool:
            if not m.get("content"):
                return False
            if m.get("role") != "system":
                return True
            # Den Chat-Systemprompt nicht in den Gesprächsverlauf übernehmen; als
            # System-Message injizierte Background-Reasoning-Ergebnisse (Legacy) bleiben drin.
            return str(m.get("content")).lstrip().startswith("[Background Reasoning Ergebnis]")

        conversation_text = "\n".join(
            f"{m.get('role')}: {m.get('content')}" for m in state.current_conversation if _keep(m)
        )
        prompt = render_prompt(
            "tools/requirements_check_user.txt",
            requirements_text=requirements_text,
            conversation_text=conversation_text,
        )

        resp = self._llm.chat_completion(
            model=self._model,
            messages=[
                {"role": "system", "content": self._system_prompt},
                {"role": "user", "content": prompt},
            ],
            task_type="requirements_check",
            service_tier=self._service_tier,
        )
        content = resp.choices[0].message.content or ""
        return ToolResult(content=content)

