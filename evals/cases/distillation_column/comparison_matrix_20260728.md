# Distillation Column – Gold vs. vier Testläufe vom 28.07.2026

Legende: `f` = fulfilled, `pf` = partially fulfilled, `nf` = not fulfilled, `na` = not applicable, `u` = unclear.

## Läufe

| Lauf | Assessment-Datei | Extraktionsmodell | Treffer | Accuracy | Abweichungen |
|---|---|---:|---:|---:|---:|
| L1 | `assessment_ua_distillation_20260728_codex_01.json` | `gemini-3.5-flash` | 113/120 | 94.2% | 7 |
| L2 | `assessment_distillation_live_20260728_codex_019fa909.json` | `gemini-3.5-flash` | 110/120 | 91.7% | 10 |
| L3 | `assessment_distcol_live_20260728_1915.json` | `gemini-3.5-flash` | 107/120 | 89.2% | 13 |
| L4 | `assessment_distcol_user_run_20260728_a91f2c.json` | `gemini-2.5-flash` | 109/120 | 90.8% | 11 |

## Requirement-Matrix

| Stage | Requirement-ID | Gold | L1 | L2 | L3 | L4 |
|---|---|:---:|:---:|:---:|:---:|:---:|
| sensors | `sensors.material_storage_fill_level` | f | f | f | f | f |
| sensors | `sensors.process_inherent_storage_state` | pf | pf | pf | pf | pf |
| sensors | `sensors.energy_storage_state_of_charge` | na | na | na | na | na |
| sensors | `sensors.storage_energy_flows` | na | na | na | na | na |
| sensors | `sensors.energy_generation_measurement` | na | na | na | na | na |
| sensors | `sensors.energy_consumption_measurement` | f | f | pf | f | f |
| sensors | `sensors.waste_flow_measurement` | na | na | na | na | na |
| sensors | `sensors.incoming_material_flow_measurement` | na | na | na | na | na |
| sensors | `sensors.product_flow_measurement` | f | f | f | pf | f |
| sensors | `sensors.actuator_position_tracking` | f | f | f | f | f |
| sensors | `sensors.process_variable_measurement` | f | f | f | f | f |
| sensors | `sensors.state_variable_measurement` | f | pf | f | f | pf |
| sensors | `sensors.grid_state_measurement` | na | na | na | na | na |
| sensors | `sensors.other_physical_quantity_measurement` | na | na | na | f | na |
| sensors | `sensors.material_quality_measurement` | na | na | na | na | na |
| sensors | `sensors.ambient_condition_measurement` | pf | pf | pf | pf | pf |
| operational_planning | `operational_planning.create_operating_plan` | f | f | f | f | pf |
| operational_planning | `operational_planning.respect_market_mechanisms` | na | nf | na | na | na |
| operational_planning | `operational_planning.ensure_production_targets` | f | f | f | f | f |
| operational_planning | `operational_planning.ensure_energy_targets` | na | na | na | na | na |
| operational_planning | `operational_planning.keep_variables_within_limits` | f | f | f | f | f |
| operational_planning | `operational_planning.optimize_target_quantity` | f | f | f | f | f |
| operational_planning | `operational_planning.suitable_planning_logic` | f | f | f | f | f |
| operational_planning | `operational_planning.multi_objective_weighting` | na | na | na | na | na |
| operational_planning | `operational_planning.replanning` | pf | pf | pf | pf | pf |
| operational_planning | `operational_planning.alternative_plans` | na | na | na | na | na |
| planning_model | `planning_model.process_quality_relationship` | na | na | na | na | na |
| planning_model | `planning_model.production_rate_relationship` | f | f | f | f | f |
| planning_model | `planning_model.energy_generation_relationship` | na | na | na | na | na |
| planning_model | `planning_model.external_factors` | f | f | f | f | f |
| planning_model | `planning_model.discrete_operational_states` | f | f | f | f | f |
| planning_model | `planning_model.state_sequences` | f | f | f | f | f |
| planning_model | `planning_model.transition_conditions` | f | f | na | f | f |
| planning_model | `planning_model.state_durations` | f | f | na | f | f |
| planning_model | `planning_model.thermal_dynamics` | f | f | f | f | f |
| planning_model | `planning_model.storage_state` | f | f | f | f | f |
| planning_model | `planning_model.logistic_dependencies` | na | na | na | na | na |
| planning_model | `planning_model.greenhouse_gas_emissions` | na | na | na | na | na |
| planning_model | `planning_model.production_volume` | f | f | f | f | f |
| planning_model | `planning_model.operational_boundaries` | f | f | f | f | f |
| planning_model | `planning_model.relevant_variable_costs` | f | f | f | f | f |
| planning_model | `planning_model.capital_costs` | na | na | na | na | na |
| planning_model | `planning_model.logistics_costs` | na | na | na | na | na |
| planning_model | `planning_model.flexibility_revenue` | na | na | na | na | na |
| planning_model | `planning_model.capacity_charges` | na | na | na | na | na |
| planning_model | `planning_model.salary_costs` | na | na | na | na | na |
| planning_model | `planning_model.emission_costs` | na | na | na | na | na |
| planning_model | `planning_model.production_media_costs` | na | na | na | na | na |
| planning_model | `planning_model.material_costs` | na | na | na | na | na |
| planning_model | `planning_model.energy_carrier_costs` | f | f | f | f | f |
| planning_model | `planning_model.maintenance_costs` | na | na | na | na | na |
| execution | `execution.replan_or_internal_flex_call` | nf | pf | pf | pf | pf |
| execution | `execution.distribute_reactive_flex_calls` | na | na | na | na | na |
| execution | `execution.generate_accurate_control_commands` | f | f | f | f | f |
| execution | `execution.automate_control_command_generation` | f | f | f | f | f |
| execution | `execution.send_commands_to_control_system` | f | f | f | f | f |
| execution | `execution.send_commands_at_appropriate_times` | f | f | f | f | f |
| forecast | `forecast.market_participation_load` | na | f | nf | f | na |
| forecast | `forecast.self_generation_load` | na | na | na | na | na |
| forecast | `forecast.peak_load_shaving_load` | na | na | na | na | na |
| forecast | `forecast.external_actor_load` | na | na | na | na | na |
| forecast | `forecast.variable_renewable_generation` | na | na | na | na | na |
| forecast | `forecast.energy_and_market_prices` | f | pf | f | f | pf |
| forecast | `forecast.downstream_production_volume` | na | na | na | na | na |
| forecast | `forecast.upstream_material_flow` | na | na | na | na | na |
| forecast | `forecast.ambient_and_weather_conditions` | pf | pf | pf | pf | pf |
| forecast | `forecast.incoming_material_quality` | na | na | na | na | na |
| simulation | `simulation.predeployment_feasibility` | na | na | na | na | na |
| simulation | `simulation.development_testing` | pf | pf | nf | nf | pf |
| simulation | `simulation.process_understanding` | f | f | f | f | f |
| data_and_information_management | `data_and_information_management.managed_data_exchange` | nf | pf | nf | nf | pf |
| data_and_information_management | `data_and_information_management.semantic_interoperability` | nf | nf | nf | pf | pf |
| data_and_information_management | `data_and_information_management.correct_distribution` | pf | pf | nf | pf | pf |
| data_and_information_management | `data_and_information_management.component_access` | pf | pf | pf | pf | pf |
| analytics | `analytics.plan_actual_execution_accuracy` | pf | pf | pf | pf | pf |
| analytics | `analytics.real_time` | nf | nf | nf | nf | nf |
| analytics | `analytics.energy_plan_actual` | pf | pf | pf | pf | pf |
| analytics | `analytics.generation_plan_actual` | na | na | na | na | na |
| analytics | `analytics.production_plan_actual` | pf | pf | pf | pf | pf |
| analytics | `analytics.quality_plan_actual` | na | na | na | na | na |
| analytics | `analytics.deviation_detection` | nf | nf | pf | pf | pf |
| analytics | `analytics.operator_notification` | nf | nf | nf | nf | nf |
| analytics | `analytics.quantify_benefits_and_drawbacks` | pf | pf | pf | pf | pf |
| analytics | `analytics.financial_benefit` | pf | pf | pf | pf | pf |
| analytics | `analytics.energy_cost` | pf | pf | pf | pf | pf |
| analytics | `analytics.production_volume` | pf | pf | pf | pf | pf |
| analytics | `analytics.other_cost_factors` | na | na | na | na | na |
| analytics | `analytics.ecological_benefit` | na | na | na | na | na |
| analytics | `analytics.compare_alternative_plans` | na | na | na | na | na |
| human_machine_interface | `human_machine_interface.flexibility_user_input` | nf | nf | nf | nf | nf |
| human_machine_interface | `human_machine_interface.user_control_commands` | nf | nf | nf | pf | nf |
| human_machine_interface | `human_machine_interface.configure_planning` | nf | nf | nf | nf | nf |
| human_machine_interface | `human_machine_interface.adjust_operational_goals` | nf | nf | nf | nf | nf |
| human_machine_interface | `human_machine_interface.adjust_model_parameters` | nf | nf | nf | nf | nf |
| human_machine_interface | `human_machine_interface.trigger_planning` | nf | nf | nf | pf | nf |
| human_machine_interface | `human_machine_interface.save_information` | nf | nf | nf | nf | nf |
| human_machine_interface | `human_machine_interface.display_measurements` | nf | nf | nf | pf | nf |
| human_machine_interface | `human_machine_interface.display_external_information` | nf | nf | nf | nf | nf |
| human_machine_interface | `human_machine_interface.display_flexibility` | na | na | na | na | na |
| human_machine_interface | `human_machine_interface.display_operating_plan` | nf | nf | nf | nf | nf |
| human_machine_interface | `human_machine_interface.display_forecasts` | nf | nf | nf | nf | nf |
| human_machine_interface | `human_machine_interface.display_kpis` | nf | nf | nf | nf | nf |
| human_machine_interface | `human_machine_interface.display_benefits_and_drawbacks` | nf | nf | nf | nf | nf |
| communication | `communication.external_actor_exchange` | nf | nf | nf | nf | pf |
| communication | `communication.market_bids` | na | na | na | na | na |
| communication | `communication.communicate_load_and_flexibility_forecasts` | na | na | na | na | na |
| communication | `communication.receive_grid_operator_calls` | na | na | na | na | na |
| communication | `communication.receive_aggregator_calls` | na | na | na | na | na |
| communication | `communication.internal_component_exchange` | nf | pf | pf | pf | pf |
| data_storage | `data_storage.support_engineering_and_evaluation` | pf | pf | pf | pf | pf |
| data_storage | `data_storage.planning_model_data` | pf | pf | pf | pf | pf |
| data_storage | `data_storage.operational_planning_data` | pf | pf | u | pf | pf |
| data_storage | `data_storage.control_program_data` | pf | pf | pf | nf | nf |
| data_storage | `data_storage.strategy_evaluation_data` | pf | pf | pf | pf | pf |
| control | `control.higher_level_sensor_access` | f | f | f | f | f |
| control | `control.send_signals_to_actuators` | f | f | f | f | f |
| control | `control.receive_automatic_commands` | f | f | f | f | f |
| control | `control.predict_energy_from_state_and_setpoints` | f | f | f | f | f |
| actuators | `actuators.execute_control_signals` | f | f | f | f | f |
| actuators | `actuators.use_case_suitability` | f | f | f | pf | pf |

## Benefit Strategy

| Gold | L1 | L2 | L3 | L4 |
|---|---|---|---|---|
| `benefit_strategy.intraday_trading` | `benefit_strategy.intraday_trading` | `benefit_strategy.intraday_trading` | `benefit_strategy.intraday_trading` | `benefit_strategy.intraday_trading` |
