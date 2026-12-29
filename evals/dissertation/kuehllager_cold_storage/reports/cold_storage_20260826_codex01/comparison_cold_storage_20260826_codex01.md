# Assessment Comparison: cold_storage_20260826_codex01

- Case: `cold_storage`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **105/120 (87.5%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 15 status, 2 strategy, 0 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 47 | 43 |
| `partially_fulfilled` | 13 | 13 |
| `not_fulfilled` | 16 | 19 |
| `not_applicable` | 44 | 45 |
| `unclear` | 0 | 0 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 14 | 2 | 0 | 0 |
| `operational_planning` | 10 | 10 | 7 | 3 | 0 | 0 |
| `planning_model` | 25 | 25 | 22 | 3 | 0 | 0 |
| `execution` | 6 | 6 | 5 | 1 | 0 | 0 |
| `forecast` | 10 | 10 | 9 | 1 | 0 | 0 |
| `simulation` | 3 | 3 | 3 | 0 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 4 | 0 | 0 | 0 |
| `analytics` | 15 | 15 | 14 | 1 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 13 | 1 | 0 | 0 |
| `communication` | 6 | 6 | 6 | 0 | 0 | 0 |
| `data_storage` | 5 | 5 | 3 | 2 | 0 | 0 |
| `control` | 4 | 4 | 4 | 0 | 0 | 0 |
| `actuators` | 2 | 2 | 1 | 1 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `actuators.use_case_suitability` | `actuators` | `fulfilled` | `not_applicable` |
| `analytics.other_cost_factors` | `analytics` | `not_applicable` | `not_fulfilled` |
| `data_storage.planning_model_data` | `data_storage` | `fulfilled` | `partially_fulfilled` |
| `data_storage.support_engineering_and_evaluation` | `data_storage` | `fulfilled` | `partially_fulfilled` |
| `execution.replan_or_internal_flex_call` | `execution` | `partially_fulfilled` | `not_fulfilled` |
| `forecast.upstream_material_flow` | `forecast` | `not_applicable` | `not_fulfilled` |
| `human_machine_interface.display_measurements` | `human_machine_interface` | `fulfilled` | `partially_fulfilled` |
| `operational_planning.alternative_plans` | `operational_planning` | `not_applicable` | `fulfilled` |
| `operational_planning.create_operating_plan` | `operational_planning` | `fulfilled` | `partially_fulfilled` |
| `operational_planning.ensure_production_targets` | `operational_planning` | `not_applicable` | `fulfilled` |
| `planning_model.logistic_dependencies` | `planning_model` | `fulfilled` | `not_applicable` |
| `planning_model.maintenance_costs` | `planning_model` | `partially_fulfilled` | `not_applicable` |
| `planning_model.storage_state` | `planning_model` | `fulfilled` | `not_applicable` |
| `sensors.process_inherent_storage_state` | `sensors` | `partially_fulfilled` | `fulfilled` |
| `sensors.process_variable_measurement` | `sensors` | `partially_fulfilled` | `not_applicable` |

## Benefit-strategy mismatches

| Field | Expected | Observed |
| --- | --- | --- |
| `case_mode` | `demo` | `productive` |
| `productive_hard_requirements_apply` | `False` | `True` |
