# Assessment Comparison: distcol_user_run_20260728_a91f2c

- Case: `distillation_column`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **109/120 (90.8%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 11 status, 0 strategy, 0 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 35 | 31 |
| `partially_fulfilled` | 19 | 28 |
| `not_fulfilled` | 21 | 16 |
| `not_applicable` | 45 | 45 |
| `unclear` | 0 | 0 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 15 | 1 | 0 | 0 |
| `operational_planning` | 10 | 10 | 9 | 1 | 0 | 0 |
| `planning_model` | 25 | 25 | 25 | 0 | 0 | 0 |
| `execution` | 6 | 6 | 5 | 1 | 0 | 0 |
| `forecast` | 10 | 10 | 9 | 1 | 0 | 0 |
| `simulation` | 3 | 3 | 3 | 0 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 2 | 2 | 0 | 0 |
| `analytics` | 15 | 15 | 14 | 1 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 14 | 0 | 0 | 0 |
| `communication` | 6 | 6 | 4 | 2 | 0 | 0 |
| `data_storage` | 5 | 5 | 4 | 1 | 0 | 0 |
| `control` | 4 | 4 | 4 | 0 | 0 | 0 |
| `actuators` | 2 | 2 | 1 | 1 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `actuators.use_case_suitability` | `actuators` | `fulfilled` | `partially_fulfilled` |
| `analytics.deviation_detection` | `analytics` | `not_fulfilled` | `partially_fulfilled` |
| `communication.external_actor_exchange` | `communication` | `not_fulfilled` | `partially_fulfilled` |
| `communication.internal_component_exchange` | `communication` | `not_fulfilled` | `partially_fulfilled` |
| `data_and_information_management.managed_data_exchange` | `data_and_information_management` | `not_fulfilled` | `partially_fulfilled` |
| `data_and_information_management.semantic_interoperability` | `data_and_information_management` | `not_fulfilled` | `partially_fulfilled` |
| `data_storage.control_program_data` | `data_storage` | `partially_fulfilled` | `not_fulfilled` |
| `execution.replan_or_internal_flex_call` | `execution` | `not_fulfilled` | `partially_fulfilled` |
| `forecast.energy_and_market_prices` | `forecast` | `fulfilled` | `partially_fulfilled` |
| `operational_planning.create_operating_plan` | `operational_planning` | `fulfilled` | `partially_fulfilled` |
| `sensors.state_variable_measurement` | `sensors` | `fulfilled` | `partially_fulfilled` |
