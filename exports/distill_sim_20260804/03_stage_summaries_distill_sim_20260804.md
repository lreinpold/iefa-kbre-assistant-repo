# Stage Summaries — Session `distill_sim_20260804`

- Quelle: `logs_v2/state_distill_sim_20260804.json` → `stage_summaries`
- Systembeschreibung: `docs/distillation_column_desc_raw.txt` (Case `distillation_column_raw`)
- Live-Lauf (`--test-mode`, ohne `--mock`), Modell `gemini-3.5-flash`
- 16/16 Stages abgeschlossen, Endstatus `session_complete`
- Die Priorisierung ist hier nicht enthalten, sie liegt in Datei 05.

> **Hinweis zur Aufbereitung:** 10 der 16 persistierten Summaries lagen im State nicht als reiner Text vor,
> sondern als roher Tool-Call bzw. als JSON-Argument von `persist_stage_summary`. Für diesen Export wurde der
> Nutztext (`summary`) unverändert entpackt. Betroffen: `constraints`, `execution`, `forecast`, `simulation`, `data_and_information_management`, `analytics`, `human_machine_interface`, `communication`, `data_storage`, `control`.

## Inhalt

1. Systemidentifikation (`subsystems`)
2. Benefit Strategy (`benefit_strategy`)
3. Constraints (`constraints`)
4. Sensors (`sensors`)
5. Operational Planning (`operational_planning`)
6. Planning Model (`planning_model`)
7. Execution (`execution`)
8. Forecast (`forecast`)
9. Simulation (`simulation`)
10. Data & Information Management (`data_and_information_management`)
11. Analytics (`analytics`)
12. Human Machine Interface (HMI) (`human_machine_interface`)
13. External Interfaces / Communication (`communication`)
14. Data Storage (`data_storage`)
15. Control (`control`)
16. Actuators (`actuators`)

---

## 1. Systemidentifikation (`subsystems`)

#### Erhobene Informationen und fachlicher Kontext
- **Fokus-System:** Destillationskolonne im Labormaßstab (Durchsatz: ca. 60 ml/h, elektrische Leistungsaufnahme bei Volllast: ca. 200 W).
- **Betriebsweise & Flexibilitätspotenzial:** Kein Teillastbetrieb möglich. Die Anlage arbeitet im reinen Ein/Aus-Betrieb. Die elektrische Heizung macht über 80 % der Gesamtleistung aus und kann unabhängig von den Nebenaggregaten geschaltet werden. Der Prozess läuft nach dem Start kontinuierlich, bis ein Niveauschalter im Sumpfbehälter auslöst und die SPS die Anlage stoppt.
- **Puffer und Speicher:** 
  - Zulaufseite: Integrierter Leitungswasserbehälter mit 1,5 l Fassungsvermögen.
  - Produktseite: Separater, externer Produktbehälter mit 1,0 l Fassungsvermögen für das Destillat.
  - Prozessintern: Sumpfbehälter dient als integrierter Puffer.
  - Es bestehen keine starren Abhängigkeiten zu vor- oder nachgelagerten Prozessen.
- **Energieinfrastruktur:** Reine Netzeinspeisung. Es ist keine eigene Erzeugungsanlage (wie PV oder BHKW) und kein elektrischer oder thermischer Energiespeicher (z. B. Batterie) am Standort vorhanden. Als "Speicher" wirken ausschließlich die thermische Trägheit der Kolonne sowie die stofflichen Puffer.

#### Offene Punkte
- Keine. Alle Fragen zur Systemidentifikation wurden vollständig beantwortet.

#### Finale Anforderungsbewertung
Diese Stage dient ausschließlich der Informationserhebung. Es wurden keine Einzelrequirements bewertet.

---

## 2. Benefit Strategy (`benefit_strategy`)

Die folgenden Inhalte fassen die Ergebnisse der Stage **Benefit Strategy** für die Destillationskolonne im Labormaßstab zusammen.

#### Erhobene Informationen und fachlicher Kontext
*   **Spezifischer Anwendungsfall / Vorhaben:** Es wird ein reiner **Demo-Case** im Labormaßstab zur Erprobung des energie-flexiblen Betriebs der Destillationskolonne (Volllast ca. 200 W) umgesetzt. 
*   **Strombeschaffung & Preisbasis:** Das System nutzt reinen Netzbezug (keine eigene Erzeugung vor Ort, keine Einspeisung). Als Preissignal für die Optimierung werden die realen Preise der kontinuierlichen Intraday-Strombörse herangezogen (Soll-Konzept entspricht der Simulation eines variablen/dynamischen Stromtarifs des Lieferanten). Eine produktive Marktteilnahme oder die Vermarktung an anderen Märkten (z. B. Systemdienstleistungen) ist nicht geplant.
*   **Zielsetzung:** Erprobung im Kleinen, wie sich der verfahrenstechnische Betrieb der Kolonne automatisiert an volatilen Strompreisen ausrichten lässt (Konzeptvalidierung und algorithmischer Test). Es bestehen keine harten Amortisationsvorgaben oder wirtschaftliche Erlöserwartungen.
*   **Ziel-Automatisierungsgrad:** Angestrebt wird ein vollautomatischer Betrieb. Das System soll Preise selbstständig abrufen, den optimalen Fahrplan berechnen und die Schaltbefehle (Heizung Ein/Aus) automatisch an die SPS übergeben. Manuelle Dateneingaben oder manuelle KPI-Berechnungen sind im Soll-Konzept nicht vorgesehen; der Bediener agiert rein überwachend (Fahrplanfreigabe, Trigger für Re-Optimierung, KPI-Review). Die aktuell noch manuelle Preisbeschaffung wird als temporäre Implementierungslücke eingestuft.

#### Offene Punkte
*   Keine. Alle Fragen zur Benefit-Strategie und dem Betriebskonzept wurden vollständig geklärt.

#### Finale Anforderungsbewertung
Im Rahmen dieser Stage wurde die Vermarktungs- und Nutzenstrategie final bewertet und im Konsens mit dem Nutzer als fester Fokus für die nachfolgenden Phasen definiert:

*   **Ausgewählte Hauptstrategie-ID:** `benefit_strategy.variable_tariffs`
    *   **Status:** Erfüllt / Ausgewählt (als Demo-Case)
    *   **Begründung & Evidenz:** Der Nutzer wünscht explizit die Ausrichtung des Betriebs an variablen Preissignalen der Intraday-Börse („Wir wollen im Kleinen erproben, wie sich der Betrieb der Kolonne an den Strompreisen ausrichten lässt“). Da es sich um einen Demo-Case im Labor handelt, entfallen die harten Kriterien für eine produktive Vermarktung (wie ein realer variabler Stromliefervertrag). Das Hard Requirement der Verfügbarkeit/Nutzungsbereitschaft eines variablen Preissignals ist durch die Nutzung realer Intraday-Börsendaten softwareseitig erfüllt.
*   **Nicht anwendbare Strategien (ausgeschlossen):**
    *   `benefit_strategy.peak_load_shaving`: Nicht anwendbar. Spitzenlastkappung ist für die 200-W-Anlage im Laborbetrieb nicht relevant.
    *   `benefit_strategy.voltage_management` / `benefit_strategy.balancing_services` / `benefit_strategy.redispatch`: Nicht anwendbar. Netz- und Systemdienstleistungen sind aufgrund der geringen Leistung (weit unter der harten 1-MW-Grenze) und des reinen Demo-Charakters ausgeschlossen.
    *   `benefit_strategy.self_consumption`: Nicht anwendbar. Es ist keine eigene Erzeugungsanlage (z. B. PV) vor Ort vorhanden.
    *   `benefit_strategy.ppa_utilization`: Nicht anwendbar. Es existiert kein PPA-Vertrag.
    *   `benefit_strategy.day_ahead_trading` / `benefit_strategy.intraday_trading`: Nicht anwendbar. Echter, produktiver Börsenhandel wird mangels Leistung und Relevanz nicht durchgeführt; die Intraday-Preise dienen ausschließlich als passives Eingangssignal für die lokale Optimierung.
    *   `benefit_strategy.energy_savings`: Nicht anwendbar. Reine Energieeinsparung durch optimierte Planung ist nicht das Primärziel des elastischen Verschiebungsbetriebs.

---

## 3. Constraints (`constraints`)

*Aufbereitung: roher Tool-Call als Text persistiert, Nutztext entpackt.*

#### Erhobene Informationen und fachlicher Kontext
- **Thermische Constraints:** Das Aufheizen der Destillationskolonne dauert ca. 30 Minuten, wobei erst ab einer Kolonnenkopftemperatur von über 90 °C Produkt fließt. Die Abkühlung erfolgt exponentiell (im heißen Zustand ca. 1 °C/Min, nahe Raumtemperatur ca. 0,25 °C/Min). Die Produktionsrate hängt direkt von dieser Kolonnentemperatur ab.
- **Umgebungsbedingungen:** Wärmeverluste hängen von der Umgebungstemperatur im Labor ab. Für die Versuchsplanung wird von konstanten 20 °C Umgebungs- und Zulauftemperatur ausgegangen.
- **Betriebliche Constraints:** Es gilt eine Mindestproduktionsmenge von 480 ml Destillat pro 24 Stunden. Der Sumpfbehälter fasst zu Tagesbeginn 1,5 l, der Produktbehälter maximal 1,0 l. Das Befüllen und Entleeren der Behälter erfolgt jeweils außerhalb des eigentlichen Planungszeitraums (zwischen den Tageshorizonten).
- **Organisatorische Einschränkungen:** Keine. Es gibt keine Mindestlaufzeiten nach dem Einschalten und keine Einschränkungen bezüglich Betriebszeiten oder Aufsicht; ein durchgehender Betrieb über mehrere Tage ist möglich.
- **Sicherheitsrelevante Größen:** Einzig ein binärer Niveauschalter im Sumpfbehälter löst bei Bedarf eine SPS-Sicherheitsabschaltung aus. Weitere Größen wie Drücke werden nicht überwacht; Kühlung und Kondensator laufen konstant mit.
- **Prozess-Vorhersagbarkeit:** Sehr hoch. Die Rohstoffqualität (reines Leitungswasser) ist konstant. Bei Volllast liegt die elektrische Leistungsaufnahme stabil bei ca. 200 W (Heizung und Nebenaggregate getrennt messbar) und die Produktionsrate bei ca. 60 ml/h, sobald die Kolonne aufgeheizt ist.
- **Messtechnische Einschränkung für die Planung:** Es existiert keine kontinuierliche Füllstandsmessung in den Behältern. Die Füllstände müssen rein rechnerisch über Zu- und Abflüsse im Planungsmodell bilanziert werden.
- **Schnittstellen und Kopplung:** Keine starren Abhängigkeiten zu vor- oder nachgelagerten Prozessen dank physischer Puffer (Zulaufbehälter 1,5 l, Produktbehälter 1,0 l).

#### Offene Punkte
- Keine.

#### Finale Anforderungsbewertung
Diese Stage dient ausschließlich der Informationserhebung. Es wurden keine Einzelrequirements bewertet.

---

## 4. Sensors (`sensors`)

#### Erhobene Informationen und fachlicher Kontext
- **Energieverbrauchsmessung (User-Korrektur):** Die elektrische Leistungsaufnahme der Heizung und der Nebenaggregate wird zwar separat gemessen, diese Messwerte sind jedoch **nicht** in die SPS eingebunden. Die SPS arbeitet steuerungstechnisch rein mit Ein/Aus-Signalen und hat keinen Zugriff auf die Leistungsdaten. Eine dauerhafte Aufzeichnung oder Historisierung findet nicht statt.
- **Stoffströme (Zulauf & Produkt):** Weder der Leitungswasser-Zulauf noch der Produktstrom des Destillats werden sensorisch gemessen. Die Betriebsplanung stützt sich auf den rechnerischen Festwert von ca. 60 ml/h im aufgeheizten Zustand. Es fallen im Prozess keinerlei Abfall- oder Entsorgungsströme an.
- **Prozess- und Zustandsgrößen:** Die Temperaturen im Kolonnenkopf sowie im Kolonnensumpf werden kontinuierlich quantitativ gemessen. Der Zustand des Heizungsaktors (Ein/Aus) wird in der SPS nachgehalten.
- **Puffer und Speicher:** Der Füllstand des externen Produktbehälters (1,0 l, dedizierter stofflicher Speicher) wird nicht sensorisch gemessen. Der integrierte Sumpfbehälter (prozessintegrierter Puffer) verfügt lediglich über einen binären Niveauschalter, der bei Erreichen des Grenzwerts eine SPS-Sicherheitsabschaltung auslöst.
- **Umgebung & Rohstoffqualität:** Die Qualität des Rohstoffs (Leitungswasser) ist konstant und wird nicht gemessen. Die Laborumgebungstemperatur wird ebenfalls nicht gemessen; es wird planungsseitig mit einer konstanten Temperatur von 20 °C gearbeitet.

#### Offene Punkte
- Keine. Alle relevanten Fragen zur sensorischen Ausstattung wurden beantwortet und durch den Nutzer final korrigiert.

#### Finale Anforderungsbewertung
- **`sensors.material_storage_fill_level`**: Nicht erfüllt. Der Füllstand des externen Produktbehälters wird nicht kontinuierlich gemessen, sondern rechnerisch über Zu- und Abflüsse bilanziert.
- **`sensors.process_inherent_storage_state`**: Teilweise erfüllt. Die thermische Trägheit (Speicherkapazität) wird über die präzise, quantitative Erfassung der Kopf- und Sumpftemperatur gut abgebildet. Der prozessintegrierte Sumpfbehälter verfügt jedoch nur über eine binäre Niveauerfassung statt einer quantitativen Füllstandsmessung.
- **`sensors.energy_storage_state_of_charge`**: Nicht anwendbar. Am Standort existieren keine elektrischen oder thermischen Energiespeicher.
- **`sensors.storage_energy_flows`**: Nicht anwendbar. Da kein Energiespeicher vorhanden ist, entfällt die Messung von Speicher-Energieflüssen.
- **`sensors.energy_generation_measurement`**: Nicht anwendbar. Es ist keine eigene Energieerzeugung (wie PV oder BHKW) vorhanden.
- **`sensors.energy_consumption_measurement`**: Teilweise erfüllt. Die Leistungsaufnahme von Heizung und Nebenaggregaten wird zwar messtechnisch separat erfasst, ist aber nicht in die SPS/Steuerung eingebunden und steht für automatisierte flexible Operationen nicht direkt datentechnisch zur Verfügung.
- **`sensors.waste_flow_measurement`**: Nicht anwendbar. Im geschlossenen System fallen keine relevanten Abfall- oder Konzentratströme an.
- **`sensors.incoming_material_flow_measurement`**: Nicht anwendbar. Es liegen keine prozessualen Restriktionen bezüglich des Zulaufmediums vor, die eine kontinuierliche Durchflussmessung zwingend erfordern.
- **`sensors.product_flow_measurement`**: Nicht erfüllt. Der erzeugte Destillatfluss wird nicht messtechnisch erfasst; die Planung basiert auf der rechnerischen Annahme von ca. 60 ml/h im heißen Betriebszustand.
- **`sensors.actuator_position_tracking`**: Erfüllt. Der binäre Schaltzustand des Heizungsaktors (Ein/Aus) wird über die SPS nachgehalten, was für das Ein/Aus-Betriebskonzept der Anlage ausreichend ist.
- **`sensors.process_variable_measurement`**: Erfüllt. Die kritischen Prozesstemperaturen (Kolonnenkopf- und Sumpftemperatur) werden kontinuierlich und hochauflösend gemessen.
- **`sensors.state_variable_measurement`**: Erfüllt. Relevante Zustandsgrößen wie Temperaturen und der kritische Sumpf-Grenzfüllstand (via binärem Niveauschalter zur Sicherheitsabschaltung) werden erfasst.
- **`sensors.grid_state_measurement`**: Nicht anwendbar. Das System erbringt keine Netzdienstleistungen (reiner Demo-Case für lokale variable Stromtarife).
- **`sensors.other_physical_quantity_measurement`**: Nicht anwendbar. Es wurden keine weiteren physikalischen Größen identifiziert, die signifikanten Einfluss auf die Energiekonversion oder Flexibilität haben.
- **`sensors.material_quality_measurement`**: Nicht anwendbar. Das genutzte Leitungswasser weist eine konstante Qualität auf, weshalb keine sensorische Messung erforderlich ist.
- **`sensors.ambient_condition_measurement`**: Nicht erfüllt. Die Laborumgebungstemperatur, welche die thermischen Verluste der Kolonne beeinflusst, wird nicht sensorisch gemessen, sondern statisch mit 20 °C angenommen.

---

## 5. Operational Planning (`operational_planning`)

Hier ist die aktualisierte und korrigierte Zusammenfassung für diese Stage. Der Punkt zum Re-Planning wurde gemäß Ihrer Korrektur angepasst (vollautomatische Neuplanung im Zielkonzept, optionale manuelle Auslösung/Freigabe durch den Bediener).

#### Erhobene Informationen und fachlicher Kontext
- **Ist-Zustand der Betriebsplanung:** Aktuell werden für die Destillationskolonne keine proaktiven Betriebspläne oder Fahrpläne erstellt („Aktuell erstellen wir keine Betriebspläne“).
- **Soll-Konzept (Zielzustand für den Demo-Case):**
  - **Fahrplanerstellung:** Es ist ein proaktiver, kostenoptimierter Fahrplan vorgesehen, der festlegt, wann die Kolonne im Ein/Aus-Betrieb läuft, um günstige Intraday-Strompreisphasen auszunutzen.
  - **Spezifische Planungslogik:** Eine konkrete mathematische Methode (z. B. Optimierungsmodell wie MILP oder eine heuristische Regellogik) ist ausdrücklich noch nicht festgelegt oder entwickelt worden.
  - **Produktionsziele:** Der Fahrplan muss sicherstellen, dass das Mindestproduktionsziel von 480 ml Destillat pro 24 Stunden erreicht wird.
  - **Einhaltung von Systemgrenzen:** Der Fahrplan muss die Füllstände rechnerisch bilanzieren und mitführen. Es muss planerisch sichergestellt werden, dass der Sumpfbehälter nicht leerläuft (Vermeidung der SPS-Sicherheitsabschaltung durch den Niveauschalter) und der externe Produktbehälter (1,0 l) nicht überläuft.
  - **Energiekonversions- und Lastziele:** Es existieren keine Vorgaben zu maximalen Lastgrenzen, Netzanschlusslimits, Leistungspreisen oder Lastspitzenkappung.
  - **Re-Planning (Neuplanung):** Bei unvorhersehenen Abweichungen oder Ereignissen im Betrieb soll eine vollautomatische Re-Optimierung/Neuplanung stattfinden. Das manuelle Anstoßen einer Neuoptimierung oder das Freigeben des Fahrplans durch den Bediener sind rein optionale, überwachende Möglichkeiten und keine notwendigen Arbeitsschritte.
  - **Alternativen & Ziele:** Es wird ein einzelnes Optimierungsziel (Kostenminimierung) verfolgt. Die Erstellung mehrerer alternativer Fahrpläne zur Auswahl durch den Bediener ist nicht vorgesehen (es wird genau ein optimaler Plan generiert).

#### Offene Punkte
- Keine.

#### Finale Anforderungsbewertung
- **Requirement-ID:** `operational_planning.create_operating_plan`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Im aktuellen Zustand existiert kein Betriebs- oder Fahrplan („Aktuell erstellen wir keine Betriebspläne“). Für den Zielzustand ist jedoch ein proaktiver Fahrplan fest eingeplant.

- **Requirement-ID:** `operational_planning.respect_market_mechanisms`  
  **Status:** Nicht anwendbar  
  **Begründung & Evidenz:** Es findet keine aktive Marktteilnahme statt, die Intraday-Preise dienen lediglich als passives Eingangssignal (vgl. Benefit-Strategy: „eine produktive Marktteilnahme... ist nicht geplant“).

- **Requirement-ID:** `operational_planning.ensure_production_targets`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Da derzeit kein Fahrplan existiert, kann das Produktionsziel von 480 ml/24h planerisch noch nicht abgesichert werden.

- **Requirement-ID:** `operational_planning.ensure_energy_targets`  
  **Status:** Nicht anwendbar  
  **Begründung & Evidenz:** Für die Anlage existieren keinerlei vertragliche oder physikalische Energiebezugs- oder Lastgrenzen („Nein, solche Vorgaben gibt es bei uns nicht“).

- **Requirement-ID:** `operational_planning.keep_variables_within_limits`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Da aktuell kein Fahrplan berechnet wird, findet auch keine planerische Überwachung und Einhaltung der rechnerischen Behälterfüllstände statt.

- **Requirement-ID:** `operational_planning.optimize_target_quantity`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Ein Optimierungsalgorithmus zur Minimierung der Strombezugskosten existiert im aktuellen System noch nicht („es gibt bisher weder ein Optimierungsmodell noch eine Regellogik bei uns“).

- **Requirement-ID:** `operational_planning.suitable_planning_logic`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Die mathematische oder regelbasierte Logik zur automatischen Generierung des Fahrplans ist noch nicht definiert oder implementiert („Auf eine konkrete Methode haben wir uns noch nicht festgelegt“).

- **Requirement-ID:** `operational_planning.multi_objective_weighting`  
  **Status:** Nicht anwendbar  
  **Begründung & Evidenz:** Es wird im Zielkonzept ausschließlich ein einzelnes Optimierungsziel (Kostenminimierung) verfolgt.

- **Requirement-ID:** `operational_planning.replanning`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Da noch keine Fahrpläne vorliegen, ist eine automatisierte Neuplanung oder Anpassung bei Abweichungen im Ist-Zustand nicht möglich. Eine vollautomatische Ausführung ist für den Zielzustand definiert.

- **Requirement-ID:** `operational_planning.alternative_plans`  
  **Status:** Nicht anwendbar  
  **Begründung & Evidenz:** Der Anwender wünscht im Zielkonzept explizit keine Auswahl zwischen alternativen Plänen („Im Zielkonzept ist genau ein kostenoptimierter Fahrplan... vorgesehen“).

---

## 6. Planning Model (`planning_model`)

Hier ist die vollständige und konsistente Ersatz-Summary für die Stage **Planning Model**. Dieses Dokument dient als persistiertes Übergabeartefakt, das alle erhobenen Informationen, die mit dem Nutzer abgestimmten Bewertungen und die vollständige Liste der geforderten Requirement-IDs enthält.

---

### Stage-Summary: Planning Model (Ersatz-Summary)

#### Erhobene Informationen und fachlicher Kontext
* **Aktueller Status des Planungsmodells:** Für die Destillationskolonne im Labormaßstab existiert im aktuellen Ist-Zustand weder ein mathematisches oder logisches Planungsmodell (wie z. B. ein MILP-Modell) noch ein fertiges Konzept für dessen Entwicklung („Nein, wir haben weder ein Planungsmodell in der Entwicklung noch ein fertiges Konzept dafür“).
* **Zielkonzept für den Demo-Case:** Im geplanten Zielzustand soll ein proaktives, kostenoptimiertes Planungsmodell entwickelt werden, welches das Systemverhalten abbildet. Da dieses Modell jedoch noch nicht entworfen wurde, können Detailfragen zu dessen mathematischer Struktur oder den berücksichtigten Variablen im Ist-Zustand nicht positiv bestätigt werden. 
* **Skip-Logik-Anwendung:** Da die fundamentale Gatekeeper-Frage („Do you have a planning model...“) verneint wurde, wurden alle nachfolgenden Detailfragen der Checkliste zu spezifischen Modellierungseigenschaften (wie z. B. zu genauen Kostenstrukturen, Logistik- oder Personalkosten) für den Ist-Zustand gemäß den Vorgaben als „Nein“ gewertet und übersprungen.
* **Prozess- und Anlagendaten (Referenzwerte für die zukünftige Modellierung):**
  * *Heizleistung:* ca. 200 W im Ein/Aus-Betrieb.
  * *Thermische Trägheit:* ca. 30 Minuten Aufheizzeit bis zur Produktgewinnung (Kopftemperatur > 90 °C).
  * *Produktionsrate:* ca. 60 ml/h im aufgeheizten Zustand.
  * *Stoffliche Speicher:* Sumpfbehälter (Sicherheitsgrenze durch binären Niveauschalter) und externer Produktbehälter (1,0 l maximales Fassungsvermögen).
  * *Produktionsvorgabe:* Mindestens 480 ml Destillat pro 24 Stunden.

#### Offene Punkte
* Keine. Der Sachverhalt, dass im aktuellen Zustand kein Planungsmodell existiert, wurde vom Nutzer eindeutig bestätigt. Unbekannte oder nicht vorhandene Informationen gelten als vollständig geklärt und stellen keine offenen Rückfragen dar.

#### Finale Anforderungsbewertung

Jede der im formalen Katalog geforderten Requirement-IDs wurde auf Basis des Nutzergesprächs final bewertet. Da im Ist-Zustand kein Planungsmodell vorhanden ist, sind alle anwendbaren modellseitigen Anforderungen als **Nicht erfüllt** eingestuft.

##### 1. Nicht anwendbare Anforderungen

* **Requirement-ID:** `planning_model.energy_generation_relationship`
  * **Status:** Nicht anwendbar
  * **Begründung & Evidenz:** Die Destillationskolonne verbraucht ausschließlich elektrische Energie und erzeugt selbst keine Energie (vgl. Systemidentifikation: „keine eigene Erzeugungsanlage“).
* **Requirement-ID:** `planning_model.logistic_dependencies`
  * **Status:** Nicht anwendbar
  * **Begründung & Evidenz:** Es bestehen keine starren logistischen oder prozessualen Abhängigkeiten zu vor- oder nachgelagerten Prozessen am Laborstandort (vgl. Constraints: „keine starren Abhängigkeiten... dank physischer Puffer“).
* **Requirement-ID:** `planning_model.flexibility_revenue`
  * **Status:** Nicht anwendbar
  * **Begründung & Evidenz:** Eine aktive Marktteilnahme oder Erbringung von Netzdienstleistungen ist für den Demo-Case im Labor nicht vorgesehen (vgl. Benefit-Strategy: „eine produktive Marktteilnahme... ist nicht geplant“).

##### 2. Nicht erfüllte Anforderungen

* **Requirement-ID:** `planning_model.process_quality_relationship`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Ein Planungsmodell zur Abbildung der Beziehung zwischen Qualitätsindikatoren und dem Energiebedarf ist nicht vorhanden („Nein, wir haben weder ein Planungsmodell in der Entwicklung...“).
* **Requirement-ID:** `planning_model.production_rate_relationship`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Der verfahrenstechnische Zusammenhang zwischen der Destillat-Produktionsrate (ca. 60 ml/h) und der Leistungsaufnahme (ca. 200 W) wird mangels eines Planungsmodells im Ist-Zustand nicht rechnerisch abgebildet.
* **Requirement-ID:** `planning_model.external_factors`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Der Einfluss externer Faktoren (wie der Labor-Umgebungstemperatur auf die thermischen Verluste der Kolonne) wird mangels eines Planungsmodells planerisch nicht berücksichtigt.
* **Requirement-ID:** `planning_model.discrete_operational_states`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Die diskreten Zustände der Anlage (Ein/Aus-Betrieb, Aufheizphase) sind mangels eines Planungsmodells nicht mathematisch hinterlegt.
* **Requirement-ID:** `planning_model.state_sequences`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Zulässige Abfolgen der Betriebszustände (z. B. dass dem Betrieb zwingend eine Aufheizphase vorausgehen muss) sind planerisch nicht definiert.
* **Requirement-ID:** `planning_model.transition_conditions`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Logische oder physikalische Bedingungen für Zustandsübergänge (z. B. Erreichen der Kopftemperatur von 90 °C vor dem Übergang in den Produktfluss) sind nicht im Modell hinterlegt.
* **Requirement-ID:** `planning_model.state_durations`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Zeitliche Mindest- oder Maximallimits für Betriebszustände werden mangels Modells planerisch nicht berücksichtigt.
* **Requirement-ID:** `planning_model.thermal_dynamics`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Die thermische Trägheit (exponentielle Abkühlung, Aufheizkurve) ist für den Betrieb hochgradig relevant, wird jedoch im Ist-Zustand nicht modelliert.
* **Requirement-ID:** `planning_model.storage_state`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Die Füllstände des integrierten Sumpfbehälters und des externen Produktbehälters (1,0 l) werden mangels eines Planungsmodells nicht bilanziert.
* **Requirement-ID:** `planning_model.greenhouse_gas_emissions`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Eine Überwachung oder Minimierung von Treibhausgasen ist mangels Modells nicht implementiert (zudem für den reinen Kosten-Demo-Case primär nicht im Fokus).
* **Requirement-ID:** `planning_model.production_volume`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Die Absicherung der Mindestproduktionsmenge von 480 ml Destillat pro 24 Stunden wird im Ist-Zustand planerisch nicht kontrolliert.
* **Requirement-ID:** `planning_model.operational_boundaries`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Physikalische Betriebsgrenzen (wie die maximalen Behälterkapazitäten von 1,5 l bzw. 1,0 l) werden planerisch nicht überwacht.
* **Requirement-ID:** `planning_model.relevant_variable_costs`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Eine flexible, kostenoptimierte Betriebsplanung unter Berücksichtigung variabler Kostenfaktoren existiert mangels Modells nicht.
* **Requirement-ID:** `planning_model.capital_costs`
  * **Status:** Nicht erfüllt (Optional)
  * **Begründung & Evidenz:** Investitions- und Kapitalkosten werden im operativen Planungshorizont des Demo-Cases nicht betrachtet.
* **Requirement-ID:** `planning_model.logistics_costs`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Da im System keine Abfälle oder Entsorgungsströme anfallen, sind Logistikkosten im Modell nicht abgebildet.
* **Requirement-ID:** `planning_model.capacity_charges`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Lastspitzen- oder Leistungspreisentgelte sind für die Laboranlage nicht relevant und werden planerisch nicht modelliert.
* **Requirement-ID:** `planning_model.salary_costs`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Personalkosten oder Schichtzulagen ändern sich durch den flexiblen Laborbetrieb nicht und werden planerisch nicht erfasst.
* **Requirement-ID:** `planning_model.emission_costs`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** CO2- oder Emissionszertifikatskosten werden im Modell nicht abgebildet.
* **Requirement-ID:** `planning_model.production_media_costs`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Kosten für zusätzliche Betriebsmedien (wie z. B. Druckluft) sind für die Anlage nicht relevant und werden nicht abgebildet.
* **Requirement-ID:** `planning_model.material_costs`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Rohstoffkosten (Leitungswasser) sind konstant und fließen nicht in die flexible Planung ein.
* **Requirement-ID:** `planning_model.energy_carrier_costs`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Die zeitlich variablen Stromkosten der kontinuierlichen Intraday-Börse sollen im Zielzustand das primäre Preissignal darstellen, werden jedoch mangels Modells im aktuellen Zustand nicht berücksichtigt.
* **Requirement-ID:** `planning_model.maintenance_costs`
  * **Status:** Nicht erfüllt
  * **Begründung & Evidenz:** Erhöhte Wartungs- oder Instandhaltungskosten durch häufigeres An- und Abfahren der Heizung werden planerisch im Ist-Zustand nicht berücksichtigt.

---

## 7. Execution (`execution`)

*Aufbereitung: roher Tool-Call als Text persistiert, Nutztext entpackt.*

#### Erhobene Informationen und fachlicher Kontext
- **Soll-Konzept (Zielzustand):** Für den Demo-Case der Destillationskolonne im Labormaßstab ist ein proaktiver, vollautomatischer Betrieb geplant. Das System soll die berechneten Fahrpläne selbstständig in konkrete Schaltbefehle (Heizung Ein/Aus) übersetzen und diese automatisch an die SPS übertragen, ohne dass der Bediener manuell eingreifen muss. Der Bediener agiert rein überwachend.
- **Umgang mit Abweichungen im Soll-Konzept:** Bei relevanten Abweichungen zwischen dem optimierten Fahrplan und den realen Messwerten im laufenden Betrieb soll das System automatisch eine Neuplanung (Re-Planning) anstoßen. Optional kann der Bediener eine solche Neuoptimierung auch manuell triggern. Interne Flexibilitätsabrufe werden nicht erzeugt; es wird direkt neu geplant.
- **Ist-Zustand der Steuerung (User-Ergänzung):** Aktuell erlaubt das laufende SPS-Programm keine externe Werteübergabe oder das direkte Beschreiben von außen. Es ist derzeit lediglich möglich, das Programm als Ganzes zu starten oder zu beenden. Einzelne Aktorwerte (wie die Heizung) lassen sich im laufenden Betrieb nur manuell über das Forcen in der SPS-Entwicklungsumgebung auf dem Labor-PC verändern.

#### Offene Punkte
- Keine.

#### Finale Anforderungsbewertung

##### 1. Nicht anwendbare Anforderungen
- **Requirement-ID:** `execution.distribute_reactive_flex_calls`
  - **Status:** Nicht anwendbar
  - **Begründung & Evidenz:** Das System verfolgt einen rein proaktiven Ansatz (Fahrplanoptimierung basierend auf Intraday-Preisen, vgl. Stage Benefit Strategy), weshalb Anforderungen an rein reaktive Flexibilitätsabrufe nicht zutreffen.

##### 2. Nicht erfüllte Anforderungen
- **Requirement-ID:** `execution.replan_or_internal_flex_call`
  - **Status:** Nicht erfüllt
  - **Begründung & Evidenz:** Da im aktuellen System noch keine Fahrpläne vorliegen (vgl. Stage Operational Planning), ist auch eine automatische Abweichungsanalyse mit anschließender Neuplanung im Ist-Zustand nicht aktiv, obwohl diese im Zielzustand vollautomatisch erfolgen soll.
- **Requirement-ID:** `execution.generate_accurate_control_commands`
  - **Status:** Nicht erfüllt
  - **Begründung & Evidenz:** Da derzeit keine Fahrpläne berechnet werden, erfolgt im Ist-Zustand auch keine Generierung von entsprechenden Steuerbefehlen für die physische Kolonne.
- **Requirement-ID:** `execution.automate_control_command_generation`
  - **Status:** Nicht erfüllt
  - **Begründung & Evidenz:** Eine automatisierte Generierung von Steuerbefehlen auf Basis von Fahrplänen ist im aktuellen Zustand nicht implementiert, da das Gesamtsystem noch aufgebaut wird.
- **Requirement-ID:** `execution.send_commands_to_control_system`
  - **Status:** Nicht erfüllt
  - **Begründung & Evidenz:** Es werden im aktuellen Betrieb keine fahrplanbasierten Steuerbefehle an die SPS der Anlage übermittelt. Zudem lässt die SPS-Software aktuell technisch noch kein Beschreiben von außen zu.
- **Requirement-ID:** `execution.send_commands_at_appropriate_times`
  - **Status:** Nicht erfüllt
  - **Begründung & Evidenz:** Eine zeitlich präzise, automatisierte Übermittlung von Fahrplanbefehlen existiert im aktuellen Ist-Zustand noch nicht.

---

## 8. Forecast (`forecast`)

*Aufbereitung: roher Tool-Call als Text persistiert, Nutztext entpackt.*

#### Erhobene Informationen und fachlicher Kontext
- **Ist-Zustand der Prognosenutzung:** Für den Betrieb der Destillationskolonne werden im aktuellen Zustand keine automatisierten Prognosen (weder Last-, Erzeugungs-, Wetter- noch Bedarfsprognosen) eingesetzt.
- **Strompreisdaten als Preissignal:** Für die geplante proaktive Fahrplanoptimierung an variablen Stromtarifen (Soll-Konzept) werden die realen Preise der kontinuierlichen Intraday-Börse genutzt. Die Beschaffung dieser Daten erfolgt im Ist-Zustand jedoch ausschließlich manuell („von Hand beim Börsenbetreiber“).
- **Relevanz anderer Prognosegrößen:** Aufgrund der Laborumgebung (konstante 20 °C Umgebungs- und Zulauftemperatur), der Rohstoffeigenschaften (konstante Qualität von Leitungswasser) und der Systemgrenzen (keine eigene Energieerzeugung, keine starren logistischen Kopplungen vor oder nach der Anlage) sind weitere Prognosen für den geplanten Betrieb nicht erforderlich.

#### Offene Punkte
- Keine. Die Abwesenheit automatisierter Prognosesysteme und die manuelle Beschaffung der Intraday-Preise wurden vom Nutzer bestätigt.

#### Finale Anforderungsbewertung

##### 1. Teilweise erfüllte Anforderungen
- **Requirement-ID:** `forecast.energy_and_market_prices`
  - **Status:** Teilweise erfüllt
  - **Begründung & Evidenz:** Für die Optimierung an variablen Stromtarifen werden zeitlich aufgelöste Strompreisdaten benötigt. Diese Daten sind zwar prinzipiell verfügbar, der Abruf erfolgt im Ist-Zustand jedoch rein manuell („Die Intraday-Preise holen wir uns bisher von Hand beim Börsenbetreiber“). Ein automatisierter Datenimport (z. B. via API) für den vollautomatischen Zielbetrieb ist noch nicht implementiert.

##### 2. Nicht anwendbare Anforderungen
- **Requirement-ID:** `forecast.market_participation_load`
  - **Status:** Nicht anwendbar
  - **Begründung & Evidenz:** Es erfolgt keine aktive Teilnahme an Energie- oder Systemdienstleistungsmärkten, die eine Übermittlung von Lastprognosen erfordert; die Preise dienen nur als passiver Optimierungs-Input.
- **Requirement-ID:** `forecast.self_generation_load`
  - **Status:** Nicht anwendbar
  - **Begründung & Evidenz:** Es ist keine eigene Erzeugungsanlage vorhanden, weshalb keine Maximierung des Eigenverbrauchs stattfindet.
- **Requirement-ID:** `forecast.peak_load_shaving_load`
  - **Status:** Nicht anwendbar
  - **Begründung & Evidenz:** Peak Load Shaving ist für den Laborbetrieb der 200-W-Anlage kein Ziel.
- **Requirement-ID:** `forecast.external_actor_load`
  - **Status:** Nicht anwendbar
  - **Begründung & Evidenz:** Es existiert keine Kooperation mit externen Akteuren, die Lastprognosen anfordern.
- **Requirement-ID:** `forecast.variable_renewable_generation`
  - **Status:** Nicht anwendbar
  - **Begründung & Evidenz:** Es gibt keine eigene Erzeugung aus fluktuierenden erneuerbaren Energien am Standort.
- **Requirement-ID:** `forecast.downstream_production_volume`
  - **Status:** Nicht anwendbar
  - **Begründung & Evidenz:** Es bestehen keine starren logistischen Abhängigkeiten zu nachgelagerten Prozessen.
- **Requirement-ID:** `forecast.upstream_material_flow`
  - **Status:** Nicht anwendbar
  - **Begründung & Evidenz:** Es bestehen keine starren logistischen Abhängigkeiten zu vorgelagerten Prozessen.
- **Requirement-ID:** `forecast.ambient_and_weather_conditions`
  - **Status:** Nicht anwendbar
  - **Begründung & Evidenz:** Die Anlage steht in einer temperaturbeständigen Laborumgebung; die Planung arbeitet mit konstanten 20 °C.
- **Requirement-ID:** `forecast.incoming_material_quality`
  - **Status:** Nicht anwendbar
  - **Begründung & Evidenz:** Als Rohstoff dient reines Leitungswasser mit konstanter Qualität; eine Qualitätsschätzung ist nicht erforderlich.

---

## 9. Simulation (`simulation`)

*Aufbereitung: JSON-Tool-Argument als Text persistiert, Nutztext entpackt.*

#### Erhobene Informationen und fachlicher Kontext
- **Keine Simulationsnutzung:** Für die Destillationskolonne im Labormaßstab werden im aktuellen Zustand keinerlei Simulationen eingesetzt (weder für die Betriebsvorbereitung, noch zur Entwicklung oder zur Analyse von Systemverlusten).
- **Prozess-Vorhersagbarkeit:** Die thermodynamischen Zusammenhänge, Aufheizzeiten (ca. 30 Min) und Produktionsraten (ca. 60 ml/h) sind gut bekannt und hochgradig vorhersagbar. 
- **Betriebskonzept:** Im Zielbetrieb wird über das zukünftige Planungsmodell genau ein optimaler Fahrplan berechnet; es gibt keine alternativen Pfade oder komplexen operativen Handlungsoptionen, die vorab simuliert und bewertet werden müssten.

#### Offene Punkte
- Keine.

#### Finale Anforderungsbewertung

- **Requirement-ID:** `simulation.development_testing`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Der Nutzer nutzt keine Simulationen („Nein, Simulationen setzen wir für die Kolonne nicht ein“), weshalb auch kein Testen von Planungsmodellen oder Ausführungskomponenten gegen ein Simulationsmodell während der Entwicklung stattfindet.

- **Requirement-ID:** `simulation.predeployment_feasibility`  
  **Status:** Nicht anwendbar  
  **Begründung & Evidenz:** Da die Anlage im Laborbetrieb hochgradig vorhersagbar ist und im Zielkonzept genau ein eindeutiger Fahrplan ohne alternative Handlungspfade berechnet wird, ist eine simulationstechnische Vorab-Validierung von Betriebsplänen nicht erforderlich.

- **Requirement-ID:** `simulation.process_understanding`  
  **Status:** Nicht anwendbar  
  **Begründung & Evidenz:** Das physikalische Verhalten und die Energieverluste des Systems sind bereits vollständig verstanden und deterministisch beschreibbar (vgl. Constraints: „Prozess-Vorhersagbarkeit: Sehr hoch“), weshalb keine Simulationen zur Erhöhung des Prozessverständnisses benötigt werden.

---

## 10. Data & Information Management (`data_and_information_management`)

*Aufbereitung: roher Tool-Call als Text persistiert, Nutztext entpackt.*

#### Erhobene Informationen und fachlicher Kontext
- **Ist-Zustand des Datenmanagements:** Es existiert keine zentrale Integrationskomponente (wie eine Middleware, ein IoT-Gateway oder ein Datenbus). Der Datenaustausch läuft punktuell über einen zentralen PC (SPS-Programmier-PC).
- **Datenzugriff & Schnittstellen:** 
  - Der zentrale PC kann auf lokale Dateien und die SPS-Entwicklungsumgebung zugreifen.
  - Externe Strompreisdaten sind datentechnisch isoliert; es gibt keinen maschinenlesbaren Zugang, und die Daten müssen manuell übertragen werden.
  - Es ist technisch kein automatisierter Schreibzugriff von außen auf das laufende SPS-Programm möglich, um beispielsweise Aktorwerte oder Fahrplanbefehle zu übergeben.
- **Semantik & Interoperabilität:** Es existiert keine formal definierte Semantik für die ausgetauschten Daten. Schnittstellen-Standards wie OPC UA (obwohl herstellerseitig auf der SPS vorhanden), ISA-88/95 oder Verwaltungsschalen (Asset Administration Shell) werden nicht genutzt. Der Zugriff auf Sensor- und Aktorwerte erfolgt direkt über die SPS-Entwicklungsumgebung.
- **Datenverteilung:** Es gibt keine Mechanismen, zeitlichen Trigger oder Ablaufroutinen, die eine zeitgerechte Verteilung der Daten absichern. Der interne Austausch erfolgt auf Best-Effort-Basis ohne zugesicherte Verfügbarkeit.

#### Offene Punkte
- Keine.

#### Finale Anforderungsbewertung

- **Requirement-ID:** `data_and_information_management.managed_data_exchange`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Für das vollautomatische Betriebskonzept fehlt eine koordinierende Integrationskomponente. Der Nutzer bestätigt: „Eine zentrale Komponente für Datenrouting oder Integration haben wir nicht, also keine Middleware, kein Gateway und keinen Datenbus.“

- **Requirement-ID:** `data_and_information_management.semantic_interoperability`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Es gibt keine einheitlich definierte Datenbedeutung im System. Der Nutzer erklärt: „Eine formal definierte Semantik für die ausgetauschten Daten gibt es bei uns damit nicht.“

- **Requirement-ID:** `data_and_information_management.correct_distribution`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Die zeitgerechte Verteilung der Betriebsdaten ist weder planerisch noch technisch abgesichert. Der Nutzer führt aus: „Dafür gibt es bei uns bisher nichts Festgelegtes, weder zeitliche Trigger noch Ablaufroutinen. Der interne Datenaustausch läuft auf Best-Effort-Basis...“

- **Requirement-ID:** `data_and_information_management.component_access`  
  **Status:** Teilweise erfüllt  
  **Begründung & Evidenz:** Der zentrale PC kann zwar auf lokale Dateien und SPS-Werte lesend zugreifen („Auf die SPS-Werte und die lokal abgelegte Dateien kommt der zentrale PC heran“), jedoch sind externe Strompreise datentechnisch isoliert („Dafür hat der PC keinen maschinenlesbaren Zugang“) und ein automatisierter Schreibzugriff auf das laufende SPS-Programm ist unmöglich („dass sich in das laufende SPS-Programm von außen keine Werte schreiben lassen“).

---

## 11. Analytics (`analytics`)

*Aufbereitung: roher Tool-Call als Text persistiert, Nutztext entpackt.*

#### Erhobene Informationen und fachlicher Kontext
- **Ist-Zustand der Auswertungen:** Für den Betrieb der Destillationskolonne werden im aktuellen Zustand keine Soll-Ist-Vergleiche, Abweichungsanalysen oder Nutzenquantifizierungen durchgeführt („Nein, das machen wir bisher nicht“).
- **Prozess- und Sensoreinschränkungen:** Da weder Durchfluss- noch Füllstandsmessungen für das Destillat vorhanden sind, kann das Produktionsvolumen im Betrieb nicht direkt messtechnisch erfasst werden. Es existiert lediglich der rechnerische Festwert von ca. 60 ml/h im aufgeheizten Zustand.
- **Kosten- und Betriebsfaktoren:** Für den Betrieb der Kolonne sind die Stromkosten der einzige variable Kostenfaktor. Andere Faktoren wie Personal, Wartung oder Wasser sind konstant bzw. irrelevant („Stromkosten sind die einzigen variablen Kosten. Wasser, Wartung, Verschleiß... irrelevant“). Ökologische Ziele oder Berichterstattungen (z. B. CO₂-Reduktion) spielen keine Rolle.
- **Soll-Konzept & konkrete KPIs für den Demo-Case (User-Ergänzung):** Das zukünftige Auswertungskonzept sieht eine quantitative Bewertung des flexiblen Betriebs vor. Hierfür wurden konkrete Kennzahlen definiert:
  - Stromkosten pro Tag
  - Stromkosten pro Liter
  - Produziertes Volumen pro Tag
  - Erfüllung des Produktionsziels (480 ml / 24h)
  - Vergleich von geplantem und gemessenem Energieverbrauch sowie geplantem und gemessenem Produktionsvolumen (Soll-Ist-Vergleiche)
  - Als Referenzfall (Baseline) dient der herkömmliche Betrieb zu den frühestmöglichen Zeitpunkten ohne Preisoptimierung. Alternative Fahrpläne sind im Zielkonzept nicht vorgesehen.

#### Offene Punkte
- Keine. Alle Fragen zur Analytics-Stage wurden vollständig beantwortet.

#### Finale Anforderungsbewertung

##### 1. Nicht erfüllte Anforderungen
- **Requirement-ID:** `analytics.plan_actual_execution_accuracy`
  - **Status:** Nicht erfüllt
  - **Begründung & Evidenz:** Im aktuellen Zustand existiert kein fahrplanbasierter Soll-Ist-Vergleich, da noch keine Fahrpläne vorliegen.
- **Requirement-ID:** `analytics.real_time`
  - **Status:** Nicht erfüllt
  - **Begründung & Evidenz:** Da keine Abweichungsanalyse stattfindet, erfolgt diese auch nicht in Echtzeit.
- **Requirement-ID:** `analytics.energy_plan_actual`
  - **Status:** Nicht erfüllt
  - **Begründung & Evidenz:** Ein geplanter vs. gemessener Abgleich des Energieverbrauchs ist im Ist-Zustand nicht implementiert.
- **Requirement-ID:** `analytics.production_plan_actual`
  - **Status:** Nicht erfüllt
  - **Begründung & Evidenz:** Ein fahrplanbasierter Abgleich des Produktionsvolumens wird aktuell mangels Fahrplänen und Mengensensorik nicht durchgeführt.
- **Requirement-ID:** `analytics.quality_plan_actual`
  - **Status:** Nicht erfüllt
  - **Begründung & Evidenz:** Prozessqualitätsindikatoren werden planerisch nicht abgeglichen.
- **Requirement-ID:** `analytics.deviation_detection`
  - **Status:** Nicht erfüllt
  - **Begründung & Evidenz:** Eine automatisierte Erkennung von Fahrplanabweichungen existiert derzeit nicht.
- **Requirement-ID:** `analytics.operator_notification`
  - **Status:** Nicht erfüllt
  - **Begründung & Evidenz:** Mangels Abweichungsanalyse erfolgt keine automatisierte Bedienerbenachrichtigung.
- **Requirement-ID:** `analytics.quantify_benefits_and_drawbacks`
  - **Status:** Nicht erfüllt
  - **Begründung & Evidenz:** Vor- und Nachteile des flexiblen Betriebs werden im Ist-Zustand noch nicht quantifiziert.
- **Requirement-ID:** `analytics.financial_benefit`
  - **Status:** Nicht erfüllt
  - **Begründung & Evidenz:** Die finanziellen Vorteile des flexiblen Betriebs werden im Ist-Zustand nicht ermittelt, sind aber für das künftige Soll-Konzept fest eingeplant.
- **Requirement-ID:** `analytics.energy_cost`
  - **Status:** Nicht erfüllt
  - **Begründung & Evidenz:** Die reinen Energiekosten werden derzeit noch nicht quantifiziert oder erfasst.
- **Requirement-ID:** `analytics.production_volume`
  - **Status:** Nicht erfüllt
  - **Begründung & Evidenz:** Eine messtechnische Erfassung und Quantifizierung des realisierten Produktionsvolumens findet im aktuellen Betrieb nicht statt.

##### 2. Nicht anwendbare Anforderungen
- **Requirement-ID:** `analytics.generation_plan_actual`
  - **Status:** Nicht anwendbar
  - **Begründung & Evidenz:** Es existiert keine eigene Energieerzeugungsanlage am Standort (vgl. Systemidentifikation).
- **Requirement-ID:** `analytics.other_cost_factors`
  - **Status:** Nicht anwendbar
  - **Begründung & Evidenz:** Sonstige Kosten wie Wartung oder Personal sind konstant oder irrelevant und fließen nicht in die Bewertung ein.
- **Requirement-ID:** `analytics.ecological_benefit`
  - **Status:** Nicht anwendbar
  - **Begründung & Evidenz:** Ökologische Reporting-Ziele oder CO2-Einsparungen sind für den Demo-Case nicht relevant.
- **Requirement-ID:** `analytics.compare_alternative_plans`
  - **Status:** Nicht anwendbar
  - **Begründung & Evidenz:** Das Betriebskonzept sieht keine Erstellung oder Bewertung alternativer Fahrpläne vor.

---

## 12. Human Machine Interface (HMI) (`human_machine_interface`)

*Aufbereitung: JSON-Tool-Argument als Text persistiert, Nutztext entpackt.*

#### Erhobene Informationen und fachlicher Kontext
- **Ist-Zustand des HMI:** Für die Destillationskolonne im Labormaßstab existiert im aktuellen Zustand kein Human-Machine-Interface (HMI), kein Steuerungs-Dashboard und keine sonstige grafische Benutzeroberfläche zur Bedienung oder Überwachung.
- **Aktuelle Interaktion:** Das Auslesen von Sensor- und Messwerten sowie das manuelle Setzen von Sollwerten und Aktorzuständen erfolgt im laufenden Betrieb direkt über die herstellereigene SPS-Entwicklungsumgebung auf dem angeschlossenen Labor-PC („Sollwerte und Sensorwerte lesen und setzen wir im Betrieb über die SPS-Entwicklungsumgebung“).
- **Zielkonzept:** Für den automatisierten Demo-Case soll der Bediener eine überwachende Rolle einnehmen (z. B. Fahrplanfreigabe, manueller Trigger für Re-Optimierung, KPI-Review). Die dafür benötigte anwenderfreundliche Schnittstelle ist im Ist-Zustand jedoch noch nicht konzipiert oder implementiert.
- **Skip-Logik-Anwendung:** Da die fundamentale Einstiegsfrage nach dem Vorhandensein eines HMIs verneint wurde, wurden alle nachgelagerten Detailfragen der Checkliste für den Ist-Zustand als nicht erfüllt übersprungen.

#### Offene Punkte
- Keine. Der Sachverhalt, dass kein HMI existiert, wurde vom Nutzer eindeutig bestätigt.

#### Finale Anforderungsbewertung

##### 1. Nicht anwendbare Anforderungen
- **Requirement-ID:** `human_machine_interface.display_flexibility`  
  **Status:** Nicht anwendbar  
  **Begründung & Evidenz:** Das System verfolgt einen rein proaktiven Ansatz zur Fahrplanoptimierung (Kostenminimierung anhand variabler Stromtarife, vgl. Stage Benefit Strategy). Anforderungen zur Darstellung aktueller/prognostizierter Energieflexibilität für reaktive Abrufe sind daher nicht relevant.

##### 2. Nicht erfüllte Anforderungen
- **Requirement-ID:** `human_machine_interface.flexibility_user_input`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Es existiert kein HMI zur Entgegennahme von Benutzereingaben bezüglich des energieflexiblen Betriebs („Nein, ein HMI gibt es bei uns nicht“).
- **Requirement-ID:** `human_machine_interface.user_control_commands`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Die Eingabe von Steuerbefehlen erfolgt mangels HMI direkt über das Programmiertool der SPS („Sollwerte und Sensorwerte lesen und setzen wir im Betrieb über die SPS-Entwicklungsumgebung“).
- **Requirement-ID:** `human_machine_interface.configure_planning`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Die Konfiguration der proaktiven Betriebsplanung (z. B. Planungshorizonte) über eine Oberfläche ist nicht möglich, da kein HMI existiert.
- **Requirement-ID:** `human_machine_interface.adjust_operational_goals`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Betriebliche Ziele wie die tägliche Mindestproduktionsmenge von 480 ml können mangels HMI nicht über ein Interface angepasst werden.
- **Requirement-ID:** `human_machine_interface.adjust_model_parameters`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Da kein HMI vorhanden ist, können Parameter des Planungsmodells (z. B. Behältergrenzen) nicht benutzerfreundlich angepasst werden.
- **Requirement-ID:** `human_machine_interface.trigger_planning`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Ein manuelles Anstoßen oder Re-Planen der Betriebsplanung ist über kein HMI möglich.
- **Requirement-ID:** `human_machine_interface.save_information`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Es existiert keine Exportfunktion für Berichte oder Daten (z. B. CSV, PDF) auf einer Bedienoberfläche.
- **Requirement-ID:** `human_machine_interface.display_measurements`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Relevante Messwerte (z. B. Kolonnentemperaturen) werden im Programmiertool der SPS und nicht auf einem anwenderfreundlichen HMI visualisiert.
- **Requirement-ID:** `human_machine_interface.display_external_information`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Externe Informationen wie die für den Betrieb genutzten Intraday-Strompreise werden auf keinem HMI angezeigt.
- **Requirement-ID:** `human_machine_interface.display_operating_plan`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Da kein HMI vorhanden ist, kann der geplante, kostenoptimierte Fahrplan im Betrieb nicht visualisiert werden.
- **Requirement-ID:** `human_machine_interface.display_forecasts`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Strompreisprognosen (Intraday-Börsenpreise) können mangels HMI nicht grafisch dargestellt werden.
- **Requirement-ID:** `human_machine_interface.display_kpis`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Die im Zielkonzept definierten Kennzahlen (z. B. Stromkosten pro Liter Destillat) werden im Ist-Zustand auf keinem HMI angezeigt.
- **Requirement-ID:** `human_machine_interface.display_benefits_and_drawbacks`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Eine Gegenüberstellung von finanziellen Vor- und Nachteilen des flexiblen Betriebs findet mangels HMI-Plattform nicht statt.

---

## 13. External Interfaces / Communication (`communication`)

*Aufbereitung: JSON-Tool-Argument als Text persistiert, Nutztext entpackt.*

#### Erhobene Informationen und fachlicher Kontext
- **Einbindung externer Akteure:** Es sind keine externen Akteure wie Netzbetreiber, Aggregatoren oder Vermarkter aktiv in den Anwendungsfall eingebunden. Eine aktive Marktteilnahme findet nicht statt; das System agiert rein passiv als Empfänger eines Preissignals.
- **Schnittstelle nach außen (Preissignal):** Für die geplante proaktive Fahrplanoptimierung werden die realen Preise der kontinuierlichen Intraday-Börse herangezogen. Im aktuellen Ist-Zustand erfolgt dieser Import manuell. Im geplanten Zielkonzept ist ein automatischer, maschinenlesbarer Abruf fest vorgesehen; auf eine konkrete technische Schnittstellenart (z. B. REST-API) wurde sich jedoch noch nicht festgelegt.
- **Interne IT/OT-Kommunikation:** Der Datenaustausch zwischen den internen IT/OT-Komponenten (SPS, Betriebsplanung etc.) erfolgt im aktuellen Zustand unreguliert auf Best-Effort-Basis ohne zugesicherte Verfügbarkeit. Es existiert kein konkretes Protokoll- oder Kopplungskonzept (z. B. via OPC UA, Modbus oder REST), um den sicheren Datenfluss im Betrieb dauerhaft zu gewährleisten.

#### Offene Punkte
- Keine. Alle relevanten Fragen zur Kommunikationsinfrastruktur wurden vollständig geklärt.

#### Finale Anforderungsbewertung

- **Requirement-ID:** `communication.external_actor_exchange`  
  **Status:** Teilweise erfüllt  
  **Begründung & Evidenz:** Der automatisierte Import der externen Intraday-Strompreise ist im Zielkonzept fest eingeplant („im Zielkonzept sollen die Preisdaten automatisch und maschinenlesbar beim System ankommen“). Eine konkrete technische Ausgestaltung existiert jedoch noch nicht, und aktuell erfolgt der Import rein manuell.

- **Requirement-ID:** `communication.internal_component_exchange`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Es gibt im Ist-Zustand kein Kopplungskonzept für die IT/OT-Komponenten. Der Nutzer bestätigt: „Dazu haben wir noch keine Festlegung getroffen, weder auf ein Protokoll noch auf eine Lösung, wie der Austausch dauerhaft sichergestellt wird. Der interne Datenaustausch läuft bei uns heute auf Best-Effort-Basis ohne zugesicherte Verfügbarkeit.“

- **Requirement-ID:** `communication.market_bids`  
  **Status:** Nicht anwendbar  
  **Begründung & Evidenz:** Es findet keine aktive Marktteilnahme (z. B. Gebotsabgabe) statt; das Preissignal dient lediglich der passiven lokalen Fahrplanoptimierung (vgl. Benefit Strategy).

- **Requirement-ID:** `communication.communicate_load_and_flexibility_forecasts`  
  **Status:** Nicht anwendbar  
  **Begründung & Evidenz:** Es sind keine externen Partner oder Akteure in den Laborbetrieb eingebunden, die die Übermittlung von Lastprognosen oder Flexibilitätspotenzialen verlangen.

- **Requirement-ID:** `communication.receive_grid_operator_calls`  
  **Status:** Nicht anwendbar  
  **Begründung & Evidenz:** Die Bereitstellung von Netzdienstleistungen (Grid Services) ist für die 200-W-Laboranlage ausgeschlossen; es werden keine Signale vom Netzbetreiber empfangen.

- **Requirement-ID:** `communication.receive_aggregator_calls`  
  **Status:** Nicht anwendbar  
  **Begründung & Evidenz:** Es ist kein Aggregator oder ähnlicher Dienstleister in den Anwendungsfall eingebunden.

---

## 14. Data Storage (`data_storage`)

*Aufbereitung: roher Tool-Call als Text persistiert, Nutztext entpackt.*

#### Erhobene Informationen und fachlicher Kontext
- **Aktueller Status der Datenaufzeichnung:** Für die Destillationskolonne im Labormaßstab existiert im aktuellen Ist-Zustand keine kontinuierliche oder dauerhafte Datenaufzeichnung. Es ist weder eine relationale Datenbank, eine NoSQL-Datenbank noch ein industrielles Historian-System vorhanden.
- **Datenzugriff im Ist-Zustand:** Alle erfassten Sensorwerte (Kopf- und Sumpftemperatur) sowie Aktorzustände (Heizungsrelais Ein/Aus) sind ausschließlich live und in Echtzeit über die herstellereigene SPS-Entwicklungsumgebung auf dem angeschlossenen Labor-PC sichtbar. Sobald ein Wert die Anzeige verlässt, geht er verloren.
- **Auswirkung auf proaktive Ansätze:** Da keine Daten persistent gespeichert werden, können historische Verläufe weder für das Training zukünftiger Planungsmodelle noch für die Dokumentation von Lastgängen oder Strompreishistorien herangezogen werden.

#### Offene Punkte
- Keine. Die Abwesenheit jeglicher Speichersysteme wurde eindeutig geklärt.

#### Finale Anforderungsbewertung

- **Requirement-ID:** `data_storage.support_engineering_and_evaluation`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Da überhaupt keine Datenhaltung existiert, können weder das Engineering noch die spätere Bewertung von flexiblen Betriebsstrategien datenbasiert unterstützt werden. Der Nutzer bestätigt: „Betriebsdaten zeichnen wir nicht auf. Es gibt weder eine Datenbank noch ein Historian-System“.

- **Requirement-ID:** `data_storage.planning_model_data`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Daten zur Charakterisierung der Beziehung zwischen Energiebedarf und Nutzen (wie z. B. Temperaturverläufe über die Aufheizdauer) werden im aktuellen System nicht kontinuierlich aufgezeichnet und stehen somit nicht für Modell-Updates oder -Evaluierungen zur Verfügung.

- **Requirement-ID:** `data_storage.operational_planning_data`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Parameter der Betriebsplanung sowie externe Eingangsvariablen (wie die Intraday-Börsenstrompreise) werden im Ist-Zustand nicht persistent gespeichert, sondern nur temporär live verarbeitet bzw. manuell erfasst.

- **Requirement-ID:** `data_storage.control_program_data`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Prozesswerte, Stellgrößen, Schaltbedingungen und manuelle Sollwertänderungen werden nicht archiviert, was das softwareseitige Engineering und die spätere Fehleranalyse von Steuerungsprogrammen verhindert („die Werte sehen wir nur live über die SPS-Entwicklungsumgebung“).

- **Requirement-ID:** `data_storage.strategy_evaluation_data`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Für die nachgelagerte Bewertung der Betriebsstrategie (wie z. B. Stromkosten pro Liter Destillat, reale Tagesproduktionsmengen) fehlt jegliche Speichermöglichkeit der energetischen und stofflichen Systemgrößen.

---

## 15. Control (`control`)

*Aufbereitung: roher Tool-Call als Text persistiert, Nutztext entpackt.*

#### Erhobene Informationen und fachlicher Kontext
- **Schnittstellen & IT-Kopplung:** Die SPS verfügt herstellerseitig über einen integrierten OPC-UA-Server, der prinzipiell das Auslesen der Sensordaten (Kopf- und Sumpftemperatur) ermöglichen würde. Im aktuellen Zustand wird diese Schnittstelle jedoch im Betrieb nicht aktiv genutzt; Werte werden stattdessen live über die SPS-Entwicklungsumgebung eingesehen. Ein externer Schreibzugriff auf Variablen zur Übergabe von Schaltbefehlen ist im aktuellen SPS-Programm technisch nicht möglich (es kann von außen lediglich das Gesamtprogramm gestartet oder beendet werden).
- **Aktorik & Code-Zugriff:** Der SPS-Code wird vollständig intern entwickelt und gepflegt; es besteht uneingeschränkter Zugriff auf das Steuerungsprogramm für künftige Anpassungen. Alle Aktoren (Heizung, Hilfsaggregate wie Pumpe, Rührwerk und Kühlung) werden im laufenden Betrieb bereits vollautomatisch von der SPS geschaltet, ohne dass manuelle Bedienhandlungen an den Geräten nötig sind.
- **Regelungskonzept & Vorhersagbarkeit:** Es liegt eine reine Ein/Aus-Vorsteuerung vor. Es gibt keinen lokalen Temperaturregelkreis und keine Kaskadenregelung. Der Energiebedarf lässt sich anhand der binären Schaltzustände von Heizung und Nebenaggregaten und der bekannten Wirkleistung (Volllast ca. 200 W) sehr präzise und zuverlässig für die Betriebsplanung vorhersagen.

#### Offene Punkte
- Keine.

#### Finale Anforderungsbewertung

- **Requirement-ID:** `control.higher_level_sensor_access`  
  **Status:** Teilweise erfüllt  
  **Begründung & Evidenz:** Die technische Infrastruktur (OPC-UA-Server der SPS) ist vorhanden („Die SPS bringt von Haus aus einen OPC-UA-Server mit“), muss jedoch für den Zugriff übergeordneter IT-Komponenten im Betrieb noch aktiv eingerichtet und angebunden werden („Genutzt wird die Schnittstelle bei uns nicht“).

- **Requirement-ID:** `control.send_signals_to_actuators`  
  **Status:** Erfüllt  
  **Begründung & Evidenz:** Alle relevanten Aktoren werden im normalen Betrieb bereits automatisch von der SPS angesteuert („Im laufenden Betrieb wird alles von der SPS geschaltet, manuell muss dabei nichts betätigt werden“).

- **Requirement-ID:** `control.receive_automatic_commands`  
  **Status:** Nicht erfüllt  
  **Begründung & Evidenz:** Das aktuelle Steuerungsprogramm lässt im laufenden Betrieb noch keinen automatisierten, externen Schreibzugriff auf Variablen (Heizung Ein/Aus) zu („Nein, das unterstützt das Programm nicht... Werte ins laufende Programm zu schreiben geht nicht“). Dies muss im SPS-Code noch implementiert werden.

- **Requirement-ID:** `control.predict_energy_from_state_and_setpoints`  
  **Status:** Erfüllt  
  **Begründung & Evidenz:** Der Energiebedarf lässt sich durch die einfache Struktur des Ein/Aus-Betriebs sehr präzise und deterministisch auf Basis des Systemzustands prognostizieren („Die elektrische Leistung ergibt sich aus den Ein/Aus-Zuständen von Heizung und Nebenaggregaten... bei Volllast rund 200 W. Diese Zuordnung... sehen wir als ausreichend zuverlässig an“).

---

## 16. Actuators (`actuators`)

#### Erhobene Informationen und fachlicher Kontext
- **Betriebs- und Steuerungscharakteristik:** Die Destillationskolonne im Labormaßstab arbeitet in einem reinen, diskreten Ein/Aus-Betrieb. Eine stufenlose oder kontinuierliche Regelung der Heizung oder Nebenaggregate ist physikalisch nicht möglich.
- **Aktueller Ansteuerungsmodus:** Im normalen Betrieb schaltet die SPS bereits alle relevanten Aktoren (Heizung, Pumpe, Rührwerk, Kühlung) vollautomatisch. Manuelle Eingriffe direkt an den Geräten sind nicht erforderlich.
- **Schnittstelleneinschränkung:** Da die SPS aktuell noch keine externen Werte für Fahrpläne verarbeiten kann, lassen sich Aktorzustände im laufenden Betrieb für flexible Tests derzeit nur manuell über das Forcen in der SPS-Entwicklungsumgebung auf dem Labor-PC manipulieren.
- **Eignung für den Anwendungsfall:** Da es sich um einen Labor-Demo-Case für variable Tarife handelt und keine hochpräzisen Netzdienstleistungen erbracht werden, sind kontinuierlich steuerbare Aktoren nicht erforderlich; die diskreten On-Off-Aktoren sind für diesen Zweck ausreichend.

#### Offene Punkte
- Keine.

#### Finale Anforderungsbewertung
- **Requirement-ID:** `actuators.execute_control_signals`  
  **Status:** Teilweise erfüllt  
  **Begründung & Evidenz:** Die Aktoren setzen die Signale der SPS zwar automatisch um. Da das SPS-Programm im Ist-Zustand jedoch keine automatisierten fahrplanbasierten Steuerbefehle von außen empfangen kann und Anpassungen im laufenden Betrieb manuell erfolgen müssen („lässt sich im laufenden Betrieb nur manuell über das Forcen in der SPS-Entwicklungsumgebung... verändern“), ist eine automatisierte Ausrichtung der Aktoren zur Einhaltung eines übergeordneten Betriebsplans (Operating Plan) noch nicht vollständig umgesetzt.
  
- **Requirement-ID:** `actuators.use_case_suitability`  
  **Status:** Erfüllt  
  **Begründung & Evidenz:** Der geplante Anwendungsfall ist ein Labor-Demo-Case zur Preisoptimierung ohne harte Präzisionsanforderungen eines aktiven Markt- oder Netzbetriebs („eine produktive Marktteilnahme... ist nicht geplant“). Die vorhandene diskrete Ein/Aus-Aktorik ist für diesen Einsatzzweck vollkommen ausreichend und geeignet.

---
