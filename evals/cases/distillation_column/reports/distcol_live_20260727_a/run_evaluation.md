# Auswertung des Live-Testlaufs `distcol_live_20260727_a`

## Laufstatus und Artefakte

- Terminaler Status: `session_complete`
- Abgeschlossene Stages: 16/16
- Persistierte Requirements: 120/120
- Fehlende / unerwartete / doppelte Requirement-IDs: 0 / 0 / 0
- Beobachtetes Artefakt: `evals/cases/distillation_column/assessment_distcol_live_20260727_a.json`
- Native Trace: `logs_v2/session_distcol_live_20260727_a.jsonl`
- Persistierter State: `logs_v2/state_distcol_live_20260727_a.json`
- Gold-Vergleich (JSON): `evals/cases/distillation_column/reports/distcol_live_20260727_a/comparison_distcol_live_20260727_a.json`
- Gold-Vergleich (Markdown): `evals/cases/distillation_column/reports/distcol_live_20260727_a/comparison_distcol_live_20260727_a.md`

Der Live-Lauf und die formale Extraktion wurden vollständig abgeschlossen, bevor `expected.json` erstmals eingelesen wurde.

## Beobachtetes Requirement-Ergebnis

Gesamtverteilung:

| Status | Anzahl |
| --- | ---: |
| Erfüllt | 36 |
| Teilweise erfüllt | 22 |
| Nicht erfüllt | 16 |
| Nicht zutreffend | 45 |
| Unklar | 1 |

Stageweise Verteilung:

| Stage | Erfüllt | Teilweise | Nicht erfüllt | Nicht zutreffend | Unklar |
| --- | ---: | ---: | ---: | ---: | ---: |
| Systemidentifikation | – | – | – | – | – |
| Benefit Strategy | Strategieentscheidung | – | – | – | – |
| Constraints | – | – | – | – | – |
| Sensors | 8 | 0 | 0 | 8 | 0 |
| Operational Planning | 5 | 1 | 0 | 4 | 0 |
| Planning Model | 12 | 0 | 0 | 13 | 0 |
| Execution | 4 | 1 | 0 | 1 | 0 |
| Forecast | 0 | 2 | 0 | 8 | 0 |
| Simulation | 1 | 1 | 0 | 1 | 0 |
| Data & Information Management | 0 | 2 | 2 | 0 | 0 |
| Analytics | 0 | 8 | 2 | 5 | 0 |
| HMI | 0 | 0 | 12 | 1 | 1 |
| Communication | 0 | 2 | 0 | 4 | 0 |
| Data Storage | 0 | 5 | 0 | 0 | 0 |
| Control | 4 | 0 | 0 | 0 | 0 |
| Actuators | 2 | 0 | 0 | 0 | 0 |

Beobachtete Benefit Strategy: `benefit_strategy.intraday_trading`, Demo-Modus, `viable`.

Inhaltliche Schwerpunkte der Bewertung:

- Voll erfüllt wurden insbesondere die Modellierung von Produktionsziel, Zuständen, thermischer Dynamik und Grenzen, die zeitgesteuerte OPC-UA-Ausführung, SPS-Zugriff und binäre Aktorik.
- Teilweise erfüllt wurden insbesondere manuelles Replanning, Forecast-Automatisierung/-güte, Simulation nur für Planung statt Execution, Best-Effort-Datenaustausch, manuelle/offline Analytics und die nur punktuelle Datenspeicherung.
- Nicht erfüllt wurden im beobachteten Lauf vor allem semantische/zeitgerechte Datenverteilung, Echtzeit-Analytics, Operator-Benachrichtigung und fast alle HMI-Funktionen.
- Nicht zutreffend waren unter anderem Energiespeicher, Eigenerzeugung, Netzdienstleistungen, Marktgebote, Peak Load Shaving, CO₂-Ziele, alternative Fahrpläne und zahlreiche nicht relevante Kosten-/Forecast-Blöcke.
- Unklar blieb nur `human_machine_interface.display_benefits_and_drawbacks`, da kein HMI existiert und künftige Anzeigepräferenzen ausdrücklich außerhalb des Status-quo-Assessments liegen.

## Gold-Abgleich

- Exact Match: nein
- Statusgenauigkeit: 105/120 = 87,5 %
- Statusabweichungen: 15
- Strategieabweichungen: 1
- Fehlende / unerwartete IDs: 0 / 0
- Artefakt-Konsistenzfehler: 0

Statusverteilung Gold → Beobachtet:

| Status | Gold | Beobachtet |
| --- | ---: | ---: |
| Erfüllt | 35 | 36 |
| Teilweise erfüllt | 17 | 22 |
| Nicht erfüllt | 22 | 16 |
| Nicht zutreffend | 46 | 45 |
| Unklar | 0 | 1 |

### Alle 15 Statusabweichungen mit Rationales und Evidenz

#### 1. `analytics.deviation_detection`

- Gold: `not_fulfilled` — Es gibt keinen automatischen oder regelmäßig durchgeführten Plan-Ist-Vergleich und keine Abweichungserkennung.
- Gold-Evidenz: “There is currently no automated plan-versus-actual analytics, deviation detection ... or regular KPI reporting.”
- Beobachtet: `partially_fulfilled` — Abweichungen können über den manuellen/offline Plan-Ist-Vergleich erkannt werden, jedoch nicht automatisch und insbesondere nicht während des Betriebs.
- Beobachtete Evidenz: „Abweichungen können über den manuellen/offline Plan‑vs‑Ist‑Vergleich erkannt werden“; „keine automatische Abweichungserkennung“.

#### 2. `analytics.energy_plan_actual`

- Gold: `not_fulfilled` — Es gibt keinen automatischen oder regelmäßig durchgeführten Plan-Ist-Vergleich und keine Abweichungserkennung.
- Gold-Evidenz: “There is currently no automated plan-versus-actual analytics, deviation detection ... or regular KPI reporting.”
- Beobachtet: `partially_fulfilled` — Geplanter und gemessener Energieverbrauch werden verglichen, aber nur manuell/offline.
- Beobachtete Evidenz: „Geplanter vs. gemessener Energieverbrauch wird verglichen, aber manuell/offline, nicht automatisiert.“

#### 3. `analytics.plan_actual_execution_accuracy`

- Gold: `not_fulfilled` — Es gibt keinen automatischen oder regelmäßig durchgeführten Plan-Ist-Vergleich und keine Abweichungserkennung.
- Gold-Evidenz: “There is currently no automated plan-versus-actual analytics, deviation detection ... or regular KPI reporting.”
- Beobachtet: `partially_fulfilled` — Die Ausführungsgenauigkeit wird über manuelle/offline Plan-Ist-Vergleiche von Energie und Produktion bewertet; ein integrierter Analytics-Prozess fehlt.
- Beobachtete Evidenz: „geplanter und gemessener Energieverbrauch sowie geplante und gemessene Produktionsmenge werden … manuell und offline verglichen“; „keine automatische Plan‑Ist‑Analyse“.

#### 4. `analytics.production_plan_actual`

- Gold: `not_fulfilled` — Es gibt keinen automatischen oder regelmäßig durchgeführten Plan-Ist-Vergleich und keine Abweichungserkennung.
- Gold-Evidenz: “There is currently no automated plan-versus-actual analytics, deviation detection ... or regular KPI reporting.”
- Beobachtet: `partially_fulfilled` — Geplante und gemessene Produktionsmenge werden verglichen, aber nur manuell/offline.
- Beobachtete Evidenz: „Geplante vs. gemessene Produktionsmenge wird verglichen, aber manuell/offline.“

#### 5. `communication.external_actor_exchange`

- Gold: `not_applicable` — Externe Markt-, Netzbetreiber- oder Aggregator-Kommunikation ist nicht Teil des Demo-Cases.
- Gold-Evidenz: “Prices are used exclusively as input signals for the optimization; market mechanisms are not represented in the operating plan.”
- Beobachtet: `partially_fulfilled` — Der Lauf behandelte die Preisquelle bzw. den Börsenbetreiber als externen Akteur; die lokale Preisdatei existiert, ist aber nicht jederzeit abgesichert.
- Beobachtete Evidenz: „Intraday-Preise werden ... als lokale Datei bereitgestellt und derzeit manuell beschafft“; „manuell und Best Effort ... keine Verfügbarkeitsgarantie“.

#### 6. `communication.internal_component_exchange`

- Gold: `not_fulfilled` — Interner Austausch funktioniert nur Best Effort; eine jederzeitige Verfügbarkeit ist nicht abgesichert.
- Gold-Evidenz: “Internal data exchange is operated on a best-effort basis without an availability guarantee.”
- Beobachtet: `partially_fulfilled` — PC↔SPS-Austausch findet praktisch statt, ist aber nicht jederzeit abgesichert.
- Beobachtete Evidenz: „Praktischer Datenaustausch zwischen PC ... und SPS/Control“; „Best Effort ohne Verfügbarkeitsgarantie ... keine Acks, Watchdogs, Alarme, durchgängige Protokollierung“.

#### 7. `data_and_information_management.component_access`

- Gold: `fulfilled` — Der zentrale PC erreicht Preisinput, Planung/Simulation und die relevanten SPS-Werte.
- Gold-Evidenz: “we have only needed one central pc for optimization, simulation, plc-code development, and plc code execution of the column.”
- Beobachtet: `partially_fulfilled` — SPS-Datenpunkte und lokale Preisdatei sind erreichbar, Preisbeschaffung und Raumthermometer aber nicht automatisiert angebunden; eine dedizierte Managementkomponente fehlt.
- Beobachtete Evidenz: „PC kann ... Intraday-Preisdatei nutzen ... SPS-Werte per OPC UA lesen und ... zurückschreiben“; „Preisbeschaffung und das Raumthermometer ... manuell bereitgestellt“.

#### 8. `data_and_information_management.correct_distribution`

- Gold: `partially_fulfilled` — Zeit- und zielgerichtete Übertragung ist implementiert, jedoch nicht gegen Verspätung, Duplikate oder Fehlzuordnung abgesichert.
- Gold-Evidenz: “Internal data exchange is operated on a best-effort basis without an availability guarantee.”
- Beobachtet: `not_fulfilled` — Der Lauf wertete das Fehlen von Quittungen, Plausibilitätschecks, Watchdogs, Alarmen und kontinuierlichem Logging als vollständiges Nichterfüllen.
- Beobachtete Evidenz: „Best Effort ohne Verfügbarkeitsgarantie“; „keine Quittungen, Plausibilitätsprüfungen, Watchdogs oder Alarme ... kein kontinuierliches Logging“.

#### 9. `execution.replan_or_internal_flex_call`

- Gold: `not_fulfilled` — Es gibt weder automatische Abweichungserkennung mit ausgelöstem Replanning noch interne Flexibilitätsaufrufe.
- Gold-Evidenz: “There is no feedback to detect deviations between an operating schedule and the actually observed operation. Internal flexibility calls are not generated.”
- Beobachtet: `partially_fulfilled` — Manuelles, aufwendiges Replanning ist möglich; automatische Erkennung/Auslösung und interne Flexibilitätsaufrufe fehlen.
- Beobachtete Evidenz: „Keine automatische Abweichungserkennung“; „Neuplanung ... manuell möglich, aber ... aufwendig“; „Interne Flexibilitätsaufrufe ... werden nicht erzeugt.“

#### 10. `forecast.energy_and_market_prices`

- Gold: `fulfilled` — Die aktuellen Intraday-Marktpreise für künftige Lieferperioden des 24-Stunden-Horizonts gelten als Forecast.
- Gold-Evidenz: “The time series shows current market prices for the available future delivery periods and therefore counts as a price forecast.”
- Beobachtet: `partially_fulfilled` — Die Zeitreihe wird genutzt, aber der Lauf zog die unbekannte Güte gegenüber späteren Preisen und die manuelle Bereitstellung als Einschränkungen heran.
- Beobachtete Evidenz: „24-Stunden-Zeitreihe realer Intraday-Preise“; „Prognosegüte vs. späterer Preis ist nicht bekannt“; „Preisbereitstellung/Beschaffung manuell“.

#### 11. `human_machine_interface.display_benefits_and_drawbacks`

- Gold: `not_fulfilled` — Es gibt kein HMI; die SPS-Entwicklungsumgebung ersetzt die geforderte Oberfläche nicht.
- Gold-Evidenz: “currently there is no HMI. PLC Set points and sensor readings can be read/set during operation via the PLC development environment.”
- Beobachtet: `unclear` — Kein HMI, aber zukünftiger Soll-Bedarf für die Anzeige von Benefits/Drawbacks ist ausdrücklich nicht festgelegt.
- Beobachtete Evidenz: „kein Panel, kein SCADA, keine Web-UI“; „Künftige HMI-Funktionen/Anzeigepräferenzen ... ausdrücklich nicht festgelegt.“

#### 12. `sensors.ambient_condition_measurement`

- Gold: `partially_fulfilled` — Die Labortemperatur wird manuell gemessen, ist aber nicht in SPS/OPC UA und nicht in den automatisierten Datenfluss integriert.
- Gold-Evidenz: “Ambient temperature is measured by a thermometer that is however not read by the plc but must be read manually.”
- Beobachtet: `fulfilled` — Der Lauf wertete die Existenz der manuellen Messung als ausreichend.
- Beobachtete Evidenz: „Raumtemperatur wird gemessen, aber manuell ... und nicht an die SPS angebunden.“

#### 13. `sensors.material_storage_fill_level`

- Gold: `partially_fulfilled` — Produktbehälter kontinuierlich, Bottombehälter nur mit Low-Level-Sensor.
- Gold-Evidenz: “The bottom container has a low-level sensor. The product container has an exact continuous level sensor.”
- Beobachtet: `fulfilled` — Beide vorhandenen Messungen und die OPC-UA-Lesbarkeit wurden als ausreichend gewertet.
- Beobachtete Evidenz: „Rohwasserbehälter 1,5 L: Niedrigstandssensor“; „Produktbehälter 1,0 L: exakter, kontinuierlicher Füllstandssensor“; „per OPC UA ... lesbar“.

#### 14. `sensors.other_physical_quantity_measurement`

- Gold: `not_applicable` — Kühlung/Kondensator sind konstant, weitere relevante Einflussgrößen sind nicht definiert.
- Gold-Evidenz: “Cooling and condenser conditions are assumed to remain constant and available and are not treated as flexibility constraints.”
- Beobachtet: `fulfilled` — Das Fehlen weiterer relevanter Messgrößen wurde als erfüllt statt nicht zutreffend eingestuft.
- Beobachtete Evidenz: „keine weitere demo-relevante physikalische Messgröße vorgesehen“; „Kühlung/Kondensator gelten als konstant verfügbar.“

#### 15. `sensors.process_inherent_storage_state`

- Gold: `partially_fulfilled` — Thermischer Zustand und Produktpuffer sind messbar; der modellierte Bottomfüllstand ist nur binär erfasst.
- Gold-Evidenz: “The Temperature is measured in the column bottom and in the column head.”
- Beobachtet: `not_applicable` — Der Lauf knüpfte die Anwendbarkeit daran, dass thermische Trägheit nicht bewusst als eigene Speicher-/Flexibilitätsstrategie genutzt wird.
- Beobachtete Evidenz: „Prozessinhärente Speicher (thermische Trägheit): nicht als eigene Speicher-/Flexibilitätsstrategie genutzt.“

### Strategieabweichung

- Gold: `benefit_strategy.variable_tariffs`
- Beobachtet: `benefit_strategy.intraday_trading`
- Gold-Rationale: Die Intraday-preisbasierte Stromkostenoptimierung ist ein gesetzter Demo-Case; produktive Hard Requirements gelten nicht.
- Gold-Evidenz: “use real prices from the intrady-energy exchange to pick the time windows where power is cheap”; “no hard requirements for demo cases.”
- Beobachtete Rationale: Die Intraday-Strategie wurde als „given“ festgelegt und als plausibel/umsetzbar bewertet.
- Beobachtete Evidenz: „Final ausgewählte Strategie ... `benefit_strategy.intraday_trading`“; „Viabilität (Demo): Ja“; „Strategie ist als feste Vorgabe ... gesetzt.“

Die fachliche Ursache ist eine unterschiedliche Taxonomie-Zuordnung desselben Preis-Use-Cases: Der Lauf nahm die explizite Börsen-/Intraday-Formulierung wörtlich, das Gold ordnet den Demo-Proxy der Strategie „variable Tarife“ zu.

## Substantielle Rückfragen des Assessment-Agenten

Der Agent fragte vertiefend nach:

- Systemgrenze, Betriebszyklen, Puffern sowie Eigenerzeugung/Energiespeichern.
- Festlegung der Benefit Strategy, Zeithorizont, Ziel-Automatisierung, Fahrplantreue, Leistung, Preisinput, Kostenziel, Peak-Load-Shaving und realer Beschaffungs-/Tarifsituation.
- Technischen Grenzen, Rohwasserqualität, Umgebungseinfluss, weiteren physikalischen Größen, Vorhersagbarkeit und organisatorischen Zeitrestriktionen.
- Leistungs-, Füllstands-, Temperatur-, Aktor-, Durchfluss-, Abfall- und Energieabflussmessungen.
- Alternativfahrplänen, Marktmechanismen und Replanning.
- Modellierung von Qualität, Logistik, Personal, Emissionen, Rohmaterialien, Medien, Wartung und Kapital.
- Abweichungsgetriggertem Replanning und internen Flexibilitätsaufrufen.
- Forecast-Arten, Preisprognosegüte, Lastprognosen und externen Forecast-Anforderungen.
- Simulationszweck, Vorabvalidierung und Software-in-the-Loop-/Execution-Tests.
- Zentraler Datenintegration, Komponentenzugriff, Semantik, Zustellabsicherung und Standards.
- Plan-Ist-Analytics, Kosten-/Produktions-KPIs, Alternativen und Operator-Benachrichtigung.
- HMI-Vorhandensein; danach griff die dokumentierte Skip-Logik.
- Externen Akteuren, externer/interner Kommunikationsverfügbarkeit und Schnittstellen.
- Kontinuierlicher Datenspeicherung.
- Automatischer Aktorsteuerung, SPS-Codezugriff und Behälterintegration.
- Binären gegenüber kontinuierlichen Stellmöglichkeiten.

## Explizit angefragte oder betrieblich notwendige, aber nicht verfügbare Informationen

| Stage | Fehlende Information | Zweck der Rückfrage |
| --- | --- | --- |
| Benefit Strategy | Reale organisatorische Strombeschaffung ist nicht bekannt. | Einordnung des tatsächlichen Liefer-/Beschaffungsmodells. |
| Benefit Strategy | Ob ein realer Stromlieferant einen dynamischen Tarif anbietet, ist nicht bekannt. | Abgrenzung Börsenpreis-Demo gegenüber realem Tarif. |
| Constraints | Konkrete numerische Temperatur- und Füllstandsgrenzen sind nicht angegeben. | Konkretisierung der sicheren/zulässigen Betriebsgrenzen. |
| Sensors | Separate Durchfluss-/Massenstromsensorik ist nicht beschrieben; ihre sichere Abwesenheit konnte nicht behauptet werden. | Einordnung von Zu-/Abflussmessung. |
| Sensors | Für Kühlleistung/Wärmeabfuhr ist keine Messung beschrieben. | Vollständigkeit der Energiebilanz-Sensorik. |
| Forecast | Prognosegüte der aktuellen Intraday-Preise gegenüber späteren Preisen ist nicht bekannt. | Einordnung der Forecast-Genauigkeit. |
| HMI | Künftige Anzeigepräferenzen für Benefits/Drawbacks sind ausdrücklich nicht festgelegt und außerhalb des Status quo. | Bewertung eines „should“-Anzeige-Requirements. |
| Control | Aktorik sowie manuelle/automatische Ausführung von Befüllen und Entleeren zwischen Tageshorizonten sind nicht beschrieben. | Einordnung der Behälterintegration in die Steuerung. |

Nicht als Informationslücken gewertet wurden irrelevante illustrative Beispiele, etwa Netzdienstleistungen, Abfallströme, Rohwasserqualität als variable Einflussgröße, CO₂-Ziele oder Peak-Load-Shaving.

## Korrigierte sachliche Ungenauigkeiten im Dialog

Der simulierte Betreiber korrigierte ausschließlich Anlagenfakten:

1. Aufheizen dauert fest 30 Minuten, nicht „etwa“ 30 Minuten.
2. Aus „Rohwasserqualität gilt als konstant/irrelevant“ folgt nicht, dass sie sicher nicht gemessen wird.
3. Aus „separate Durchflussmessung ist nicht beschrieben“ folgt nicht sicher, dass keine existiert.
4. Aus „Messung von Kühlleistung/Wärmeabfuhr ist nicht beschrieben“ folgt nicht sicher, dass keine existiert.
5. Das Zielbild ist vollständig automatisiert, nicht nur „weitgehend“ automatisiert.

Formale Requirements-Klassifikationen wurden während des Laufs nicht korrigiert oder gesteuert.

## Fehler und Auffälligkeiten

- Alle Assessment-CLI-Antworten hatten `error: null`; es gab keinen Modell- oder Toolfehler im System unter Test.
- Die Post-hoc-Extraktion erzeugte erfolgreich 120 validierte Findings.
- Das Vergleichsskript beendete sich mit Exitcode 1, weil `exact_match=false`; beide Reports wurden ordnungsgemäß geschrieben. Das ist das erwartete Signal für Abweichungen, kein Ausführungsfehler.
- Auffälligkeit im finalen CLI-Envelope: Trotz `status: session_complete` und 16/16 abgeschlossenen Stages enthielt `stage_id` wieder `benefit_strategy` und `message` eine bereits erledigte Benefit-Strategy-Frage. Der persistierte Abschlussstatus und die Stage-Liste waren dennoch vollständig.
