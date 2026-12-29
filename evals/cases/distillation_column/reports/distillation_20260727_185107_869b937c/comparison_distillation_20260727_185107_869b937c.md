# Assessment Comparison: distillation_20260727_185107_869b937c

- Case: `distillation_column`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **113/120 (94.2%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 7 status, 0 strategy, 0 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 35 | 35 |
| `partially_fulfilled` | 19 | 21 |
| `not_fulfilled` | 21 | 18 |
| `not_applicable` | 45 | 46 |
| `unclear` | 0 | 0 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 14 | 2 | 0 | 0 |
| `operational_planning` | 10 | 10 | 10 | 0 | 0 | 0 |
| `planning_model` | 25 | 25 | 24 | 1 | 0 | 0 |
| `execution` | 6 | 6 | 6 | 0 | 0 | 0 |
| `forecast` | 10 | 10 | 10 | 0 | 0 | 0 |
| `simulation` | 3 | 3 | 3 | 0 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 2 | 2 | 0 | 0 |
| `analytics` | 15 | 15 | 15 | 0 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 14 | 0 | 0 | 0 |
| `communication` | 6 | 6 | 4 | 2 | 0 | 0 |
| `data_storage` | 5 | 5 | 5 | 0 | 0 | 0 |
| `control` | 4 | 4 | 4 | 0 | 0 | 0 |
| `actuators` | 2 | 2 | 2 | 0 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `communication.external_actor_exchange` | `communication` | `not_fulfilled` | `partially_fulfilled` |
| `communication.internal_component_exchange` | `communication` | `not_fulfilled` | `partially_fulfilled` |
| `data_and_information_management.component_access` | `data_and_information_management` | `partially_fulfilled` | `fulfilled` |
| `data_and_information_management.semantic_interoperability` | `data_and_information_management` | `not_fulfilled` | `partially_fulfilled` |
| `planning_model.state_durations` | `planning_model` | `fulfilled` | `not_applicable` |
| `sensors.material_storage_fill_level` | `sensors` | `fulfilled` | `partially_fulfilled` |
| `sensors.process_inherent_storage_state` | `sensors` | `partially_fulfilled` | `fulfilled` |
