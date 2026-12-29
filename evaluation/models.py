from __future__ import annotations

import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


AssessmentStatus = Literal[
    "fulfilled",
    "partially_fulfilled",
    "not_fulfilled",
    "not_applicable",
    "unclear",
]

CatalogEntryKind = Literal[
    "heading",
    "requirement",
    "guidance",
    "editorial_instruction",
    "strategy_definition",
]


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class SourceLocation(StrictModel):
    file: str
    start_line: int = Field(ge=1)
    end_line: int = Field(ge=1)

    @model_validator(mode="after")
    def end_not_before_start(self) -> "SourceLocation":
        if self.end_line < self.start_line:
            raise ValueError("end_line must not be before start_line")
        return self


class CatalogEntry(StrictModel):
    id: str = Field(pattern=r"^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+$")
    kind: CatalogEntryKind
    text: str = Field(min_length=1)
    source: SourceLocation


class CatalogStage(StrictModel):
    stage_id: str = Field(pattern=r"^[a-z][a-z0-9_]*$")
    title: str = Field(min_length=1)
    assessment_mode: Literal[
        "requirements",
        "strategy_recommendation",
        "information_only",
    ]
    source_file: str | None = None
    source_sha256: str | None = Field(
        default=None,
        pattern=r"^[0-9a-f]{64}$",
    )
    entries: list[CatalogEntry]

    @model_validator(mode="after")
    def unique_entry_ids(self) -> "CatalogStage":
        ids = [entry.id for entry in self.entries]
        duplicates = sorted({entry_id for entry_id in ids if ids.count(entry_id) > 1})
        if duplicates:
            raise ValueError(f"duplicate catalog entry ids: {duplicates}")
        return self


class RequirementCatalog(StrictModel):
    schema_version: Literal["1.0"]
    catalog_id: str = Field(min_length=1)
    title: str = Field(min_length=1)
    description: str = Field(min_length=1)
    stages: list[CatalogStage]

    @model_validator(mode="after")
    def unique_ids_and_stages(self) -> "RequirementCatalog":
        stage_ids = [stage.stage_id for stage in self.stages]
        duplicate_stages = sorted(
            {stage_id for stage_id in stage_ids if stage_ids.count(stage_id) > 1}
        )
        if duplicate_stages:
            raise ValueError(f"duplicate stage ids: {duplicate_stages}")

        entry_ids = [
            entry.id
            for stage in self.stages
            for entry in stage.entries
        ]
        duplicate_entries = sorted(
            {entry_id for entry_id in entry_ids if entry_ids.count(entry_id) > 1}
        )
        if duplicate_entries:
            raise ValueError(f"duplicate catalog entry ids: {duplicate_entries}")
        return self

    def requirement_entries(self) -> list[CatalogEntry]:
        return [
            entry
            for stage in self.stages
            for entry in stage.entries
            if entry.kind == "requirement"
        ]

    def requirement_stage_by_id(self) -> dict[str, str]:
        return {
            entry.id: stage.stage_id
            for stage in self.stages
            for entry in stage.entries
            if entry.kind == "requirement"
        }


class RequirementAssessment(StrictModel):
    requirement_id: str = Field(
        pattern=r"^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+$"
    )
    stage_id: str = Field(pattern=r"^[a-z][a-z0-9_]*$")
    status: AssessmentStatus
    rationale: str = Field(min_length=1)
    evidence_quotes: list[str] = Field(default_factory=list)


class StrategyAssessment(StrictModel):
    selected_strategy_id: str = Field(
        pattern=r"^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+$"
    )
    case_mode: Literal["demo", "productive"]
    viability: Literal["viable", "not_viable", "unclear"]
    focus_only_on_selected_strategy: bool
    productive_hard_requirements_apply: bool
    rationale: str = Field(min_length=1)
    evidence_quotes: list[str] = Field(default_factory=list)


class ReviewedFindings(StrictModel):
    schema_version: Literal["1.0"]
    artifact_type: Literal["reviewed_findings"]
    case_id: str = Field(min_length=1)
    catalog_id: str = Field(min_length=1)
    assessments: list[RequirementAssessment]
    strategy_result: StrategyAssessment

    @model_validator(mode="after")
    def unique_assessments(self) -> "ReviewedFindings":
        ids = [item.requirement_id for item in self.assessments]
        duplicates = sorted(
            {requirement_id for requirement_id in ids if ids.count(requirement_id) > 1}
        )
        if duplicates:
            raise ValueError(f"duplicate reviewed assessment ids: {duplicates}")
        return self


class EvaluationInput(StrictModel):
    kind: Literal[
        "session_log",
        "state",
        "markdown_log",
        "system_description",
        "requirement_catalog",
        "reviewed_findings",
    ]
    path: str = Field(min_length=1)
    sha256: str = Field(pattern=r"^[0-9a-f]{64}$")


class GenerationInfo(StrictModel):
    method: Literal["llm_post_hoc", "reviewed_post_hoc"]
    model: str | None = None
    note: str | None = None


class AssessmentArtifact(StrictModel):
    schema_version: Literal["1.0"]
    artifact_type: Literal["assessment_artifact"]
    session_id: str = Field(min_length=1)
    case_id: str = Field(min_length=1)
    catalog_id: str = Field(min_length=1)
    generation: GenerationInfo
    inputs: list[EvaluationInput]
    assessments: list[RequirementAssessment]
    strategy_result: StrategyAssessment

    @model_validator(mode="after")
    def unique_assessments(self) -> "AssessmentArtifact":
        ids = [item.requirement_id for item in self.assessments]
        duplicates = sorted(
            {requirement_id for requirement_id in ids if ids.count(requirement_id) > 1}
        )
        if duplicates:
            raise ValueError(f"duplicate assessment ids: {duplicates}")
        return self


class GoldExpected(StrictModel):
    schema_version: Literal["1.0"]
    artifact_type: Literal["gold_expected"]
    case_id: str = Field(min_length=1)
    title: str = Field(min_length=1)
    catalog_id: str = Field(min_length=1)
    system_description: str = Field(min_length=1)
    expected_assessments: list[RequirementAssessment]
    expected_strategy: StrategyAssessment

    @model_validator(mode="after")
    def unique_assessments(self) -> "GoldExpected":
        ids = [item.requirement_id for item in self.expected_assessments]
        duplicates = sorted(
            {requirement_id for requirement_id in ids if ids.count(requirement_id) > 1}
        )
        if duplicates:
            raise ValueError(f"duplicate expected assessment ids: {duplicates}")
        return self


class StatusMismatch(StrictModel):
    requirement_id: str
    stage_id: str
    expected_status: AssessmentStatus
    observed_status: AssessmentStatus
    expected_rationale: str
    observed_rationale: str


class StrategyMismatch(StrictModel):
    field: str
    expected: str | bool
    observed: str | bool


class ComparisonSummary(StrictModel):
    exact_match: bool
    expected_requirement_count: int = Field(ge=0)
    observed_requirement_count: int = Field(ge=0)
    matched_status_count: int = Field(ge=0)
    status_accuracy: float = Field(ge=0.0, le=1.0)
    missing_requirement_count: int = Field(ge=0)
    unexpected_requirement_count: int = Field(ge=0)
    status_mismatch_count: int = Field(ge=0)
    strategy_mismatch_count: int = Field(ge=0)
    artifact_consistency_error_count: int = Field(ge=0)


class ComparisonReport(StrictModel):
    schema_version: Literal["1.0"]
    artifact_type: Literal["assessment_comparison"]
    case_id: str
    session_id: str
    catalog_id: str
    summary: ComparisonSummary
    expected_status_distribution: dict[AssessmentStatus, int]
    observed_status_distribution: dict[AssessmentStatus, int]
    confusion_matrix: dict[str, dict[str, int]]
    missing_requirement_ids: list[str]
    unexpected_requirement_ids: list[str]
    status_mismatches: list[StatusMismatch]
    strategy_mismatches: list[StrategyMismatch]
    artifact_consistency_errors: list[str]
    stage_results: dict[str, dict[str, int]]


def _load_json(path: Path) -> object:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def load_requirement_catalog(path: Path) -> RequirementCatalog:
    return RequirementCatalog.model_validate(_load_json(path))


def load_gold_expected(path: Path) -> GoldExpected:
    return GoldExpected.model_validate(_load_json(path))


def load_assessment_artifact(path: Path) -> AssessmentArtifact:
    return AssessmentArtifact.model_validate(_load_json(path))


def load_reviewed_findings(path: Path) -> ReviewedFindings:
    return ReviewedFindings.model_validate(_load_json(path))
