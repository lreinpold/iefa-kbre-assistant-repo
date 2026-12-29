# Assessment Comparison: decanter_live_20260818_134500

- Case: `decanter_raw`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **94/120 (78.3%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 26 status, 0 strategy, 0 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 17 | 20 |
| `partially_fulfilled` | 7 | 7 |
| `not_fulfilled` | 50 | 45 |
| `not_applicable` | 46 | 48 |
| `unclear` | 0 | 0 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 13 | 3 | 0 | 0 |
| `operational_planning` | 10 | 10 | 5 | 5 | 0 | 0 |
| `planning_model` | 25 | 25 | 20 | 5 | 0 | 0 |
| `execution` | 6 | 6 | 6 | 0 | 0 | 0 |
| `forecast` | 10 | 10 | 9 | 1 | 0 | 0 |
| `simulation` | 3 | 3 | 3 | 0 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 2 | 2 | 0 | 0 |
| `analytics` | 15 | 15 | 12 | 3 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 10 | 4 | 0 | 0 |
| `communication` | 6 | 6 | 5 | 1 | 0 | 0 |
| `data_storage` | 5 | 5 | 3 | 2 | 0 | 0 |
| `control` | 4 | 4 | 4 | 0 | 0 | 0 |
| `actuators` | 2 | 2 | 2 | 0 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `analytics.other_cost_factors` | `analytics` | `not_applicable` | `not_fulfilled` |
| `analytics.production_volume` | `analytics` | `not_fulfilled` | `partially_fulfilled` |
| `analytics.real_time` | `analytics` | `not_applicable` | `not_fulfilled` |
| `communication.internal_component_exchange` | `communication` | `not_fulfilled` | `partially_fulfilled` |
| `data_and_information_management.correct_distribution` | `data_and_information_management` | `not_applicable` | `not_fulfilled` |
| `data_and_information_management.semantic_interoperability` | `data_and_information_management` | `not_applicable` | `partially_fulfilled` |
| `data_storage.strategy_evaluation_data` | `data_storage` | `not_fulfilled` | `partially_fulfilled` |
| `data_storage.support_engineering_and_evaluation` | `data_storage` | `not_fulfilled` | `partially_fulfilled` |
| `forecast.downstream_production_volume` | `forecast` | `not_applicable` | `not_fulfilled` |
| `human_machine_interface.display_benefits_and_drawbacks` | `human_machine_interface` | `not_fulfilled` | `not_applicable` |
| `human_machine_interface.display_forecasts` | `human_machine_interface` | `not_fulfilled` | `not_applicable` |
| `human_machine_interface.display_measurements` | `human_machine_interface` | `fulfilled` | `partially_fulfilled` |
| `human_machine_interface.save_information` | `human_machine_interface` | `partially_fulfilled` | `fulfilled` |
| `operational_planning.alternative_plans` | `operational_planning` | `not_fulfilled` | `not_applicable` |
| `operational_planning.ensure_energy_targets` | `operational_planning` | `not_fulfilled` | `not_applicable` |
| `operational_planning.ensure_production_targets` | `operational_planning` | `partially_fulfilled` | `not_fulfilled` |
| `operational_planning.keep_variables_within_limits` | `operational_planning` | `partially_fulfilled` | `not_fulfilled` |
| `operational_planning.replanning` | `operational_planning` | `partially_fulfilled` | `not_fulfilled` |
| `planning_model.external_factors` | `planning_model` | `not_fulfilled` | `not_applicable` |
| `planning_model.flexibility_revenue` | `planning_model` | `not_fulfilled` | `not_applicable` |
| `planning_model.maintenance_costs` | `planning_model` | `not_fulfilled` | `not_applicable` |
| `planning_model.material_costs` | `planning_model` | `not_fulfilled` | `not_applicable` |
| `planning_model.process_quality_relationship` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `sensors.incoming_material_flow_measurement` | `sensors` | `not_fulfilled` | `fulfilled` |
| `sensors.process_variable_measurement` | `sensors` | `partially_fulfilled` | `fulfilled` |
| `sensors.state_variable_measurement` | `sensors` | `partially_fulfilled` | `fulfilled` |
