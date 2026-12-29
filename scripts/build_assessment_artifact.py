from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from agent.llm_handler import LLMHandler
from config import AppConfig
from evaluation.extractor import extract_post_hoc, load_jsonl_events
from evaluation.models import (
    EvaluationInput,
    load_requirement_catalog,
    load_reviewed_findings,
)


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _display_path(path: Path) -> str:
    resolved = path.resolve()
    try:
        return resolved.relative_to(PROJECT_ROOT).as_posix()
    except ValueError:
        return resolved.as_posix()


def _input(kind: str, path: Path) -> EvaluationInput:
    return EvaluationInput(
        kind=kind,
        path=_display_path(path),
        sha256=_sha256(path),
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Create a formal assessment artifact after an interactive run. By "
            "default an LLM transcribes final decisions exclusively from the "
            "persisted stage summaries; the catalog supplies IDs and schema. Log "
            "and system description are retained only as provenance inputs. "
            "--reviewed-findings provides a deterministic offline path."
        )
    )
    parser.add_argument("--catalog", type=Path, required=True)
    parser.add_argument("--log", type=Path, required=True)
    parser.add_argument("--state", type=Path, required=True)
    parser.add_argument("--system-description", type=Path, required=True)
    parser.add_argument("--session-id", required=True)
    parser.add_argument("--case-id", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--reviewed-findings", type=Path)
    parser.add_argument("--model", default=AppConfig().summary_model)
    parser.add_argument(
        "--service-tier",
        default=AppConfig().service_tier,
        help="Inference tier for OpenAI models; currently ignored for Gemini.",
    )
    args = parser.parse_args()

    catalog_path = args.catalog.resolve()
    log_path = args.log.resolve()
    state_path = args.state.resolve()
    description_path = args.system_description.resolve()
    output_path = args.output.resolve()

    catalog = load_requirement_catalog(catalog_path)
    load_jsonl_events(log_path)
    state_data = json.loads(state_path.read_text(encoding="utf-8"))
    stage_summaries = dict(state_data.get("stage_summaries") or {})
    description_path.read_text(encoding="utf-8")

    inputs = [
        _input("requirement_catalog", catalog_path),
        _input("session_log", log_path),
        _input("state", state_path),
        _input("system_description", description_path),
    ]
    markdown_path = log_path.with_suffix(".md")
    if markdown_path.exists():
        inputs.append(_input("markdown_log", markdown_path))

    reviewed = None
    llm = None
    if args.reviewed_findings:
        reviewed_path = args.reviewed_findings.resolve()
        reviewed = load_reviewed_findings(reviewed_path)
        inputs.append(_input("reviewed_findings", reviewed_path))
    else:
        llm = LLMHandler.from_environment(
            dotenv_path=PROJECT_ROOT / ".env",
            override=True,
        )
        llm.validate_models([args.model])

    artifact = extract_post_hoc(
        catalog=catalog,
        session_id=args.session_id,
        case_id=args.case_id,
        stage_summaries=stage_summaries,
        inputs=inputs,
        reviewed=reviewed,
        llm=llm,
        model=args.model,
        service_tier=args.service_tier,
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        artifact.model_dump_json(indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        f"Wrote {output_path} with {len(artifact.assessments)} validated findings "
        f"using {artifact.generation.method}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
