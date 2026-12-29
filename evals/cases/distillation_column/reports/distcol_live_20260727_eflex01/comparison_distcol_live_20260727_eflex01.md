# Assessment Comparison: distcol_live_20260727_eflex01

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
| `fulfilled` | 35 | 33 |
| `partially_fulfilled` | 19 | 20 |
| `not_fulfilled` | 21 | 20 |
| `not_applicable` | 45 | 45 |
| `unclear` | 0 | 2 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 15 | 1 | 0 | 0 |
| `operational_planning` | 10 | 10 | 9 | 1 | 0 | 0 |
| `planning_model` | 25 | 25 | 24 | 1 | 0 | 0 |
| `execution` | 6 | 6 | 4 | 2 | 0 | 0 |
| `forecast` | 10 | 10 | 10 | 0 | 0 | 0 |
| `simulation` | 3 | 3 | 2 | 1 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 4 | 0 | 0 | 0 |
| `analytics` | 15 | 15 | 14 | 1 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 12 | 2 | 0 | 0 |
| `communication` | 6 | 6 | 6 | 0 | 0 | 0 |
| `data_storage` | 5 | 5 | 4 | 1 | 0 | 0 |
| `control` | 4 | 4 | 3 | 1 | 0 | 0 |
| `actuators` | 2 | 2 | 2 | 0 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `analytics.real_time` | `analytics` | `not_fulfilled` | `not_applicable` |
| `control.higher_level_sensor_access` | `control` | `fulfilled` | `partially_fulfilled` |
| `data_storage.planning_model_data` | `data_storage` | `partially_fulfilled` | `fulfilled` |
| `execution.automate_control_command_generation` | `execution` | `fulfilled` | `unclear` |
| `execution.replan_or_internal_flex_call` | `execution` | `not_fulfilled` | `partially_fulfilled` |
| `human_machine_interface.display_benefits_and_drawbacks` | `human_machine_interface` | `not_fulfilled` | `unclear` |
| `human_machine_interface.display_flexibility` | `human_machine_interface` | `not_applicable` | `not_fulfilled` |
| `operational_planning.ensure_energy_targets` | `operational_planning` | `not_applicable` | `fulfilled` |
| `planning_model.transition_conditions` | `planning_model` | `fulfilled` | `not_applicable` |
| `sensors.material_storage_fill_level` | `sensors` | `fulfilled` | `partially_fulfilled` |
| `simulation.development_testing` | `simulation` | `partially_fulfilled` | `not_fulfilled` |
