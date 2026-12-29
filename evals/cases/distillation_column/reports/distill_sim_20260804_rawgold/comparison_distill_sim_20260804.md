# Assessment Comparison: distill_sim_20260804

- Case: `distillation_column_raw`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **103/120 (85.8%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 17 status, 1 strategy, 1 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 9 | 6 |
| `partially_fulfilled` | 3 | 7 |
| `not_fulfilled` | 63 | 71 |
| `not_applicable` | 45 | 36 |
| `unclear` | 0 | 0 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 15 | 1 | 0 | 0 |
| `operational_planning` | 10 | 10 | 10 | 0 | 0 | 0 |
| `planning_model` | 25 | 25 | 15 | 10 | 0 | 0 |
| `execution` | 6 | 6 | 6 | 0 | 0 | 0 |
| `forecast` | 10 | 10 | 9 | 1 | 0 | 0 |
| `simulation` | 3 | 3 | 2 | 1 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 4 | 0 | 0 | 0 |
| `analytics` | 15 | 15 | 14 | 1 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 14 | 0 | 0 | 0 |
| `communication` | 6 | 6 | 5 | 1 | 0 | 0 |
| `data_storage` | 5 | 5 | 5 | 0 | 0 | 0 |
| `control` | 4 | 4 | 3 | 1 | 0 | 0 |
| `actuators` | 2 | 2 | 1 | 1 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `actuators.execute_control_signals` | `actuators` | `fulfilled` | `partially_fulfilled` |
| `analytics.quality_plan_actual` | `analytics` | `not_applicable` | `not_fulfilled` |
| `communication.external_actor_exchange` | `communication` | `not_fulfilled` | `partially_fulfilled` |
| `control.higher_level_sensor_access` | `control` | `fulfilled` | `partially_fulfilled` |
| `forecast.ambient_and_weather_conditions` | `forecast` | `not_fulfilled` | `not_applicable` |
| `planning_model.capacity_charges` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.capital_costs` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.emission_costs` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.greenhouse_gas_emissions` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.logistics_costs` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.maintenance_costs` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.material_costs` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.process_quality_relationship` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.production_media_costs` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.salary_costs` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `sensors.energy_consumption_measurement` | `sensors` | `fulfilled` | `partially_fulfilled` |
| `simulation.process_understanding` | `simulation` | `not_fulfilled` | `not_applicable` |

## Benefit-strategy mismatches

| Field | Expected | Observed |
| --- | --- | --- |
| `selected_strategy_id` | `benefit_strategy.intraday_trading` | `benefit_strategy.variable_tariffs` |

## Artifact consistency errors

- observed case_id 'distillation_column' does not match 'distillation_column_raw'
