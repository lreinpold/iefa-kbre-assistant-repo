from __future__ import annotations

import argparse
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from evaluation.models import (
    AssessmentArtifact,
    load_assessment_artifact,
    load_gold_expected,
)


STATUS_CODE = {
    "fulfilled": "f",
    "partially_fulfilled": "pf",
    "not_fulfilled": "nf",
    "not_applicable": "na",
    "unclear": "u",
}


def _parse_observed(value: str) -> tuple[str, Path]:
    label, separator, path = value.partition("=")
    if not separator or not label.strip() or not path.strip():
        raise argparse.ArgumentTypeError(
            "--observed must use LABEL=PATH, for example L1=assessment.json"
        )
    return label.strip(), Path(path.strip())


def _display_path(path: Path, output_path: Path) -> str:
    try:
        return path.resolve().relative_to(output_path.parent.resolve()).as_posix()
    except ValueError:
        return path.resolve().as_posix()


def _assessment_map(
    artifact: AssessmentArtifact,
) -> dict[str, str]:
    return {
        item.requirement_id: item.status
        for item in artifact.assessments
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Create a compact Markdown status matrix for Gold Expected and "
            "multiple observed assessment artifacts."
        )
    )
    parser.add_argument("--gold", type=Path, required=True)
    parser.add_argument(
        "--observed",
        action="append",
        type=_parse_observed,
        required=True,
        metavar="LABEL=PATH",
    )
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--title", default="Gold comparison")
    args = parser.parse_args()

    output_path = args.output.resolve()
    gold = load_gold_expected(args.gold.resolve())
    runs = [
        (
            label,
            path.resolve(),
            load_assessment_artifact(path.resolve()),
        )
        for label, path in args.observed
    ]

    gold_by_id = {
        item.requirement_id: item
        for item in gold.expected_assessments
    }
    gold_ids = set(gold_by_id)
    if len(gold_by_id) != len(gold.expected_assessments):
        raise ValueError("Gold Expected contains duplicate requirement IDs")

    observed_maps: list[tuple[str, Path, AssessmentArtifact, dict[str, str]]] = []
    for label, path, artifact in runs:
        if artifact.catalog_id != gold.catalog_id:
            raise ValueError(
                f"{label}: catalog_id {artifact.catalog_id!r} differs from "
                f"Gold {gold.catalog_id!r}"
            )
        observed_by_id = _assessment_map(artifact)
        observed_ids = set(observed_by_id)
        if observed_ids != gold_ids:
            raise ValueError(
                f"{label}: requirement coverage differs from Gold; "
                f"missing={sorted(gold_ids - observed_ids)}, "
                f"unexpected={sorted(observed_ids - gold_ids)}"
            )
        observed_maps.append((label, path, artifact, observed_by_id))

    lines = [
        f"# {args.title}",
        "",
        (
            "Legende: `f` = fulfilled, `pf` = partially fulfilled, "
            "`nf` = not fulfilled, `na` = not applicable, `u` = unclear."
        ),
        "",
        "## Läufe",
        "",
        (
            "| Lauf | Assessment-Datei | Extraktionsmodell | Treffer | "
            "Accuracy | Abweichungen |"
        ),
        "|---|---|---:|---:|---:|---:|",
    ]
    requirement_count = len(gold.expected_assessments)
    for label, path, artifact, observed_by_id in observed_maps:
        matches = sum(
            observed_by_id[item.requirement_id] == item.status
            for item in gold.expected_assessments
        )
        model = artifact.generation.model or "–"
        lines.append(
            f"| {label} | `{_display_path(path, output_path)}` | "
            f"`{model}` | {matches}/{requirement_count} | "
            f"{matches / requirement_count:.1%} | "
            f"{requirement_count - matches} |"
        )

    labels = [label for label, _, _, _ in observed_maps]
    lines.extend(
        [
            "",
            "## Requirement-Matrix",
            "",
            (
                "| Stage | Requirement-ID | Gold | "
                + " | ".join(labels)
                + " |"
            ),
            "|---|---|"
            + ":---:|" * (1 + len(labels)),
        ]
    )
    for expected in gold.expected_assessments:
        statuses = [
            STATUS_CODE[observed_by_id[expected.requirement_id]]
            for _, _, _, observed_by_id in observed_maps
        ]
        lines.append(
            f"| {expected.stage_id} | `{expected.requirement_id}` | "
            f"{STATUS_CODE[expected.status]} | "
            + " | ".join(statuses)
            + " |"
        )

    strategy_values = [gold.expected_strategy.selected_strategy_id]
    strategy_values.extend(
        artifact.strategy_result.selected_strategy_id
        for _, _, artifact, _ in observed_maps
    )
    lines.extend(
        [
            "",
            "## Benefit Strategy",
            "",
            "| Gold | " + " | ".join(labels) + " |",
            "|---|" + "---|" * len(labels),
            "| "
            + " | ".join(f"`{value}`" for value in strategy_values)
            + " |",
            "",
        ]
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(
        f"Wrote {output_path} with {requirement_count} requirement rows "
        f"and {len(observed_maps)} observed runs."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
