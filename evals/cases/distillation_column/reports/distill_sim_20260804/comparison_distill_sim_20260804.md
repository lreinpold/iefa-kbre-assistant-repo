# Assessment Comparison: distill_sim_20260804

- Case: `distillation_column`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **62/120 (51.7%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 58 status, 1 strategy, 0 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 35 | 6 |
| `partially_fulfilled` | 19 | 7 |
| `not_fulfilled` | 21 | 71 |
| `not_applicable` | 45 | 36 |
| `unclear` | 0 | 0 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 12 | 4 | 0 | 0 |
| `operational_planning` | 10 | 10 | 4 | 6 | 0 | 0 |
| `planning_model` | 25 | 25 | 3 | 22 | 0 | 0 |
| `execution` | 6 | 6 | 2 | 4 | 0 | 0 |
| `forecast` | 10 | 10 | 8 | 2 | 0 | 0 |
| `simulation` | 3 | 3 | 1 | 2 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 3 | 1 | 0 | 0 |
| `analytics` | 15 | 15 | 7 | 8 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 14 | 0 | 0 | 0 |
| `communication` | 6 | 6 | 5 | 1 | 0 | 0 |
| `data_storage` | 5 | 5 | 0 | 5 | 0 | 0 |
| `control` | 4 | 4 | 2 | 2 | 0 | 0 |
| `actuators` | 2 | 2 | 1 | 1 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `actuators.execute_control_signals` | `actuators` | `fulfilled` | `partially_fulfilled` |
| `analytics.energy_cost` | `analytics` | `partially_fulfilled` | `not_fulfilled` |
| `analytics.energy_plan_actual` | `analytics` | `partially_fulfilled` | `not_fulfilled` |
| `analytics.financial_benefit` | `analytics` | `partially_fulfilled` | `not_fulfilled` |
| `analytics.plan_actual_execution_accuracy` | `analytics` | `partially_fulfilled` | `not_fulfilled` |
| `analytics.production_plan_actual` | `analytics` | `partially_fulfilled` | `not_fulfilled` |
| `analytics.production_volume` | `analytics` | `partially_fulfilled` | `not_fulfilled` |
| `analytics.quality_plan_actual` | `analytics` | `not_applicable` | `not_fulfilled` |
| `analytics.quantify_benefits_and_drawbacks` | `analytics` | `partially_fulfilled` | `not_fulfilled` |
| `communication.external_actor_exchange` | `communication` | `not_fulfilled` | `partially_fulfilled` |
| `control.higher_level_sensor_access` | `control` | `fulfilled` | `partially_fulfilled` |
| `control.receive_automatic_commands` | `control` | `fulfilled` | `not_fulfilled` |
| `data_and_information_management.correct_distribution` | `data_and_information_management` | `partially_fulfilled` | `not_fulfilled` |
| `data_storage.control_program_data` | `data_storage` | `partially_fulfilled` | `not_fulfilled` |
| `data_storage.operational_planning_data` | `data_storage` | `partially_fulfilled` | `not_fulfilled` |
| `data_storage.planning_model_data` | `data_storage` | `partially_fulfilled` | `not_fulfilled` |
| `data_storage.strategy_evaluation_data` | `data_storage` | `partially_fulfilled` | `not_fulfilled` |
| `data_storage.support_engineering_and_evaluation` | `data_storage` | `partially_fulfilled` | `not_fulfilled` |
| `execution.automate_control_command_generation` | `execution` | `fulfilled` | `not_fulfilled` |
| `execution.generate_accurate_control_commands` | `execution` | `fulfilled` | `not_fulfilled` |
| `execution.send_commands_at_appropriate_times` | `execution` | `fulfilled` | `not_fulfilled` |
| `execution.send_commands_to_control_system` | `execution` | `fulfilled` | `not_fulfilled` |
| `forecast.ambient_and_weather_conditions` | `forecast` | `partially_fulfilled` | `not_applicable` |
| `forecast.energy_and_market_prices` | `forecast` | `fulfilled` | `partially_fulfilled` |
| `operational_planning.create_operating_plan` | `operational_planning` | `fulfilled` | `not_fulfilled` |
| `operational_planning.ensure_production_targets` | `operational_planning` | `fulfilled` | `not_fulfilled` |
| `operational_planning.keep_variables_within_limits` | `operational_planning` | `fulfilled` | `not_fulfilled` |
| `operational_planning.optimize_target_quantity` | `operational_planning` | `fulfilled` | `not_fulfilled` |
| `operational_planning.replanning` | `operational_planning` | `partially_fulfilled` | `not_fulfilled` |
| `operational_planning.suitable_planning_logic` | `operational_planning` | `fulfilled` | `not_fulfilled` |
| `planning_model.capacity_charges` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.capital_costs` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.discrete_operational_states` | `planning_model` | `fulfilled` | `not_fulfilled` |
| `planning_model.emission_costs` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.energy_carrier_costs` | `planning_model` | `fulfilled` | `not_fulfilled` |
| `planning_model.external_factors` | `planning_model` | `fulfilled` | `not_fulfilled` |
| `planning_model.greenhouse_gas_emissions` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.logistics_costs` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.maintenance_costs` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.material_costs` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.operational_boundaries` | `planning_model` | `fulfilled` | `not_fulfilled` |
| `planning_model.process_quality_relationship` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.production_media_costs` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.production_rate_relationship` | `planning_model` | `fulfilled` | `not_fulfilled` |
| `planning_model.production_volume` | `planning_model` | `fulfilled` | `not_fulfilled` |
| `planning_model.relevant_variable_costs` | `planning_model` | `fulfilled` | `not_fulfilled` |
| `planning_model.salary_costs` | `planning_model` | `not_applicable` | `not_fulfilled` |
| `planning_model.state_durations` | `planning_model` | `fulfilled` | `not_fulfilled` |
| `planning_model.state_sequences` | `planning_model` | `fulfilled` | `not_fulfilled` |
| `planning_model.storage_state` | `planning_model` | `fulfilled` | `not_fulfilled` |
| `planning_model.thermal_dynamics` | `planning_model` | `fulfilled` | `not_fulfilled` |
| `planning_model.transition_conditions` | `planning_model` | `fulfilled` | `not_fulfilled` |
| `sensors.ambient_condition_measurement` | `sensors` | `partially_fulfilled` | `not_fulfilled` |
| `sensors.energy_consumption_measurement` | `sensors` | `fulfilled` | `partially_fulfilled` |
| `sensors.material_storage_fill_level` | `sensors` | `fulfilled` | `not_fulfilled` |
| `sensors.product_flow_measurement` | `sensors` | `fulfilled` | `not_fulfilled` |
| `simulation.development_testing` | `simulation` | `partially_fulfilled` | `not_fulfilled` |
| `simulation.process_understanding` | `simulation` | `fulfilled` | `not_applicable` |

## Benefit-strategy mismatches

| Field | Expected | Observed |
| --- | --- | --- |
| `selected_strategy_id` | `benefit_strategy.intraday_trading` | `benefit_strategy.variable_tariffs` |
