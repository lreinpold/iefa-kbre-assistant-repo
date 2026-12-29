# Assessment Comparison: distcol_live_20260919_01

- Case: `distillation_column_raw`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **101/120 (84.2%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 19 status, 0 strategy, 0 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 9 | 8 |
| `partially_fulfilled` | 3 | 10 |
| `not_fulfilled` | 67 | 56 |
| `not_applicable` | 41 | 46 |
| `unclear` | 0 | 0 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 13 | 3 | 0 | 0 |
| `operational_planning` | 10 | 10 | 7 | 3 | 0 | 0 |
| `planning_model` | 25 | 25 | 23 | 2 | 0 | 0 |
| `execution` | 6 | 6 | 5 | 1 | 0 | 0 |
| `forecast` | 10 | 10 | 9 | 1 | 0 | 0 |
| `simulation` | 3 | 3 | 0 | 3 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 4 | 0 | 0 | 0 |
| `analytics` | 15 | 15 | 14 | 1 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 13 | 1 | 0 | 0 |
| `communication` | 6 | 6 | 5 | 1 | 0 | 0 |
| `data_storage` | 5 | 5 | 5 | 0 | 0 | 0 |
| `control` | 4 | 4 | 2 | 2 | 0 | 0 |
| `actuators` | 2 | 2 | 1 | 1 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `actuators.use_case_suitability` | `actuators` | `fulfilled` | `partially_fulfilled` |
| `analytics.quality_plan_actual` | `analytics` | `not_fulfilled` | `not_applicable` |
| `communication.internal_component_exchange` | `communication` | `not_fulfilled` | `partially_fulfilled` |
| `control.higher_level_sensor_access` | `control` | `fulfilled` | `partially_fulfilled` |
| `control.receive_automatic_commands` | `control` | `not_fulfilled` | `partially_fulfilled` |
| `execution.send_commands_to_control_system` | `execution` | `not_fulfilled` | `partially_fulfilled` |
| `forecast.market_participation_load` | `forecast` | `not_applicable` | `not_fulfilled` |
| `human_machine_interface.display_benefits_and_drawbacks` | `human_machine_interface` | `not_fulfilled` | `not_applicable` |
| `operational_planning.create_operating_plan` | `operational_planning` | `not_fulfilled` | `partially_fulfilled` |
| `operational_planning.ensure_production_targets` | `operational_planning` | `not_fulfilled` | `fulfilled` |
| `operational_planning.keep_variables_within_limits` | `operational_planning` | `not_fulfilled` | `partially_fulfilled` |
| `planning_model.process_quality_relationship` | `planning_model` | `not_fulfilled` | `not_applicable` |
| `planning_model.state_durations` | `planning_model` | `not_fulfilled` | `not_applicable` |
| `sensors.incoming_material_flow_measurement` | `sensors` | `not_applicable` | `not_fulfilled` |
| `sensors.material_quality_measurement` | `sensors` | `not_fulfilled` | `not_applicable` |
| `sensors.other_physical_quantity_measurement` | `sensors` | `not_applicable` | `not_fulfilled` |
| `simulation.development_testing` | `simulation` | `not_fulfilled` | `not_applicable` |
| `simulation.predeployment_feasibility` | `simulation` | `not_fulfilled` | `not_applicable` |
| `simulation.process_understanding` | `simulation` | `not_fulfilled` | `not_applicable` |
