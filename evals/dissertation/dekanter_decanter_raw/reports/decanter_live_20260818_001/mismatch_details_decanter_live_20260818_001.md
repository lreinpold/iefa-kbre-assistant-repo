# Detaillierter Statusabweichungsbericht

Automatischer Vergleich von beobachtetem Assessment und Gold Expected. Status und Abdeckung werden maschinell bewertet; Begründungen und Evidenztexte werden zur fachlichen Prüfung gegenübergestellt, aber nicht als exakte Textübereinstimmung benotet.

Abweichungen: **28**

## 1. `analytics.other_cost_factors`

- Stage: `analytics`
- Gold-Status: `not_applicable`
- Beobachteter Status: `not_fulfilled`

**Gold-Begründung**

Fuer das beschriebene System nicht zutreffend.

**Beobachtete Begründung**

Logistikkosten sind zwar relevant und dürfen künftig manuell berechnet werden, eine Quantifizierung im Rahmen des flexiblen Betriebs findet aber derzeit noch nicht statt. Andere Faktoren wie Wartungs- oder Personalkosten sind irrelevant.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “der flexible Demo-Betrieb ist noch nicht umgesetzt, daher wird sein finanzieller Nutzen derzeit nicht quantifiziert.”
- “Die Logistikkosten sind als Kostenfaktor relevant und dürfen manuell berechnet werden.”

## 2. `analytics.real_time`

- Stage: `analytics`
- Gold-Status: `not_applicable`
- Beobachteter Status: `not_fulfilled`

**Gold-Begründung**

Fuer das beschriebene System nicht zutreffend.

**Beobachtete Begründung**

Da überhaupt keine Soll-Ist-Analysen stattfinden, erfolgt auch keine Echtzeit-Analyse. Zudem liegt kein Hochpräzisions-Use-Case vor (rein manuelles Demo-Konzept).

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Nein, es gibt derzeit weder formale Soll-Ist-Vergleiche noch eine automatisierte Abweichungserkennung.”

## 3. `communication.internal_component_exchange`

- Stage: `communication`
- Gold-Status: `not_fulfilled`
- Beobachteter Status: `fulfilled`

**Gold-Begründung**

Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.

**Beobachtete Begründung**

Für das für den Demo-Fall vereinbarte, rein manuelle Betriebskonzept ist die manuelle Übermittlung von Daten durch das Personal ausreichend und explizit akzeptiert. Der Datenaustausch ist über diesen Weg gewährleistet.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “die Übertragung erfolgt manuell und ist für die Demo akzeptiert.”

## 4. `data_storage.control_program_data`

- Stage: `data_storage`
- Gold-Status: `fulfilled`
- Beobachteter Status: `partially_fulfilled`

**Gold-Begründung**

Aus der Anlagenbeschreibung als erfuellt zu bewerten.

**Beobachtete Begründung**

Prozessmesswerte, Sollwerte und Aktuatorzustände werden lückenlos historisiert. Eine ereignisbasierte, separate Aufzeichnung von Bedienbefehlen, Störungsmeldungen oder diskreten Schaltbedingungen erfolgt jedoch nicht.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Sollwerte und Aktuatorzustände werden im Prozessleitsystem protokolliert...”
- “Eine darüber hinausgehende separate Aufzeichnung von Bedienbefehlen, Störungen oder Schaltbedingungen gibt es nicht.”

## 5. `data_storage.operational_planning_data`

- Stage: `data_storage`
- Gold-Status: `not_fulfilled`
- Beobachteter Status: `partially_fulfilled`

**Gold-Begründung**

Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.

**Beobachtete Begründung**

Während prozessseitige Parameter wie die Schlammqualität erfasst werden, findet keine Speicherung externer Einflussfaktoren (Intraday-Referenzpreise) oder der internen Zulaufprognosen statt.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Historische Intraday-Referenzpreise werden nicht gespeichert, und die groben Zulaufschätzungen der Bediener werden weder aufgezeichnet noch quantifiziert.”

## 6. `data_storage.strategy_evaluation_data`

- Stage: `data_storage`
- Gold-Status: `not_fulfilled`
- Beobachteter Status: `partially_fulfilled`

**Gold-Begründung**

Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.

**Beobachtete Begründung**

Der Stromverbrauch und das Produktvolumen (Trockenschlammaustrag) sind als Datensätze vorhanden. Es fehlen jedoch Daten zu den Logistikkosten, den tatsächlichen Entleerungsmengen der Trockenschlammbehälter sowie der systematischen Erfassung hypothetischer Stromeinsparungen zur Nutzenbewertung.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Der Trockenschlammaustrag wird gemessen und protokolliert ... Entleerungsvolumina, Logistikkostendaten und hypothetische Stromkosteneinsparungen werden derzeit nicht gespeichert.”

## 7. `data_storage.support_engineering_and_evaluation`

- Stage: `data_storage`
- Gold-Status: `not_fulfilled`
- Beobachteter Status: `partially_fulfilled`

**Gold-Begründung**

Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.

**Beobachtete Begründung**

Das System speichert zwar grundlegende Betriebs- und Produktdaten zur physikalischen Modellbildung des Dekanters, wichtige Daten zur Auswertung der operativen Einsatzplanung und zur finanziellen Nutzenbewertung sind jedoch im System nicht verfügbar.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Feststoffgehalt und Schlammqualität werden gemessen und als Prozessleitsystemwerte protokolliert. Historische Intraday-Referenzpreise werden nicht gespeichert...”
- “Entleerungsvolumina, Logistikkostendaten und hypothetische Stromkosteneinsparungen werden derzeit nicht gespeichert.”

## 8. `forecast.downstream_production_volume`

- Stage: `forecast`
- Gold-Status: `not_applicable`
- Beobachteter Status: `not_fulfilled`

**Gold-Begründung**

Fuer das beschriebene System nicht zutreffend.

**Beobachtete Begründung**

Um die Absicherung der nachgelagerten Trockenschlammbehälter vor den festen Leerungszeiten planerisch zu gewährleisten, fehlt eine vorausschauende Prognose der Behälterfüllstände (bzw. des akkumulierten Schlamm-Produktionsvolumens) zu den Terminen um 08:00, 12:00 und ca. 18:00 Uhr.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Die Leerungszeiten are bekannt und festgelegt [...] lediglich eine Prognose des Behälterfüllstands zu diesen Zeiten existiert nicht.”

## 9. `forecast.upstream_material_flow`

- Stage: `forecast`
- Gold-Status: `not_fulfilled`
- Beobachteter Status: `partially_fulfilled`

**Gold-Begründung**

Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.

**Beobachtete Begründung**

Der zu erwartende Zulauf in das Dünnschlammbecken wird von den Bedienern grob abgeschätzt. Diese Prognose erfolgt jedoch rein mental auf Basis persönlicher Erfahrung und wird weder quantifiziert noch aufgezeichnet.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Aktuell schätzen die Bediener nur den erwarteten Zulauf grob aus Erfahrung; diese Schätzung wird weder aufgezeichnet noch quantifiziert.”

## 10. `human_machine_interface.display_benefits_and_drawbacks`

- Stage: `human_machine_interface`
- Gold-Status: `not_fulfilled`
- Beobachteter Status: `not_applicable`

**Gold-Begründung**

Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.

**Beobachtete Begründung**

Eine Live-Visualisierung von Vor- und Nachteilen ist für diesen manuellen Demo-Anwendungsfall nicht relevant, da dem Nutzer eine nachgelagerte, manuelle Auswertung außerhalb der HMI genügt.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Für den Demo-Betrieb reicht eine spätere manuelle Auswertung außerhalb der HMI aus; eine Live-Anzeige der finanziellen Vor- und Nachteile ist nicht erforderlich.”

## 11. `human_machine_interface.display_measurements`

- Stage: `human_machine_interface`
- Gold-Status: `fulfilled`
- Beobachteter Status: `partially_fulfilled`

**Gold-Begründung**

Aus der Anlagenbeschreibung als erfuellt zu bewerten.

**Beobachtete Begründung**

Elektrische Leistungsaufnahme und Materialdurchsatz des Dekanters sind sichtbar, die Füllstände der für die zeitliche Verschiebung kritischen Materialspeicher fehlen jedoch.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Die HMI zeigt Stromleistung und Durchsatzmesswerte an. Die manuell erfassten Dünnschlammbeckenstände liegen in einer separaten Datenbank, die Trockenschlammbehälterstände werden nicht gemessen...”

## 12. `operational_planning.alternative_plans`

- Stage: `operational_planning`
- Gold-Status: `not_fulfilled`
- Beobachteter Status: `not_applicable`

**Gold-Begründung**

Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.

**Beobachtete Begründung**

Die Erstellung alternativer Betriebspläne ist für das vorgesehene Betriebskonzept explizit nicht gewünscht und wird nicht benötigt.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Für das vorgesehene Betriebskonzept genügt ein einzelner kostenoptimierter Fahrplan; eine Auswahl zwischen mehreren Szenarien ist nicht vorgesehen.”

## 13. `operational_planning.create_operating_plan`

- Stage: `operational_planning`
- Gold-Status: `not_fulfilled`
- Beobachteter Status: `partially_fulfilled`

**Gold-Begründung**

Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.

**Beobachtete Begründung**

Es wird zwar ein informeller Einsatzplan im Voraus erstellt, dieser definiert jedoch keine konkreten Betriebspunkte, Sollwerte oder exakten Zeiten.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Die Bediener planen derzeit informell aus ihrer Erfahrung, wann und wie lange der Dekanter laufen muss. [...] Konkrete formalisierte Uhrzeiten, Betriebszustände oder Durchsatzsollwerte werden dabei nicht in einem Fahrplan festgelegt.”

## 14. `operational_planning.ensure_energy_targets`

- Stage: `operational_planning`
- Gold-Status: `not_fulfilled`
- Beobachteter Status: `not_applicable`

**Gold-Begründung**

Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.

**Beobachtete Begründung**

Es existieren für den Dekanter bzw. Standort keine spezifischen einzuhaltenden Energieziele wie Lastobergrenzen oder Verbrauchsreduktionsvorgaben.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Peak-Load-Management ist nicht relevant, und das Ziel zur Senkung des Gesamtenergieverbrauchs liegt bei null Prozent; der Nutzen soll nur aus der zeitlichen Verschiebung entstehen.”

## 15. `operational_planning.ensure_production_targets`

- Stage: `operational_planning`
- Gold-Status: `partially_fulfilled`
- Beobachteter Status: `not_fulfilled`

**Gold-Begründung**

Aus der Anlagenbeschreibung als teilweise erfuellt zu bewerten.

**Beobachtete Begründung**

Der aktuelle Planungsprozess sichert das Erreichen der Produktionsziele nicht verlässlich im Voraus ab.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Nein, das wird nicht zuverlässig sichergestellt. Der aktuelle Plan weicht häufig von der vorgesehenen Dünnschlamm-Verarbeitungsmenge ab.”

## 16. `operational_planning.keep_variables_within_limits`

- Stage: `operational_planning`
- Gold-Status: `partially_fulfilled`
- Beobachteter Status: `not_fulfilled`

**Gold-Begründung**

Aus der Anlagenbeschreibung als teilweise erfuellt zu bewerten.

**Beobachtete Begründung**

Die Einhaltung der Füllstände von Dünnschlammbecken und Trockenschlammbehältern wird nicht im Voraus über den Planungshorizont sichergestellt, sondern im laufenden Betrieb kontrolliert.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Nicht über den gesamten Planungszeitraum im Voraus. Die Bediener kontrollieren Becken und Behälter regelmäßig im Betrieb und passen den Plan bei Abweichungen aus Erfahrung an.”

## 17. `operational_planning.multi_objective_weighting`

- Stage: `operational_planning`
- Gold-Status: `not_applicable`
- Beobachteter Status: `partially_fulfilled`

**Gold-Begründung**

Fuer das beschriebene System nicht zutreffend.

**Beobachtete Begründung**

Es werden zwar mehrere Ziele (Stromkosten, Logistikkosten, Start-Stopp-Vermeidung) berücksichtigt, eine formale Gewichtung oder mathematische Abwägung findet jedoch nicht statt.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Relevant sind zusätzlich die Logistikkosten für die Behälterleerungen, und häufiges Starten und Stoppen wird vermieden [...] Bisher erfolgt die Planung rein informell durch das Personal.”

## 18. `operational_planning.respect_market_mechanisms`

- Stage: `operational_planning`
- Gold-Status: `not_applicable`
- Beobachteter Status: `not_fulfilled`

**Gold-Begründung**

Fuer das beschriebene System nicht zutreffend.

**Beobachtete Begründung**

Marktmechanismen des angestrebten Intraday-Marktes (wie 15-Minuten-Intervalle oder Handelsgrenzen) werden in der aktuellen Planung nicht berücksichtigt.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Nein, solche Marktmechanismen werden in der aktuellen informellen Planung nicht berücksichtigt.”

## 19. `operational_planning.suitable_planning_logic`

- Stage: `operational_planning`
- Gold-Status: `not_fulfilled`
- Beobachteter Status: `partially_fulfilled`

**Gold-Begründung**

Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.

**Beobachtete Begründung**

Es gibt keine formalisierte oder systemgestützte Planungslogik. Es wird lediglich die informelle, erfahrungsbasierte Logik des Personals genutzt.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Die Bediener planen derzeit informell aus ihrer Erfahrung [...] Es gibt keine Optimierungsalgorithmen, mathematischen Hilfsmittel oder ein Planungsmodell.”

## 20. `planning_model.external_factors`

- Stage: `planning_model`
- Gold-Status: `not_fulfilled`
- Beobachteter Status: `not_applicable`

**Gold-Begründung**

Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.

**Beobachtete Begründung**

Externe Faktoren wie die Umgebungstemperatur haben keinen Einfluss auf die Ressource; die Schlammeigenschaften (Qualität) werden messtechnisch erfasst, ihr quantitativer Einfluss ist jedoch nicht modellierbar.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Bestätigt in Stage `constraints`.”

## 21. `planning_model.flexibility_revenue`

- Stage: `planning_model`
- Gold-Status: `not_fulfilled`
- Beobachteter Status: `not_applicable`

**Gold-Begründung**

Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.

**Beobachtete Begründung**

Es werden keine Netzdienstleistungen oder direkten Flexibilitätsvermarktungen durchgeführt, die Erlöse generieren.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Bestätigt in Stage `benefit_strategy` (Demo-Fall ohne echte Marktteilnahme).”

## 22. `planning_model.maintenance_costs`

- Stage: `planning_model`
- Gold-Status: `not_fulfilled`
- Beobachteter Status: `not_applicable`

**Gold-Begründung**

Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.

**Beobachtete Begründung**

Instandhaltungskosten verändern sich durch den flexiblen Betrieb nicht relevant und sind keine Zielgröße des Modells.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Bestätigt in Stage `operational_planning` (Wartungskosten spielen keine Rolle).”

## 23. `planning_model.material_costs`

- Stage: `planning_model`
- Gold-Status: `not_fulfilled`
- Beobachteter Status: `not_applicable`

**Gold-Begründung**

Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.

**Beobachtete Begründung**

Rohstoffkosten (Dünnschlammzulauf) sind nicht variabel bzw. hängen nicht vom flexiblen Betrieb ab.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Bestätigt in Stage `operational_planning`.”

## 24. `planning_model.state_durations`

- Stage: `planning_model`
- Gold-Status: `not_fulfilled`
- Beobachteter Status: `not_applicable`

**Gold-Begründung**

Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.

**Beobachtete Begründung**

Es gibt keine festen minimalen oder maximalen Haltezeiten für die Betriebszustände, die ein Modell berücksichtigen müsste.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “...es gibt keine feste Begrenzung ihrer Anzahl [der Starts/Stopps].”

## 25. `sensors.incoming_material_flow_measurement`

- Stage: `sensors`
- Gold-Status: `not_fulfilled`
- Beobachteter Status: `fulfilled`

**Gold-Begründung**

Aus der Anlagenbeschreibung als nicht erfuellt zu bewerten.

**Beobachtete Begründung**

Der Zufluss an Rohschlamm direkt in das Betriebsmittel (Dekanter) wird messtechnisch erfasst.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Direkt am Dekanter werden der Dünnschlammdurchsatz hinein [...] gemessen.”

## 26. `sensors.process_variable_measurement`

- Stage: `sensors`
- Gold-Status: `partially_fulfilled`
- Beobachteter Status: `fulfilled`

**Gold-Begründung**

Aus der Anlagenbeschreibung als teilweise erfuellt zu bewerten.

**Beobachtete Begründung**

Kritische Prozessgrößen (wie Drehzahlen, Drücke und Temperaturen) werden erfasst und aufgezeichnet.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “die für unseren Anwendungsfall relevanten Prozessgrößen und die Aktuatorzustände werden gemessen und im Prozessleitsystem im Ein-Minuten-Intervall protokolliert. Weitere kritische Prozessparameter gibt es für diesen Fall nicht.”

## 27. `sensors.state_variable_measurement`

- Stage: `sensors`
- Gold-Status: `partially_fulfilled`
- Beobachteter Status: `fulfilled`

**Gold-Begründung**

Aus der Anlagenbeschreibung als teilweise erfuellt zu bewerten.

**Beobachtete Begründung**

Relevante interne Zustandsparameter für den Betrieb des Dekanters werden gemessen und im PLS protokolliert (die Speicherfüllstände werden hierbei exklusiv über die spezifischen Speicher-Requirements abgedeckt).

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “die für unseren Anwendungsfall relevanten Prozessgrößen und die Aktuatorzustände werden gemessen”

## 28. `sensors.waste_flow_measurement`

- Stage: `sensors`
- Gold-Status: `fulfilled`
- Beobachteter Status: `partially_fulfilled`

**Gold-Begründung**

Aus der Anlagenbeschreibung als erfuellt zu bewerten.

**Beobachtete Begründung**

Für die Pufferung des Trockenschlamms (Abfallprodukt) gelten verfahrenstechnische Einschränkungen (Entleerungszeiten). Der Zulauf (Trockenschlammaustrag des Dekanters) wird gemessen, der Ablauf (Entleerungsmenge aus den Behältern) wird jedoch nicht messtechnisch erfasst.

**Gold-Evidenz**

- (keine Evidenzzitate)

**Beobachtete Evidenz**

- “Der Trockenschlammaustrag [...] wird gemessen, die Entleerungsmengen [...] werden jedoch nicht separat gemessen.”

