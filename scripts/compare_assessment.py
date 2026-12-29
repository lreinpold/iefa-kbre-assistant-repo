from __future__ import annotations

import argparse
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from evaluation.comparison import compare_assessments, render_markdown_report
from evaluation.models import (
    load_assessment_artifact,
    load_gold_expected,
    load_requirement_catalog,
)


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Compare a post-run assessment artifact with a complete gold-expected "
            "file and write JSON plus Markdown reports."
        )
    )
    parser.add_argument("--catalog", type=Path, required=True)
    parser.add_argument("--gold", type=Path, required=True)
    parser.add_argument("--observed", type=Path, required=True)
    parser.add_argument(
        "--output-dir",
        type=Path,
        required=True,
        help="Directory for comparison_<session>.json and .md",
    )
    args = parser.parse_args()

    catalog = load_requirement_catalog(args.catalog.resolve())
    gold = load_gold_expected(args.gold.resolve())
    observed = load_assessment_artifact(args.observed.resolve())
    report = compare_assessments(
        catalog=catalog,
        gold=gold,
        observed=observed,
    )

    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    stem = f"comparison_{observed.session_id}"
    json_path = output_dir / f"{stem}.json"
    markdown_path = output_dir / f"{stem}.md"
    json_path.write_text(
        report.model_dump_json(indent=2) + "\n",
        encoding="utf-8",
    )
    markdown_path.write_text(
        render_markdown_report(report),
        encoding="utf-8",
    )

    print(f"Wrote {json_path}")
    print(f"Wrote {markdown_path}")
    print(
        f"exact_match={report.summary.exact_match} "
        f"status_accuracy={report.summary.status_accuracy:.1%}"
    )
    return 0 if report.summary.exact_match else 1


if __name__ == "__main__":
    raise SystemExit(main())
