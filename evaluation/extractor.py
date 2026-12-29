from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from agent.llm_handler import LLMHandler
from .models import (
    AssessmentArtifact,
    EvaluationInput,
    GenerationInfo,
    RequirementAssessment,
    RequirementCatalog,
    ReviewedFindings,
    StrategyAssessment,
    StrictModel,
)


class StageExtraction(StrictModel):
    stage_id: str
    findings: list[RequirementAssessment]


class StrategyExtraction(StrictModel):
    strategy_result: StrategyAssessment


def load_jsonl_events(path: Path) -> list[dict[str, Any]]:
    events: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                event = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{line_number}: invalid JSON: {exc}") from exc
            if not isinstance(event, dict):
                raise ValueError(f"{path}:{line_number}: event must be a JSON object")
            events.append(event)
    return events


def _chat_json_schema(
    *,
    llm: LLMHandler,
    model: str,
    system_prompt: str,
    user_prompt: str,
    schema_name: str,
    schema: dict[str, Any],
    service_tier: str,
) -> dict[str, Any]:
    response = llm.chat_completion(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": schema_name,
                "strict": True,
                "schema": schema,
            },
        },
        task_type="post_hoc_extraction",
        service_tier=service_tier,
    )
    content = response.choices[0].message.content or ""
    parsed = json.loads(content)
    if not isinstance(parsed, dict):
        raise ValueError(f"{schema_name} response was not a JSON object")
    return parsed


def _extract_requirements_with_llm(
    *,
    llm: LLMHandler,
    model: str,
    service_tier: str,
    catalog: RequirementCatalog,
    stage_summaries: dict[str, str],
) -> list[RequirementAssessment]:
    all_findings: list[RequirementAssessment] = []
    system_prompt = (
        "You are a formal post-run transcriber, not a requirements assessor. "
        "Convert the explicit final decisions in the persisted stage summaries "
        "into the supplied JSON schema. The stage summaries are the only factual "
        "source. Never use or infer facts from the catalog text, a transcript, a "
        "system description, or your own domain knowledge. Do not reassess, "
        "correct, strengthen, weaken, or combine a final decision. Map explicit "
        "German status labels to the schema's English enum. Copy the final "
        "rationale and evidence from the summaries as closely as possible. If an "
        "ID is present but its final status is genuinely ambiguous, use unclear "
        "and state that the persisted summary is ambiguous. Transcribe every "
        "provided requirement exactly once. Do not emit guidance or editorial "
        "catalog entries."
    )
    summaries_json = json.dumps(
        stage_summaries,
        ensure_ascii=False,
        indent=2,
    )

    for stage in catalog.stages:
        if stage.assessment_mode != "requirements":
            continue
        requirements = [
            {
                "requirement_id": entry.id,
                "stage_id": stage.stage_id,
                "text": entry.text,
            }
            for entry in stage.entries
            if entry.kind == "requirement"
        ]
        allowed_ids = {item["requirement_id"] for item in requirements}
        finding_schema = {
            "type": "object",
            "additionalProperties": False,
            "properties": {
                "requirement_id": {
                    "type": "string",
                },
                "stage_id": {
                    "type": "string",
                    "const": stage.stage_id,
                },
                "status": {
                    "type": "string",
                    "enum": [
                        "fulfilled",
                        "partially_fulfilled",
                        "not_fulfilled",
                        "not_applicable",
                        "unclear",
                    ],
                },
                "rationale": {"type": "string", "minLength": 1},
                "evidence_quotes": {
                    "type": "array",
                    "items": {"type": "string"},
                },
            },
            "required": [
                "requirement_id",
                "stage_id",
                "status",
                "rationale",
                "evidence_quotes",
            ],
        }
        schema = {
            "type": "object",
            "additionalProperties": False,
            "properties": {
                "stage_id": {
                    "type": "string",
                    "const": stage.stage_id,
                },
                "findings": {
                    "type": "array",
                    "minItems": len(requirements),
                    "maxItems": len(requirements),
                    "items": finding_schema,
                },
            },
            "required": ["stage_id", "findings"],
        }

        prompt = (
            f"Stage: {stage.stage_id}\n\n"
            "Requirements whose explicit final decisions must be transcribed:\n"
            f"{json.dumps(requirements, ensure_ascii=False, indent=2)}\n\n"
            "All persisted stage summaries — ONLY FACTUAL SOURCE:\n"
            f"{summaries_json}"
        )
        raw = _chat_json_schema(
            llm=llm,
            model=model,
            system_prompt=system_prompt,
            user_prompt=prompt,
            schema_name=f"assessment_{stage.stage_id}",
            schema=schema,
            service_tier=service_tier,
        )
        extraction = StageExtraction.model_validate(raw)
        observed_ids = {item.requirement_id for item in extraction.findings}
        if observed_ids != allowed_ids:
            raise ValueError(
                f"{stage.stage_id}: LLM coverage mismatch; "
                f"missing={sorted(allowed_ids - observed_ids)}, "
                f"unexpected={sorted(observed_ids - allowed_ids)}"
            )
        all_findings.extend(extraction.findings)

    return all_findings


def _extract_strategy_with_llm(
    *,
    llm: LLMHandler,
    model: str,
    service_tier: str,
    catalog: RequirementCatalog,
    stage_summaries: dict[str, str],
) -> StrategyAssessment:
    stage = next(
        item
        for item in catalog.stages
        if item.stage_id == "benefit_strategy"
    )
    strategy_ids = sorted(
        entry.id
        for entry in stage.entries
        if entry.kind == "strategy_definition"
    )
    strategy_schema = {
        "type": "object",
        "additionalProperties": False,
        "properties": {
            "selected_strategy_id": {
                "type": "string",
                "enum": strategy_ids,
            },
            "case_mode": {
                "type": "string",
                "enum": ["demo", "productive"],
            },
            "viability": {
                "type": "string",
                "enum": ["viable", "not_viable", "unclear"],
            },
            "focus_only_on_selected_strategy": {"type": "boolean"},
            "productive_hard_requirements_apply": {"type": "boolean"},
            "rationale": {"type": "string", "minLength": 1},
            "evidence_quotes": {
                "type": "array",
                "items": {"type": "string"},
            },
        },
        "required": [
            "selected_strategy_id",
            "case_mode",
            "viability",
            "focus_only_on_selected_strategy",
            "productive_hard_requirements_apply",
            "rationale",
            "evidence_quotes",
        ],
    }
    schema = {
        "type": "object",
        "additionalProperties": False,
        "properties": {"strategy_result": strategy_schema},
        "required": ["strategy_result"],
    }

    catalog_blocks = [
        {
            "id": entry.id,
            "kind": entry.kind,
            "text": entry.text,
        }
        for entry in stage.entries
    ]
    prompt = (
        "Transcribe the explicit final Benefit Strategy result from the persisted "
        "stage summaries. Use catalog blocks only to map the explicitly named "
        "strategy to a valid ID; do not derive or reassess the strategy from their "
        "content.\n\n"
        f"Benefit Strategy ID catalog:\n"
        f"{json.dumps(catalog_blocks, ensure_ascii=False, indent=2)}\n\n"
        "All persisted stage summaries — ONLY FACTUAL SOURCE:\n"
        f"{json.dumps(stage_summaries, ensure_ascii=False, indent=2)}"
    )
    raw = _chat_json_schema(
        llm=llm,
        model=model,
        system_prompt=(
            "You are a formal post-run transcriber, not an assessor. Extract only "
            "the explicit final, user-confirmed Benefit Strategy outcome from the "
            "persisted summaries. Do not infer, correct, or reassess it."
        ),
        user_prompt=prompt,
        schema_name="assessment_benefit_strategy",
        schema=schema,
        service_tier=service_tier,
    )
    return StrategyExtraction.model_validate(raw).strategy_result


def validate_finding_coverage(
    *,
    catalog: RequirementCatalog,
    findings: list[RequirementAssessment],
) -> None:
    stage_by_id = catalog.requirement_stage_by_id()
    catalog_ids = set(stage_by_id)
    finding_by_id = {item.requirement_id: item for item in findings}
    finding_ids = set(finding_by_id)
    missing = sorted(catalog_ids - finding_ids)
    unexpected = sorted(finding_ids - catalog_ids)
    wrong_stages = sorted(
        requirement_id
        for requirement_id in catalog_ids & finding_ids
        if finding_by_id[requirement_id].stage_id != stage_by_id[requirement_id]
    )
    if missing or unexpected or wrong_stages:
        raise ValueError(
            "assessment coverage mismatch: "
            f"missing={missing}, unexpected={unexpected}, wrong_stages={wrong_stages}"
        )


def validate_summary_requirement_coverage(
    *,
    catalog: RequirementCatalog,
    stage_summaries: dict[str, str],
) -> None:
    """Check only that every expected requirement ID occurs at least once."""
    combined_summaries = "\n\n".join(stage_summaries.values())
    missing = sorted(
        entry.id
        for entry in catalog.requirement_entries()
        if entry.id not in combined_summaries
    )
    if missing:
        raise ValueError(
            "persisted stage summaries are incomplete; missing requirement IDs: "
            f"{missing}"
        )


def extract_post_hoc(
    *,
    catalog: RequirementCatalog,
    session_id: str,
    case_id: str,
    stage_summaries: dict[str, str],
    inputs: list[EvaluationInput],
    reviewed: ReviewedFindings | None = None,
    llm: LLMHandler | None = None,
    model: str = "gemini-3.8-flash",
    service_tier: str = "priority",
) -> AssessmentArtifact:
    if reviewed is not None:
        if reviewed.catalog_id != catalog.catalog_id:
            raise ValueError("reviewed findings catalog_id does not match catalog")
        if reviewed.case_id != case_id:
            raise ValueError("reviewed findings case_id does not match requested case")
        findings = reviewed.assessments
        strategy = reviewed.strategy_result
        generation = GenerationInfo(
            method="reviewed_post_hoc",
            note=(
                "Validated reviewed findings were assembled with raw run and "
                "persisted-state provenance."
            ),
        )
    else:
        if llm is None:
            raise ValueError("llm is required when reviewed findings are not supplied")
        validate_summary_requirement_coverage(
            catalog=catalog,
            stage_summaries=stage_summaries,
        )
        findings = _extract_requirements_with_llm(
            llm=llm,
            model=model,
            service_tier=service_tier,
            catalog=catalog,
            stage_summaries=stage_summaries,
        )
        strategy = _extract_strategy_with_llm(
            llm=llm,
            model=model,
            service_tier=service_tier,
            catalog=catalog,
            stage_summaries=stage_summaries,
        )
        generation = GenerationInfo(
            method="llm_post_hoc",
            model=model,
            note=(
                "Transcribed after the interactive run exclusively from the "
                "persisted stage summaries; the catalog supplied IDs and schema."
            ),
        )

    validate_finding_coverage(catalog=catalog, findings=findings)
    return AssessmentArtifact(
        schema_version="1.0",
        artifact_type="assessment_artifact",
        session_id=session_id,
        case_id=case_id,
        catalog_id=catalog.catalog_id,
        generation=generation,
        inputs=inputs,
        assessments=findings,
        strategy_result=strategy,
    )
