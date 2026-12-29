# Assessment Comparison: distillation_live_20260728_codex_019fa909

- Case: `distillation_column`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **110/120 (91.7%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 10 status, 0 strategy, 0 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 35 | 32 |
| `partially_fulfilled` | 19 | 20 |
| `not_fulfilled` | 21 | 21 |
| `not_applicable` | 45 | 46 |
| `unclear` | 0 | 1 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 15 | 1 | 0 | 0 |
| `operational_planning` | 10 | 10 | 10 | 0 | 0 | 0 |
| `planning_model` | 25 | 25 | 23 | 2 | 0 | 0 |
| `execution` | 6 | 6 | 5 | 1 | 0 | 0 |
| `forecast` | 10 | 10 | 9 | 1 | 0 | 0 |
| `simulation` | 3 | 3 | 2 | 1 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 3 | 1 | 0 | 0 |
| `analytics` | 15 | 15 | 14 | 1 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 14 | 0 | 0 | 0 |
| `communication` | 6 | 6 | 5 | 1 | 0 | 0 |
| `data_storage` | 5 | 5 | 4 | 1 | 0 | 0 |
| `control` | 4 | 4 | 4 | 0 | 0 | 0 |
| `actuators` | 2 | 2 | 2 | 0 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `analytics.deviation_detection` | `analytics` | `not_fulfilled` | `partially_fulfilled` |
| `communication.internal_component_exchange` | `communication` | `not_fulfilled` | `partially_fulfilled` |
| `data_and_information_management.correct_distribution` | `data_and_information_management` | `partially_fulfilled` | `not_fulfilled` |
| `data_storage.operational_planning_data` | `data_storage` | `partially_fulfilled` | `unclear` |
| `execution.replan_or_internal_flex_call` | `execution` | `not_fulfilled` | `partially_fulfilled` |
| `forecast.market_participation_load` | `forecast` | `not_applicable` | `not_fulfilled` |
| `planning_model.state_durations` | `planning_model` | `fulfilled` | `not_applicable` |
| `planning_model.transition_conditions` | `planning_model` | `fulfilled` | `not_applicable` |
| `sensors.energy_consumption_measurement` | `sensors` | `fulfilled` | `partially_fulfilled` |
| `simulation.development_testing` | `simulation` | `partially_fulfilled` | `not_fulfilled` |
