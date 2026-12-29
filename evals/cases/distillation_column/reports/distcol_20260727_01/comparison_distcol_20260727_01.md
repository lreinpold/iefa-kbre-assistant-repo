# Assessment Comparison: distcol_20260727_01

- Case: `distillation_column`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **108/120 (90.0%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 12 status, 1 strategy, 0 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 35 | 36 |
| `partially_fulfilled` | 17 | 18 |
| `not_fulfilled` | 22 | 24 |
| `not_applicable` | 46 | 42 |
| `unclear` | 0 | 0 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 12 | 4 | 0 | 0 |
| `operational_planning` | 10 | 10 | 9 | 1 | 0 | 0 |
| `planning_model` | 25 | 25 | 25 | 0 | 0 | 0 |
| `execution` | 6 | 6 | 6 | 0 | 0 | 0 |
| `forecast` | 10 | 10 | 10 | 0 | 0 | 0 |
| `simulation` | 3 | 3 | 2 | 1 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 3 | 1 | 0 | 0 |
| `analytics` | 15 | 15 | 13 | 2 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 14 | 0 | 0 | 0 |
| `communication` | 6 | 6 | 4 | 2 | 0 | 0 |
| `data_storage` | 5 | 5 | 4 | 1 | 0 | 0 |
| `control` | 4 | 4 | 4 | 0 | 0 | 0 |
| `actuators` | 2 | 2 | 2 | 0 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `analytics.plan_actual_execution_accuracy` | `analytics` | `not_fulfilled` | `partially_fulfilled` |
| `analytics.production_plan_actual` | `analytics` | `not_fulfilled` | `partially_fulfilled` |
| `communication.external_actor_exchange` | `communication` | `not_applicable` | `partially_fulfilled` |
| `communication.internal_component_exchange` | `communication` | `not_fulfilled` | `partially_fulfilled` |
| `data_and_information_management.correct_distribution` | `data_and_information_management` | `partially_fulfilled` | `not_fulfilled` |
| `data_storage.strategy_evaluation_data` | `data_storage` | `partially_fulfilled` | `not_fulfilled` |
| `operational_planning.respect_market_mechanisms` | `operational_planning` | `not_applicable` | `not_fulfilled` |
| `sensors.incoming_material_flow_measurement` | `sensors` | `not_applicable` | `not_fulfilled` |
| `sensors.other_physical_quantity_measurement` | `sensors` | `not_applicable` | `fulfilled` |
| `sensors.process_inherent_storage_state` | `sensors` | `partially_fulfilled` | `fulfilled` |
| `sensors.product_flow_measurement` | `sensors` | `fulfilled` | `partially_fulfilled` |
| `simulation.development_testing` | `simulation` | `partially_fulfilled` | `not_fulfilled` |

## Benefit-strategy mismatches

| Field | Expected | Observed |
| --- | --- | --- |
| `selected_strategy_id` | `benefit_strategy.variable_tariffs` | `benefit_strategy.intraday_trading` |
