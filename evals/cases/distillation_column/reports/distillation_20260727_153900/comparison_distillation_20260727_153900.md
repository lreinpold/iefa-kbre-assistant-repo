# Assessment Comparison: distillation_20260727_153900

- Case: `distillation_column`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **109/120 (90.8%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 11 status, 1 strategy, 0 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 35 | 35 |
| `partially_fulfilled` | 17 | 18 |
| `not_fulfilled` | 22 | 16 |
| `not_applicable` | 46 | 47 |
| `unclear` | 0 | 4 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 15 | 1 | 0 | 0 |
| `operational_planning` | 10 | 10 | 9 | 1 | 0 | 0 |
| `planning_model` | 25 | 25 | 25 | 0 | 0 | 0 |
| `execution` | 6 | 6 | 4 | 2 | 0 | 0 |
| `forecast` | 10 | 10 | 10 | 0 | 0 | 0 |
| `simulation` | 3 | 3 | 2 | 1 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 4 | 0 | 0 | 0 |
| `analytics` | 15 | 15 | 11 | 4 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 14 | 0 | 0 | 0 |
| `communication` | 6 | 6 | 4 | 2 | 0 | 0 |
| `data_storage` | 5 | 5 | 5 | 0 | 0 | 0 |
| `control` | 4 | 4 | 4 | 0 | 0 | 0 |
| `actuators` | 2 | 2 | 2 | 0 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `analytics.deviation_detection` | `analytics` | `not_fulfilled` | `partially_fulfilled` |
| `analytics.energy_plan_actual` | `analytics` | `not_fulfilled` | `unclear` |
| `analytics.plan_actual_execution_accuracy` | `analytics` | `not_fulfilled` | `unclear` |
| `analytics.production_plan_actual` | `analytics` | `not_fulfilled` | `unclear` |
| `communication.external_actor_exchange` | `communication` | `not_applicable` | `partially_fulfilled` |
| `communication.internal_component_exchange` | `communication` | `not_fulfilled` | `partially_fulfilled` |
| `execution.generate_accurate_control_commands` | `execution` | `fulfilled` | `unclear` |
| `execution.replan_or_internal_flex_call` | `execution` | `not_fulfilled` | `partially_fulfilled` |
| `operational_planning.replanning` | `operational_planning` | `partially_fulfilled` | `fulfilled` |
| `sensors.process_inherent_storage_state` | `sensors` | `partially_fulfilled` | `not_applicable` |
| `simulation.development_testing` | `simulation` | `partially_fulfilled` | `not_applicable` |

## Benefit-strategy mismatches

| Field | Expected | Observed |
| --- | --- | --- |
| `selected_strategy_id` | `benefit_strategy.variable_tariffs` | `benefit_strategy.intraday_trading` |
