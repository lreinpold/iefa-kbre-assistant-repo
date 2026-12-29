# Beobachtete Requirement-Ergebnisse

- Session: `decanter_live_20260818_001`
- Fall: `decanter_raw`
- Extraktion: `llm_post_hoc` mit `gemini-3.5-flash`

## Statusverteilung

| Status | Anzahl |
| --- | ---: |
| Erfüllt | 18 |
| Teilweise erfüllt | 13 |
| Nicht erfüllt | 40 |
| Nicht zutreffend | 49 |
| Unklar | 0 |

## Benefit Strategy

- Gewählte Strategie: `benefit_strategy.intraday_trading`
- Fallmodus: `demo`
- Tragfähigkeit: `viable`
- Begründung: Der Nutzer plant einen Demo-Fall zur Senkung der Energiekosten, bei dem der Dekanter bevorzugt in Zeiten niedriger Intraday-Strompreise läuft. Der manuelle Ablauf durch Bediener ist explizit akzeptiert. Da keine externen Verpflichtungen oder Netzdienstleistungen erbracht werden, ist das gewählte Vorgehen für den risikofreien Erkenntnisgewinn voll viabel.

## Requirements nach Stage und Status

### `sensors`

#### Erfüllt (7)

- `sensors.energy_consumption_measurement` — Der elektrische Energiebedarf des Dekanters wird kontinuierlich gemessen und in hoher zeitlicher Auflösung im PLS protokolliert.
- `sensors.incoming_material_flow_measurement` — Der Zufluss an Rohschlamm direkt in das Betriebsmittel (Dekanter) wird messtechnisch erfasst.
- `sensors.product_flow_measurement` — Der Produktaustritt (Trockenschlammaustrag) aus dem Dekanter wird messtechnisch erfasst.
- `sensors.actuator_position_tracking` — Aktuatorzustände und Stellungsrückmeldungen werden im einminütigen Takt im Prozessleitsystem aufgezeichnet.
- `sensors.process_variable_measurement` — Kritische Prozessgrößen (wie Drehzahlen, Drücke und Temperaturen) werden erfasst und aufgezeichnet.
- `sensors.state_variable_measurement` — Relevante interne Zustandsparameter für den Betrieb des Dekanters werden gemessen und im PLS protokolliert (die Speicherfüllstände werden hierbei exklusiv über die spezifischen Speicher-Requirements abgedeckt).
- `sensors.material_quality_measurement` — Die für den Stromverbrauch des Dekanters relevanten Eigenschaften des Dünnschlamms (Feststoffgehalt und Qualität) werden messtechnisch erfasst.

#### Teilweise erfüllt (2)

- `sensors.material_storage_fill_level` — Der Füllstand des Dünnschlammbeckens wird nur dreimal täglich manuell aufgezeichnet, während für die Trockenschlammbehälter überhaupt keine messtechnische Erfassung existiert.
- `sensors.waste_flow_measurement` — Für die Pufferung des Trockenschlamms (Abfallprodukt) gelten verfahrenstechnische Einschränkungen (Entleerungszeiten). Der Zulauf (Trockenschlammaustrag des Dekanters) wird gemessen, der Ablauf (Entleerungsmenge aus den Behältern) wird jedoch nicht messtechnisch erfasst.

#### Nicht zutreffend (7)

- `sensors.process_inherent_storage_state` — Es werden keine prozessintegrierten Speicher für den flexiblen Betrieb genutzt.
- `sensors.energy_storage_state_of_charge` — Am Standort sind keine elektrischen oder thermischen Energiespeicher vorhanden.
- `sensors.storage_energy_flows` — Da keine Energiespeicher am Standort vorhanden sind, ist die Messung von Energieströmen zur Zustandsschätzung nicht anwendbar.
- `sensors.energy_generation_measurement` — Es ist keine relevante On-Site-Energieerzeugung vorhanden.
- `sensors.grid_state_measurement` — Es werden keine Netzdienstleistungen erbracht; der physikalische Netzzustand ist für den geplanten manuellen Intraday-Demo-Fall nicht relevant.
- `sensors.other_physical_quantity_measurement` — Es gibt keine weiteren prozess- oder energierelevanten physikalischen Größen, die einen Einfluss auf den Betrieb haben.
- `sensors.ambient_condition_measurement` — Die Umgebungsbedingungen haben laut Nutzer keinen Einfluss auf den Betrieb und die Produktivität und müssen daher nicht erfasst werden.

### `operational_planning`

#### Teilweise erfüllt (4)

- `operational_planning.create_operating_plan` — Es wird zwar ein informeller Einsatzplan im Voraus erstellt, dieser definiert jedoch keine konkreten Betriebspunkte, Sollwerte oder exakten Zeiten.
- `operational_planning.suitable_planning_logic` — Es gibt keine formalisierte oder systemgestützte Planungslogik. Es wird lediglich die informelle, erfahrungsbasierte Logik des Personals genutzt.
- `operational_planning.multi_objective_weighting` — Es werden zwar mehrere Ziele (Stromkosten, Logistikkosten, Start-Stopp-Vermeidung) berücksichtigt, eine formale Gewichtung oder mathematische Abwägung findet jedoch nicht statt.
- `operational_planning.replanning` — Eine Anpassung des Plans bei Abweichungen ist möglich, findet aber rein reaktiv, manuell und auf Basis von Erfahrungswerten statt.

#### Nicht erfüllt (4)

- `operational_planning.respect_market_mechanisms` — Marktmechanismen des angestrebten Intraday-Marktes (wie 15-Minuten-Intervalle oder Handelsgrenzen) werden in der aktuellen Planung nicht berücksichtigt.
- `operational_planning.ensure_production_targets` — Der aktuelle Planungsprozess sichert das Erreichen der Produktionsziele nicht verlässlich im Voraus ab.
- `operational_planning.keep_variables_within_limits` — Die Einhaltung der Füllstände von Dünnschlammbecken und Trockenschlammbehältern wird nicht im Voraus über den Planungshorizont sichergestellt, sondern im laufenden Betrieb kontrolliert.
- `operational_planning.optimize_target_quantity` — Es werden keinerlei Algorithmen oder mathematische Hilfsmittel zur Kostenminimierung oder Zieloptimierung eingesetzt.

#### Nicht zutreffend (2)

- `operational_planning.ensure_energy_targets` — Es existieren für den Dekanter bzw. Standort keine spezifischen einzuhaltenden Energieziele wie Lastobergrenzen oder Verbrauchsreduktionsvorgaben.
- `operational_planning.alternative_plans` — Die Erstellung alternativer Betriebspläne ist für das vorgesehene Betriebskonzept explizit nicht gewünscht und wird nicht benötigt.

### `planning_model`

#### Nicht erfüllt (11)

- `planning_model.production_rate_relationship` — Da kein mathematisches Modell existiert, wird auch die Beziehung zwischen der Produktionsrate (Austrag an Trockenschlamm) und der elektrischen Leistungsaufnahme des Dekanters nicht modelliert.
- `planning_model.discrete_operational_states` — Die diskreten Zustände des Dekanters werden mangels Planungsmodell nicht abgebildet.
- `planning_model.state_sequences` — Die zulässige Zustandsfolge wird planerisch nicht softwareseitig berücksichtigt, obwohl eine klare Sequenz existiert.
- `planning_model.transition_conditions` — Die 15-minütige Anlaufphase als Übergangsbedingung wird planerisch nicht mathematisch abgebildet.
- `planning_model.storage_state` — Die Füllstände der vorhandenen Speicher (Dünnschlammbecken, Trockenschlammbehälter) werden in keinem Planungsmodell abgebildet.
- `planning_model.logistic_dependencies` — Die logistischen Zu- und Abflussbeziehungen zwischen den Speichern und dem Dekanter werden mangels Modell nicht rechnerisch abgebildet.
- `planning_model.production_volume` — Die Schlammdurchsatzmengen (Produktionsvolumen des Trockenschlamms) werden über den Planungshorizont hinweg nicht modellbasiert abgebildet.
- `planning_model.operational_boundaries` — Füllstandsgrenzen und Betriebspunkte werden nicht modellseitig überwacht oder abgebildet.
- `planning_model.relevant_variable_costs` — Relevante variable Kosten (Stromkosten über Intraday-Preise und Logistikkosten für den Schlammabtransport) werden mangels Modell nicht im Voraus berechnet oder optimiert.
- `planning_model.logistics_costs` — Die für den Abtransport des Trockenschlamms anfallenden Logistikkosten sind eine relevante Zielgröße, werden aber nicht in einem Modell abgebildet.
- `planning_model.energy_carrier_costs` — Die variablen Stromkosten (Intraday-Tarif) sind die primäre Optimierungsgröße, werden jedoch derzeit nicht in einem Planungsmodell abgebildet.

#### Nicht zutreffend (14)

- `planning_model.process_quality_relationship` — Für den Dekanter existieren keine qualitativen Anforderungen an das Trenn- oder Entwässerungsergebnis, die im Betrieb variabel optimiert oder modelliert werden müssten.
- `planning_model.energy_generation_relationship` — Die Ressource ist ein elektrischer Verbraucher und erzeugt selbst keine Energie.
- `planning_model.external_factors` — Externe Faktoren wie die Umgebungstemperatur haben keinen Einfluss auf die Ressource; die Schlammeigenschaften (Qualität) werden messtechnisch erfasst, ihr quantitativer Einfluss ist jedoch nicht modellierbar.
- `planning_model.state_durations` — Es gibt keine festen minimalen oder maximalen Haltezeiten für die Betriebszustände, die ein Modell berücksichtigen müsste.
- `planning_model.thermal_dynamics` — Das System weist keine temperaturabhängige Nutzenfunktion auf, eine thermische Modellierung ist irrelevant.
- `planning_model.greenhouse_gas_emissions` — Die Reduktion von Treibhausgasen ist kein explizites Ziel des Use Cases.
- `planning_model.capital_costs` — Investitions- und Lebensdauerkosten sind für die rein operative, manuelle Einsatzplanung des Demo-Falls nicht relevant.
- `planning_model.flexibility_revenue` — Es werden keine Netzdienstleistungen oder direkten Flexibilitätsvermarktungen durchgeführt, die Erlöse generieren.
- `planning_model.capacity_charges` — Leistungspreise und Peak-Load-Management spielen für den Use Case keine Rolle.
- `planning_model.salary_costs` — Personalkosten ändern sich durch den flexiblen Betrieb nicht und werden planerisch nicht berücksichtigt.
- `planning_model.emission_costs` — CO₂-Emissionskosten sind für die Betriebsplanung des Dekanters nicht relevant.
- `planning_model.production_media_costs` — Hilfsmedien (wie Polymer oder Druckluft) spielen für die Flexibilitätsplanung kostenmäßig keine Rolle.
- `planning_model.material_costs` — Rohstoffkosten (Dünnschlammzulauf) sind nicht variabel bzw. hängen nicht vom flexiblen Betrieb ab.
- `planning_model.maintenance_costs` — Instandhaltungskosten verändern sich durch den flexiblen Betrieb nicht relevant und sind keine Zielgröße des Modells.

### `execution`

#### Erfüllt (4)

- `execution.replan_or_internal_flex_call` — Bei relevanten Abweichungen führen die Bediener ein manuelles Replanning auf Basis ihrer Erfahrung durch. Dies ist für den gewählten manuellen Demo-Betrieb ausreichend und zulässig.
- `execution.generate_accurate_control_commands` — Die Steuerbefehle zur Umsetzung des Fahrplans werden durch das Bedienpersonal manuell generiert und direkt am System eingegeben.
- `execution.send_commands_to_control_system` — Die Steuerbefehle werden manuell durch das Personal direkt in das Steuerungssystem eingegeben und somit dorthin übertragen.
- `execution.send_commands_at_appropriate_times` — Die zeitgerechte Übertragung und Umsetzung der Befehle wird durch die manuelle Steuerung der Bediener auf Basis ihrer Erfahrung sichergestellt.

#### Nicht zutreffend (2)

- `execution.distribute_reactive_flex_calls` — Es liegt ein proaktiver Ansatz (Fahrplanbetrieb/Lastverschiebung zur Stromeinsparung) und kein reaktiver Ansatz vor.
- `execution.automate_control_command_generation` — Da vereinbarungsgemäß ein rein manueller Betrieb für den Demo-Fall vorgesehen ist, entfällt die Anforderung zur Automatisierung der Steuerbefehlsgenerierung.

### `forecast`

#### Teilweise erfüllt (1)

- `forecast.upstream_material_flow` — Der zu erwartende Zulauf in das Dünnschlammbecken wird von den Bedienern grob abgeschätzt. Diese Prognose erfolgt jedoch rein mental auf Basis persönlicher Erfahrung und wird weder quantifiziert noch aufgezeichnet.

#### Nicht erfüllt (3)

- `forecast.energy_and_market_prices` — Für die Erstellung des Demo-Fahrplans werden variable Intraday-Preise als Referenzsignal benötigt. Es ist jedoch derzeit kein Prognose- oder Datenbereitstellungssystem für diese Marktpreise im Einsatz.
- `forecast.downstream_production_volume` — Um die Absicherung der nachgelagerten Trockenschlammbehälter vor den festen Leerungszeiten planerisch zu gewährleisten, fehlt eine vorausschauende Prognose der Behälterfüllstände (bzw. des akkumulierten Schlamm-Produktionsvolumens) zu den Terminen um 08:00, 12:00 und ca. 18:00 Uhr.
- `forecast.incoming_material_quality` — Obwohl der Feststoffgehalt im Dünnschlamm gemessen wird und dieser die elektrische Leistungsaufnahme des Dekanters beeinflusst, existiert keine vorausschauende Prognose oder Abschätzung dieser physikalischen Materialqualität für anstehende Planungszeiträume.

#### Nicht zutreffend (6)

- `forecast.market_participation_load` — Es findet keine aktive Teilnahme an Energie- oder Systemdienstleistungsmärkten statt (reiner risikofreier Demo-Fall).
- `forecast.self_generation_load` — Es liegt kein Anwendungsfall zur Maximierung von Eigenstromnutzung vor, da für den Dekanter keine Eigenerzeugung relevant ist.
- `forecast.peak_load_shaving_load` — Die Reduzierung oder Begrenzung der Spitzenlast ist kein Ziel des Anwendungsfalls.
- `forecast.external_actor_load` — Es besteht keine Kooperation mit externen Akteuren (wie Netzbetreibern), die Lastprognosen des Dekanters anfordern.
- `forecast.variable_renewable_generation` — Da keine relevante Eigenerzeugung am Standort für diesen Anwendungsfall genutzt wird, ist keine Erzeugungsprognose erforderlich.
- `forecast.ambient_and_weather_conditions` — Das System ist nicht temperatur- oder wetterabhängig.

### `simulation`

#### Nicht zutreffend (3)

- `simulation.predeployment_feasibility` — Eine modellgestützte Vorab-Bewertung der Betriebspläne mittels Simulation ist für den einfachen manuellen Betrieb des Dekanters nicht erforderlich.
- `simulation.development_testing` — Da ein rein manueller Demo-Betrieb stattfindet und keine komplexen automatisierten Steuerungs- oder optimierten Planungskomponenten entwickelt werden, entfällt der Bedarf an simulationsbasierten Tests während der Entwicklung.
- `simulation.process_understanding` — Das grundlegende Prozessverhalten des Dekanters und die Auslastung der Puffer are für den vorgesehenen Betrieb ausreichend bekannt; eine Simulation zur tieferen Untersuchung von Verlustquellen ist nicht erforderlich.

### `data_and_information_management`

#### Nicht zutreffend (4)

- `data_and_information_management.managed_data_exchange` — Ein automatisierte Daten- und Informationsmanagementsystem zur Koordinierung und Weiterleitung von Daten ist für das vereinbarte Konzept nicht erforderlich, da die flexibilitätsbezogene Datenübertragung manuell erfolgt.
- `data_and_information_management.semantic_interoperability` — Da für die Flexibilitätsanwendung keine automatisierten informationstechnischen Schnittstellen oder direkt gekoppelten IT-Komponenten eingesetzt werden, ist eine semantische Standardisierung auf Systemebene für diesen Use Case nicht relevant.
- `data_and_information_management.correct_distribution` — Die zeitgerechte und korrekte Verteilung flexibilitätsrelevanter Informationen liegt in der operativen Verantwortung des Bedienpersonals und wird nicht durch IT-Komponenten automatisiert gesteuert.
- `data_and_information_management.component_access` — Da kein automatisiertes Datenmanagementsystem für die Energieflexibilität implementiert oder geplant ist, entfällt die Anforderung eines systemweiten, automatisierten Datenzugriffs über ein solches System.

### `analytics`

#### Nicht erfüllt (12)

- `analytics.plan_actual_execution_accuracy` — Es werden im aktuellen Zustand keine Soll-Ist-Vergleiche durchgeführt.
- `analytics.real_time` — Da überhaupt keine Soll-Ist-Analysen stattfinden, erfolgt auch keine Echtzeit-Analyse. Zudem liegt kein Hochpräzisions-Use-Case vor (rein manuelles Demo-Konzept).
- `analytics.energy_plan_actual` — Ein Abgleich des geplanten mit dem gemessenen Energieverbrauch zur Genauigkeitsbewertung findet nicht statt.
- `analytics.production_plan_actual` — Obwohl Schlammdurchsatz und Trockenschlammaustrag im Normalbetrieb gemessen werden, erfolgt kein planerischer Soll-Ist-Abgleich für den flexiblen Betrieb.
- `analytics.quality_plan_actual` — Ein Vergleich von geplanten und gemessenen Prozessqualitätsindikatoren wird nicht durchgeführt (und ist mangels variabler Qualitätsanforderungen auch nicht geplant).
- `analytics.deviation_detection` — Es erfolgt keine automatische Erkennung von Abweichungen zwischen Plänen und Messwerten im Betrieb.
- `analytics.operator_notification` — Da keine Abweichungen erfasst werden, existiert auch kein Benachrichtigungsmechanismus für Bediener.
- `analytics.quantify_benefits_and_drawbacks` — Da der Demo-Betrieb noch nicht aktiv ist, erfolgt keine systematische Quantifizierung von Vor- und Nachteilen des flexiblen Betriebs.
- `analytics.financial_benefit` — Der finanzielle Nutzen des flexiblen Betriebs im Vergleich zum herkömmlichen Betrieb wird derzeit noch nicht quantifiziert.
- `analytics.energy_cost` — Spezifische Energiekosten des flexiblen Betriebs werden nicht erfasst; die Festpreiskosten sind für die Demo nicht relevant (es sollen künftig Intraday-Referenzpreise genutzt werden).
- `analytics.production_volume` — Das erreichte Produktionsvolumen wird für den flexiblen Betrieb noch nicht ausgewertet.
- `analytics.other_cost_factors` — Logistikkosten sind zwar relevant und dürfen künftig manuell berechnet werden, eine Quantifizierung im Rahmen des flexiblen Betriebs findet aber derzeit noch nicht statt. Andere Faktoren wie Wartungs- oder Personalkosten sind irrelevant.

#### Nicht zutreffend (3)

- `analytics.generation_plan_actual` — Am Standort des Dekanters ist keine eigene Energieerzeugung vorhanden.
- `analytics.ecological_benefit` — Die Relevanzbedingung ist nicht erfüllt, da ökologische Ziele und ein CO₂-Reporting für diesen Anwendungsfall nicht relevant sind.
- `analytics.compare_alternative_plans` — Die Relevanzbedingung ist nicht erfüllt, da keine alternativen Betriebspläne erstellt werden.

### `human_machine_interface`

#### Erfüllt (1)

- `human_machine_interface.user_control_commands` — Die Bediener können die relevanten Betriebszustände und Sollwerte direkt über das PLS-Interface ansteuern.

#### Teilweise erfüllt (2)

- `human_machine_interface.save_information` — Der Export ist auf historische Prozessmesswerte und Sollwerte begrenzt. Es können keine Berichte mit spezifischem Fokus auf die Energieflexibilität gespeichert werden.
- `human_machine_interface.display_measurements` — Elektrische Leistungsaufnahme und Materialdurchsatz des Dekanters sind sichtbar, die Füllstände der für die zeitliche Verschiebung kritischen Materialspeicher fehlen jedoch.

#### Nicht erfüllt (9)

- `human_machine_interface.flexibility_user_input` — Es gibt keine Schnittstelle für Eingaben bzgl. des flexiblen Betriebs, da keine eigene HMI für die Energieflexibilitätsplanung existiert und die PLS-HMI keine Planungsfunktionen aufweist.
- `human_machine_interface.configure_planning` — Eine Konfiguration der Betriebsplanung im Vorfeld (wie Planungshorizonte oder Systemgrenzen) ist über die Schnittstelle mangels Software-Funktionen nicht möglich.
- `human_machine_interface.adjust_operational_goals` — Operative Ziele (z. B. Gewichtung von Strom- vs. Logistikkosten) können nicht über die Benutzeroberfläche angepasst werden.
- `human_machine_interface.adjust_model_parameters` — Es können keine Parameter eines Planungsmodells über die HMI gepflegt oder manipuliert werden.
- `human_machine_interface.trigger_planning` — Das manuelle Starten eines Berechnungslaufs für die Betriebsplanung ist systemseitig nicht vorgesehen.
- `human_machine_interface.display_external_information` — Externe Marktdaten wie die für den Fahrplan benötigten Intraday-Preise werden auf der HMI nicht visualisiert.
- `human_machine_interface.display_operating_plan` — Der aktuell gültige Betriebs- oder Fahrplan wird für die Bediener nicht auf der Benutzeroberfläche angezeigt.
- `human_machine_interface.display_forecasts` — Es werden keine Prognosedaten (wie z. B. der erwartete Dünnschlammzulauf) auf der Benutzeroberfläche dargestellt.
- `human_machine_interface.display_kpis` — Spezifische Kennzahlen zur Energieflexibilität werden dem Personal auf der HMI nicht angezeigt.

#### Nicht zutreffend (2)

- `human_machine_interface.display_flexibility` — Die Anforderung ist nur für reaktive Ansätze relevant. Für den Dekanter ist ein proaktiver Fahrplanbetrieb vorgesehen.
- `human_machine_interface.display_benefits_and_drawbacks` — Eine Live-Visualisierung von Vor- und Nachteilen ist für diesen manuellen Demo-Anwendungsfall nicht relevant, da dem Nutzer eine nachgelagerte, manuelle Auswertung außerhalb der HMI genügt.

### `communication`

#### Erfüllt (1)

- `communication.internal_component_exchange` — Für das für den Demo-Fall vereinbarte, rein manuelle Betriebskonzept ist die manuelle Übermittlung von Daten durch das Personal ausreichend und explizit akzeptiert. Der Datenaustausch ist über diesen Weg gewährleistet.

#### Nicht zutreffend (5)

- `communication.external_actor_exchange` — Der Anwendungsfall ist als rein interner Demo-Fall konzipiert und hängt nicht von automatisierten externen Datenquellen ab.
- `communication.market_bids` — Es findet im Rahmen des risikofreien Demo-Betriebs keine aktive Teilnahme an Energie- oder Regelenergiemärkten statt.
- `communication.communicate_load_and_flexibility_forecasts` — Es sind keine externen Akteure eingebunden, die explizite Lastprognosen oder Flexibilitätspotenziale anfordern.
- `communication.receive_grid_operator_calls` — Es werden keine Netzdienstleistungen erbracht; ein Empfang von Rufen des Netzbetreibers ist nicht vorgesehen.
- `communication.receive_aggregator_calls` — Ein Aggregator oder ähnlicher Dienstleister ist nicht in den Anwendungsfall involviert.

### `data_storage`

#### Erfüllt (1)

- `data_storage.planning_model_data` — Stromverbrauch, Dünnschlammdurchsatz und Rohstoffqualität werden kontinuierlich und hochauflösend im PLS historisiert, was eine ausreichende Datengrundlage für die Erstellung und Validierung eines mathematischen Planungsmodells bietet.

#### Teilweise erfüllt (4)

- `data_storage.support_engineering_and_evaluation` — Das System speichert zwar grundlegende Betriebs- und Produktdaten zur physikalischen Modellbildung des Dekanters, wichtige Daten zur Auswertung der operativen Einsatzplanung und zur finanziellen Nutzenbewertung sind jedoch im System nicht verfügbar.
- `data_storage.operational_planning_data` — Während prozessseitige Parameter wie die Schlammqualität erfasst werden, findet keine Speicherung externer Einflussfaktoren (Intraday-Referenzpreise) oder der internen Zulaufprognosen statt.
- `data_storage.control_program_data` — Prozessmesswerte, Sollwerte und Aktuatorzustände werden lückenlos historisiert. Eine ereignisbasierte, separate Aufzeichnung von Bedienbefehlen, Störungsmeldungen oder diskreten Schaltbedingungen erfolgt jedoch nicht.
- `data_storage.strategy_evaluation_data` — Der Stromverbrauch und das Produktvolumen (Trockenschlammaustrag) sind als Datensätze vorhanden. Es fehlen jedoch Daten zu den Logistikkosten, den tatsächlichen Entleerungsmengen der Trockenschlammbehälter sowie der systematischen Erfassung hypothetischer Stromeinsparungen zur Nutzenbewertung.

### `control`

#### Erfüllt (2)

- `control.send_signals_to_actuators` — Die SPS des Dekanters sendet alle notwendigen Steuersignale automatisch an die unterlagerten Aktoren. Für die Speicher existiert kein Steuerungsprogramm, weshalb die Anforderung für diese nicht anwendbar ist.
- `control.predict_energy_from_state_and_setpoints` — Über den präzise einstellbaren Durchsatzsollwert des geschlossenen Regelkreises lässt sich der Stromverbrauch des Dekanters im Betrieb sehr zuverlässig vorhersagen und steuern. Passive Speicher besitzen kein Steuerungsprogramm und keinen eigenen relevanten Energiebedarf, weshalb das Requirement für sie nicht anwendbar ist.

#### Nicht erfüllt (1)

- `control.higher_level_sensor_access` — Für den Dekanter besteht keine Möglichkeit des automatisierten Datenzugriffs auf Sensorwerte für die Planungsebene, da Schnittstellen wie OPC UA sowie ERP-/MES-Anbindungen fehlen. Für die Speichersysteme ist die Anforderung nicht anwendbar, da diese kein Steuerungssystem besitzen.

#### Nicht zutreffend (1)

- `control.receive_automatic_commands` — Die Bedingung ist nicht erfüllt, da vereinbarungsgemäß für den Demo-Fall ein rein manuelles Betriebskonzept (Eingabe durch das Personal direkt am PLS) festgelegt wurde. Eine automatisierte Übertragung von Betriebsplänen an die Steuerung ist nicht vorgesehen.

### `actuators`

#### Erfüllt (2)

- `actuators.execute_control_signals` — Das System führt übergeordnete Steuersignale verlässlich aus. Der Durchsatzsollwert dient als präzise Stellgröße zur gezielten Manipulation der Verarbeitungsrate und damit indirekt der elektrischen Leistungsaufnahme.
- `actuators.use_case_suitability` — Da der Durchsatzsollwert stufenlos regulierbar ist, erfüllt das System die Anforderungen an eine kontinuierliche Stellgröße, wie sie für fahrplanbasierte Use Cases (hier: Demo-Fahrplan auf Basis von Intraday-Referenzpreisen) erforderlich ist.

