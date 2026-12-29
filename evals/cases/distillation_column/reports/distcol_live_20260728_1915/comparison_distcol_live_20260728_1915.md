# Assessment Comparison: distcol_live_20260728_1915

- Case: `distillation_column`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **107/120 (89.2%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 13 status, 0 strategy, 0 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 35 | 35 |
| `partially_fulfilled` | 19 | 26 |
| `not_fulfilled` | 21 | 16 |
| `not_applicable` | 45 | 43 |
| `unclear` | 0 | 0 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 14 | 2 | 0 | 0 |
| `operational_planning` | 10 | 10 | 10 | 0 | 0 | 0 |
| `planning_model` | 25 | 25 | 25 | 0 | 0 | 0 |
| `execution` | 6 | 6 | 5 | 1 | 0 | 0 |
| `forecast` | 10 | 10 | 9 | 1 | 0 | 0 |
| `simulation` | 3 | 3 | 2 | 1 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 3 | 1 | 0 | 0 |
| `analytics` | 15 | 15 | 14 | 1 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 11 | 3 | 0 | 0 |
| `communication` | 6 | 6 | 5 | 1 | 0 | 0 |
| `data_storage` | 5 | 5 | 4 | 1 | 0 | 0 |
| `control` | 4 | 4 | 4 | 0 | 0 | 0 |
| `actuators` | 2 | 2 | 1 | 1 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `actuators.use_case_suitability` | `actuators` | `fulfilled` | `partially_fulfilled` |
| `analytics.deviation_detection` | `analytics` | `not_fulfilled` | `partially_fulfilled` |
| `communication.internal_component_exchange` | `communication` | `not_fulfilled` | `partially_fulfilled` |
| `data_and_information_management.semantic_interoperability` | `data_and_information_management` | `not_fulfilled` | `partially_fulfilled` |
| `data_storage.control_program_data` | `data_storage` | `partially_fulfilled` | `not_fulfilled` |
| `execution.replan_or_internal_flex_call` | `execution` | `not_fulfilled` | `partially_fulfilled` |
| `forecast.market_participation_load` | `forecast` | `not_applicable` | `fulfilled` |
| `human_machine_interface.display_measurements` | `human_machine_interface` | `not_fulfilled` | `partially_fulfilled` |
| `human_machine_interface.trigger_planning` | `human_machine_interface` | `not_fulfilled` | `partially_fulfilled` |
| `human_machine_interface.user_control_commands` | `human_machine_interface` | `not_fulfilled` | `partially_fulfilled` |
| `sensors.other_physical_quantity_measurement` | `sensors` | `not_applicable` | `fulfilled` |
| `sensors.product_flow_measurement` | `sensors` | `fulfilled` | `partially_fulfilled` |
| `simulation.development_testing` | `simulation` | `partially_fulfilled` | `not_fulfilled` |
