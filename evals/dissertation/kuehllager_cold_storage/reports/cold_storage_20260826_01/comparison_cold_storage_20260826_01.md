# Assessment Comparison: cold_storage_20260826_01

- Case: `cold_storage`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **103/120 (85.8%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 17 status, 2 strategy, 0 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 47 | 43 |
| `partially_fulfilled` | 13 | 12 |
| `not_fulfilled` | 16 | 14 |
| `not_applicable` | 44 | 51 |
| `unclear` | 0 | 0 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 13 | 3 | 0 | 0 |
| `operational_planning` | 10 | 10 | 9 | 1 | 0 | 0 |
| `planning_model` | 25 | 25 | 22 | 3 | 0 | 0 |
| `execution` | 6 | 6 | 4 | 2 | 0 | 0 |
| `forecast` | 10 | 10 | 7 | 3 | 0 | 0 |
| `simulation` | 3 | 3 | 3 | 0 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 4 | 0 | 0 | 0 |
| `analytics` | 15 | 15 | 13 | 2 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 12 | 2 | 0 | 0 |
| `communication` | 6 | 6 | 6 | 0 | 0 | 0 |
| `data_storage` | 5 | 5 | 5 | 0 | 0 | 0 |
| `control` | 4 | 4 | 4 | 0 | 0 | 0 |
| `actuators` | 2 | 2 | 1 | 1 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `actuators.use_case_suitability` | `actuators` | `fulfilled` | `not_applicable` |
| `analytics.deviation_detection` | `analytics` | `not_fulfilled` | `partially_fulfilled` |
| `analytics.other_cost_factors` | `analytics` | `not_applicable` | `not_fulfilled` |
| `execution.generate_accurate_control_commands` | `execution` | `partially_fulfilled` | `fulfilled` |
| `execution.replan_or_internal_flex_call` | `execution` | `partially_fulfilled` | `not_fulfilled` |
| `forecast.incoming_material_quality` | `forecast` | `not_fulfilled` | `not_applicable` |
| `forecast.peak_load_shaving_load` | `forecast` | `fulfilled` | `not_applicable` |
| `forecast.self_generation_load` | `forecast` | `fulfilled` | `partially_fulfilled` |
| `human_machine_interface.display_benefits_and_drawbacks` | `human_machine_interface` | `not_fulfilled` | `not_applicable` |
| `human_machine_interface.display_measurements` | `human_machine_interface` | `fulfilled` | `partially_fulfilled` |
| `operational_planning.multi_objective_weighting` | `operational_planning` | `partially_fulfilled` | `fulfilled` |
| `planning_model.external_factors` | `planning_model` | `fulfilled` | `partially_fulfilled` |
| `planning_model.logistic_dependencies` | `planning_model` | `fulfilled` | `not_applicable` |
| `planning_model.storage_state` | `planning_model` | `fulfilled` | `not_applicable` |
| `sensors.material_quality_measurement` | `sensors` | `not_fulfilled` | `not_applicable` |
| `sensors.process_inherent_storage_state` | `sensors` | `partially_fulfilled` | `fulfilled` |
| `sensors.process_variable_measurement` | `sensors` | `partially_fulfilled` | `not_applicable` |

## Benefit-strategy mismatches

| Field | Expected | Observed |
| --- | --- | --- |
| `case_mode` | `demo` | `productive` |
| `productive_hard_requirements_apply` | `False` | `True` |
