# Assessment Comparison: distcol_live_20260726_7c4a19_llm_posthoc

- Case: `distillation_column`
- Catalog: `energy-flexibility-requirements`
- Exact match: **no**
- Status accuracy: **114/120 (95.0%)**
- Coverage: 0 missing, 0 unexpected
- Mismatches: 6 status, 0 strategy, 0 consistency

Rationales and evidence remain in both artifacts for review, but are not graded automatically.

## Status distribution

| Status | Expected | Observed |
| --- | ---: | ---: |
| `fulfilled` | 34 | 34 |
| `partially_fulfilled` | 17 | 16 |
| `not_fulfilled` | 22 | 22 |
| `not_applicable` | 47 | 47 |
| `unclear` | 0 | 1 |

## Stage results

| Stage | Expected | Observed | Matched | Status mismatch | Missing | Unexpected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sensors` | 16 | 16 | 15 | 1 | 0 | 0 |
| `operational_planning` | 10 | 10 | 9 | 1 | 0 | 0 |
| `planning_model` | 25 | 25 | 25 | 0 | 0 | 0 |
| `execution` | 6 | 6 | 6 | 0 | 0 | 0 |
| `forecast` | 10 | 10 | 8 | 2 | 0 | 0 |
| `simulation` | 3 | 3 | 3 | 0 | 0 | 0 |
| `data_and_information_management` | 4 | 4 | 4 | 0 | 0 | 0 |
| `analytics` | 15 | 15 | 14 | 1 | 0 | 0 |
| `human_machine_interface` | 14 | 14 | 13 | 1 | 0 | 0 |
| `communication` | 6 | 6 | 6 | 0 | 0 | 0 |
| `data_storage` | 5 | 5 | 5 | 0 | 0 | 0 |
| `control` | 4 | 4 | 4 | 0 | 0 | 0 |
| `actuators` | 2 | 2 | 2 | 0 | 0 | 0 |

## Status mismatches

| Requirement | Stage | Expected | Observed |
| --- | --- | --- | --- |
| `analytics.energy_cost` | `analytics` | `partially_fulfilled` | `unclear` |
| `forecast.ambient_and_weather_conditions` | `forecast` | `partially_fulfilled` | `not_applicable` |
| `forecast.energy_and_market_prices` | `forecast` | `not_applicable` | `fulfilled` |
| `human_machine_interface.display_forecasts` | `human_machine_interface` | `not_fulfilled` | `not_applicable` |
| `operational_planning.alternative_plans` | `operational_planning` | `not_applicable` | `not_fulfilled` |
| `sensors.state_variable_measurement` | `sensors` | `fulfilled` | `partially_fulfilled` |
