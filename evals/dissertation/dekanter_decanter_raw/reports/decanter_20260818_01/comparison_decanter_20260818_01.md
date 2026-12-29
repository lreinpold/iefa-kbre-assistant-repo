# Assessment Comparison: decanter_20260818_01

- Case: `decanter_raw`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **93/120 (77.5%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 27 status, 0 strategy, 0 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 17 | 21 |
| `partially_fulfilled` | 7 | 6 |
| `not_fulfilled` | 50 | 49 |
| `not_applicable` | 46 | 42 |
| `unclear` | 0 | 2 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 12 | 4 | 0 | 0 |
| `operational_planning` | 10 | 10 | 4 | 6 | 0 | 0 |
| `planning_model` | 25 | 25 | 21 | 4 | 0 | 0 |
| `execution` | 6 | 6 | 6 | 0 | 0 | 0 |
| `forecast` | 10 | 10 | 9 | 1 | 0 | 0 |
| `simulation` | 3 | 3 | 3 | 0 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 1 | 3 | 0 | 0 |
| `analytics` | 15 | 15 | 12 | 3 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 12 | 2 | 0 | 0 |
| `communication` | 6 | 6 | 5 | 1 | 0 | 0 |
| `data_storage` | 5 | 5 | 3 | 2 | 0 | 0 |
| `control` | 4 | 4 | 3 | 1 | 0 | 0 |
| `actuators` | 2 | 2 | 2 | 0 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `analytics.other_cost_factors` | `analytics` | `not_applicable` | `not_fulfilled` |
| `analytics.production_volume` | `analytics` | `not_fulfilled` | `partially_fulfilled` |
| `analytics.real_time` | `analytics` | `not_applicable` | `not_fulfilled` |
| `communication.internal_component_exchange` | `communication` | `not_fulfilled` | `unclear` |
| `control.predict_energy_from_state_and_setpoints` | `control` | `fulfilled` | `unclear` |
| `data_and_information_management.component_access` | `data_and_information_management` | `not_applicable` | `fulfilled` |
| `data_and_information_management.correct_distribution` | `data_and_information_management` | `not_applicable` | `not_fulfilled` |
| `data_and_information_management.semantic_interoperability` | `data_and_information_management` | `not_applicable` | `partially_fulfilled` |
| `data_storage.strategy_evaluation_data` | `data_storage` | `not_fulfilled` | `partially_fulfilled` |
| `data_storage.support_engineering_and_evaluation` | `data_storage` | `not_fulfilled` | `partially_fulfilled` |
| `forecast.market_participation_load` | `forecast` | `not_applicable` | `not_fulfilled` |
| `human_machine_interface.display_measurements` | `human_machine_interface` | `fulfilled` | `partially_fulfilled` |
| `human_machine_interface.save_information` | `human_machine_interface` | `partially_fulfilled` | `fulfilled` |
| `operational_planning.alternative_plans` | `operational_planning` | `not_fulfilled` | `not_applicable` |
| `operational_planning.ensure_energy_targets` | `operational_planning` | `not_fulfilled` | `not_applicable` |
| `operational_planning.ensure_production_targets` | `operational_planning` | `partially_fulfilled` | `not_fulfilled` |
| `operational_planning.keep_variables_within_limits` | `operational_planning` | `partially_fulfilled` | `not_fulfilled` |
| `operational_planning.multi_objective_weighting` | `operational_planning` | `not_applicable` | `not_fulfilled` |
| `operational_planning.replanning` | `operational_planning` | `partially_fulfilled` | `not_fulfilled` |
| `planning_model.flexibility_revenue` | `planning_model` | `not_fulfilled` | `not_applicable` |
| `planning_model.maintenance_costs` | `planning_model` | `not_fulfilled` | `not_applicable` |
| `planning_model.material_costs` | `planning_model` | `not_fulfilled` | `not_applicable` |
| `planning_model.process_quality_relationship` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `sensors.incoming_material_flow_measurement` | `sensors` | `not_fulfilled` | `fulfilled` |
| `sensors.other_physical_quantity_measurement` | `sensors` | `not_applicable` | `fulfilled` |
| `sensors.process_variable_measurement` | `sensors` | `partially_fulfilled` | `fulfilled` |
| `sensors.state_variable_measurement` | `sensors` | `partially_fulfilled` | `fulfilled` |
