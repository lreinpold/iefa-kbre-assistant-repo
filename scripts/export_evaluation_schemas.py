from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from evaluation.models import (
    AssessmentArtifact,
    ComparisonReport,
    GoldExpected,
    RequirementCatalog,
    ReviewedFindings,
)


DEFAULT_OUTPUT_DIR = PROJECT_ROOT / "evals" / "schemas"
SCHEMAS = {
    "requirement-catalog.schema.json": RequirementCatalog,
    "gold-expected.schema.json": GoldExpected,
    "reviewed-findings.schema.json": ReviewedFindings,
    "assessment-artifact.schema.json": AssessmentArtifact,
    "comparison-report.schema.json": ComparisonReport,
}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Export the strict Pydantic evaluation models as JSON Schema."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
    )
    args = parser.parse_args()

    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    for filename, model in SCHEMAS.items():
        output_path = output_dir / filename
        output_path.write_text(
            json.dumps(
                model.model_json_schema(),
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        print(f"Wrote {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
