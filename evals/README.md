# Parallel post-run assessment evaluation

This directory contains a formal evaluation path that is independent from the
interactive agent runtime. The existing files under `requirements/` remain the
source material and are not generated or overwritten by this infrastructure.
The interactive `RequirementsCheckTool` continues to return flexible Markdown.

## Artifacts

- `requirements_catalog.json` assigns stable semantic IDs and preserves the
  original order, source locations, source hashes, requirements, guidance,
  editorial workflow instructions, and Benefit Strategy definitions.
- `schemas/` contains JSON Schemas exported from the strict Pydantic models used
  at runtime.
- The gold-expected files live next to the system descriptions they belong to,
  named after them: `docs/<description>.expected.json`. Each contains all 120
  individual requirement results and the Benefit Strategy result in the same
  file, and names its description in the `system_description` field. Currently
  `docs/distillation_column_desc.expected.json` covers the advanced maturity
  state and `docs/distillation_column_desc_raw.expected.json` the raw state
  before any flexibilisation measures. They are maintained by hand as data;
  there is no generator.
- `cases/distillation_column/assessment_*.json` is the formal artifact for one
  completed run.
- `cases/distillation_column/reviewed_findings.json` is the independently
  reviewed post-hoc extraction used by the deterministic reference test. The
  gold builder does not regenerate it, so catalog or expectation changes can
  expose a real coverage or status difference.
- `cases/distillation_column/reports/` contains machine-readable JSON and compact
  Markdown comparisons.

There is intentionally no revision field and no `reason_assertions` mechanism.
Statuses, coverage, catalog references, and the structured Benefit Strategy are
graded. Rationales and evidence quotes are retained for human review but are not
matched as exact strings.

## Build and compare the reference case

From the repository root:

```powershell
python scripts/build_requirement_catalog.py
python scripts/export_evaluation_schemas.py
python scripts/validate_gold.py `
  --catalog evals/requirements_catalog.json `
  --gold docs/distillation_column_desc.expected.json docs/distillation_column_desc_raw.expected.json
python scripts/build_assessment_artifact.py `
  --catalog evals/requirements_catalog.json `
  --log logs_v2/session_distcol_live_20260726_7c4a19.jsonl `
  --state logs_v2/state_distcol_live_20260726_7c4a19.json `
  --system-description docs/distillation_column_desc.txt `
  --session-id distcol_live_20260726_7c4a19 `
  --case-id distillation_column `
  --reviewed-findings evals/cases/distillation_column/reviewed_findings.json `
  --output evals/cases/distillation_column/assessment_distcol_live_20260726_7c4a19.json
python scripts/compare_assessment.py `
  --catalog evals/requirements_catalog.json `
  --gold docs/distillation_column_desc.expected.json `
  --observed evals/cases/distillation_column/assessment_distcol_live_20260726_7c4a19.json `
  --output-dir evals/cases/distillation_column/reports
```

The `--reviewed-findings` path is deterministic and offline. It is used for the
reference fixture and tests. For a new run, omit that option. The post-run LLM
then transcribes the final decisions exclusively from all persisted Stage
Summaries; it does not reassess the transcript or system description. The
catalog supplies IDs and the output schema. Log and system description remain
listed only as provenance inputs.

Before a Stage Summary is persisted, the runtime checks only whether every
expected Requirement-ID of that stage occurs at least once. Missing IDs trigger
a targeted regeneration of the complete Summary. Duplicates and status
formatting are deliberately not checked at this point. The post-run JSON is
schema-validated and must contain every catalog requirement exactly once.

## Tests and intentional manipulations

```powershell
python -m unittest discover -s tests -v
```

`tests/test_evaluation.py` checks the exact reference match and intentionally
manipulates copies of the structured run output. It verifies separate detection
of:

- a changed status;
- a deleted finding;
- an unexpected finding;
- a changed Benefit Strategy;
- an invalid status enum;
- a wrong stage reference.

A rationale-only wording change deliberately does not fail the comparison.

## Historical post-hoc extraction trials

The stored `llm_posthoc*` artifacts were produced with the earlier evaluator,
which also interpreted transcript and system-description content. They are kept
as historical mismatch evidence, but they do not represent the current
Summary-only transcription path:

- first prompt: 114/120 matching statuses (95.0%);
- stricter source-precedence prompt: 113/120 matching statuses (94.2%).

The reports are stored below `cases/distillation_column/reports/llm_posthoc*`.
The reviewed deterministic artifact remains the regression reference and
matches 120/120.
