from __future__ import annotations

import json
import unittest
from pathlib import Path

from pydantic import ValidationError

from evaluation.comparison import compare_assessments
from evaluation.extractor import (
    validate_finding_coverage,
    validate_summary_requirement_coverage,
)
from evaluation.models import (
    AssessmentArtifact,
    load_assessment_artifact,
    load_gold_expected,
    load_requirement_catalog,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = PROJECT_ROOT / "evals" / "requirements_catalog.json"
CASE_DIR = PROJECT_ROOT / "evals" / "cases" / "distillation_column"
GOLD_PATH = PROJECT_ROOT / "docs" / "distillation_column_desc.expected.json"
RAW_GOLD_PATH = PROJECT_ROOT / "docs" / "distillation_column_desc_raw.expected.json"
OBSERVED_PATH = (
    CASE_DIR / "assessment_distcol_live_20260726_7c4a19.json"
)
SCHEMA_DIR = PROJECT_ROOT / "evals" / "schemas"


class EvaluationFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.catalog = load_requirement_catalog(CATALOG_PATH)
        cls.gold = load_gold_expected(GOLD_PATH)
        cls.observed = load_assessment_artifact(OBSERVED_PATH)

    def _artifact_from_dict(self, payload: dict) -> AssessmentArtifact:
        return AssessmentArtifact.model_validate(payload)

    def _observed_dict(self) -> dict:
        return self.observed.model_dump(mode="json")

    def test_catalog_preserves_requirements_and_editorial_content(self) -> None:
        requirements = self.catalog.requirement_entries()
        self.assertEqual(len(requirements), 120)

        benefit_stage = next(
            stage
            for stage in self.catalog.stages
            if stage.stage_id == "benefit_strategy"
        )
        kinds = {entry.kind for entry in benefit_stage.entries}
        self.assertIn("strategy_definition", kinds)
        self.assertIn("editorial_instruction", kinds)
        self.assertIn("guidance", kinds)

        workflow = next(
            entry
            for entry in benefit_stage.entries
            if entry.id == "benefit_strategy.workflow_deviation"
        )
        self.assertIn("goal is NOT to assess individual requirements", workflow.text)

    def test_gold_is_complete_and_exact_reference_artifact_matches(self) -> None:
        report = compare_assessments(
            catalog=self.catalog,
            gold=self.gold,
            observed=self.observed,
        )
        self.assertTrue(report.summary.exact_match)
        self.assertEqual(report.summary.expected_requirement_count, 120)
        self.assertEqual(report.summary.matched_status_count, 120)
        self.assertEqual(report.summary.status_accuracy, 1.0)
        self.assertEqual(
            report.expected_status_distribution,
            {
                "fulfilled": 35,
                "partially_fulfilled": 19,
                "not_fulfilled": 21,
                "not_applicable": 45,
                "unclear": 0,
            },
        )

    def test_raw_gold_covers_the_catalog_and_holds_the_expected_distribution(
        self,
    ) -> None:
        raw_gold = load_gold_expected(RAW_GOLD_PATH)
        catalog_ids = {entry.id for entry in self.catalog.requirement_entries()}
        gold_ids = {item.requirement_id for item in raw_gold.expected_assessments}
        self.assertEqual(gold_ids, catalog_ids)

        distribution: dict[str, int] = {}
        for item in raw_gold.expected_assessments:
            distribution[item.status] = distribution.get(item.status, 0) + 1
        self.assertEqual(
            distribution,
            {
                "fulfilled": 9,
                "partially_fulfilled": 3,
                "not_fulfilled": 67,
                "not_applicable": 41,
            },
        )

    def test_status_manipulation_is_classified_as_status_mismatch(self) -> None:
        payload = self._observed_dict()
        target = next(
            item
            for item in payload["assessments"]
            if item["requirement_id"] == "forecast.ambient_and_weather_conditions"
        )
        target["status"] = "fulfilled"
        manipulated = self._artifact_from_dict(payload)

        report = compare_assessments(
            catalog=self.catalog,
            gold=self.gold,
            observed=manipulated,
        )
        self.assertFalse(report.summary.exact_match)
        self.assertEqual(report.summary.status_mismatch_count, 1)
        self.assertEqual(report.status_mismatches[0].requirement_id, target["requirement_id"])
        self.assertEqual(report.status_mismatches[0].expected_status, "partially_fulfilled")
        self.assertEqual(report.status_mismatches[0].observed_status, "fulfilled")

    def test_deleted_finding_is_classified_as_missing(self) -> None:
        payload = self._observed_dict()
        removed_id = payload["assessments"][0]["requirement_id"]
        payload["assessments"] = payload["assessments"][1:]
        manipulated = self._artifact_from_dict(payload)

        report = compare_assessments(
            catalog=self.catalog,
            gold=self.gold,
            observed=manipulated,
        )
        self.assertFalse(report.summary.exact_match)
        self.assertEqual(report.summary.missing_requirement_count, 1)
        self.assertEqual(report.missing_requirement_ids, [removed_id])

    def test_added_finding_is_classified_as_unexpected(self) -> None:
        payload = self._observed_dict()
        payload["assessments"].append(
            {
                "requirement_id": "synthetic.unexpected",
                "stage_id": "sensors",
                "status": "fulfilled",
                "rationale": "Synthetic manipulation for comparator testing.",
                "evidence_quotes": [],
            }
        )
        manipulated = self._artifact_from_dict(payload)

        report = compare_assessments(
            catalog=self.catalog,
            gold=self.gold,
            observed=manipulated,
        )
        self.assertFalse(report.summary.exact_match)
        self.assertEqual(report.summary.unexpected_requirement_count, 1)
        self.assertEqual(
            report.unexpected_requirement_ids,
            ["synthetic.unexpected"],
        )

    def test_strategy_manipulation_is_classified_separately(self) -> None:
        payload = self._observed_dict()
        payload["strategy_result"]["selected_strategy_id"] = (
            "benefit_strategy.energy_savings"
        )
        manipulated = self._artifact_from_dict(payload)

        report = compare_assessments(
            catalog=self.catalog,
            gold=self.gold,
            observed=manipulated,
        )
        self.assertFalse(report.summary.exact_match)
        self.assertEqual(report.summary.strategy_mismatch_count, 1)
        self.assertEqual(
            report.strategy_mismatches[0].field,
            "selected_strategy_id",
        )

    def test_invalid_status_is_rejected_by_formal_model(self) -> None:
        payload = self._observed_dict()
        payload["assessments"][0]["status"] = "mostly_fulfilled"
        with self.assertRaises(ValidationError):
            self._artifact_from_dict(payload)

    def test_rationale_only_change_is_not_automatically_graded(self) -> None:
        payload = self._observed_dict()
        payload["assessments"][0]["rationale"] = "Different editorial wording."
        manipulated = self._artifact_from_dict(payload)

        report = compare_assessments(
            catalog=self.catalog,
            gold=self.gold,
            observed=manipulated,
        )
        self.assertTrue(report.summary.exact_match)

    def test_wrong_stage_reference_is_detected(self) -> None:
        payload = self._observed_dict()
        payload["assessments"][0]["stage_id"] = "analytics"
        manipulated = self._artifact_from_dict(payload)
        report = compare_assessments(
            catalog=self.catalog,
            gold=self.gold,
            observed=manipulated,
        )
        self.assertFalse(report.summary.exact_match)
        self.assertEqual(report.summary.artifact_consistency_error_count, 1)
        with self.assertRaises(ValueError):
            validate_finding_coverage(
                catalog=self.catalog,
                findings=manipulated.assessments,
            )

    def test_summary_coverage_checks_only_literal_id_presence(self) -> None:
        all_ids = [entry.id for entry in self.catalog.requirement_entries()]
        summaries = {
            "all": "\n".join(all_ids + [all_ids[0]]) + "\ninvalid status text"
        }
        validate_summary_requirement_coverage(
            catalog=self.catalog,
            stage_summaries=summaries,
        )

        summaries["all"] = summaries["all"].replace(all_ids[-1], "")
        with self.assertRaisesRegex(ValueError, all_ids[-1]):
            validate_summary_requirement_coverage(
                catalog=self.catalog,
                stage_summaries=summaries,
            )

    def test_exported_schemas_exclude_rejected_fields(self) -> None:
        for schema_path in SCHEMA_DIR.glob("*.schema.json"):
            payload = json.loads(schema_path.read_text(encoding="utf-8"))
            serialized = json.dumps(payload)
            self.assertNotIn("reason_assertions", serialized)
            self.assertNotIn('"revision"', serialized)


if __name__ == "__main__":
    unittest.main()
