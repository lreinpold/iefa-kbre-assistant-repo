from __future__ import annotations

import argparse
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from evaluation.models import load_gold_expected, load_requirement_catalog


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Validate a gold-expected file against the requirement catalog. The "
            "schema is checked by the loader; this script additionally enforces "
            "exact requirement-ID coverage, correct stage references, and, when "
            "the system description is readable, that every evidence quote "
            "appears verbatim in it."
        )
    )
    parser.add_argument("--catalog", type=Path, required=True)
    parser.add_argument("--gold", type=Path, required=True, nargs="+")
    parser.add_argument(
        "--skip-quote-check",
        action="store_true",
        help="Do not verify evidence quotes against the system description.",
    )
    parser.add_argument(
        "--strict-quotes",
        action="store_true",
        help="Treat quote mismatches as failures instead of warnings.",
    )
    args = parser.parse_args()

    catalog = load_requirement_catalog(args.catalog.resolve())
    catalog_ids = {entry.id for entry in catalog.requirement_entries()}
    stage_by_id = catalog.requirement_stage_by_id()

    failed = False
    for gold_path in args.gold:
        gold = load_gold_expected(gold_path.resolve())
        problems: list[str] = []

        gold_ids = {item.requirement_id for item in gold.expected_assessments}
        for requirement_id in sorted(catalog_ids - gold_ids):
            problems.append(f"missing requirement: {requirement_id}")
        for requirement_id in sorted(gold_ids - catalog_ids):
            problems.append(f"unknown requirement: {requirement_id}")

        for item in gold.expected_assessments:
            expected_stage = stage_by_id.get(item.requirement_id)
            if expected_stage is not None and item.stage_id != expected_stage:
                problems.append(
                    f"wrong stage for {item.requirement_id}: "
                    f"{item.stage_id} instead of {expected_stage}"
                )

        quote_problems: list[str] = []
        description_path = PROJECT_ROOT / gold.system_description
        if not args.skip_quote_check:
            if not description_path.is_file():
                problems.append(
                    f"system description not found: {gold.system_description}"
                )
            else:
                description = description_path.read_text(encoding="utf-8")
                for item in gold.expected_assessments:
                    for quote in item.evidence_quotes:
                        # "..." marks an abridged quote; every fragment must be verbatim.
                        fragments = [
                            fragment.strip(". ")
                            for fragment in quote.split("...")
                        ]
                        if any(
                            fragment and fragment not in description
                            for fragment in fragments
                        ):
                            quote_problems.append(
                                f"quote not found in description for "
                                f"{item.requirement_id}: {quote[:80]}"
                            )
        if args.strict_quotes:
            problems.extend(quote_problems)

        counts: dict[str, int] = {}
        for item in gold.expected_assessments:
            counts[item.status] = counts.get(item.status, 0) + 1

        if problems:
            failed = True
            print(f"FAIL {gold_path} ({gold.case_id})")
            for problem in problems:
                print(f"  {problem}")
        else:
            print(
                f"OK   {gold_path} ({gold.case_id}): "
                f"{len(gold.expected_assessments)} requirements, {counts}"
            )
        if quote_problems and not args.strict_quotes:
            print(f"  {len(quote_problems)} quote warnings:")
            for problem in quote_problems:
                print(f"    {problem}")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
