# Assessment Comparison: distcol_live_20260727_a

- Case: `distillation_column`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **105/120 (87.5%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 15 status, 1 strategy, 0 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 35 | 36 |
| `partially_fulfilled` | 17 | 22 |
| `not_fulfilled` | 22 | 16 |
| `not_applicable` | 46 | 45 |
| `unclear` | 0 | 1 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 12 | 4 | 0 | 0 |
| `operational_planning` | 10 | 10 | 10 | 0 | 0 | 0 |
| `planning_model` | 25 | 25 | 25 | 0 | 0 | 0 |
| `execution` | 6 | 6 | 5 | 1 | 0 | 0 |
| `forecast` | 10 | 10 | 9 | 1 | 0 | 0 |
| `simulation` | 3 | 3 | 3 | 0 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 2 | 2 | 0 | 0 |
| `analytics` | 15 | 15 | 11 | 4 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 13 | 1 | 0 | 0 |
| `communication` | 6 | 6 | 4 | 2 | 0 | 0 |
| `data_storage` | 5 | 5 | 5 | 0 | 0 | 0 |
| `control` | 4 | 4 | 4 | 0 | 0 | 0 |
| `actuators` | 2 | 2 | 2 | 0 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `analytics.deviation_detection` | `analytics` | `not_fulfilled` | `partially_fulfilled` |
| `analytics.energy_plan_actual` | `analytics` | `not_fulfilled` | `partially_fulfilled` |
| `analytics.plan_actual_execution_accuracy` | `analytics` | `not_fulfilled` | `partially_fulfilled` |
| `analytics.production_plan_actual` | `analytics` | `not_fulfilled` | `partially_fulfilled` |
| `communication.external_actor_exchange` | `communication` | `not_applicable` | `partially_fulfilled` |
| `communication.internal_component_exchange` | `communication` | `not_fulfilled` | `partially_fulfilled` |
| `data_and_information_management.component_access` | `data_and_information_management` | `fulfilled` | `partially_fulfilled` |
| `data_and_information_management.correct_distribution` | `data_and_information_management` | `partially_fulfilled` | `not_fulfilled` |
| `execution.replan_or_internal_flex_call` | `execution` | `not_fulfilled` | `partially_fulfilled` |
| `forecast.energy_and_market_prices` | `forecast` | `fulfilled` | `partially_fulfilled` |
| `human_machine_interface.display_benefits_and_drawbacks` | `human_machine_interface` | `not_fulfilled` | `unclear` |
| `sensors.ambient_condition_measurement` | `sensors` | `partially_fulfilled` | `fulfilled` |
| `sensors.material_storage_fill_level` | `sensors` | `partially_fulfilled` | `fulfilled` |
| `sensors.other_physical_quantity_measurement` | `sensors` | `not_applicable` | `fulfilled` |
| `sensors.process_inherent_storage_state` | `sensors` | `partially_fulfilled` | `not_applicable` |

## Benefit-strategy mismatches

| Field | Expected | Observed |
| --- | --- | --- |
| `selected_strategy_id` | `benefit_strategy.variable_tariffs` | `benefit_strategy.intraday_trading` |
