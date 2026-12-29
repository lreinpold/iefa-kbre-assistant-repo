# Assessment Comparison: distcol_raw_live_20260919_001

- Case: `distillation_column_raw`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **103/120 (85.8%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 17 status, 0 strategy, 0 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 9 | 9 |
| `partially_fulfilled` | 3 | 7 |
| `not_fulfilled` | 67 | 60 |
| `not_applicable` | 41 | 44 |
| `unclear` | 0 | 0 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 14 | 2 | 0 | 0 |
| `operational_planning` | 10 | 10 | 10 | 0 | 0 | 0 |
| `planning_model` | 25 | 25 | 22 | 3 | 0 | 0 |
| `execution` | 6 | 6 | 4 | 2 | 0 | 0 |
| `forecast` | 10 | 10 | 9 | 1 | 0 | 0 |
| `simulation` | 3 | 3 | 0 | 3 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 3 | 1 | 0 | 0 |
| `analytics` | 15 | 15 | 15 | 0 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 13 | 1 | 0 | 0 |
| `communication` | 6 | 6 | 4 | 2 | 0 | 0 |
| `data_storage` | 5 | 5 | 5 | 0 | 0 | 0 |
| `control` | 4 | 4 | 3 | 1 | 0 | 0 |
| `actuators` | 2 | 2 | 1 | 1 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `actuators.use_case_suitability` | `actuators` | `fulfilled` | `partially_fulfilled` |
| `communication.external_actor_exchange` | `communication` | `not_fulfilled` | `partially_fulfilled` |
| `communication.internal_component_exchange` | `communication` | `not_fulfilled` | `partially_fulfilled` |
| `control.receive_automatic_commands` | `control` | `not_fulfilled` | `partially_fulfilled` |
| `data_and_information_management.component_access` | `data_and_information_management` | `partially_fulfilled` | `not_fulfilled` |
| `execution.automate_control_command_generation` | `execution` | `not_fulfilled` | `not_applicable` |
| `execution.send_commands_to_control_system` | `execution` | `not_fulfilled` | `partially_fulfilled` |
| `forecast.market_participation_load` | `forecast` | `not_applicable` | `not_fulfilled` |
| `human_machine_interface.display_flexibility` | `human_machine_interface` | `not_applicable` | `not_fulfilled` |
| `planning_model.energy_carrier_costs` | `planning_model` | `not_fulfilled` | `not_applicable` |
| `planning_model.process_quality_relationship` | `planning_model` | `not_fulfilled` | `not_applicable` |
| `planning_model.state_durations` | `planning_model` | `not_fulfilled` | `not_applicable` |
| `sensors.incoming_material_flow_measurement` | `sensors` | `not_applicable` | `not_fulfilled` |
| `sensors.other_physical_quantity_measurement` | `sensors` | `not_applicable` | `fulfilled` |
| `simulation.development_testing` | `simulation` | `not_fulfilled` | `not_applicable` |
| `simulation.predeployment_feasibility` | `simulation` | `not_fulfilled` | `not_applicable` |
| `simulation.process_understanding` | `simulation` | `not_fulfilled` | `not_applicable` |
