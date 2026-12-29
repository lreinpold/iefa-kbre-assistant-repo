from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = PROJECT_ROOT / "evals" / "requirements_catalog.json"

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from evaluation.catalog_builder import build_catalog


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Build the parallel formal requirements catalog from the existing text "
            "files without modifying those source files."
        )
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"Output JSON path (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args()

    catalog = build_catalog(PROJECT_ROOT)
    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        catalog.model_dump_json(indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        f"Wrote {output} with {len(catalog.requirement_entries())} "
        "assessable requirements."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
