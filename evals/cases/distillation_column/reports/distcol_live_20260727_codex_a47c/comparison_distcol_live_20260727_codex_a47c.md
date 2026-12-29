# Assessment Comparison: distcol_live_20260727_codex_a47c

- Case: `distillation_column`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **114/120 (95.0%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 6 status, 0 strategy, 0 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 35 | 37 |
| `partially_fulfilled` | 19 | 16 |
| `not_fulfilled` | 21 | 22 |
| `not_applicable` | 45 | 44 |
| `unclear` | 0 | 1 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 12 | 4 | 0 | 0 |
| `operational_planning` | 10 | 10 | 10 | 0 | 0 | 0 |
| `planning_model` | 25 | 25 | 25 | 0 | 0 | 0 |
| `execution` | 6 | 6 | 6 | 0 | 0 | 0 |
| `forecast` | 10 | 10 | 10 | 0 | 0 | 0 |
| `simulation` | 3 | 3 | 3 | 0 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 4 | 0 | 0 | 0 |
| `analytics` | 15 | 15 | 15 | 0 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 14 | 0 | 0 | 0 |
| `communication` | 6 | 6 | 6 | 0 | 0 | 0 |
| `data_storage` | 5 | 5 | 3 | 2 | 0 | 0 |
| `control` | 4 | 4 | 4 | 0 | 0 | 0 |
| `actuators` | 2 | 2 | 2 | 0 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `data_storage.operational_planning_data` | `data_storage` | `partially_fulfilled` | `unclear` |
| `data_storage.planning_model_data` | `data_storage` | `partially_fulfilled` | `fulfilled` |
| `sensors.ambient_condition_measurement` | `sensors` | `partially_fulfilled` | `not_fulfilled` |
| `sensors.material_storage_fill_level` | `sensors` | `fulfilled` | `partially_fulfilled` |
| `sensors.other_physical_quantity_measurement` | `sensors` | `not_applicable` | `fulfilled` |
| `sensors.process_inherent_storage_state` | `sensors` | `partially_fulfilled` | `fulfilled` |
