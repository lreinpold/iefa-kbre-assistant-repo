# Detailauswertung: decanter_20260818_004836

## Überblick

- Exakter Match: Nein
- Statusgenauigkeit: 93/120 (77.5 %)
- Fehlende IDs: 0
- Unerwartete IDs: 0
- Statusabweichungen: 27
- Strategy-Abweichungen: 0
- Konsistenzfehler: 0

Die automatische Prüfung bewertet Abdeckung, Status, Benefit Strategy und Artefaktkonsistenz. Begründungs- und Evidenztexte werden für die fachliche Prüfung erhalten, aber nicht auf exakte Zeichenketten-Gleichheit bewertet.

## Beobachtete Statusverteilung nach Stage

| Stage | Erfüllt | Teilweise | Nicht erfüllt | Nicht zutreffend | Unklar | Gesamt |
|---|---:|---:|---:|---:|---:|---:|
| `sensors` | 8 | 1 | 0 | 7 | 0 | 16 |
| `operational_planning` | 2 | 2 | 3 | 3 | 0 | 10 |
| `planning_model` | 0 | 0 | 12 | 13 | 0 | 25 |
| `execution` | 4 | 0 | 0 | 2 | 0 | 6 |
| `forecast` | 0 | 1 | 3 | 6 | 0 | 10 |
| `simulation` | 0 | 0 | 0 | 3 | 0 | 3 |
| `data_and_information_management` | 0 | 0 | 0 | 4 | 0 | 4 |
| `analytics` | 0 | 2 | 10 | 3 | 0 | 15 |
| `human_machine_interface` | 2 | 1 | 10 | 1 | 0 | 14 |
| `communication` | 0 | 1 | 0 | 5 | 0 | 6 |
| `data_storage` | 1 | 3 | 1 | 0 | 0 | 5 |
| `control` | 1 | 0 | 2 | 1 | 0 | 4 |
| `actuators` | 2 | 0 | 0 | 0 | 0 | 2 |

## Alle beobachteten Requirements nach Status

### Erfüllt (20)

- **sensors:** `sensors.energy_consumption_measurement`, `sensors.waste_flow_measurement`, `sensors.incoming_material_flow_measurement`, `sensors.product_flow_measurement`, `sensors.actuator_position_tracking`, `sensors.process_variable_measurement`, `sensors.state_variable_measurement`, `sensors.material_quality_measurement`
- **operational_planning:** `operational_planning.keep_variables_within_limits`, `operational_planning.replanning`
- **execution:** `execution.replan_or_internal_flex_call`, `execution.generate_accurate_control_commands`, `execution.send_commands_to_control_system`, `execution.send_commands_at_appropriate_times`
- **human_machine_interface:** `human_machine_interface.user_control_commands`, `human_machine_interface.save_information`
- **data_storage:** `data_storage.planning_model_data`
- **control:** `control.send_signals_to_actuators`
- **actuators:** `actuators.execute_control_signals`, `actuators.use_case_suitability`

### Teilweise erfüllt (11)

- **sensors:** `sensors.material_storage_fill_level`
- **operational_planning:** `operational_planning.create_operating_plan`, `operational_planning.multi_objective_weighting`
- **forecast:** `forecast.upstream_material_flow`
- **analytics:** `analytics.production_plan_actual`, `analytics.production_volume`
- **human_machine_interface:** `human_machine_interface.display_measurements`
- **communication:** `communication.internal_component_exchange`
- **data_storage:** `data_storage.support_engineering_and_evaluation`, `data_storage.control_program_data`, `data_storage.strategy_evaluation_data`

### Nicht erfüllt (41)

- **operational_planning:** `operational_planning.ensure_production_targets`, `operational_planning.optimize_target_quantity`, `operational_planning.suitable_planning_logic`
- **planning_model:** `planning_model.production_rate_relationship`, `planning_model.discrete_operational_states`, `planning_model.state_sequences`, `planning_model.transition_conditions`, `planning_model.state_durations`, `planning_model.storage_state`, `planning_model.logistic_dependencies`, `planning_model.production_volume`, `planning_model.operational_boundaries`, `planning_model.relevant_variable_costs`, `planning_model.logistics_costs`, `planning_model.energy_carrier_costs`
- **forecast:** `forecast.energy_and_market_prices`, `forecast.downstream_production_volume`, `forecast.incoming_material_quality`
- **analytics:** `analytics.plan_actual_execution_accuracy`, `analytics.real_time`, `analytics.energy_plan_actual`, `analytics.quality_plan_actual`, `analytics.deviation_detection`, `analytics.operator_notification`, `analytics.quantify_benefits_and_drawbacks`, `analytics.financial_benefit`, `analytics.energy_cost`, `analytics.other_cost_factors`
- **human_machine_interface:** `human_machine_interface.flexibility_user_input`, `human_machine_interface.configure_planning`, `human_machine_interface.adjust_operational_goals`, `human_machine_interface.adjust_model_parameters`, `human_machine_interface.trigger_planning`, `human_machine_interface.display_external_information`, `human_machine_interface.display_operating_plan`, `human_machine_interface.display_forecasts`, `human_machine_interface.display_kpis`, `human_machine_interface.display_benefits_and_drawbacks`
- **data_storage:** `data_storage.operational_planning_data`
- **control:** `control.higher_level_sensor_access`, `control.predict_energy_from_state_and_setpoints`

### Nicht zutreffend (48)

- **sensors:** `sensors.process_inherent_storage_state`, `sensors.energy_storage_state_of_charge`, `sensors.storage_energy_flows`, `sensors.energy_generation_measurement`, `sensors.grid_state_measurement`, `sensors.other_physical_quantity_measurement`, `sensors.ambient_condition_measurement`
- **operational_planning:** `operational_planning.respect_market_mechanisms`, `operational_planning.ensure_energy_targets`, `operational_planning.alternative_plans`
- **planning_model:** `planning_model.process_quality_relationship`, `planning_model.energy_generation_relationship`, `planning_model.external_factors`, `planning_model.thermal_dynamics`, `planning_model.greenhouse_gas_emissions`, `planning_model.capital_costs`, `planning_model.flexibility_revenue`, `planning_model.capacity_charges`, `planning_model.salary_costs`, `planning_model.emission_costs`, `planning_model.production_media_costs`, `planning_model.material_costs`, `planning_model.maintenance_costs`
- **execution:** `execution.distribute_reactive_flex_calls`, `execution.automate_control_command_generation`
- **forecast:** `forecast.market_participation_load`, `forecast.self_generation_load`, `forecast.peak_load_shaving_load`, `forecast.external_actor_load`, `forecast.variable_renewable_generation`, `forecast.ambient_and_weather_conditions`
- **simulation:** `simulation.predeployment_feasibility`, `simulation.development_testing`, `simulation.process_understanding`
- **data_and_information_management:** `data_and_information_management.managed_data_exchange`, `data_and_information_management.semantic_interoperability`, `data_and_information_management.correct_distribution`, `data_and_information_management.component_access`
- **analytics:** `analytics.generation_plan_actual`, `analytics.ecological_benefit`, `analytics.compare_alternative_plans`
- **human_machine_interface:** `human_machine_interface.display_flexibility`
- **communication:** `communication.external_actor_exchange`, `communication.market_bids`, `communication.communicate_load_and_flexibility_forecasts`, `communication.receive_grid_operator_calls`, `communication.receive_aggregator_calls`
- **control:** `control.receive_automatic_commands`

### Unklar (0)


## Statusabweichungen gegenüber Gold

### 1. `analytics.other_cost_factors` (analytics)

- **Gold:** `not_applicable` — Fuer das beschriebene System nicht zutreffend.
- **Beobachtet:** `not_fulfilled` — Die betroffenen Logistikkosten für die Behälterentleerung werden im Kontext des flexiblen Betriebs nicht ausgewertet oder quantifiziert.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Die Logistikkosten der Behälterleerung werden für den flexiblen Betrieb derzeit nicht quantifiziert oder ausgewertet.

### 2. `analytics.production_plan_actual` (analytics)

- **Gold:** `not_fulfilled` — Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.
- **Beobachtet:** `partially_fulfilled` — Ein Abgleich der verarbeiteten Schlammmenge findet zwar informell durch das Personal statt, es gibt jedoch keine systematische oder automatisierte Abweichungsanalyse.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Nur informell: Die Bediener stellen fest, dass der aktuelle Plan häufig von der geplanten Dünnschlamm-Verarbeitungsmenge abweicht.

### 3. `analytics.production_volume` (analytics)

- **Gold:** `not_fulfilled` — Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.
- **Beobachtet:** `partially_fulfilled` — Die benötigten Durchflussdaten werden in festen Ein-Minuten-Intervallen erfasst und im PLS definiert. Eine spezifische Auswertung oder Quantifizierung der Produktionsmenge zur Absicherung der Produktivität im flexiblen Betrieb findet jedoch noch nicht statt.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Der Dünnschlammdurchsatz wird gemessen und im Minutentakt protokolliert. Einen bereits laufenden energie-flexiblen Betrieb, dessen Produktionsmenge gesondert ausgewertet wird, gibt es noch nicht.

### 4. `analytics.real_time` (analytics)

- **Gold:** `not_applicable` — Fuer das beschriebene System nicht zutreffend.
- **Beobachtet:** `not_fulfilled` — Da derzeit keine automatisierte Auswertung stattfindet, erfolgt diese auch nicht in Echtzeit. Zudem ist diese Anforderung für den gewählten rein manuellen Low-Precision-Demo-Case nicht anwendbar.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Eine automatisierte Abweichungserkennung gibt es nicht.

### 5. `communication.internal_component_exchange` (communication)

- **Gold:** `not_fulfilled` — Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.
- **Beobachtet:** `partially_fulfilled` — Die betriebliche Kommunikation zwischen PLS und lokaler Dekantersteuerung ist funktional (ohne formale Verfügbarkeitsgarantien). Ein durchgängiger systemübergreidender Datenaustausch fehlt jedoch, da die separate Datenbank für die manuellen Füllstandsmessungen des Dünnschlammbeckens nicht integriert ist.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Die separate Datenbank mit den manuellen Beckenmessungen ist jedoch nicht mit dem Prozessleitsystem oder der HMI integriert; ein durchgängiger systemübergreifender Datenaustausch ist daher nicht vorhanden. | betriebliche Kommunikation zwischen PLS und lokaler Steuerung funktioniert; eine ausdrücklich geprüfte Fehlerfreiheit oder Verfügbarkeitsgarantie habe ich nicht angegeben

### 6. `control.predict_energy_from_state_and_setpoints` (control)

- **Gold:** `fulfilled` — Aus der Anlagenbeschreibung als erfuellt zu bewerten.
- **Beobachtet:** `not_fulfilled` — Eine Verbrauchs-Prädiktion anhand der Steuerungssollwerte kann im System nicht abgebildet werden. Da das Steuerungsprogramm gesperrt und intern nicht einsehbar ist, kann ein interner Zusammenhang nicht verifiziert werden; außerhalb der Blackbox wurde kein quantitativer Zusammenhang zwischen dem Durchsatzsollwert und der elektrischen Leistung beschrieben.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Weil das Lieferantenprogramm gesperrt und intern nicht einsehbar ist, können wir nicht feststellen, ob darin ein quantitativer Zusammenhang hinterlegt ist. Bekannt ist nur, dass ein solcher Zusammenhang außerhalb der Blackbox nicht beschrieben wurde.

### 7. `data_storage.control_program_data` (data_storage)

- **Gold:** `fulfilled` — Aus der Anlagenbeschreibung als erfuellt zu bewerten.
- **Beobachtet:** `partially_fulfilled` — Relevante Prozesswerte, physikalische Sollwerte und Aktorzustände werden im PLS aufgezeichnet. Störungsereignisse, logische Schaltbedingungen des Herstellers sowie manuelle Benutzereingriffe und Befehle werden hingegen nicht archiviert. Das SPS-Steuerungsprogramm ist lieferantenseitig gesperrt.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** „Prozessmesswerte, Sollwerte und Aktorzustände werden protokolliert. Das lokale Steuerungsprogramm stammt jedoch vom Lieferanten, ist gesperrt [...] separate Archivierung von Störungsereignissen, Schaltbedingungen oder Benutzerbefehlen ist nicht vorhanden.“

### 8. `data_storage.strategy_evaluation_data` (data_storage)

- **Gold:** `not_fulfilled` — Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.
- **Beobachtet:** `partially_fulfilled` — Die zur Absicherung des Prozesses notwendigen technischen Daten (Durchsätze, Stromverbrauch, Materialqualitäten) werden dauerhaft im Minutentakt erfasst. Für eine valide wirtschaftliche Evaluierung der energie-flexiblen Betriebsweise fehlen jedoch die systematischen Aufzeichnungen der herangezogenen Intraday-Preise, der realen Energiekosten sowie der Logistikkosten für die Behälterentleerungen.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** „Dauerhaft protokolliert werden Stromverbrauch, Dünnschlammdurchsatz, Trockenschlammaustrag sowie Dünnschlamm-Feststoffgehalt und -qualität. Intraday-Preise, Energiekosten, Logistikkosten und Emissionen werden dafür nicht gespeichert.“

### 9. `data_storage.support_engineering_and_evaluation` (data_storage)

- **Gold:** `not_fulfilled` — Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.
- **Beobachtet:** `partially_fulfilled` — Technische Kernparameter wie Leistungsaufnahme, Durchflüsse und Qualitätsgrößen werden im festen Ein-Minuten-Intervall im PLS aufgezeichnet und stehen für das technische Engineering bereit. Zur ganzheitlichen, systemgestützten Evaluierung und prozessualen Begleitung flexibler Betriebsstrategien fehlen jedoch wesentliche Steuerungs-, Planungs- und Finanzaufzeichnungen im System.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Vorhandene Aufzeichnung verfahrenstechnischer Werte im PLS bei gleichzeitigem Fehlen von Aufzeichnungen zu Preisen, Steuerungsevents (Störungen, Befehle) und Logistikkosten.

### 10. `forecast.downstream_production_volume` (forecast)

- **Gold:** `not_applicable` — Fuer das beschriebene System nicht zutreffend.
- **Beobachtet:** `not_fulfilled` — Es gibt keine Prognosen über den Trockenschlammaustrag oder die Containerkapazitäten zur planerischen Berücksichtigung der festen Leerungszeiten.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Nutzeraussage ("Es werden keine aufgezeichneten oder quantifizierten Prognosen erzeugt")

### 11. `forecast.upstream_material_flow` (forecast)

- **Gold:** `not_fulfilled` — Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.
- **Beobachtet:** `partially_fulfilled` — Es existiert zwar keine quantitative, formale Prognose des Dünnschlamm-Zulaufs, dieser wird jedoch von den Bedienern grob aus Erfahrung abgeschätzt.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Nutzeraussage ("Aktuell schätzen die Bediener den erwarteten Zufluss in das Dünnschlammbecken nur grob aus Erfahrung")

### 12. `human_machine_interface.display_measurements` (human_machine_interface)

- **Gold:** `fulfilled` — Aus der Anlagenbeschreibung als erfuellt zu bewerten.
- **Beobachtet:** `partially_fulfilled` — Wichtige Messwerte wie Wirkleistung und Durchsatz sind sichtbar. Es fehlen jedoch die für den flexiblen Betrieb kritischen Füllstände des Dünnschlammbeckens und der Trockenschlammbehälter.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Die HMI zeigt Stromleistung und Durchsatz an. Den manuell gemessenen Pegel des Dünnschlammbeckens und den nicht gemessenen Füllstand der Trockenschlammbehälter zeigt sie nicht an.

### 13. `human_machine_interface.save_information` (human_machine_interface)

- **Gold:** `partially_fulfilled` — Aus der Anlagenbeschreibung als teilweise erfuellt zu bewerten.
- **Beobachtet:** `fulfilled` — Historische Prozessdaten können exportiert und gespeichert werden.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Historische Messwerte und Sollwerte können gespeichert und exportiert werden.

### 14. `operational_planning.alternative_plans` (operational_planning)

- **Gold:** `not_fulfilled` — Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.
- **Beobachtet:** `not_applicable` — Für den geplanten Demobetrieb besteht kein Bedarf an alternativen Plänen; ein einziger optimal berechneter Plan ist als Betreiberannahme ausreichend.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Für die Demo reicht ein einziger optimal berechneter Plan aus. Das ist eine Betreiberannahme, weil hierzu keine ausdrückliche Vorgabe festgelegt ist.

### 15. `operational_planning.create_operating_plan` (operational_planning)

- **Gold:** `not_fulfilled` — Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.
- **Beobachtet:** `partially_fulfilled` — Die Bediener schätzen zwar auf Basis ihrer Erfahrung ab, wann die Anlage läuft, legen jedoch keine konkreten Sollwerte, Fahrplanzeiten oder Betriebszustände im Voraus formal fest.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Bediener erstellen derzeit nur informelle Betriebspläne aus ihrer Erfahrung und schätzen dabei ab, wann und wie lange der Dekanter laufen muss | Konkrete Durchsatzsollwerte oder Betriebszustände werden dabei nicht formal im Voraus festgelegt.

### 16. `operational_planning.ensure_energy_targets` (operational_planning)

- **Gold:** `not_fulfilled` — Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.
- **Beobachtet:** `not_applicable` — Es existieren im betrachteten System keine Energieverbrauchs- oder Lastbegrenzungsziele für die Planung.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Nein, es gibt kein maximales Verbrauchslimit oder anderes Energieverbrauchsziel.

### 17. `operational_planning.ensure_production_targets` (operational_planning)

- **Gold:** `partially_fulfilled` — Aus der Anlagenbeschreibung als teilweise erfuellt zu bewerten.
- **Beobachtet:** `not_fulfilled` — Die derzeitige informelle Planung stellt die Erreichung der Produktionsziele (Dünnschlamm-Verarbeitungsmenge) nicht zuverlässig sicher.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Nein. Der aktuelle Betriebsplan weicht häufig von der geplanten Dünnschlamm-Verarbeitungsmenge ab.

### 18. `operational_planning.keep_variables_within_limits` (operational_planning)

- **Gold:** `partially_fulfilled` — Aus der Anlagenbeschreibung als teilweise erfuellt zu bewerten.
- **Beobachtet:** `fulfilled` — Das Einhalten der Puffergrenzen (Dünnschlammbecken und Trockenschlammbehälter) wird durch regelmäßige Sichtkontrollen und manuelle Plananpassungen durch die Bediener zuverlässig gesichert.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Die Bediener kontrollieren die Puffer regelmäßig und passen den Plan bei Abweichungen aus ihrer Erfahrung an. Ein ungeplantes Voll- oder Leerlaufen kommt nicht vor.

### 19. `operational_planning.multi_objective_weighting` (operational_planning)

- **Gold:** `not_applicable` — Fuer das beschriebene System nicht zutreffend.
- **Beobachtet:** `partially_fulfilled` — Bediener wägen mehrere konkurrierende Ziele (Stromkosten, Logistikkosten, Verarbeitungsmenge, Puffergrenzen) manuell und informell ab, es existiert jedoch kein formalisiertes System oder Gewichtungsverfahren dafür.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Relevant sind die Stromkosten des Dekanters und die Logistikkosten für die Behälterleerung; zugleich müssen die erforderliche Verarbeitungsmenge und die Puffergrenzen eingehalten werden.

### 20. `operational_planning.replanning` (operational_planning)

- **Gold:** `partially_fulfilled` — Aus der Anlagenbeschreibung als teilweise erfuellt zu bewerten.
- **Beobachtet:** `fulfilled` — Die Bediener können den Plan bei Abweichungen flexibel und manuell auf Basis ihrer Erfahrung anpassen.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Die Bediener kontrollieren die Puffer regelmäßig und passen den Plan bei Abweichungen aus ihrer Erfahrung an.

### 21. `planning_model.external_factors` (planning_model)

- **Gold:** `not_fulfilled` — Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.
- **Beobachtet:** `not_applicable` — Umgebungsfaktoren wie die Temperatur haben keinen signifikanten Einfluss auf den Prozess und müssen nicht modelliert werden.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Umgebungsfaktoren wie die Temperatur haben keinen signifikanten Einfluss auf den Prozess und müssen nicht modelliert werden.

### 22. `planning_model.flexibility_revenue` (planning_model)

- **Gold:** `not_fulfilled` — Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.
- **Beobachtet:** `not_applicable` — Erlöse aus Netzdienstleistungen sind für den gewählten reinen Demo-Case nicht vorgesehen.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Erlöse aus Netzdienstleistungen sind für den gewählten reinen Demo-Case nicht vorgesehen.

### 23. `planning_model.maintenance_costs` (planning_model)

- **Gold:** `not_fulfilled` — Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.
- **Beobachtet:** `not_applicable` — Zusätzliche instandhaltungsrelevante Kosten durch vermehrtes An- und Abfahren werden für den Demo-Case nicht modelliert.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Zusätzliche instandhaltungsrelevante Kosten durch vermehrtes An- und Abfahren werden für den Demo-Case nicht modelliert.

### 24. `planning_model.material_costs` (planning_model)

- **Gold:** `not_fulfilled` — Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.
- **Beobachtet:** `not_applicable` — Rohstoff- oder Materialkosten sind für die reine Schlammentwässerung im operativen Planungshorizont nicht variabel.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Rohstoff- oder Materialkosten sind für die reine Schlammentwässerung im operativen Planungshorizont nicht variabel.

### 25. `sensors.incoming_material_flow_measurement` (sensors)

- **Gold:** `not_fulfilled` — Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.
- **Beobachtet:** `fulfilled` — Der Zufluss an Dünnschlamm aus dem vorgeschalteten Becken wird messtechnisch erfasst.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Ja, sowohl der Dünnschlammdurchsatz... gemessen.

### 26. `sensors.process_variable_measurement` (sensors)

- **Gold:** `partially_fulfilled` — Aus der Anlagenbeschreibung als teilweise erfuellt zu bewerten.
- **Beobachtet:** `fulfilled` — Kritische Prozessgrößen wie Durchsatz und Qualität des Dünnschlamms werden messtechnisch überwacht.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Ja. Dünnschlamm-Feststoffgehalt und -qualität... nachverfolgt.

### 27. `sensors.state_variable_measurement` (sensors)

- **Gold:** `partially_fulfilled` — Aus der Anlagenbeschreibung als teilweise erfuellt zu bewerten.
- **Beobachtet:** `fulfilled` — Wichtige Systemzustände werden erfasst.
- **Gold-Evidenz:** Keine Evidenzzitate hinterlegt.
- **Beobachtete Evidenz:** Ja. Dünnschlamm-Feststoffgehalt und -qualität sowie die Aktorzustände...
