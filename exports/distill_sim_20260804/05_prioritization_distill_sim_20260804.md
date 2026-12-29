# Priorisierungsergebnis — Session `distill_sim_20260804`

- Quelle: `logs_v2/state_distill_sim_20260804.json` → `stage_summaries["prioritization"]`
- Persistiert durch `persist_prioritization` nach Freigabe durch den Nutzer
- Überarbeitete Fassung inkl. Nutzer-Feedback (Referenzfall definiert, 8-Wochen-Rahmen ohne Hardware-Investition)
- Enthält einen als intern gekennzeichneten Analyseteil (Teil A), der im Chat nicht ausgegeben wurde

---

Hier ist die überarbeitete, priorisierte Maßnahmenliste für den energie-flexiblen Betrieb Ihrer Destillationskolonne. 

Die Änderungen basieren direkt auf Ihrem Feedback: Der Referenzfall ist nun als geklärt definiert (Betrieb zu frühestmöglichen Zeitpunkten ohne Preisoptimierung), weshalb der entsprechende Klärungspunkt entfällt. Zudem untermauert der straffe Umsetzungsrahmen von 8 Wochen den rein softwareseitigen, pragmatischen Ansatz ohne physische Sensor-Nachrüstungen.

---

##### Teil A: Interne Analyse (nicht für den Nutzer bestimmt)

In dieser internen Analyse sind die Maßnahmen den Reifegrad-Ebenen zugeordnet und mit den zugrundeliegenden Anforderungen verknüpft.

*   **Begründung der Abweichung von der Standardlogik (8-Wochen-Constraint):** 
    Gemäß dem Nutzer-Feedback sind größere Hardware-Umbauten oder Sensor-Nachrüstungen (Ebene 1) im 8-Wochen-Zeitfenster ausgeschlossen. Daher werden die als „Nicht erfüllt“ bewerteten Anforderungen bezüglich der Füllstands- und Durchflussmessung (`sensors.material_storage_fill_level`, `sensors.product_flow_measurement`) bewusst nicht über physische Sensorik gelöst. Stattdessen weichen wir auf eine **rein softwareseitige, rechnerische Bilanzierung** im Planungsmodell (Ebene 3) aus. 
    Die Maßnahme zur Anbindung der Leistungsmessung (Ebene 1) beschränkt sich rein auf die datentechnische Erschließung bereits vorhandener Messgeräte (z. B. über serielle Schnittstellen oder SPS-Eingänge) ohne Anlagenumbau.

| Maßnahme / Aufgabe | Ebene | Relevante Requirement-IDs / Defizite | Begründung / Abhängigkeiten |
| :--- | :--- | :--- | :--- |
| **1. Datentechnische Anbindung der vorhandenen Leistungsmessung** | Ebene 1 | `sensors.energy_consumption_measurement` | Die physische Messung existiert bereits. Es muss lediglich die digitale Schnittstelle erschlossen werden. Basis für den Soll-Ist-Abgleich. |
| **2. Aktivierung der OPC-UA-Schnittstelle der SPS** | Ebene 2 | `control.higher_level_sensor_access`, `data_and_information_management.component_access` | Reine Software-Konfiguration. Ermöglicht den maschinellen Lesezugriff auf Temperaturen und Aktorzustände. |
| **3. Historisierung einrichten (Datenbank/Historian)** | Ebene 2 | `data_storage.support_engineering_and_evaluation`, `data_storage.planning_model_data`, `data_storage.operational_planning_data`, `data_storage.control_program_data`, `data_storage.strategy_evaluation_data` | Software-Installation auf dem Labor-PC. Ermöglicht die Speicherung zur Modellvalidierung. *Setzt Maßnahme 2 voraus.* |
| **4. SPS-Programm für externen Schreibzugriff anpassen** | Ebene 3 | `control.receive_automatic_commands`, `execution.send_commands_to_control_system`, `actuators.execute_control_signals` | Anpassung im SPS-Code, um Schaltbefehle (Heizung Ein/Aus) via OPC UA von außen zu empfangen. *Setzt Maßnahme 2 voraus.* |
| **5. Mathematisches Planungsmodell entwickeln** | Ebene 3 | `planning_model.production_rate_relationship`, `planning_model.thermal_dynamics`, `planning_model.storage_state`, `operational_planning.create_operating_plan`, `operational_planning.ensure_production_targets`, `operational_planning.keep_variables_within_limits` | Python-basiertes Modell zur Fahrplangenerierung (Heizzeit, rechnerische Volumenbilanzierung des 1,0-Liter-Behälters statt Sensorik). |
| **6. End-to-End-Ablaufsteuerung aufsetzen (Fahrplan-Ausführung)** | Ebene 3 | `execution.generate_accurate_control_commands`, `execution.automate_control_command_generation`, `execution.send_commands_at_appropriate_times` | Steuerungsskript auf dem Labor-PC, das Preisdaten, Modell und SPS-Schaltbefehle verbindet. *Setzt Maßnahme 4 und 5 voraus.* |
| **7. Einfaches HMI & Analytics-Dashboard implementieren** | Ebene 3 | `analytics.plan_actual_execution_accuracy`, `analytics.financial_benefit`, `analytics.production_volume`, `human_machine_interface.display_measurements`, `human_machine_interface.display_operating_plan`, `human_machine_interface.display_kpis` | Visualisierung der Live-Werte und Berechnung der Key-KPIs (z. B. Stromkosten pro Liter Destillat). *Setzt Maßnahme 3 voraus.* |
| **8. Automatisierung des Preisdaten-Imports (API)** | Ebene 4 | `forecast.energy_and_market_prices`, `communication.external_actor_exchange` | Ersetzt den manuellen Download der Intraday-Preise durch eine API-Schnittstelle. *Setzt Maßnahme 6 voraus.* |
| **9. Logik für automatische Neuplanung (Re-Planning) integrieren** | Ebene 4 | `operational_planning.replanning`, `execution.replan_or_internal_flex_call`, `analytics.deviation_detection` | Automatische Optimierung bei signifikanten thermischen Abweichungen im Prozess. *Setzt Maßnahme 6 voraus.* |
| **10. HMI-Ausbau um Bediener-Interaktion und Baseline-Vergleich** | Ebene 4 | `human_machine_interface.flexibility_user_input`, `human_machine_interface.adjust_operational_goals`, `human_machine_interface.trigger_planning`, `analytics.quantify_benefits_and_drawbacks` | Ermöglicht Anpassung des Tagesziels und stellt die Einsparungen der Baseline (Fahrweise zu frühestmöglichen Zeiten) direkt dar. *Setzt Maßnahme 7 voraus.* |

---

##### Teil B: Nutzerfertige Priorisierung

Um die Destillationskolonne innerhalb des vorgegebenen Rahmens von 8 Wochen erfolgreich und ohne teure Hardware-Umbauten an den volatilen Strompreisen der Börse auszurichten, wird folgende softwarezentrierte Roadmap empfohlen.

###### 1. Priorisierte Maßnahmen

1. **Vorhandene Leistungsmessung der Heizung datentechnisch erschließen**
   * *Beschreibung:* Die physisch bereits vorhandenen Messgeräte für die elektrische Leistung der Heizung und der Nebenaggregate müssen angebunden werden (z. B. über serielle Schnittstellen oder freie SPS-Eingänge). Da keine neue Sensorik beschafft werden darf, ist diese rein datentechnische Einbindung der erste kritische Schritt, um den tatsächlichen Energieverbrauch später überhaupt erfassen und mit dem Optimierungsplan abgleichen zu können.
   * *Abgeleitet aus:* Fehlende Einbindung der vorhandenen Leistungsmessung in die IT/OT-Infrastruktur.
   * *Abhängigkeiten:* Keine.

2. **OPC-UA-Schnittstelle der SPS aktivieren und konfigurieren**
   * *Beschreibung:* Aktivieren Sie den integrierten OPC-UA-Server auf der SPS. Über diese Schnittstelle müssen die kritischen Live-Daten (Sumpf- und Kopftemperatur sowie der aktuelle Schaltzustand der Heizung) für den Labor-PC lesbar gemacht werden. Dies erfordert keinerlei Hardware und legt das digitale Fundament für die gesamte Softwarekette.
   * *Abgeleitet aus:* Bisher ungenutzte OPC-UA-Schnittstelle; Live-Daten sind aktuell nur im Programmiertool sichtbar.
   * *Abhängigkeiten:* Keine.

3. **Zentrale Datenaufzeichnung (Datenbank) auf dem Labor-PC einrichten**
   * *Beschreibung:* Installieren Sie eine schlanke, kontinuierlich schreibende Datenbank (z. B. InfluxDB) direkt auf dem Labor-PC. Ein einfacher Software-Client liest die Daten aus der SPS (Maßnahme 2) und der Leistungsmessung (Maßnahme 1) via OPC UA aus und speichert sie persistent. Ohne dieses zeitreihenbasierte Logging gehen alle Daten live verloren, was die spätere Nutzenbewertung und Modellvalidierung unmöglich macht.
   * *Abgeleitet aus:* Vollständiges Fehlen einer Datenhistorisierung.
   * *Abhängigkeiten:* Setzt die Umsetzung der Maßnahmen 1 und 2 voraus.

4. **SPS-Programm für externen Schreibzugriff anpassen**
   * *Beschreibung:* Modifizieren Sie das Steuerungsprogramm der SPS so, dass es externe Schaltbefehle (Heizung Ein/Aus) über die OPC-UA-Schnittstelle im laufenden Betrieb akzeptiert. Aktuell kann die Anlage von außen nur gestartet oder gestoppt werden, was eine flexible, fahrplanbasierte Steuerung blockiert.
   * *Abgeleitet aus:* Fehlende Möglichkeit, gezielte Aktor-Schaltbefehle automatisiert von außen in das laufende SPS-Programm zu schreiben.
   * *Abhängigkeiten:* Setzt Maßnahme 2 voraus.

5. **Mathematisches Planungs- und Optimierungsmodell entwickeln**
   * *Beschreibung:* Erstellen Sie ein mathematisches Modell (z. B. in Python), das das thermische Verhalten (30 Minuten Aufheizzeit, Abkühlverhalten) abbildet und ein Tagesproduktionsziel von 480 ml garantiert. Da keine Füllstandssensoren nachgerüstet werden können, muss das Modell die Füllstände des Sumpfes und des externen 1,0-Liter-Produktbehälters rein rechnerisch bilanzieren (basierend auf der bekannten Produktionsrate von 60 ml/h im heißen Zustand), um ein Leer- oder Überlaufen sicher zu verhindern.
   * *Abgeleitet aus:* Fehlendes Planungsmodell und fehlende physische Füllstandsmessung im Produktbehälter.
   * *Abhängigkeiten:* Keine (kann parallel zu den datentechnischen Vorarbeiten entwickelt werden).

6. **Lokale Ablaufsteuerung implementieren (Steuerungskette schließen)**
   * *Beschreibung:* Entwickeln Sie ein zentrales Steuerungsskript auf dem Labor-PC. Dieses Skript liest die manuell bereitgestellte Preisdatei ein, übergibt sie an das Planungsmodell (Maßnahme 5), berechnet den optimalen Fahrplan und sendet die resultierenden Ein/Aus-Schaltbefehle zeitgenau via OPC UA an die SPS (Maßnahme 4). Damit läuft das System erstmals im geschlossenen, fahrplanbasierten Demobetrieb.
   * *Abgeleitet aus:* Fehlende automatisierte Generierung und Übermittlung von Steuerbefehlen auf Basis von Fahrplänen.
   * *Abhängigkeiten:* Setzt die Maßnahmen 4 und 5 voraus.

7. **Einfaches Dashboard und automatisierte KPI-Berechnung aufbauen**
   * *Beschreibung:* Erstellen Sie eine einfache Benutzeroberfläche (z. B. mit Grafana), um dem Laborpersonal die aktuellen Temperaturen, den Heizungsstatus und den aktiven Fahrplan anzuzeigen. Integrieren Sie auf Basis der Datenbank (Maßnahme 3) eine automatisierte Berechnung der täglichen Stromkosten sowie des rechnerisch erzeugten Destillatvolumens.
   * *Abgeleitet aus:* Vollständiges Fehlen eines HMIs zur Visualisierung und fehlende automatisierte KPI-Berechnungen.
   * *Abhängigkeiten:* Setzt Maßnahme 3 und 6 voraus.

8. **Automatisierung der Preisschnittstelle (API-Anbindung)**
   * *Beschreibung:* Integrieren Sie eine automatisierte Schnittstelle (z. B. REST-API) in die Ablaufsteuerung (Maßnahme 6), die die Intraday-Börsenstrompreise selbstständig und maschinenlesbar direkt abruft. Dies eliminiert das fehleranfällige und zeitintensive manuelle Herunterladen der Preisdaten über den Webbrowser.
   * *Abgeleitet aus:* Rein manueller Import der Intraday-Preisdaten.
   * *Abhängigkeiten:* Setzt die erfolgreiche Implementierung der lokalen Ablaufsteuerung (Maßnahme 6) voraus.

9. **Überwachungs- und Re-Planning-Logik integrieren**
   * *Beschreibung:* Implementieren Sie eine Routine im Steuerungsskript, die kontinuierlich prüft, ob der reale Prozess vom Plan abweicht (z. B. wenn die Kolonne im Labor langsamer aufheizt als modelliert oder die SPS vorzeitig über den Sumpf-Sicherheitskontakt abschaltet). Bei signifikanten Abweichungen muss das System automatisch eine Neuoptimierung des verbleibenden Tagesfahrplans triggern.
   * *Abgeleitet aus:* Fehlende automatisierte Erkennung von Planabweichungen und fehlende Re-Planning-Routine.
   * *Abhängigkeiten:* Setzt Maßnahme 3 (Ist-Daten) und Maßnahme 6 (Planerstellung) voraus.

10. **HMI-Dashboard um Interaktion und Baseline-Vergleich erweitern**
    * *Beschreibung:* Erweitern Sie die Benutzeroberfläche (Maßnahme 7) um Eingabefelder, über die der Bediener das Tages-Produktionsziel anpassen, eine manuelle Neuplanung anstoßen oder den Fahrplan freigeben kann. Implementieren Sie zudem eine automatische Gegenüberstellung der tatsächlich erzielten Kosten mit dem nun eindeutig definierten Referenzszenario (Betrieb zu frühestmöglichen Zeitpunkten ohne Preisoptimierung), um den finanziellen Vorteil des Projekts direkt auszuweisen.
    * *Abgeleitet aus:* Fehlende interaktive Eingabemöglichkeiten im HMI und fehlender systematischer Nutzenvergleich.
    * *Abhängigkeiten:* Setzt Maßnahme 7 voraus.

---

###### 2. Zu klärende Punkte

1. **[DRINGLICH] Schnittstellen der vorhandenen Leistungsmessgeräte klären**
   * *Welche Information wird benötigt:* Es muss die genaue physikalische und protokollarische Schnittstelle der vorhandenen Leistungsmessgeräte der Heizung ermittelt werden (z. B. Modbus RTU, RS485, Ethernet oder Analogsignal).
   * *Wofür wird sie gebraucht:* Zur Vorbereitung der schnellen datentechnischen Anbindung an den Labor-PC oder die SPS (Maßnahme 1), um Verzögerungen im engen 8-Wochen-Plan zu vermeiden.
2. **[DRINGLICH] Software-Freigaben auf dem Labor-PC prüfen**
   * *Welche Information wird benötigt:* Es muss geklärt werden, ob auf dem Labor-PC die Installation der benötigten Open-Source-Software-Tools (z. B. Python, InfluxDB, Grafana) IT-seitig zulässig ist und die notwendigen Administrator-Rechte vorliegen.
   * *Wofür wird sie gebraucht:* Ohne diese Freigabe können die Datenhaltung (Maßnahme 3), das Modell (Maßnahme 5) und die Ablaufsteuerung (Maßnahme 6) nicht auf dem Zielsystem implementiert werden.

---

###### 3. Bewusste Einschränkungen

1. **Risiko von Bilanzierungsfehlern bei der Füllstandsüberwachung**
   * *Einschränkung:* Da aufgrund des 8-Wochen-Zeithorizonts keine kontinuierlichen Füllstandssensoren nachgerüstet werden, erfolgt die Einhaltung der Behältergrenzen (maximal 1,0 l Destillat im Produktbehälter und Schutz vor Sumpf-Leerlauf) rein rechnerisch über ein im Planungsmodell hinterlegtes mathematisches Integral (basierend auf der angenommenen konstanten Rate von ca. 60 ml/h im heißen Betrieb).
   * *Konsequenz:* Sollte sich die reale Produktionsrate verändern (z. B. durch schleichenden Verschleiß, Zugluft im Labor oder leichte Schwankungen der Heizleistung), weicht der reale Füllstand im Laufe der Zeit unbemerkt vom berechneten Füllstand ab. Als einziger, rein reaktiver Schutz greift hierbei die physische SPS-Sicherheitsabschaltung über den binären Niveauschalter im Sumpf, um einen Trockenlauf der Heizung zu verhindern. Der Produktbehälter muss zudem weiterhin manuell vorab auf ausreichende Restkapazität geprüft werden.
