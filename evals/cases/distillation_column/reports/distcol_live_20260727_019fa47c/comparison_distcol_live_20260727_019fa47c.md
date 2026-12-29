# Assessment Comparison: distcol_live_20260727_019fa47c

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
| `fulfilled` | 35 | 39 |
| `partially_fulfilled` | 19 | 18 |
| `not_fulfilled` | 21 | 18 |
| `not_applicable` | 45 | 45 |
| `unclear` | 0 | 0 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 13 | 3 | 0 | 0 |
| `operational_planning` | 10 | 10 | 10 | 0 | 0 | 0 |
| `planning_model` | 25 | 25 | 25 | 0 | 0 | 0 |
| `execution` | 6 | 6 | 6 | 0 | 0 | 0 |
| `forecast` | 10 | 10 | 10 | 0 | 0 | 0 |
| `simulation` | 3 | 3 | 3 | 0 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 3 | 1 | 0 | 0 |
| `analytics` | 15 | 15 | 15 | 0 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 14 | 0 | 0 | 0 |
| `communication` | 6 | 6 | 4 | 2 | 0 | 0 |
| `data_storage` | 5 | 5 | 4 | 1 | 0 | 0 |
| `control` | 4 | 4 | 4 | 0 | 0 | 0 |
| `actuators` | 2 | 2 | 2 | 0 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `communication.external_actor_exchange` | `communication` | `not_fulfilled` | `not_applicable` |
| `communication.internal_component_exchange` | `communication` | `not_fulfilled` | `partially_fulfilled` |
| `data_and_information_management.managed_data_exchange` | `data_and_information_management` | `not_fulfilled` | `partially_fulfilled` |
| `data_storage.planning_model_data` | `data_storage` | `partially_fulfilled` | `fulfilled` |
| `sensors.ambient_condition_measurement` | `sensors` | `partially_fulfilled` | `fulfilled` |
| `sensors.other_physical_quantity_measurement` | `sensors` | `not_applicable` | `fulfilled` |
| `sensors.process_inherent_storage_state` | `sensors` | `partially_fulfilled` | `fulfilled` |
