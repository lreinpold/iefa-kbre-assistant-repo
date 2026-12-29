# Assessment Comparison: distraw_20260805_c02

- Case: `distillation_column_raw`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **110/120 (91.7%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 10 status, 0 strategy, 0 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 9 | 9 |
| `partially_fulfilled` | 3 | 3 |
| `not_fulfilled` | 67 | 61 |
| `not_applicable` | 41 | 46 |
| `unclear` | 0 | 1 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 15 | 1 | 0 | 0 |
| `operational_planning` | 10 | 10 | 9 | 1 | 0 | 0 |
| `planning_model` | 25 | 25 | 24 | 1 | 0 | 0 |
| `execution` | 6 | 6 | 6 | 0 | 0 | 0 |
| `forecast` | 10 | 10 | 8 | 2 | 0 | 0 |
| `simulation` | 3 | 3 | 0 | 3 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 3 | 1 | 0 | 0 |
| `analytics` | 15 | 15 | 15 | 0 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 14 | 0 | 0 | 0 |
| `communication` | 6 | 6 | 5 | 1 | 0 | 0 |
| `data_storage` | 5 | 5 | 5 | 0 | 0 | 0 |
| `control` | 4 | 4 | 4 | 0 | 0 | 0 |
| `actuators` | 2 | 2 | 2 | 0 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `communication.external_actor_exchange` | `communication` | `not_fulfilled` | `partially_fulfilled` |
| `data_and_information_management.component_access` | `data_and_information_management` | `partially_fulfilled` | `not_fulfilled` |
| `forecast.ambient_and_weather_conditions` | `forecast` | `not_fulfilled` | `not_applicable` |
| `forecast.market_participation_load` | `forecast` | `not_applicable` | `not_fulfilled` |
| `operational_planning.optimize_target_quantity` | `operational_planning` | `not_fulfilled` | `unclear` |
| `planning_model.process_quality_relationship` | `planning_model` | `not_fulfilled` | `not_applicable` |
| `sensors.material_quality_measurement` | `sensors` | `not_fulfilled` | `not_applicable` |
| `simulation.development_testing` | `simulation` | `not_fulfilled` | `not_applicable` |
| `simulation.predeployment_feasibility` | `simulation` | `not_fulfilled` | `not_applicable` |
| `simulation.process_understanding` | `simulation` | `not_fulfilled` | `not_applicable` |
