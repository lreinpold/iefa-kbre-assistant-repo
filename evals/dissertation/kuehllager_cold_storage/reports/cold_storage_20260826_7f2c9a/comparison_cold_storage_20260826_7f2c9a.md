# Assessment Comparison: cold_storage_20260826_7f2c9a

- Case: `cold_storage`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **101/120 (84.2%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 19 status, 2 strategy, 0 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 47 | 43 |
| `partially_fulfilled` | 13 | 7 |
| `not_fulfilled` | 16 | 24 |
| `not_applicable` | 44 | 46 |
| `unclear` | 0 | 0 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 13 | 3 | 0 | 0 |
| `operational_planning` | 10 | 10 | 10 | 0 | 0 | 0 |
| `planning_model` | 25 | 25 | 22 | 3 | 0 | 0 |
| `execution` | 6 | 6 | 4 | 2 | 0 | 0 |
| `forecast` | 10 | 10 | 8 | 2 | 0 | 0 |
| `simulation` | 3 | 3 | 2 | 1 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 3 | 1 | 0 | 0 |
| `analytics` | 15 | 15 | 11 | 4 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 14 | 0 | 0 | 0 |
| `communication` | 6 | 6 | 6 | 0 | 0 | 0 |
| `data_storage` | 5 | 5 | 3 | 2 | 0 | 0 |
| `control` | 4 | 4 | 3 | 1 | 0 | 0 |
| `actuators` | 2 | 2 | 2 | 0 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `analytics.energy_plan_actual` | `analytics` | `partially_fulfilled` | `not_fulfilled` |
| `analytics.generation_plan_actual` | `analytics` | `partially_fulfilled` | `not_fulfilled` |
| `analytics.plan_actual_execution_accuracy` | `analytics` | `partially_fulfilled` | `not_fulfilled` |
| `analytics.quality_plan_actual` | `analytics` | `partially_fulfilled` | `not_fulfilled` |
| `control.predict_energy_from_state_and_setpoints` | `control` | `partially_fulfilled` | `fulfilled` |
| `data_and_information_management.managed_data_exchange` | `data_and_information_management` | `fulfilled` | `partially_fulfilled` |
| `data_storage.strategy_evaluation_data` | `data_storage` | `fulfilled` | `partially_fulfilled` |
| `data_storage.support_engineering_and_evaluation` | `data_storage` | `fulfilled` | `partially_fulfilled` |
| `execution.generate_accurate_control_commands` | `execution` | `partially_fulfilled` | `fulfilled` |
| `execution.replan_or_internal_flex_call` | `execution` | `partially_fulfilled` | `not_fulfilled` |
| `forecast.incoming_material_quality` | `forecast` | `not_fulfilled` | `not_applicable` |
| `forecast.peak_load_shaving_load` | `forecast` | `fulfilled` | `not_applicable` |
| `planning_model.logistic_dependencies` | `planning_model` | `fulfilled` | `not_applicable` |
| `planning_model.maintenance_costs` | `planning_model` | `partially_fulfilled` | `not_applicable` |
| `planning_model.process_quality_relationship` | `planning_model` | `fulfilled` | `not_applicable` |
| `sensors.incoming_material_flow_measurement` | `sensors` | `not_applicable` | `not_fulfilled` |
| `sensors.process_variable_measurement` | `sensors` | `partially_fulfilled` | `not_fulfilled` |
| `sensors.state_variable_measurement` | `sensors` | `not_applicable` | `not_fulfilled` |
| `simulation.predeployment_feasibility` | `simulation` | `not_applicable` | `not_fulfilled` |

## Benefit-strategy mismatches

| Field | Expected | Observed |
| --- | --- | --- |
| `case_mode` | `demo` | `productive` |
| `productive_hard_requirements_apply` | `False` | `True` |
