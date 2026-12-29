from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Optional

_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from config import AppConfig

from agent.core import _INTERNAL_START_TRIGGER, build_system_prompt, CliAgent
from agent.state import AgentState


def _read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, data: dict[str, Any], *, overwrite: bool) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and not overwrite:
        raise FileExistsError(f"Output already exists: {path}")
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def _stage_index_by_id(config: AppConfig) -> dict[str, int]:
    return {s.id: i for i, s in enumerate(config.stages)}


def _requirements_text_for_stage(config: AppConfig, *, stage_index: int) -> str:
    stage = config.stages[stage_index]
    try:
        if stage.requirements_file and stage.requirements_file.exists():
            return stage.requirements_file.read_text(encoding="utf-8")
    except Exception:
        pass
    return "In dieser Stage werden nur Informationen erhoben. Es gibt in dieser Stage daher keine Anforderungen, die zu überprüfen wären."


def _questions_text_for_stage(config: AppConfig, *, stage_index: int) -> str:
    stage = config.stages[stage_index]
    try:
        return stage.questions_file.read_text(encoding="utf-8")
    except Exception:
        return ""


def _first_question_from_questions_file(config: AppConfig, *, stage_index: int) -> str:
    raw = _questions_text_for_stage(config, stage_index=stage_index)
    questions = CliAgent._parse_questions(raw)
    return (questions[0].strip() if questions else "").strip()


def _first_assistant_question_from_existing_conversation(messages: list[dict[str, Any]]) -> Optional[str]:
    """
    Best-effort: find the first assistant message after the internal stage start trigger.
    Prefers the first non-empty assistant content.
    """
    if not messages:
        return None

    start_idx = -1
    for i, m in enumerate(messages):
        if m.get("role") == "user" and str(m.get("content") or "").strip() == _INTERNAL_START_TRIGGER:
            start_idx = i

    for m in messages[start_idx + 1 :]:
        if m.get("role") != "assistant":
            continue
        content = str(m.get("content") or "").strip()
        if content:
            return content
    return None


def reset_state_file_to_stage_start(
    *,
    input_path: Path,
    output_path: Path,
    target_stage_id: str,
    overwrite: bool,
) -> Path:
    config = AppConfig()
    idx_by_id = _stage_index_by_id(config)
    if target_stage_id not in idx_by_id:
        known = ", ".join(idx_by_id.keys())
        raise ValueError(f"Unknown stage id '{target_stage_id}'. Known: {known}")

    raw = _read_json(input_path)
    original_state = AgentState.from_dict(raw)
    original_conversation = list(original_state.current_conversation or [])

    target_index = idx_by_id[target_stage_id]
    stage_ids_in_order = [s.id for s in config.stages]
    allowed_prior_stage_ids = set(stage_ids_in_order[:target_index])

    # Reset progress markers: keep only stages BEFORE the target stage.
    stage_summaries = dict(getattr(original_state, "stage_summaries", {}) or {})
    stage_summaries = {k: v for k, v in stage_summaries.items() if k in allowed_prior_stage_ids}

    completed_stage_ids = list(getattr(original_state, "completed_stage_ids", []) or [])
    completed_stage_ids = [sid for sid in completed_stage_ids if sid in allowed_prior_stage_ids]

    # Initialize new state at the requested stage.
    new_state = AgentState(current_stage_id=target_stage_id, current_stage_index=target_index)
    new_state.stage_summaries = stage_summaries
    new_state.completed_stage_ids = completed_stage_ids
    new_state.current_stage_questions_text = _questions_text_for_stage(config, stage_index=target_index)
    new_state.current_stage_requirements_text = _requirements_text_for_stage(config, stage_index=target_index)
    new_state.pending_background_reasoning = None

    system_prompt = build_system_prompt(config=config, state=new_state)
    new_state.reinitialize_conversation(system_prompt)

    # Ensure the state is "awaiting input" at the first question of the stage.
    first_question = None
    if original_state.current_stage_id == target_stage_id:
        first_question = _first_assistant_question_from_existing_conversation(original_conversation)
    if not first_question:
        first_question = _first_question_from_questions_file(config, stage_index=target_index)

    new_state.current_conversation.append({"role": "user", "content": _INTERNAL_START_TRIGGER})
    new_state.current_conversation.append({"role": "assistant", "content": first_question})

    _write_json(output_path, new_state.to_dict(), overwrite=overwrite)
    return output_path


def _default_output_path(input_path: Path, stage_id: str) -> Path:
    return input_path.with_name(f"{input_path.stem}__reset_{stage_id}{input_path.suffix}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Reset a persisted test-mode state JSON to the beginning of a given stage.\n"
            "- Keeps summaries/completed markers only for stages BEFORE the given stage.\n"
            "- Resets conversation so it ends at the first assistant question of the stage."
        )
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Path to the input state JSON (e.g. logs_v2/state_demo.json).",
    )
    parser.add_argument(
        "--stage",
        required=True,
        help="Target stage id (see config.py).",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output path for the reset copy (default: <input>__reset_<stage>.json).",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite output file if it exists.",
    )

    args = parser.parse_args()
    input_path = Path(args.input)
    if not input_path.exists():
        raise FileNotFoundError(f"Input not found: {input_path}")

    stage_id = str(args.stage).strip()
    output_path = Path(args.output) if args.output else _default_output_path(input_path, stage_id)

    written = reset_state_file_to_stage_start(
        input_path=input_path,
        output_path=output_path,
        target_stage_id=stage_id,
        overwrite=bool(args.overwrite),
    )
    print(str(written))


if __name__ == "__main__":
    main()

