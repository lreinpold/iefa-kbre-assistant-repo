# Finale Priorisierung — Session `distraw_20260805_c02`

Persistiert nach Freigabe durch den Betreiber, Quelle: `stage_summaries['prioritization']`.

---

### Teil A: Interne Analyse

Die folgende Analyse ordnet die identifizierten Defizite den vier Reifegradebenen zu und begründet die vorgeschlagene Reihenfolge anhand der funktionalen Abhängigkeiten.

1. **Maßnahme 1: SPS-Schnittstelle für externen Schreibzugriff ertüchtigen (OPC-UA)**
   * *Ebene:* Übergang Ebene 1 zu Ebene 3 (Messbarkeit/Steuerbarkeit herstellen)
   * *Requirement-IDs:* `control.receive_automatic_commands`, `communication.internal_component_exchange`
   * *Begründung:* Die SPS verfügt zwar über einen OPC-UA-Server, dieser wird aber nicht genutzt. Da aktuell von außen nur das gesamte SPS-Programm gestartet/gestoppt werden kann, aber keine gezielten Schaltbefehle für den Heizer empfangen werden können, blockiert dieses Defizit jegliche automatisierte Fahrplanausführung. Dies muss der erste Schritt sein.

2. **Maßnahme 2: Kontinuierliches Daten-Logging auf dem PC einrichten**
   * *Ebene:* Ebene 2 (Datenbasis aufbauen)
   * *Requirement-IDs:* Alle Requirements aus `data_storage`, `analytics.plan_actual_execution_accuracy`
   * *Begründung:* Es werden keinerlei Betriebsdaten historisiert. Bevor ein verlässliches Planungsmodell optimiert werden kann, müssen die Temperaturen und Schaltzustände kontinuierlich aufgezeichnet werden.
   * *Abhängigkeit:* Setzt Maßnahme 1 voraus (Datenzugriff über OPC-UA).

3. **Maßnahme 3: Automatisierte API-Schnittstelle für Intraday-Preise implementieren**
   * *Ebene:* Ebene 3 (Strategie zum Laufen bringen)
   * *Requirement-IDs:* `forecast.energy_and_market_prices`, `communication.external_actor_exchange`, `data_and_information_management.component_access`
   * *Begründung:* Der manuelle Preisdatenimport durch den Bediener verhindert das angestrebte vollautomatische Betriebskonzept. Ein einfaches Skript zur Preisbeschaffung ist die notwendige Datengrundlage für die automatisierte Planung.

4. **Maßnahme 4: Erstmaliges, vereinfachtes Planungsmodell entwickeln**
   * *Ebene:* Ebene 3 (Strategie zum Laufen bringen)
   * *Requirement-IDs:* `operational_planning.create_operating_plan`, `operational_planning.suitable_planning_logic`, `operational_planning.ensure_production_targets`, `operational_planning.keep_variables_within_limits`, alle nicht erfüllten Requirements aus `planning_model`
   * *Begründung:* Es existiert kein Planungsmodell. Für den Einstieg wird ein einfaches Modell benötigt, das das Tagesziel (480 ml) durch Auswahl der günstigsten Preisstunden absichert. Thermische Dynamiken (Aufheizzeit von 30 Min) und der maximale Füllstand des Produktbehälters (1,0 Liter) werden hier zunächst über statische Vereinfachungen (Sicherheitszuschläge) abgebildet.
   * *Abhängigkeit:* Setzt Maßnahme 3 voraus.

5. **Maßnahme 5: Automatische Fahrplanausführung und Sicherheitsüberwachung umsetzen**
   * *Ebene:* Ebene 3 (Strategie zum Laufen bringen)
   * *Requirement-IDs:* `execution.generate_accurate_control_commands`, `execution.send_commands_to_control_system`, `execution.replan_or_internal_flex_call`
   * *Begründung:* Schließt die steuerungstechnische Kette. Das PC-Skript muss die berechneten Schaltzeiten aktiv an die SPS senden und gleichzeitig den binären Niveauschalter im Sumpf überwachen, um bei Leerlauf den Prozess sicher zu stoppen.
   * *Abhängigkeit:* Setzt Maßnahme 1 und 4 voraus.

6. **Maßnahme 6: Automatisches Reporting und KPI-Berechnung aufbauen**
   * *Ebene:* Ebene 3 (Strategie zum Laufen bringen)
   * *Requirement-IDs:* `analytics.quantify_benefits_and_drawbacks`, `analytics.financial_benefit`, `analytics.deviation_detection`
   * *Begründung:* Da vereinbarungsgemäß kein HMI aufgebaut wird, benötigt der Betreiber einen automatisierten Report (z. B. tägliche CSV-Zusammenfassung), um den Erfolg des flexiblen Betriebs (Kostenersparnis gegenüber einer Baseline) bewerten zu können.
   * *Abhängigkeit:* Setzt die Datenbasis aus Maßnahme 2 und die Ausführung aus Maßnahme 5 voraus.

7. **Maßnahme 7: Raumtemperatursensor im Labor nachrüsten**
   * *Ebene:* Ebene 1 (Messbarkeit herstellen)
   * *Requirement-IDs:* `sensors.ambient_condition_measurement`
   * *Begründung:* Die Raumtemperatur schwankt spürbar und beeinflusst die thermischen Verluste der unklimatisierten Kolonne. Bevor das Modell in Ebene 4 präzisiert werden kann, muss diese Störgröße messbar sein.

8. **Maßnahme 8: Planungsmodell thermodynamisch verfeinern**
   * *Ebene:* Ebene 4 (Optimierung)
   * *Requirement-IDs:* `planning_model.thermal_dynamics`, `planning_model.external_factors`
   * *Begründung:* Die statische Aufheizzeit von 30 Minuten wird durch eine dynamische Berechnung ersetzt (z. B. schnellere Aufheizung, wenn die Kolonne vom vorherigen Zyklus noch warm ist). Zudem wird die gemessene Raumtemperatur einbezogen, um die tatsächliche Produktionsrate genauer vorherzusagen.
   * *Abhängigkeit:* Setzt die Messung aus Maßnahme 7 und historische Daten aus Maßnahme 2 voraus.

---

### Teil B: Nutzerfertige Priorisierung

#### 1. Priorisierte Maßnahmen

1. **SPS-Schnittstelle für automatische Steuerung freischalten**
   * *Beschreibung:* Aktivieren Sie den in Ihrer SPS bereits integrierten OPC-UA-Server und konfigurieren Sie ihn so, dass ein externer PC nicht nur Daten lesen, sondern auch gezielte Schaltbefehle (Heizer Ein/Aus) in das laufende Programm schreiben kann. Aktuell kann die Anlage von außen nur komplett gestartet oder gestoppt werden. Ohne diese gezielte externe Ansteuerung des Heizers ist eine automatisierte Ausführung von zeitlich gestaffelten Fahrplänen technisch unmöglich.
   * *Abgeleitet aus:* Fehlende Möglichkeit zum automatischen Empfang von externen Steuerbefehlen sowie ungenutzte OPC-UA-Schnittstelle.
   * *Abhängigkeiten:* Keine.

2. **Kontinuierliches Daten-Logging auf dem PC einrichten**
   * *Beschreibung:* Richten Sie auf dem Labor-PC ein einfaches Software-Skript oder ein Datenbank-Tool ein, das über die OPC-UA-Schnittstelle kontinuierlich alle wichtigen Prozesswerte (Temperaturen im Sumpf und Kopf, Heizerzustand, Stromverbrauch) abfragt und mit Zeitstempel abspeichert. Nur so schaffen Sie die notwendige historische Datenbasis, um das thermische Verhalten der Anlage zu verstehen und später Soll-Ist-Abgleiche durchzuführen.
   * *Abgeleitet aus:* Vollständig fehlende Aufzeichnung und Speicherung von Betriebsdaten im aktuellen System.
   * *Abhängigkeiten:* Setzt die Freischaltung der OPC-UA-Schnittstelle (Maßnahme 1) voraus.

3. **Automatisierte Schnittstelle für Intraday-Preise implementieren**
   * *Beschreibung:* Entwickeln Sie ein Skript auf dem PC, das die kontinuierlichen Intraday-Strompreise automatisiert über eine Programmierschnittstelle (API) des Marktdatenanbieters abruft und in einem für die Planung lesbaren Format lokal speichert. Der aktuelle manuelle Abruf durch einen Bediener verhindert das von Ihnen angestrebte vollautomatische Betriebskonzept.
   * *Abgeleitet aus:* Manueller Abruf der externen Strompreisdaten durch den Bediener.
   * *Abhängigkeiten:* Keine.

4. **Erstmaliges, vereinfachtes Planungsmodell und Fahrplanerstellung entwickeln**
   * *Beschreibung:* Implementieren Sie ein erstes einfaches Planungsmodell auf dem PC. Dieses muss rechnerisch sicherstellen, dass das tägliche Produktionsziel von 480 ml Destillat erreicht wird. Setzen Sie dafür feste Erfahrungswerte an: Planen Sie pro Tag exakt 8 Stunden stationären Betrieb (à 60 ml/h) plus pauschal 30 Minuten Aufheizzeit pro Startvorgang in den jeweils günstigsten Intraday-Preisfenstern ein. Das Modell muss zudem rechnerisch überwachen, dass die Kapazität des Produktbehälters (1,0 Liter) innerhalb eines Planungszyklus niemals überschritten wird.
   * *Abgeleitet aus:* Fehlende proaktive Betriebsplanung und fehlendes mathematisch-logisches Modell zur Abbildung des Prozesses.
   * *Abhängigkeiten:* Setzt die automatisierte Preisschnittstelle (Maßnahme 3) voraus.

5. **Automatische Fahrplanausführung und Sicherheitsüberwachung umsetzen**
   * *Beschreibung:* Erstellen Sie ein Steuerungsprogramm auf dem PC, das den berechneten Fahrplan zeitgesteuert abarbeitet. Das Programm sendet die Schaltbefehle für den Heizer automatisch via OPC-UA an die SPS. Integrieren Sie eine Sicherheitsabfrage: Sobald die SPS über den Niveauschalter im Sumpfbehälter signalisiert, dass kein Wasser mehr vorhanden ist, muss das PC-Programm die Ausführung stoppen und den Bediener benachrichtigen.
   * *Abgeleitet aus:* Manueller Start/Stopp der Anlage über die SPS-Entwicklungsumgebung und fehlende automatische Befehlsgenerierung.
   * *Abhängigkeiten:* Setzt die SPS-Schnittstelle (Maßnahme 1) und das Planungsmodell (Maßnahme 4) voraus.

6. **Automatisches Reporting und Erfolgsbewertung aufbauen**
   * *Beschreibung:* Implementieren Sie ein Auswertungsskript, das nach jedem abgeschlossenen Tageshorizont die wichtigsten Kennzahlen berechnet. Dazu gehören die täglichen Stromkosten, die Kosten pro Liter Destillat, die tatsächlich erzeugte Menge sowie eine Abweichungsanalyse (geplanter vs. tatsächlicher Verbrauch). Da für dieses Projekt bewusst kein grafisches HMI aufgebaut wird, sollte das Skript die Ergebnisse als übersichtlichen täglichen Bericht (z. B. als CSV-Datei oder automatisierte E-Mail) für Sie zusammenfassen und den finanziellen Vorteil gegenüber einem konventionellen Sofort-Start-Betrieb (Baseline) ausweisen.
   * *Abgeleitet aus:* Fehlender Soll-Ist-Vergleich und fehlende Quantifizierung des finanziellen Nutzens im aktuellen System.
   * *Abhängigkeiten:* Setzt das Daten-Logging (Maßnahme 2) und die Fahrplanausführung (Maßnahme 5) voraus.

7. **Raumtemperatursensor im Labor nachrüsten**
   * *Beschreibung:* Installieren Sie einen einfachen Raumtemperatursensor im unklimatisierten Labor und binden Sie diesen messtechnisch an (entweder direkt an den PC oder an einen freien analogen Eingang der SPS). Die Raumtemperatur beeinflusst die thermischen Verluste der Kolonne und damit direkt die Produktionsrate. Ohne diese Messung können Sie den Temperatureinfluss im späteren Betrieb nicht korrigieren.
   * *Abgeleitet aus:* Fehlende Messung der Raumtemperatur trotz nachgewiesenem Einfluss auf den Destillationsprozess.
   * *Abhängigkeiten:* Keine.

8. **Planungsmodell thermodynamisch verfeinern**
   * *Beschreibung:* Sobald Sie ausreichend historische Betriebsdaten gesammelt haben, verfeinern Sie das Planungsmodell auf dem PC. Ersetzen Sie die pauschale 30-minütige Aufheizzeit durch eine dynamische Berechnung, die das Abkühlverhalten berücksichtigt (ist die Kolonne noch warm, verkürzt sich die Aufheizzeit). Beziehen Sie zudem die gemessene Raumtemperatur ein, um die erwartete Produktionsrate dynamisch an die Laborbedingungen anzupassen. Dies erhöht die Präzision Ihres Fahrplans und verhindert ungewollte Unterproduktionen.
   * *Abgeleitet aus:* Schwankende physikalische Parameter (Aufheizzeit, Produktionsrate) und unberücksichtigte thermische Trägheit im einfachen Planungsmodell.
   * *Abhängigkeiten:* Setzt den Raumtemperatursensor (Maßnahme 7), das Basismodell (Maßnahme 4) sowie historische Logdaten (Maßnahme 2) voraus.

---

#### 2. Zu klärende Punkte

1. **[DRINGLICH] Festlegung der Planungs- und Optimierungslogik:** Es muss im Projektteam entschieden werden, ob die tägliche Fahrplanerstellung auf dem PC über eine einfache Heuristik (z. B. "Wähle stumpf die günstigsten Stunden") oder über einen mathematischen Optimierungsalgorithmus (z. B. lineare Programmierung) gelöst werden soll. Diese Entscheidung ist kritisch für die Softwarearchitektur des Planungsmodells (Maßnahme 4).
2. **[DRINGLICH] Analyse der Streuung von Prozessparametern:** Die physikalischen Parameter der Kolonne (Aufheizzeit, Abkühlung, Produktionsrate) schwanken von Lauf zu Lauf aus unklaren Gründen. Bevor das einfache Planungsmodell in Betrieb geht, muss analysiert werden, wie groß diese Schwankungen maximal sind. Nur so können ausreichende zeitliche und volumetrische Sicherheitszuschläge eingeplant werden, damit das Tagesproduktionsziel (480 ml) trotz dieser Unsicherheiten im Demo-Betrieb niemals gefährdet wird.
3. **[NACH RANGIG] Methode zur Bestimmung der tatsächlichen Produktionsmenge klären:** Da an der Anlage kein physikalischer Durchflusssensor für das erzeugte Destillat existiert, muss geklärt werden, wie die Produktionsmenge für das tägliche Reporting erfasst wird. Soll dies über eine manuelle Messung/Ausliterung durch den Bediener am Ende des Tages geschehen oder soll die Menge mathematisch über die Zeitdauer des aktiven Destillationszustands geschätzt werden?

---

#### 3. Bewusste Einschränkungen

1. **Indirekte Füllstandsüberwachung des Produktbehälters (1,0 Liter):** Da am Destillatbehälter kein kontinuierlicher Füllstandssensor vorhanden ist, kann ein drohendes Überlaufen nicht physikalisch durch die Steuerung überwacht werden. 
   * *Konsequenz:* Das Planungsmodell muss den Füllstand rein rechnerisch (Betriebszeit im Destillationsmodus multipliziert mit der angenommenen Produktionsrate) mitführen und den Betrieb vor Erreichen der 1,0-Liter-Grenze stoppen. Zudem muss organisatorisch sichergestellt sein, dass ein Bediener den Behälter vor jedem neuen Tageszyklus manuell entleert.
2. **Keine Echtzeit-Durchflussmessung für Destillat und Wasserzufluss:** Es existiert keine Sensorik, um den tatsächlichen Fluss des Leitungswassers in die Anlage oder des Destillats aus der Anlage im laufenden Betrieb zu messen.
   * *Konsequenz:* Der genaue Erstellungsfortschritt des Destillats kann während des Betriebs nicht live verfolgt werden. Für den Soll-Ist-Abgleich im Reporting muss mit der rechnerischen Schätzung (z. B. 60 ml pro Stunde im stationären Zustand) gearbeitet werden.
3. **Verzicht auf ein grafisches Bediener-Interface (HMI):** Es wird im gesamten Demo-Projekt keine grafische Oberfläche zur Interaktion mit der Anlage aufgebaut.
   * *Konsequenz:* Der Bediener muss alle Eingaben (z. B. die Freigabe des berechneten Fahrplans oder den manuellen Anstoß einer Neuoptimierung) direkt in der SPS-Entwicklungsumgebung oder über Kommandozeilen-Befehle auf dem PC ausführen. Visualisierungen von Preisen, Fahrplänen und KPIs stehen nur in Form von Texten, Logdateien oder exportierten Berichten (z. B. CSV) zur Verfügung.
