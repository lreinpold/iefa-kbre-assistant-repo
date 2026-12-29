from __future__ import annotations

from pathlib import Path
from typing import Any


def _project_root() -> Path:
    # agent/ lives directly under the repo root.
    return Path(__file__).resolve().parents[1]


def load_prompt(relative_path_under_prompts: str) -> str:
    """
    Load a UTF-8 prompt file from `<repo_root>/prompts/<relative_path_under_prompts>`.
    """
    prompt_path = _project_root() / "prompts" / relative_path_under_prompts
    return prompt_path.read_text(encoding="utf-8")


def render_prompt(relative_path_under_prompts: str, **kwargs: Any) -> str:
    """
    Load and format a prompt template from the prompts folder.
    Uses Python `str.format(**kwargs)`.
    """
    tmpl = load_prompt(relative_path_under_prompts)
    return tmpl.format(**kwargs)


def extract_stage_questions_from_system_prompt(system_prompt_text: str) -> str:
    """
    Best-effort extraction of the current stage checklist/questions from the system prompt text.
    Note: Prefer using AgentState.current_stage_questions_text for deterministic access.
    """
    if not system_prompt_text:
        return ""
    marker_de = "Fragen, die in dieser Stage beantwortet werden müssen (Checkliste):"
    marker_en = "Questions that need to be answered in this stage"

    idx = system_prompt_text.find(marker_de)
    if idx != -1:
        start = idx + len(marker_de)
        return system_prompt_text[start:].strip()

    idx = system_prompt_text.find(marker_en)
    if idx != -1:
        start = idx + len(marker_en)
        return system_prompt_text[start:].strip()

    return ""

