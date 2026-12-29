from __future__ import annotations

from collections import Counter

from .models import (
    AssessmentArtifact,
    ComparisonReport,
    ComparisonSummary,
    GoldExpected,
    RequirementCatalog,
    StatusMismatch,
    StrategyMismatch,
)


STATUS_ORDER = [
    "fulfilled",
    "partially_fulfilled",
    "not_fulfilled",
    "not_applicable",
    "unclear",
]

STRATEGY_FIELDS = [
    "selected_strategy_id",
    "case_mode",
    "viability",
    "focus_only_on_selected_strategy",
    "productive_hard_requirements_apply",
]


class GoldCoverageError(ValueError):
    """Raised when the gold file does not fully and consistently cover the catalog."""


def _distribution(items: list[object]) -> dict[str, int]:
    counter = Counter(getattr(item, "status") for item in items)
    return {status: counter.get(status, 0) for status in STATUS_ORDER}


def _validate_gold_coverage(
    *,
    catalog: RequirementCatalog,
    gold: GoldExpected,
) -> None:
    if gold.catalog_id != catalog.catalog_id:
        raise GoldCoverageError(
            f"gold catalog_id {gold.catalog_id!r} does not match "
            f"{catalog.catalog_id!r}"
        )

    stage_by_id = catalog.requirement_stage_by_id()
    catalog_ids = set(stage_by_id)
    gold_by_id = {
        item.requirement_id: item
        for item in gold.expected_assessments
    }
    missing = sorted(catalog_ids - set(gold_by_id))
    unexpected = sorted(set(gold_by_id) - catalog_ids)
    wrong_stages = sorted(
        requirement_id
        for requirement_id in catalog_ids & set(gold_by_id)
        if gold_by_id[requirement_id].stage_id != stage_by_id[requirement_id]
    )
    if missing or unexpected or wrong_stages:
        raise GoldCoverageError(
            "gold coverage mismatch: "
            f"missing={missing}, unexpected={unexpected}, wrong_stages={wrong_stages}"
        )


def compare_assessments(
    *,
    catalog: RequirementCatalog,
    gold: GoldExpected,
    observed: AssessmentArtifact,
) -> ComparisonReport:
    _validate_gold_coverage(catalog=catalog, gold=gold)

    stage_by_id = catalog.requirement_stage_by_id()
    expected_by_id = {
        item.requirement_id: item
        for item in gold.expected_assessments
    }
    observed_by_id = {
        item.requirement_id: item
        for item in observed.assessments
    }

    expected_ids = set(expected_by_id)
    observed_ids = set(observed_by_id)
    missing_ids = sorted(expected_ids - observed_ids)
    unexpected_ids = sorted(observed_ids - expected_ids)
    common_ids = sorted(expected_ids & observed_ids)

    status_mismatches: list[StatusMismatch] = []
    matched_status_count = 0
    confusion: dict[str, dict[str, int]] = {
        expected_status: {observed_status: 0 for observed_status in STATUS_ORDER}
        for expected_status in STATUS_ORDER
    }

    stage_results: dict[str, dict[str, int]] = {}
    for stage in catalog.stages:
        if stage.assessment_mode == "requirements":
            stage_results[stage.stage_id] = {
                "expected": 0,
                "observed": 0,
                "matched": 0,
                "status_mismatched": 0,
                "missing": 0,
                "unexpected": 0,
            }

    for requirement_id, expected_item in expected_by_id.items():
        stage_results[expected_item.stage_id]["expected"] += 1

    for requirement_id, observed_item in observed_by_id.items():
        stage_id = stage_by_id.get(requirement_id, observed_item.stage_id)
        if stage_id in stage_results:
            stage_results[stage_id]["observed"] += 1

    for requirement_id in missing_ids:
        stage_results[expected_by_id[requirement_id].stage_id]["missing"] += 1

    for requirement_id in unexpected_ids:
        stage_id = observed_by_id[requirement_id].stage_id
        if stage_id in stage_results:
            stage_results[stage_id]["unexpected"] += 1

    for requirement_id in common_ids:
        expected_item = expected_by_id[requirement_id]
        observed_item = observed_by_id[requirement_id]
        confusion[expected_item.status][observed_item.status] += 1
        if expected_item.status == observed_item.status:
            matched_status_count += 1
            stage_results[expected_item.stage_id]["matched"] += 1
        else:
            stage_results[expected_item.stage_id]["status_mismatched"] += 1
            status_mismatches.append(
                StatusMismatch(
                    requirement_id=requirement_id,
                    stage_id=expected_item.stage_id,
                    expected_status=expected_item.status,
                    observed_status=observed_item.status,
                    expected_rationale=expected_item.rationale,
                    observed_rationale=observed_item.rationale,
                )
            )

    strategy_mismatches: list[StrategyMismatch] = []
    for field in STRATEGY_FIELDS:
        expected_value = getattr(gold.expected_strategy, field)
        observed_value = getattr(observed.strategy_result, field)
        if expected_value != observed_value:
            strategy_mismatches.append(
                StrategyMismatch(
                    field=field,
                    expected=expected_value,
                    observed=observed_value,
                )
            )

    consistency_errors: list[str] = []
    if observed.catalog_id != catalog.catalog_id:
        consistency_errors.append(
            f"observed catalog_id {observed.catalog_id!r} does not match "
            f"{catalog.catalog_id!r}"
        )
    if observed.case_id != gold.case_id:
        consistency_errors.append(
            f"observed case_id {observed.case_id!r} does not match {gold.case_id!r}"
        )
    for requirement_id in common_ids:
        expected_stage = stage_by_id[requirement_id]
        observed_stage = observed_by_id[requirement_id].stage_id
        if observed_stage != expected_stage:
            consistency_errors.append(
                f"{requirement_id}: observed stage_id {observed_stage!r} does not "
                f"match catalog stage {expected_stage!r}"
            )

    expected_count = len(expected_by_id)
    exact_match = not (
        missing_ids
        or unexpected_ids
        or status_mismatches
        or strategy_mismatches
        or consistency_errors
    )
    accuracy = matched_status_count / expected_count if expected_count else 1.0

    return ComparisonReport(
        schema_version="1.0",
        artifact_type="assessment_comparison",
        case_id=gold.case_id,
        session_id=observed.session_id,
        catalog_id=catalog.catalog_id,
        summary=ComparisonSummary(
            exact_match=exact_match,
            expected_requirement_count=expected_count,
            observed_requirement_count=len(observed_by_id),
            matched_status_count=matched_status_count,
            status_accuracy=accuracy,
            missing_requirement_count=len(missing_ids),
            unexpected_requirement_count=len(unexpected_ids),
            status_mismatch_count=len(status_mismatches),
            strategy_mismatch_count=len(strategy_mismatches),
            artifact_consistency_error_count=len(consistency_errors),
        ),
        expected_status_distribution=_distribution(gold.expected_assessments),
        observed_status_distribution=_distribution(observed.assessments),
        confusion_matrix=confusion,
        missing_requirement_ids=missing_ids,
        unexpected_requirement_ids=unexpected_ids,
        status_mismatches=status_mismatches,
        strategy_mismatches=strategy_mismatches,
        artifact_consistency_errors=consistency_errors,
        stage_results=stage_results,
    )


def render_markdown_report(report: ComparisonReport) -> str:
    summary = report.summary
    lines = [
        f"# Assessment Comparison: {report.session_id}",
        "",
        f"- Case: `{report.case_id}`",
        f"- Catalog: `{report.catalog_id}`",
        f"- Exact match: **{'yes' if summary.exact_match else 'no'}**",
        (
            f"- Status accuracy: **{summary.matched_status_count}/"
            f"{summary.expected_requirement_count} "
            f"({summary.status_accuracy:.1%})**"
        ),
        (
            "- Coverage: "
            f"{summary.missing_requirement_count} missing, "
            f"{summary.unexpected_requirement_count} unexpected"
        ),
        (
            "- Mismatches: "
            f"{summary.status_mismatch_count} status, "
            f"{summary.strategy_mismatch_count} strategy, "
            f"{summary.artifact_consistency_error_count} consistency"
        ),
        "",
        "Rationales and evidence remain in both artifacts for review, but are not "
        "graded automatically.",
        "",
        "## Status distribution",
        "",
        "| Status | Expected | Observed |",
        "| --- | ---: | ---: |",
    ]
    for status in STATUS_ORDER:
        lines.append(
            f"| `{status}` | {report.expected_status_distribution[status]} | "
            f"{report.observed_status_distribution[status]} |"
        )

    lines.extend(
        [
            "",
            "## Stage results",
            "",
            "| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    for stage_id, result in report.stage_results.items():
        lines.append(
            f"| `{stage_id}` | {result['expected']} | {result['observed']} | "
            f"{result['matched']} | {result['status_mismatched']} | "
            f"{result['missing']} | {result['unexpected']} |"
        )

    if report.status_mismatches:
        lines.extend(
            [
                "",
                "## Status mismatches",
                "",
                "| Requirement | Stage | Expected | Observed |",
                "| --- | --- | --- | --- |",
            ]
        )
        for mismatch in report.status_mismatches:
            lines.append(
                f"| `{mismatch.requirement_id}` | `{mismatch.stage_id}` | "
                f"`{mismatch.expected_status}` | `{mismatch.observed_status}` |"
            )

    if report.missing_requirement_ids:
        lines.extend(["", "## Missing requirements", ""])
        lines.extend(f"- `{item}`" for item in report.missing_requirement_ids)

    if report.unexpected_requirement_ids:
        lines.extend(["", "## Unexpected requirements", ""])
        lines.extend(f"- `{item}`" for item in report.unexpected_requirement_ids)

    if report.strategy_mismatches:
        lines.extend(
            [
                "",
                "## Benefit-strategy mismatches",
                "",
                "| Field | Expected | Observed |",
                "| --- | --- | --- |",
            ]
        )
        for mismatch in report.strategy_mismatches:
            lines.append(
                f"| `{mismatch.field}` | `{mismatch.expected}` | "
                f"`{mismatch.observed}` |"
            )

    if report.artifact_consistency_errors:
        lines.extend(["", "## Artifact consistency errors", ""])
        lines.extend(f"- {item}" for item in report.artifact_consistency_errors)

    return "\n".join(lines) + "\n"
