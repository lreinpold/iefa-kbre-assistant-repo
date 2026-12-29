# Stage-Bewertungen des Assessment-Agenten — Session `distraw_20260805_c02`

Persistierte Stage-Summaries (Fazit je Stage inkl. Requirement-Bewertungen und Begründungen),
Quelle: `logs_v2/state_distraw_20260805_c02.json` → `stage_summaries`.

---

## Stage: Systemidentifikation (`subsystems`)

## Erhobene Informationen und fachlicher Kontext
- **Fokus-System:** Eine Labor-Destillationskolonne zur Destillation von Leitungswasser.
- **Betriebsweise und inhärente Flexibilität:** Die Kolonne kennt keinen Teillastbetrieb, sondern arbeitet ausschließlich im Ein-/Aus-Betrieb. Einmal gestartet, läuft das System kontinuierlich durch, bis ein Niveauschalter im Sumpfbehälter auslöst und die SPS den Prozess stoppt. Flexibilität ist somit über die zeitliche Verschiebung der Start-Stopp-Zyklen gegeben. Ein separater Fokus auf ein Subsystem ist nicht erforderlich; das Gesamtsystem ist der Untersuchungsgegenstand.
- **Speichersysteme (Puffer):**
  - *Prozessinterner/Vorgelagerter Puffer:* Fest in die Anlage integrierter Sumpfbehälter mit 1,5 Litern Fassungsvermögen für Leitungswasser.
  - *Nachgelagerter Puffer:* Separater Produktbehälter mit 1,0 Liter Fassungsvermögen für das fertige Destillat.
  - *Weitere Speicher:* Keine weiteren materiellen oder thermischen Puffer vorhanden.
- **Eigene Erzeugungsanlagen und Energiespeicher:** Am Standort existieren weder eigene Energieerzeugungsanlagen (z. B. PV, BHKW) noch elektrische oder thermische Energiespeicher (z. B. Batteriespeicher).

## Offene Punkte
- Keine. Alle Fragen der Checkliste wurden vollständig und eindeutig beantwortet.

## Finale Anforderungsbewertung
- In dieser Informations-Stage ("Systemidentifikation") wurden keine Einzelrequirements bewertet.

---

## Stage: Benefit Strategy (`benefit_strategy`)

## Erhobene Informationen und fachlicher Kontext
- **Fokus-System:** Labor-Destillationskolonne zur Destillation von Leitungswasser mit einer Volllastleistung von ca. 200 W.
- **Geplante Vermarktungsmaßnahme & Ziel:** Es ist ein konkreter Demo-Case auf Basis von echten Preisen des kontinuierlichen Intraday-Handels geplant. Ziel ist die Demonstration des energie-flexiblen Betriebs durch Verschiebung des Stromverbrauchs in günstige Preisfenster bei gleichzeitiger Absicherung des Tagesproduktionsziels.
- **Fahrplantreue & Betriebsweise:** Die Bereitschaft und Fähigkeit zur präzisen Einhaltung von zeitlich vordefinierten Ein- und Ausschaltzeiten (Fahrplänen) ist gegeben.
- **Ziel-Automatisierungsgrad:** Vollautomatisches Betriebskonzept (automatischer Preisabruf, Fahrplanberechnung, Übertragung, Ausführung, Neuplanung, KPI-Berechnung und Reporting). Manuelle Datenübertragungen oder Befehlseingaben sind im Zielkonzept ausdrücklich nicht erwünscht. Der Bediener übernimmt eine rein überwachende Rolle (Fahrplanfreigabe, Anstoß zur Neuoptimierung, KPI-Review). Die aktuell noch manuelle Preisbeschaffung wird als temporäre Umsetzungslücke (Abweichung zum Zielkonzept) eingestuft.
- **Ausschlüsse:** Keine eigene Erzeugung am Standort vorhanden (keine Eigenverbrauchsoptimierung). Peak Load Shaving ist für den Betrieb nicht relevant. Kein direkter Strombeschaffungsvertrag über eigenen Handel vorhanden (für den Demo-Case-Charakter nicht erforderlich).

## Offene Punkte
- Keine. Alle für diese Stage relevanten Fragen der Checkliste wurden vollständig beantwortet.

## Finale Anforderungsbewertung

### Ausgewählte Strategie
- **ID:** `benefit_strategy.intraday_trading`
- **Kontext:** Demo-Case (Forschungs- und Entwicklungsfokus).
- **Viabilität:** Vollständig viabel für den beschriebenen Demo-Case.
- **Fokusentscheidung:** Vom Nutzer als feste Vorgabe ("Given") für alle nachfolgenden Stages definiert.
- **Geltende Hard Requirements:** Da es sich um einen Demo-Case handelt, entfallen produktive Markteintrittshürden (z. B. Mindestleistung > 1 MW). Die anlagenseitigen Hard Requirements (Möglichkeit zur präzisen Fahrplantreue und Vorhandensein eines klaren Optimierungsziels) sind voll erfüllt.
- **Ziel-Automatisierungsgrad:** Vollautomatisch (Closed-Loop-Zielbild mit rein überwachendem Operator).
- **Begründung und Evidenz:** Der Nutzer wünscht explizit die Erprobung des flexiblen Betriebs einer 200-W-Anlage anhand von Intraday-Preissignalen unter Einhaltung des Tagesproduktionsziels. Die technische Eignung der Ein/Aus-Steuerung der Kolonne für feste Fahrpläne ist gegeben.

---

### Bewertung aller Requirement-IDs der Stage
- **`benefit_strategy.variable_tariffs`**: Nicht anwendbar. Der Fokus liegt auf dem Intraday-Handel (Demo-Case); es ist kein variabler Tarifvertrag vorhanden oder geplant.
- **`benefit_strategy.peak_load_shaving`**: Nicht anwendbar. Peak Load Shaving ist für den Nutzer kein relevantes Thema.
- **`benefit_strategy.voltage_management`**: Nicht anwendbar. Kein produktiver Netzdienst geplant; die elektrische Leistung (200 W) liegt weit unter der Hürde von 1 MW.
- **`benefit_strategy.balancing_services`**: Nicht anwendbar. Kein produktiver Netzdienst geplant; die elektrische Leistung (200 W) liegt weit unter der Hürde von 1 MW.
- **`benefit_strategy.redispatch`**: Nicht anwendbar. Kein produktiver Netzdienst geplant; die elektrische Leistung (200 W) liegt weit unter der Hürde von 1 MW.
- **`benefit_strategy.energy_savings`**: Nicht anwendbar. Das primäre Ziel ist die zeitliche Verschiebung von Lasten und nicht die direkte Steigerung der Energieeffizienz durch optimierte Planung.
- **`benefit_strategy.self_consumption`**: Nicht anwendbar. Am Standort ist keine Eigenerzeugung vorhanden.
- **`benefit_strategy.ppa_utilization`**: Nicht anwendbar. Es ist kein PPA-Vertrag vorhanden oder geplant.
- **`benefit_strategy.day_ahead_trading`**: Nicht anwendbar. Der Fokus liegt explizit auf dem kontinuierlichen Intraday-Markt.
- **`benefit_strategy.intraday_trading`**: **Erfüllt (als Demo-Case)**. Die Hard Requirements für die Durchführung eines Demo-Cases (Fähigkeit zur Einhaltung von Ein-/Ausschaltzeiten) sind durch die inhärente Flexibilität der Kolonne und die Nutzerbereitschaft erfüllt. Produktive Marktzugangsvoraussetzungen sind für diesen Anwendungsfall nicht relevant.

---

## Stage: Constraints (`constraints`)

## Erhobene Informationen und fachlicher Kontext

- **Zeitliche Randbedingungen & Thermische Dynamik:** Es existieren keine organisatorischen, vertraglichen oder personellen Einschränkungen (keine festen Laborarbeitszeiten oder Anwesenheitspflichten). Der zeitliche Betrieb wird primär durch die thermische Trägheit limitiert: Die Kolonne benötigt eine Aufheizzeit von ca. 30 Minuten, bevor die Destillatbildung einsetzt. Nach dem Ausschalten kühlt sie anfangs mit ca. 1 °C/Min ab, in der Nähe der Raumtemperatur mit ca. 0,25 °C/Min.
- **Materialflüsse & Puffer:** Der vorgelagerte Sumpfbehälter (1,5 Liter Leitungswasser) und der nachgelagerte Produktbehälter (1,0 Liter Kapazität) werden flexibel außerhalb des Betriebsfensters (zwischen den Tageshorizonten) befüllt bzw. entleert. Es gibt keine Kopplung an vorgelagerte Rohstoffquellen oder nachgelagerte Prozesse im laufenden Betrieb.
- **Kritische Betriebsgrößen & Betriebsparameter:** 
  - Ein Niveauschalter stoppt die Anlage automatisch bei drohendem Leerlauf des Sumpfbehälters. 
  - Die maximale Kapazität des Produktbehälters (1,0 Liter) darf nicht überschritten werden.
  - Die Destillatbildung setzt erst ab einer Kolonnenkopftemperatur von über 90 °C ein.
  - Die Produktionsrate im stationären Betrieb liegt bei ca. 60 ml Destillat pro Stunde.
  - Der Heizer verursacht über 80 % der gesamten elektrischen Leistungsaufnahme und kann unabhängig von den Nebenaggregaten geschaltet werden.
- **Umgebungseinflüsse:** Die Qualität des Leitungswassers ist konstant und hat keinen Einfluss auf den Prozess. Die Raumtemperatur im unklimatisierten Labor schwankt im Tages- und Jahresverlauf spürbar; sie beeinflusst die thermischen Verluste der Kolonne, den Temperaturverlauf und damit direkt die Produktionsrate.
- **Prognostizierbarkeit:** Die physikalischen Prozessparameter (Aufheizzeit, Abkühlverhalten, Produktionsrate) basieren auf Erfahrungswerten und streuen von Lauf zu Lauf merklich aus nicht vollständig verstandenen Ursachen. Einzige Ausnahme ist die Zuordnung der Schaltzustände (Heizer und Nebenaggregate) zur elektrischen Leistung, welche als ausreichend stabil und zuverlässig prognostizierbar eingestuft wird.

## Offene Punkte
- Keine. Alle Fragen der Checkliste wurden vollständig beantwortet.

## Finale Anforderungsbewertung
- In dieser Informations-Stage („Constraints“) wurden keine Einzelrequirements bewertet.

---

## Stage: Sensors (`sensors`)

## Erhobene Informationen und fachlicher Kontext

*   **Energiefluss (elektrischer Verbrauch):** Die elektrische Leistungsaufnahme der Destillationskolonne wird kontinuierlich messtechnisch erfasst, und zwar separat für den Heizer (Hauptverbraucher) und für die übrigen Nebenaggregate.
*   **Material- und Speicherpuffer:**
    *   *Externer Materialspeicher (Produktbehälter, 1,0 Liter):* Es ist keine Füllstandsmessung vorhanden.
    *   *Prozessintegrierter Puffer (Sumpfbehälter, 1,5 Liter):* Es ist kein quantitativ aufgelöster Füllstand vorhanden. Die Überwachung erfolgt ausschließlich binär über einen Niveauschalter zur automatischen Abschaltung bei Leerlauf.
    *   *Prozessintegrierter thermischer Speicher (thermische Trägheit):* Der thermische Zustand wird über quantitative und kontinuierliche Temperaturmessungen im Sumpf und im Kolonnenkopf erfasst.
*   **Materialflüsse:** Weder der Rohstoffzufluss (Leitungswasser) noch die erzeugte Produktmenge (Destillat) werden messtechnisch erfasst.
*   **Abfallströme:** Es fällt kein relevanter Abfall-, Konzentrat- oder Entsorgungsstrom an; es existieren diesbezüglich keine Einschränkungen.
*   **Prozessvariablen und Aktoren:** Die prozesskritischen Temperaturen (Sumpf und Kolonnenkopf) werden kontinuierlich gemessen. Die Schaltzustände der Aktoren (Heizer, Nebenaggregate) liegen als Ein-/Aus-Variablen direkt im SPS-Code vor und sind für das Steuerungsprogramm beobachtbar; eine separate physische Rückmeldung der Aktorstellungen existiert nicht. Sensor- und Aktorwerte sind über die SPS-Entwicklungsumgebung einsehbar.
*   **Umgebungseinflüsse:** Die Raumtemperatur im Labor schwankt spürbar und beeinflusst die thermischen Verluste sowie die Produktionsrate der Kolonne; sie wird jedoch nicht messtechnisch erfasst.
*   **Rohstoffqualität:** Die Qualität des Leitungswassers ist konstant und hat keinen Einfluss auf den Prozess; eine Messung ist nicht vorhanden.
*   **Netzdienste / Grid-Messung:** Es werden keine Netzdienstleistungen erbracht; Netzzustandsgrößen (Spannung/Frequenz) werden an der Anlage nicht gemessen.

## Offene Punkte

*   Keine. Alle Fragen der Checkliste wurden vollständig und eindeutig beantwortet.

## Finale Anforderungsbewertung

*   **`sensors.material_storage_fill_level`**: **Nicht erfüllt**. Der Füllstand des externen 1,0-Liter-Produktbehälters wird nicht messtechnisch erfasst („Nein, der Fuellstand des Produktbehaelters wird nicht gemessen“).
*   **`sensors.process_inherent_storage_state`**: **Teilweise erfüllt**. Die thermische Trägheit wird über Sumpf- und Kopftemperatur quantitativ gemessen („Die Temperatur wird im Sumpf und im Kolonnenkopf quantitativ gemessen“). Das Wasservolumen im integrierten Sumpfbehälter wird jedoch nur binär überwacht („Der Niveauschalter im Sumpfbehaelter liefert nur ein binaeres Schwellwertsignal, einen quantitativ aufgeloesten Fuellstand gibt es nicht“).
*   **`sensors.energy_storage_state_of_charge`**: **Nicht anwendbar**. Am Standort existieren keine elektrischen oder thermischen Energiespeicher („Am Standort existieren weder eigene Energieerzeugungsanlagen [...] noch elektrische oder thermische Energiespeicher“).
*   **`sensors.storage_energy_flows`**: **Nicht anwendbar**. Keine Energiespeicher am Standort vorhanden, für die Energieflüsse erfasst werden müssten.
*   **`sensors.energy_generation_measurement`**: **Nicht anwendbar**. Es existiert keine eigene Energieerzeugung am Standort.
*   **`sensors.energy_consumption_measurement`**: **Erfüllt**. Die elektrische Leistungsaufnahme der Kolonne wird separat für den Heizer und die Nebenaggregate messtechnisch erfasst („Die Leistungsaufnahme wird getrennt fuer den Heizer und fuer die uebrigen Nebenaggregate gemessen“).
*   **`sensors.waste_flow_measurement`**: **Nicht anwendbar**. Es fällt kein relevanter Abfall- oder Konzentratstrom an („Nein, bei uns faellt kein relevanter Abfall-, Konzentrat- oder Entsorgungsstrom an“).
*   **`sensors.incoming_material_flow_measurement`**: **Nicht anwendbar**. Es liegen keine prozessualen oder zeitlichen Restriktionen bezüglich der Zufuhr des Leitungswassers vor, die eine kontinuierliche Flussmessung zwingend erfordern würden.
*   **`sensors.product_flow_measurement`**: **Nicht erfüllt**. Die erzeugte Destillatmenge wird im laufenden Betrieb nicht messtechnisch erfasst („Nein, weder der Wasserzufluss noch die erzeugte Destillatmenge wird gemessen“).
*   **`sensors.actuator_position_tracking`**: **Erfüllt**. Die Schaltzustände von Heizer und Nebenaggregaten liegen als Variablen direkt im SPS-Code vor und sind somit für das Steuerungsprogramm beobachtbar („Die Schaltzustaende von Heizer und Nebenaggregaten liegen als Ein-/Aus-Variablen im SPS-Code vor“).
*   **`sensors.process_variable_measurement`**: **Erfüllt**. Die prozesskritischen Temperaturen (Sumpf und Kolonnenkopf) werden kontinuierlich gemessen („Die Temperatur wird im Sumpf und im Kolonnenkopf quantitativ gemessen“).
*   **`sensors.state_variable_measurement`**: **Erfüllt**. Relevante Zustandsvariablen wie die Temperaturen werden kontinuierlich gemessen („Die Temperatur wird im Sumpf und im Kolonnenkopf quantitativ gemessen“). Die Füllstände und thermischen Speicherzustände werden separat über die spezifischen Speicher-Requirements bewertet.
*   **`sensors.grid_state_measurement`**: **Nicht anwendbar**. Es werden keine Netzdienstleistungen erbracht („die Kolonne für den flexiblen Betrieb anhand von Intraday-Preisen gesteuert werden soll“).
*   **`sensors.other_physical_quantity_measurement`**: **Nicht anwendbar**. Es wurden keine weiteren prozessrelevanten physikalischen Größen identifiziert, die nicht über andere Anforderungen abgedeckt sind.
*   **`sensors.material_quality_measurement`**: **Nicht anwendbar**. Die Qualität des Leitungswassers ist konstant und hat keinen Einfluss auf den Prozess („Die Qualität des Leitungswassers ist konstant und hat keinen Einfluss auf den Prozess“).
*   **`sensors.ambient_condition_measurement`**: **Nicht erfüllt**. Die schwankende Raumtemperatur im Labor, die nachweislich die thermischen Verluste und die Produktivität beeinflusst, wird nicht gemessen („Nein, die Raumtemperatur im Labor wird nicht gemessen“).

---

## Stage: Operational Planning (`operational_planning`)

```markdown
## Erhobene Informationen und fachlicher Kontext
- **Status quo der Betriebsplanung:** Im aktuellen regulären Betrieb der Labor-Destillationskolonne werden keine proaktiven Betriebspläne oder Fahrpläne erstellt. Die Anlage wird manuell bei Bedarf gestartet und läuft kontinuierlich durch, bis sie über den Niveauschalter stoppt.
- **Geplante Betriebsplanung (Demo-Case):** 
  - Für den geplanten Demo-Case soll eine proaktive Fahrplanung eingeführt werden, die die konkreten Ein- und Ausschaltzeiten (Betriebszustand Heizer Ein/Aus) der Kolonne für den jeweiligen Tag vorgibt.
  - Ziel ist die Verschiebung des Stromverbrauchs in kostengünstige Zeitfenster auf Basis echter Intraday-Preise.
  - Das tägliche Produktionsziel von 480 ml Destillat innerhalb von 24 Stunden hat oberste Priorität und muss durch den Fahrplan stets abgesichert werden (auch bei Ausweichen in teurere Stunden).
  - Der Fahrplan muss prozesskritische Grenzen über den Planungshorizont hinweg einhalten (insbesondere das maximale Fassungsvermögen des 1,0-Liter-Produktbehälters sowie thermische Restriktionen).
- **Ausschlüsse und Einschränkungen:**
  - **Keine echte Marktteilnahme:** Echte Marktmechanismen (z. B. Gebotsabgabe, Mindestgebotsgrößen, Vorlaufzeiten) sind im Demo-Case nicht relevant; die Preise dienen als reines Eingangssignal.
  - **Keine Energiebezugsziele:** Es existieren keine Lastobergrenzen oder Gesamtstromverbrauchsziele für die Planung.
  - **Eines Optimierungsziel:** Die Stromkostenminimierung ist das einzige Optimierungsziel. CO₂-Reduktion oder ökologisches Reporting sind nicht Teil des Demos.
  - **Keine Alternativpläne:** Der Bediener wünscht keine Auswahl aus mehreren alternativen Plänen; es wird genau ein optimaler Fahrplan berechnet.
- **Planungslogik und Algorithmus:** Ob die Erstellung des Fahrplans im Demo-Case über einen mathematischen Optimierungsalgorithmus oder über heuristische/regelbasierte Logiken erfolgen soll, ist im aktuellen Projektstand noch nicht entschieden.
- **Re-Planning:** Im Zielkonzept soll bei Abweichungen eine automatische Neuplanung untertägig erfolgen; alternativ kann der Bediener eine manuelle Neuoptimierung anstoßen.

## Offene Punkte
- Keine. Alle Fragen der Checkliste wurden vollständig und eindeutig beantwortet.

## Finale Anforderungsbewertung

- **`operational_planning.create_operating_plan`**: **Nicht erfüllt**. Im aktuellen Systemzustand wird kein proaktiver Betriebsplan oder Fahrplan erstellt („Heute erstellen wir keine Betriebsplaene, wir starten die Kolonne einfach“).
- **`operational_planning.respect_market_mechanisms`**: **Nicht anwendbar**. Für den Demo-Case ist keine aktive Marktteilnahme mit Geboten vorgesehen („Eine echte Marktteilnahme mit Geboten, Vorlaufzeiten oder Mindestgebotsgroessen ist im Demo-Case nicht vorgesehen“).
- **`operational_planning.ensure_production_targets`**: **Nicht erfüllt**. Ein Konzept zur mathematischen oder logischen Absicherung des Tagesproduktionsziels (480 ml) im Rahmen einer Betriebsplanung ist im Ist-Zustand nicht vorhanden („Umgesetzt ist davon heute noch nichts“).
- **`operational_planning.ensure_energy_targets`**: **Nicht anwendbar**. Es sind keine spezifischen Energieumwandlungsziele oder Lastgrenzen vorgegeben („Weder eine Lastobergrenze noch ein Zielwert fuer den Gesamtverbrauch sind vorgegeben“).
- **`operational_planning.keep_variables_within_limits`**: **Nicht erfüllt**. Die rechnerische Berücksetzung und Einhaltung von Behälter- und Prozessgrenzen über den Planungshorizont hinweg ist aktuell noch nicht implementiert („Umgesetzt ist davon heute noch nichts“).
- **`operational_planning.optimize_target_quantity`**: **Unklar (bewusst offen)**. Es ist im aktuellen Projektstand explizit noch nicht festgelegt, ob ein mathematischer Optimierungsalgorithmus oder eine heuristische Logik zur Minimierung der Stromkosten eingesetzt werden soll („ob per Optimierungsalgorithmus oder Heuristik, ist offen“).
- **`operational_planning.suitable_planning_logic`**: **Nicht erfüllt**. Eine Methode zur automatischen oder systematischen Erstellung von Fahrplänen existiert im heutigen Betrieb nicht („Heute erstellen wir keine Betriebsplaene“).
- **`operational_planning.multi_objective_weighting`**: **Nicht anwendbar**. Die Stromkostenminimierung ist das einzige Optimierungsziel des Demo-Cases („Nein, die Stromkosten sind das einzige Optimierungsziel“).
- **`operational_planning.replanning`**: **Nicht erfüllt**. Da im heutigen Betrieb keine Fahrpläne vorliegen, existiert auch kein Prozess zur Anpassung oder zum Re-Planning bei Abweichungen („Heute erstellen wir keine Betriebsplaene“).
- **`operational_planning.alternative_plans`**: **Nicht anwendbar**. Der Bediener fordert keine Alternativpläne zur Auswahl („Es wird genau einen kostenoptimierten Fahrplan geben. Alternative Fahrplaene zur Auswahl sind nicht Teil des Demos“).
```

---

## Stage: Planning Model (`planning_model`)

## Erhobene Informationen und fachlicher Kontext
- **Status quo Planungsmodell:** Es existiert aktuell kein mathematisches, logisches, simulationsbasiertes oder anderweitiges Planungsmodell für den Betrieb der Labor-Destillationskolonne. 
- **Einstiegs- und Skip-Regel:** Durch die explizite Verneinung eines existierenden Planungsmodells wurden alle nachfolgenden detaillierten Fragen zu Modellstrukturen, Parametern und Kostenfaktoren im Ist-Zustand übersprungen.
- **Systemkontext (Zusammenfassung der Rahmenbedingungen):**
  - Die Anlage (200 W Volllast) arbeitet im Ein-/Aus-Betrieb. Sie weist eine thermische Trägheit auf (ca. 30 min Aufheizzeit, Abkühlung mit 0,25 bis 1 °C/min), die die Produktivität bestimmt (stationär ca. 60 ml Destillat/h).
  - Puffer vorhanden: Sumpfbehälter (1,5 l Wasser, nur binärer Niveauschalter) und separater Produktbehälter (1,0 l, keine Messung).
  - Zielstellung für den Demo-Case: Absicherung eines Tagesproduktionsziels von 480 ml Destillat innerhalb von 24 Stunden bei gleichzeitiger Minimierung der Stromkosten anhand von kontinuierlichen Intraday-Strompreisen.

## Offene Punkte
- Keine. Die Erhebung der Status-quo-Modelleigenschaften ist mit dem klaren "Nein" bezüglich der Existenz eines Modells vollständig abgeschlossen.

## Finale Anforderungsbewertung

### Nicht erfüllte Requirements
- **`planning_model.production_rate_relationship`**: **Nicht erfüllt**. Es existiert kein Modell, um die Relation zwischen der stationären Produktionsrate (ca. 60 ml/h) und dem elektrischen Energiebedarf der Kolonne abzubilden (Evidenz: *"Nein, ein solches Planungsmodell gibt es bei uns nicht"*).
- **`planning_model.external_factors`**: **Nicht erfüllt**. Der nachweisliche Einfluss der unklimatisierten Raumtemperatur auf die thermischen Verluste und die Produktivität der Kolonne ist modellseitig nicht erfasst.
- **`planning_model.discrete_operational_states`**: **Nicht erfüllt**. Die diskreten Zustände (Ein/Aus, Aufheizphase) werden in keinem Planungsmodell abgebildet.
- **`planning_model.state_sequences`**: **Nicht erfüllt**. Die prozessualen Sequenzen (Aufheizen $\rightarrow$ stationäre Destillation $\rightarrow$ Abkühlen) sind nicht modelliert.
- **`planning_model.transition_conditions`**: **Nicht erfüllt**. Bedingungen für Zustandsübergänge (z. B. Erreichen einer Kopftemperatur von > 90 °C vor Beginn der Destillation) sind nicht im Modell hinterlegt.
- **`planning_model.state_durations`**: **Nicht erfüllt**. Mindestlaufzeiten (z. B. bedingt durch die 30-minütige Aufheizzeit) werden modellseitig nicht berücksichtigt.
- **`planning_model.thermal_dynamics`**: **Nicht erfüllt**. Die für die Betriebsplanung hochrelevante thermische Trägheit (Temperaturtrajektorie im Sumpf und Kopf) ist nicht mathematisch modelliert.
- **`planning_model.storage_state`**: **Nicht erfüllt**. Die Füllstände bzw. Kapazitäten der Speicher (Sumpfbehälter und Produktbehälter) werden in keinem Planungsmodell dynamisch mitgeführt.
- **`planning_model.production_volume`**: **Nicht erfüllt**. Das Tagesproduktionsziel von 480 ml Destillat ist modellseitig nicht als einzuhaltende Randbedingung hinterlegt.
- **`planning_model.operational_boundaries`**: **Nicht erfüllt**. Rechnerische Grenzen (z. B. die Vermeidung des Überlaufens des 1,0-Liter-Produktbehälters) werden mangels Modell nicht überwacht.
- **`planning_model.relevant_variable_costs`**: **Nicht erfüllt**. Es existiert kein Planungsmodell, um variable Kosten zur Fahrplanoptimierung zu berechnen.
- **`planning_model.energy_carrier_costs`**: **Nicht erfüllt**. Die zeitlich variablen Preise des kontinuierlichen Intraday-Strommarkts werden in keinem Modell als Kostenfaktor berücksichtigt.

### Nicht anwendbare Requirements
- **`planning_model.process_quality_relationship`**: **Nicht anwendbar**. Die Qualität des Leitungswassers ist konstant; es existieren keine zu planenden Prozessqualitätsindikatoren.
- **`planning_model.energy_generation_relationship`**: **Nicht anwendbar**. Das System ist ein reiner Verbraucher und erzeugt selbst keine Energie.
- **`planning_model.logistic_dependencies`**: **Nicht anwendbar**. Es existieren im laufenden Betrieb keine materialfluss- oder energieseitigen Kopplungen an andere Ressourcen.
- **`planning_model.greenhouse_gas_emissions`**: **Nicht anwendbar**. Die Reduktion von CO₂-Emissionen ist kein explizites Ziel des Demo-Cases.
- **`planning_model.capital_costs`**: **Nicht anwendbar**. Investitionskosten sind für die operative Fahrplanung im Demo-Case nicht relevant.
- **`planning_model.logistics_costs`**: **Nicht anwendbar**. Es fallen keine fahrplanabhängigen Entsorgungs- oder Logistikkosten an.
- **`planning_model.flexibility_revenue`**: **Nicht anwendbar**. Erlöse aus Netzdiensten sind aufgrund der geringen Anschlussleistung (200 W) und des reinen Intraday-Fokus ausgeschlossen.
- **`planning_model.capacity_charges`**: **Nicht anwendbar**. Leistungspreise/Netznutzungsentgelte sind für das System und die genutzte Flexibilität im Demo-Case nicht relevant.
- **`planning_model.salary_costs`**: **Nicht anwendbar**. Ein vollautomatischer Betrieb ist geplant; es ergeben sich keine flexibilitätsbedingten Lohnkostenänderungen.
- **`planning_model.emission_costs`**: **Nicht anwendbar**. CO₂- oder andere Emissionskosten sind für den Betrieb der Laboranlage nicht relevant.
- **`planning_model.production_media_costs`**: **Nicht anwendbar**. Es werden keine weiteren Hilfsmedien (wie Druckluft) eingesetzt.
- **`planning_model.material_costs`**: **Nicht anwendbar**. Die Rohstoffkosten für Leitungswasser sind vernachlässigbar klein und fließen nicht in die operative Optimierung ein.
- **`planning_model.maintenance_costs`**: **Nicht anwendbar**. Es wird nicht erwartet, dass sich die Instandhaltungskosten durch das Anlagensetting im Demo-Betrieb signifikant verändern oder modelliert werden müssen.

---

## Stage: Execution (`execution`)

## Erhobene Informationen und fachlicher Kontext
- **Fokus-System & Betriebsweise:** Labor-Destillationskolonne (200 W Volllast), für die ein proaktiver, fahrplanbasierter Betrieb (Intraday-Handel-Demo-Case) geplant ist.
- **Manueller Ist-Zustand:** Im aktuellen Betrieb existieren keine Fahrpläne oder proaktiven Betriebspläne. Start und Stopp der Anlage (SPS-Programm) werden rein manuell über die SPS-Entwicklungsumgebung am Labor-PC angestoßen.
- **Ablaufsteuerung:** Nach dem manuellen Start läuft die Kolonne kontinuierlich durch, bis die SPS den Prozess über das binäre Signal des Niveauschalter-Schwellwerts im Sumpfbehälter stoppt.
- **Abweichungsbehandlung (Replanning):** Da keine Fahrpläne vorliegen, findet im Ist-Zustand keine Überwachung von Plan-Ist-Abweichungen statt. Es existieren keinerlei Mechanismen für ein untertägiges Replanning oder für die Erstellung interner Flexibilitätsabrufe.
- **Steuerbefehle:** Es erfolgt keine automatische Generierung, zeitliche Triggerung oder automatische Übertragung von Steuerbefehlen (z. B. Schaltsignale für den Heizer) an die SPS.

## Offene Punkte
- Keine. Alle Fragen der Checkliste wurden vollständig beantwortet.

## Finale Anforderungsbewertung

- **`execution.replan_or_internal_flex_call`**: **Nicht erfüllt**. Im aktuellen System ist kein Mechanismus vorhanden, um Abweichungen zwischen Betriebsplan und Messwerten zu erkennen oder eine Neuplanung anzustoßen (Evidenz: *„Heute gibt es weder Fahrplaene noch eine Neuplanung, weder manuell noch automatisiert.“*).
- **`execution.distribute_reactive_flex_calls`**: **Nicht anwendbar**. Für den Demo-Case wird ein rein proaktiver Ansatz verfolgt; reaktive Flexibilitätsabrufe von externen Akteuren sind nicht vorgesehen (Evidenz: Bestätigung der proaktiven Ausrichtung im Rahmen der Benefit-Strategy und Bestätigung der Zusammenfassung).
- **`execution.generate_accurate_control_commands`**: **Nicht erfüllt**. Es werden keine Steuerbefehle automatisch generiert, um Pläne im realen System umzusetzen (Evidenz: *„Es werden keine Steuerbefehle automatisch generiert oder gesendet.“*).
- **`execution.automate_control_command_generation`**: **Nicht erfüllt**. Da der Betrieb nicht fahrplanbasiert automatisiert ist, existiert auch keine automatisierte Erzeugung von Steuerbefehlen (Evidenz: *„Es werden keine Steuerbefehle automatisch generiert oder gesendet.“*).
- **`execution.send_commands_to_control_system`**: **Nicht erfüllt**. Es findet keine automatische Übermittlung von Steuerbefehlen an die Steuerung statt; der Anlagenstart/-stopp wird manuell über die SPS-Software ausgelöst (Evidenz: *„Wir starten und stoppen das SPS-Programm manuell ueber die SPS-Entwicklungsumgebung am Labor-PC...“*).
- **`execution.send_commands_at_appropriate_times`**: **Nicht erfüllt**. Da keine automatisierten Steuerbefehle vorliegen, erfolgt auch keine zeitgerechte Übermittlung zur Fahrplanumsetzung (Evidenz: *„Es werden keine Steuerbefehle automatisch generiert oder gesendet.“*).

---

## Stage: Forecast (`forecast`)

Anbei ist die zusammenfassende Dokumentation der Ergebnisse und Bewertungen aus der Stage **Forecast** zur Persistierung.

---

## Erhobene Informationen und fachlicher Kontext

- **Status quo Prognosen:** Im aktuellen Betrieb der Labor-Destillationskolonne werden keine Prognosen oder Vorhersagen (weder für Stromlasten, Preise noch für die Raumtemperatur) aktiv genutzt.
- **Energie- und Marktpreisdaten:** Zukünftige Preisdaten des kontinuierlichen Intraday-Handels für kommende Lieferperioden können prinzipiell über den Börsenbetreiber bezogen werden. Dieser Abruf erfolgt im aktuellen Ist-Zustand jedoch ausschließlich manuell. Es existiert keine zyklische, automatisierte oder maschinenlesbare Schnittstelle zur automatischen Bereitstellung dieser Preisprognosen für die Betriebsplanung.
- **Verbrauchsprognosen:** Es werden derzeit keine Prognosen zur elektrischen Last (Stromverbrauch) der Kolonne generiert.
- **Ausschlüsse und Relevanzgrenzen:** Prognosen zur Eigenerzeugung aus erneuerbaren Energien, zu nachgelagerten Produktionsmengen, zu vorgelagerten Materialflüssen sowie zur Material- bzw. Wasserqualität sind für das System nicht relevant (keine Eigenerzeugung vorhanden, keine laufenden logistischen Kopplungen im Betrieb, konstante Wasserqualität).

## Offene Punkte
- Keine. Alle Fragen der Checkliste wurden vollständig und eindeutig beantwortet.

## Finale Anforderungsbewertung

- **`forecast.market_participation_load`**: **Nicht erfüllt**. Für die Einplanung der Kolonne in den Intraday-Handel ist eine Lastprognose erforderlich, welche im aktuellen System nicht generiert wird (Evidenz: *"Nein, Prognosen nutzen wir fuer den Betrieb bisher nicht."*).
- **`forecast.energy_and_market_prices`**: **Teilweise erfüllt**. Zukünftige Preise des kontinuierlichen Intraday-Handels können zwar manuell abgerufen werden, ein automatisierter und zyklischer Abruf für das angestrebte vollautomatische Betriebskonzept existiert jedoch nicht (Evidenz: *"Einen zyklischen oder automatisierten maschinenlesbaren Abruf der jeweils aktuellen Preise gibt es aber nicht."*).
- **`forecast.self_generation_load`**: **Nicht anwendbar**. Am Standort ist keine Eigenerzeugung vorhanden; eine Lastprognose zur Eigenverbrauchsmaximierung ist somit nicht relevant (Evidenz: Keine eigene Energieerzeugung am Standort).
- **`forecast.peak_load_shaving_load`**: **Nicht anwendbar**. Peak Load Shaving ist kein Bestandteil des Anwendungsfalls (Evidenz: Reiner Fokus auf Intraday-Handel).
- **`forecast.external_actor_load`**: **Nicht anwendbar**. Es existiert keine Kooperation mit externen Akteuren, die eine Lastprognose anfordern (Evidenz: Keine externen Datenanforderungen vorhanden).
- **`forecast.variable_renewable_generation`**: **Nicht anwendbar**. Es ist keine eigene Erzeugungsanlage am Standort vorhanden (Evidenz: Keine eigene Energieerzeugung am Standort).
- **`forecast.downstream_production_volume`**: **Nicht anwendbar**. Es bestehen keine logistischen Abhängigkeiten zu nachgelagerten Prozessen im laufenden Betrieb (Evidenz: Keine Kopplung an nachgelagerte Prozesse).
- **`forecast.upstream_material_flow`**: **Nicht anwendbar**. Es bestehen keine logistischen Abhängigkeiten zu vorgelagerten Prozessen im laufenden Betrieb (Evidenz: Keine Kopplung an vorgelagerte Prozesse).
- **`forecast.ambient_and_weather_conditions`**: **Nicht anwendbar**. Es wird kein Anwendungsfall betrieben oder angestrebt, der eine aktive Wetterprognose erfordert (Evidenz: Keine Nutzung von Umgebungsprognosen).
- **`forecast.incoming_material_quality`**: **Nicht anwendbar**. Die Qualität des Leitungswassers ist konstant und hat keinen variablen Einfluss auf den Prozess (Evidenz: Konstante Wasserqualität).

---

## Stage: Simulation (`simulation`)

## Erhobene Informationen und fachlicher Kontext
- **Status quo Simulation:** Im aktuellen Betrieb der Labor-Destillationskolonne existieren keinerlei Simulationsmodelle oder -werkzeuge, und es werden keine Simulationen durchgeführt.
- **Simulative Vorab-Absicherung von Betriebsplänen:** Es ist für den geplanten Demo-Case keine simulative Absicherung, Verifizierung oder Vorab-Validierung berechneter Fahrpläne vorgesehen. Die berechneten Fahrpläne (Schaltzeiten für den Heizer) sollen ohne vorherige Prüfung direkt an der physischen Anlage ausgeführt werden.
- **Virtuelle Tests im Engineering (Development Testing):** Ein virtuelles Testen der Steuerungs- und Optimierungssoftware gegen ein Simulationsmodell der Kolonne ist für das Projekt nicht vorgesehen. Das System wird direkt in einem achtwöchigen physischen Versuchsbetrieb ohne vorherige virtuelle Inbetriebsetzung getestet.
- **Simulationsgestütztes Prozessverständnis:** Es ist bekannt, dass die physikalischen Prozessparameter (wie Aufheizzeit, Abkühlverhalten, Produktionsrate) merklich von Lauf zu Lauf streuen und die exakten Ursachen hierfür im Ist-Zustand nicht vollständig verstanden sind. Dennoch ist der Einsatz simulationsbasierter Modelle zur Ursachenforschung (z. B. zur Untersuchung von Energieverlusten oder Umgebungseinflüssen) für den Demo-Case nicht geplant.

## Offene Punkte
- Keine. Alle für diese Stage relevanten Fragen der Checkliste wurden vollständig und eindeutig beantwortet.

## Finale Anforderungsbewertung

- **`simulation.predeployment_feasibility`**: **Nicht anwendbar**. 
  - *Begründung:* Die Relevanzbedingung zur simulativen Vorab-Validierung von Betriebsplänen ist nicht gegeben, da im anvisierten Demo-Case eine direkte Ausführung ohne simulative Absicherung festgelegt ist.
  - *Evidenz:* *"Eine simulative Vorab-Absicherung der Fahrplaene ist bei uns nicht vorgesehen; der Demo-Case sieht die direkte Ausfuehrung vor."*

- **`simulation.development_testing`**: **Nicht anwendbar**.
  - *Begründung:* Das Testen von Planungsmodellen und Steuerungskomponenten gegen ein virtuelles Ressourcenmodell ist im Engineering-Prozess des Nutzers nicht vorgesehen.
  - *Evidenz:* *"Auch ein virtueller Test der Software gegen ein Kolonnenmodell ist nicht eingeplant. Der Demo laeuft in einem Horizont von acht Wochen ohne groessere Umbauten."*

- **`simulation.process_understanding`**: **Nicht anwendbar**.
  - *Begründung:* Obwohl die Kennwerte der Kolonne im Betrieb schwanken und die Ursachen hierfür nicht vollends transparent sind, wird der Einsatz eines physikalischen Simulationsmodells zur Ursachenforschung vom Nutzer nicht in Betracht gezogen bzw. ist nicht Bestandteil des Vorhabens.
  - *Evidenz:* *"Fakt ist: Die Kennwerte streuen merklich von Lauf zu Lauf, und die Ursachen sind bei uns nicht vollstaendig verstanden. Ob eine Simulation das richtige Mittel waere, kann ich nicht beurteilen; bisher setzen wir keine ein."*

---

## Stage: Data & Information Management (`data_and_information_management`)

## Erhobene Informationen und fachlicher Kontext
- **Fokus-System:** Labor-Destillationskolonne zur Destillation von Leitungswasser (Volllastleistung ca. 200 W).
- **Status quo Datenmanagement:** Es existiert keine dedizierte, zentrale Datenmanagement- oder Integrationskomponente zur automatischen Koordination und Weiterleitung von Daten. Der Datenaustausch erfolgt im aktuellen Setup auf Best-Effort-Basis ohne Verfügbarkeitsgarantien über einen einzelnen PC, der für die SPS-Entwicklung und -Ausführung genutzt wird.
- **Datenzugriff & Schnittstellen:** Der genutzte PC kann auf SPS-Werte und lokal gespeicherte Eingangsdateien zugreifen. Ein direkter, maschinenlesbarer Zugriff auf externe Daten (wie die für den Demo-Case benötigten kontinuierlichen Intraday-Strompreise) existiert nicht. Diese Preisdaten müssen von einem Bediener manuell abgerufen und übertragen werden.
- **Semantische Interoperabilität & Standards:** Eine semantisch eindeutige Definition der ausgetauschten Daten oder ein übergreifendes Informationsmodell ist nicht vorhanden. Die SPS verfügt werkseitig über einen OPC-UA-Server, über den Sensorwerte prinzipiell ausgelesen werden könnten; dieser Server wird jedoch für den Datenaustausch nicht aktiv genutzt (Zugriff erfolgt direkt über die SPS-Entwicklungsumgebung). Weitere Schnittstellen- oder Datenstandards (z. B. ISA-95, ISA-88, Verwaltungsschale) sind nicht im Einsatz.
- **Datenverteilung:** Es sind keine automatisierten Übertragungsabläufe implementiert, die eine korrekte und zeitgerechte Verteilung von Daten (z. B. zukünftigen Fahrplänen) an die beteiligten IT-Komponenten sicherstellen oder garantieren können.

## Offene Punkte
- Keine. Alle Fragen der Checkliste wurden vollständig und eindeutig beantwortet.

## Finale Anforderungsbewertung

- **`data_and_information_management.managed_data_exchange`**: **Nicht erfüllt**.
  - *Begründung:* Das angestrebte vollautomatische Betriebskonzept erfordert einen automatisierten Datenaustausch, es existiert jedoch keine koordinierende Integrations- oder Routingkomponente.
  - *Evidenz:* *"Eine zentrale Komponente fuer Daten- und Informationsrouting gibt es nicht. Bisher brauchten wir nur den einen zentralen PC..."*

- **`data_and_information_management.semantic_interoperability`**: **Nicht erfüllt**.
  - *Begründung:* Die zwischen den Komponenten ausgetauschten Daten sind semantisch nicht eindeutig definiert; ein Informationsmodell liegt nicht vor.
  - *Evidenz:* *"Nein, eine semantisch eindeutige Definition der ausgetauschten Daten oder ein Informationsmodell haben wir nicht."*

- **`data_and_information_management.correct_distribution`**: **Nicht erfüllt**.
  - *Begründung:* Die korrekte und zeitgerechte Verteilung von Daten an die verschiedenen IT-Komponenten ist nicht gewährleistet und erfolgt rein auf Best-Effort-Basis.
  - *Evidenz:* *"Nein, sichergestellt ist das nicht. Der interne Datenaustausch laeuft auf Best-Effort-Basis ohne Verfuegbarkeitsgarantie, und es gibt keine automatisierten Uebertragungsablaeufe."*

- **`data_and_information_management.component_access`**: **Nicht erfüllt**.
  - *Begründung:* Es existiert kein durchgängiger Zugriff auf alle flexibilitätsrelevanten Datenquellen, da der manuelle Übertrag von externen Strompreisen durch einen Bediener erforderlich ist.
  - *Evidenz:* *"Einen direkten maschinenlesbaren Zugriff auf aktuelle externe Strompreise hat der PC nicht; die muss ein Bediener erst manuell uebertragen."*

---

## Stage: Analytics (`analytics`)

```markdown
## Erhobene Informationen und fachlicher Kontext

- **Status quo der energetischen und betrieblichen Analyse (Analytics):** Im aktuellen Betrieb der Labor-Destillationskolonne werden keinerlei Soll-Ist-Vergleiche, Abweichungserkennungen, Prozessbewertungen oder Nutzenberechnungen durchgeführt.
- **Konzept für das geplante Demo-Projekt:**
  - **Finanzieller Nutzen & Baseline:** Der finanzielle Nutzen der Energieflexibilität soll im Demo-Szenario explizit quantifiziert werden. Als konventionelle Referenz (Baseline) für den Vergleich wird ein fiktiver Betrieb zu den frühestmöglichen Zeiten (ohne Preisoptimierung) definiert.
  - **Geplante KPIs:** Für die analytische Bewertung des flexiblen Demo-Betriebs sind folgende Kennzahlen vorgesehen: tägliche Stromkosten (absolut), Stromkosten pro Liter Destillat, die tatsächlich produzierte Menge pro Tag, die Erfüllung des Tagesproduktionsziels (480 ml) sowie der geplante versus gemessene Energieverbrauch und die Produktionsmenge.
- **Ausschlüsse und Relevanzgrenzen:**
  - **Andere Kostenfaktoren:** Stromkosten sind der einzige variable Faktor, der im Rahmen der Analysen betrachtet wird. Kosten für Wasser, Wartung, Verschleiß, Personal, Emissionen sowie Kapitalkosten werden für das Demo-Projekt als konstant oder irrelevant eingestuft.
  - **Ökologische Ziele:** Eine CO₂-Reduktion oder ökologisches Reporting sind keine Ziele des Vorhabens und werden analytisch nicht ausgewertet.
  - **Alternative Pläne:** Es wird stets nur ein einziger, optimaler Fahrplan berechnet und ausgeführt; ein Vergleich alternativer Pläne findet nicht statt.

## Offene Punkte
- Keine. Alle Fragen der Checkliste wurden vollständig und eindeutig beantwortet.

## Finale Anforderungsbewertung

- **`analytics.plan_actual_execution_accuracy`**: **Nicht erfüllt**. Im aktuellen Betrieb existieren keinerlei Soll-Ist-Vergleiche, um die Ausführungsgenauigkeit von Betriebsplänen zu bewerten (Evidenz: *"Nein, Soll-Ist-Vergleiche oder eine Abweichungserkennung gibt es bei uns heute nicht."*).
- **`analytics.real_time`**: **Nicht erfüllt**. Da im Ist-Zustand keine Soll-Ist-Vergleiche durchgeführt werden, erfolgt auch keine Echtzeitanalyse (Evidenz: *"Nein, Soll-Ist-Vergleiche oder eine Abweichungserkennung gibt es bei uns heute nicht."*).
- **`analytics.energy_plan_actual`**: **Nicht erfüllt**. Ein Abgleich des geplanten Energieverbrauchs mit realen Messdaten zur Einhaltung von Betriebsplänen findet heute nicht statt (Evidenz: *"Nein, Soll-Ist-Vergleiche oder eine Abweichungserkennung gibt es bei uns heute nicht."*).
- **`analytics.generation_plan_actual`**: **Nicht anwendbar**. Am Standort ist keine Eigenerzeugung vorhanden (Evidenz: Keine eigene Energieerzeugung am Standort).
- **`analytics.production_plan_actual`**: **Nicht erfüllt**. Ein Vergleich der geplanten Produktionsmenge mit dem tatsächlich erzeugten Volumen findet im aktuellen Zustand nicht statt (Evidenz: *"Nein, Soll-Ist-Vergleiche oder eine Abweichungserkennung gibt es bei uns heute nicht."*).
- **`analytics.quality_plan_actual`**: **Nicht erfüllt**. Es werden keine Soll-Ist-Vergleiche für Prozessqualitätsindikatoren durchgeführt (Evidenz: *"Nein, Soll-Ist-Vergleiche oder eine Abweichungserkennung gibt es bei uns heute nicht."*).
- **`analytics.deviation_detection`**: **Nicht erfüllt**. Eine automatisierte Erkennung von Abweichungen zwischen Plänen und echten Messwerten ist derzeit nicht implementiert (Evidenz: *"Nein, Soll-Ist-Vergleiche oder eine Abweichungserkennung gibt es bei uns heute nicht."*).
- **`analytics.operator_notification`**: **Nicht erfüllt**. Mangels Abweichungserkennung existiert im aktuellen Betrieb kein System zur Benachrichtigung des Operators (Evidenz: *"Nein, Soll-Ist-Vergleiche oder eine Abweichungserkennung gibt es bei uns heute nicht."*).
- **`analytics.quantify_benefits_and_drawbacks`**: **Nicht erfüllt**. Eine Quantifizierung der Vor- und Nachteile des flexiblen Betriebs findet im Ist-Zustand nicht statt (Evidenz: *"Heute quantifizieren wir nichts."*).
- **`analytics.financial_benefit`**: **Nicht erfüllt**. Ein finanzieller Nutzenvergleich gegenüber einem konventionellen Referenzbetrieb ist im aktuellen Zustand nicht umgesetzt (Evidenz: *"Heute quantifizieren wir nichts."*).
- **`analytics.energy_cost`**: **Nicht erfüllt**. Die tatsächlich anfallenden Energiekosten des flexiblen Betriebs werden derzeit analytisch nicht quantifiziert (Evidenz: *"Heute quantifizieren wir nichts."*).
- **`analytics.production_volume`**: **Nicht erfüllt**. Eine Quantifizierung des erzielten Produktionsvolumens zur Absicherung der Produktivität erfolgt im heutigen Betrieb nicht (Evidenz: *"Heute quantifizieren wir nichts."*).
- **`analytics.other_cost_factors`**: **Nicht anwendbar**. Die Relevanzbedingung ist nicht erfüllt, da Stromkosten der einzige variable Faktor sind und alle übrigen Kosten als konstant oder irrelevant definiert wurden (Evidenz: *"Wasser, Wartung, Verschleiss, Personal, Emissionen und Kapitalkosten gelten fuer den Demo als konstant oder irrelevant."*).
- **`analytics.ecological_benefit`**: **Nicht anwendbar**. CO₂-Einsparungen und ökologisches Reporting sind für das Projekt explizit ausgeschlossen (Evidenz: *"Nein, CO2-Reduktion und oekologisches Reporting sind keine Ziele des Demos."*).
- **`analytics.compare_alternative_plans`**: **Nicht anwendbar**. Der Betrieb sieht keine Berechnung oder Bewertung von alternativen Betriebsplänen vor (Evidenz: Siehe Stage `operational_planning`: *"Es wird genau einen kostenoptimierten Fahrplan geben. Alternative Fahrplaene zur Auswahl sind nicht Teil des Demos"*).
```

tool: Call `stage_transition` with `next_stage_id="human_machine_interface"`.

---

## Stage: Human Machine Interface (HMI) (`human_machine_interface`)

## Erhobene Informationen und fachlicher Kontext
- **Status quo HMI:** Es existiert derzeit kein Human Machine Interface (HMI) oder eine vergleichbare grafische Benutzeroberfläche für den Betrieb der Labor-Destillationskolonne. Das Fehlen eines HMI ist eine bewusste Entscheidung und explizit Teil des aktuellen Testfalls.
- **Interaktion und Anlagensteuerung:** Das Auslesen von Prozessmesswerten sowie die Eingabe von Sollwerten und Betriebszuständen erfolgen direkt im Betrieb über die SPS-Entwicklungsumgebung auf dem Labor-PC.
- **Informationsdarstellung und Datenexport:** Aufgrund des fehlenden HMI erfolgt keine Visualisierung von internen Messwerten, externen Preisen, Fahrplänen, Prognosen, KPIs oder der energetischen Nutzenbewertung für den Bediener über eine dedizierte Oberfläche. Ein Datenexport (z. B. CSV, Berichte) über ein HMI ist ebenfalls nicht vorhanden.
- **Betriebsweise:** Es wird ein proaktiver Ansatz (tägliche Fahrplanerstellung für den kontinuierlichen Intraday-Handel) verfolgt. Ein reaktiver Ansatz mit der Notwendigkeit, auf kurzfristige externe Flexibilitätsabrufe zu reagieren, ist nicht vorgesehen.

## Offene Punkte
- Keine. Alle Fragen der Checkliste wurden vollständig und eindeutig beantwortet.

## Finale Anforderungsbewertung

- **`human_machine_interface.flexibility_user_input`**: **Nicht erfüllt**. Es existiert keine Benutzeroberfläche zur Eingabe von Parametern bezüglich des energieflexiblen Betriebs (Evidenz: *"Nein, ein HMI gibt es derzeit nicht."*).
- **`human_machine_interface.user_control_commands`**: **Nicht erfüllt**. Das System akzeptiert keine Steuerbefehle über eine HMI; Sollwertvorgaben erfolgen direkt in der SPS-Software (Evidenz: *"Sollwerte und Messwerte lesen und setzen wir im Betrieb ueber die SPS-Entwicklungsumgebung."*).
- **`human_machine_interface.configure_planning`**: **Nicht erfüllt**. Die Konfiguration der proaktiven Betriebsplanung (z. B. Planungshorizonte) über ein HMI ist mangels Schnittstelle ausgeschlossen (Evidenz: *"Nein, ein HMI gibt es derzeit nicht."*).
- **`human_machine_interface.adjust_operational_goals`**: **Nicht erfüllt**. Operative Ziele wie das Tagesproduktionsziel können nicht über ein HMI angepasst werden (Evidenz: *"Nein, ein HMI gibt es derzeit nicht."*).
- **`human_machine_interface.adjust_model_parameters`**: **Nicht erfüllt**. Die Anpassung von Planungsmodell-Parametern über eine Benutzeroberfläche ist nicht möglich (Evidenz: *"Nein, ein HMI gibt es derzeit nicht."*).
- **`human_machine_interface.trigger_planning`**: **Nicht erfüllt**. Das manuelle Anstoßen oder die untertägige Re-Planung über eine Bedieneroberfläche ist nicht implementiert (Evidenz: *"Nein, ein HMI gibt es derzeit nicht."*).
- **`human_machine_interface.save_information`**: **Nicht erfüllt**. Es existiert keine HMI-Funktion zum Speichern oder Exportieren relevanter Daten im gewünschten Format (Evidenz: *"Nein, ein HMI gibt es derzeit nicht."*).
- **`human_machine_interface.display_measurements`**: **Nicht erfüllt**. Kontinuierliche Prozessmessungen werden nicht auf einer Benutzeroberfläche für den Bediener visualisiert (Evidenz: *"Sollwerte und Messwerte lesen und setzen wir im Betrieb ueber die SPS-Entwicklungsumgebung."*).
- **`human_machine_interface.display_external_information`**: **Nicht erfüllt**. Externe Daten (Intraday-Preise) können mangels HMI nicht dargestellt werden (Evidenz: *"Nein, ein HMI gibt es derzeit nicht."*).
- **`human_machine_interface.display_flexibility`**: **Nicht anwendbar**. Die Kolonne wird proaktiv fahrplanbasiert betrieben; eine Anzeige der aktuellen/prognostizierten Flexibilität zur Reaktion auf externe reaktive Flexibilitätsabrufe ist für den Anwendungsfall nicht relevant (Evidenz: Fokus auf proaktiven Intraday-Handel gemäß Benefit Strategy).
- **`human_machine_interface.display_operating_plan`**: **Nicht erfüllt**. Der berechnete fahrplanbasierte Betriebsplan kann auf keinem HMI dargestellt werden (Evidenz: *"Nein, ein HMI gibt es derzeit nicht."*).
- **`human_machine_interface.display_forecasts`**: **Nicht erfüllt**. Prognoseinformationen (z. B. Preisprognosen) werden nicht auf einer Benutzeroberfläche dargestellt (Evidenz: *"Nein, ein HMI gibt es derzeit nicht."*).
- **`human_machine_interface.display_kpis`**: **Nicht erfüllt**. KPIs des energie-flexiblen Betriebs werden mangels HMI-Komponente nicht für den Bediener visualisiert (Evidenz: *"Nein, ein HMI gibt es derzeit nicht."*).
- **`human_machine_interface.display_benefits_and_drawbacks`**: **Nicht erfüllt**. Ein Vergleich der Vor- und Nachteile (z. B. finanzielle Einsparungen gegenüber einer Baseline) kann auf keiner Oberfläche ausgegeben werden (Evidenz: *"Nein, ein HMI gibt es derzeit nicht."*).

---

## Stage: External Interfaces / Communication (`communication`)

tool: Call `persist_stage_summary` with `summary="## Erhobene Informationen und fachlicher Kontext

*   **Systemkontext & Externe Akteure:** Das System (Labor-Destillationskolonne, 200 W) wird im Rahmen eines reinen Forschungs- und Entwicklungs-Demo-Cases betrieben. Es sind keine externen Akteure wie Netzbetreiber oder Aggregatoren aktiv in den Anwendungsfall eingebunden. 
*   **Externer Datenzugriff:** Die einzige benötigte externe Datenquelle sind die kontinuierlichen Intraday-Strompreise. Der Abruf dieser Preisdaten erfolgt im Ist-Zustand ausschließlich manuell durch den Bediener und ist nicht automatisiert oder maschinenlesbar implementiert.
*   **Interner Datenaustausch (IT/OT):** Der interne Datenaustausch zwischen dem PC und der SPS-Steuerung ist im aktuellen Zustand nicht sichergestellt und erfolgt auf Best-Effort-Basis ohne jegliche Verfügbarkeitsgarantie. Der PC greift proprietär direkt über die SPS-Entwicklungsumgebung auf das Steuerungsprogramm zu. Standardisierte Schnittstellen oder Kommunikationsprotokolle wie der native OPC-UA-Server der SPS werden im Ist-Zustand nicht für den Datenaustausch genutzt.
*   **Marktteilnahme und Netzdienste:** Eine aktive, produktive Marktteilnahme mit Gebotsabgabe findet nicht statt. Es werden keine Netzdienstleistungen erbracht. Daher besteht keine Notwendigkeit für die Übermittlung von Lastprognosen, Flexibilitätspotenzialen oder den Empfang von externen Flexibilitätsaufrufen.

## Offene Punkte

*   Keine. Alle Fragen der Checkliste wurden vollständig und eindeutig beantwortet.

## Finale Anforderungsbewertung

*   **`communication.external_actor_exchange`**: **Teilweise erfüllt**. Die für den Demo-Case benötigten externen Intraday-Preisdaten sind prinzipiell verfügbar, ihr Abruf erfolgt im Ist-Zustand jedoch ausschließlich manuell durch einen Bediener und nicht automatisiert oder maschinenlesbar (Evidenz: *„...wird von einem Bediener manuell durchgeführt...“*).
*   **`communication.internal_component_exchange`**: **Nicht erfüllt**. Der interne Datenaustausch zwischen den Komponenten ist im aktuellen Zustand nicht sichergestellt. Er läuft auf Best-Effort-Basis ohne Verfügbarkeitsgarantie und proprietär über die SPS-Software, ohne die Nutzung standardisierter Protokolle (Evidenz: *„Sichergestellt ist der nicht, er laeuft auf Best-Effort-Basis ohne Verfuegbarkeitsgarantie. Der PC greift ueber die SPS-Entwicklungsumgebung auf die SPS zu; der native OPC-UA-Server der SPS wird nicht genutzt...“*).
*   **`communication.market_bids`**: **Nicht anwendbar**. Es findet keine aktive Marktteilnahme mit Gebotsplatzierung oder -annahme statt (Evidenz: Bestätigung der Fokussierung auf einen reinen Demo-Case).
*   **`communication.communicate_load_and_flexibility_forecasts`**: **Nicht anwendbar**. Es existieren keine externen Akteure, die die Bereitstellung von Lastprognosen oder Flexibilitätspotenzialen verlangen (Evidenz: Bestätigung, dass keine externen Akteure wie Netzbetreiber oder Aggregatoren beteiligt sind).
*   **`communication.receive_grid_operator_calls`**: **Nicht anwendbar**. Da keine Netzdienste erbracht werden, entfällt der Empfang von Flexibilitätsaufrufen von Netzbetreibern (Evidenz: Bestätigung, dass keine Netzdienste erbracht werden).
*   **`communication.receive_aggregator_calls`**: **Nicht anwendbar**. Da kein Aggregator oder ähnlicher Dienstleister in den Use Case eingebunden ist, entfällt der Empfang von Flexibilitätsaufrufen (Evidenz: Bestätigung, dass kein Aggregator involviert ist)."`.

---

## Stage: Data Storage (`data_storage`)

## Erhobene Informationen und fachlicher Kontext
- **Status quo Datenspeicherung:** Für den Betrieb der Labor-Destillationskolonne werden aktuell keine Betriebsdaten kontinuierlich erfasst, protokolliert oder in einer Datenbank (bzw. einem Historian-System) persistent gespeichert.
- **Systemkontext (Zusammenfassung der Relevanz):** Durch die vollständige Verneinung einer kontinuierlichen Datenaufzeichnung entfallen alle nachgelagerten spezifischen Speicherungskategorien für den geplanten proaktiven Intraday-Demo-Case.

## Offene Punkte
- Keine. Alle Fragen der Checkliste wurden vollständig und eindeutig beantwortet und das Fazit vom Nutzer freigegeben.

## Finale Anforderungsbewertung

- **`data_storage.support_engineering_and_evaluation`**: **Nicht erfüllt**. Es findet keine Speicherung von Betriebsdaten statt, um das Engineering und die Evaluierung energie-flexibler Betriebsstrategien zu unterstützen (Evidenz: *„Nein, die Betriebsdaten werden nicht kontinuierlich erfasst oder in einer Datenbank bzw. einem Historian gespeichert.“*).
- **`data_storage.planning_model_data`**: **Nicht erfüllt**. Für den geplanten proaktiven Ansatz werden keine operativen Daten (z. B. Verbrauchsdaten, Produktionsvolumen, Umgebungstemperaturen) kontinuierlich und persistent gespeichert, um ein Planungsmodell zu entwickeln oder zu aktualisieren (Evidenz: *„Nein, die Betriebsdaten werden nicht kontinuierlich erfasst...“*).
- **`data_storage.operational_planning_data`**: **Nicht erfüllt**. Es werden keine Daten zur Durchführung der operativen Planung (wie Modellparameter oder historische externe Preise) persistent gespeichert (Evidenz: *„Nein, die Betriebsdaten werden nicht kontinuierlich erfasst...“*).
- **`data_storage.control_program_data`**: **Nicht erfüllt**. Prozesswerte, Stellgrößen, Sollwerte oder Schaltbedingungen werden nicht für das Engineering oder die Ausführung von Steuerungsprogrammen aufgezeichnet (Evidenz: *„Nein, die Betriebsdaten werden nicht kontinuierlich erfasst...“*).
- **`data_storage.strategy_evaluation_data`**: **Nicht erfüllt**. Relevante Daten zur späteren Bewertung der energie-flexiblen Betriebsstrategie (wie der tatsächliche Energieverbrauch, die erzeugte Destillatmenge oder Stromkosten) werden nicht gespeichert (Evidenz: *„Nein, die Betriebsdaten werden nicht kontinuierlich erfasst...“*).

---

## Stage: Control (`control`)

## Erhobene Informationen und fachlicher Kontext

- **Code-Zugriff und Entwicklung:** Der SPS-Code der Destillationskolonne wird vom Nutzer komplett selbst entwickelt. Es besteht uneingeschränkter und direkter Zugriff auf den Quellcode des Steuerungsprogramms.
- **Aktorsteuerung:** Alle prozessrelevanten Aktoren (Heizer und Nebenaggregate) werden direkt und vollautomatisch über Ein-/Aus-Variablen im SPS-Programm geschaltet. Es ist keine manuelle Bedienung von Aktoren vor Ort erforderlich.
- **Datenzugriff und Schnittstellen:**
  - *Lesender Zugriff:* Die SPS verfügt ab Werk über einen nativen OPC-UA-Server, über den Sensorwerte für übergeordnete IT-Komponenten grundsätzlich ausgelesen werden können. Diese Schnittstelle wird im aktuellen Setup jedoch nicht aktiv genutzt.
  - *Schreibender Zugriff:* Ein Schreiben von Sollwerten oder Steuerbefehlen in das laufende Programm von außen ist technisch nicht möglich. Extern können lediglich das Starten und das Beenden des gesamten SPS-Programms getriggert werden.
- **Regelungskonzept:** Die Steuerung der Kolonne ist als reine Ein-/Aus-Steuerung (Vorwärtsregelung / Feed-forward) ohne lokalen Temperaturregelkreis und ohne Kaskadenregelung ausgeführt. Als einzige prozessuale Rückkopplung (Feedback) fungiert ein binärer Niveauschalter im Sumpfbehälter, der bei drohendem Leerlauf den Prozess stoppt.
- **Leistungsprognose:** Da die Zuordnung der Schaltzustände zur elektrischen Leistungsaufnahme stabil ist, kann der Energiebedarf der Kolonne zuverlässig auf Basis des Betriebszustands vorhergesagt werden (ca. 200 W Volllast im Ein-Zustand des Heizers).
- **Zugehörige Subsysteme (Speicher / Erzeugung):** Die identifizierten materiellen Puffer (Sumpf- und Produktbehälter) sind rein passive Medienbehälter und besitzen keine eigenen, separaten Steuerungsprogramme. Eine Eigenerzeugungsanlage existiert am Standort nicht.

## Offene Punkte

- Keine. Alle Fragen der Checkliste wurden vollständig und eindeutig beantwortet.

## Finale Anforderungsbewertung

- **`control.higher_level_sensor_access`**: **Erfüllt**.
  - *Begründung:* Die Steuerung ermöglicht über den integrierten OPC-UA-Server prinzipiell den Zugriff auf Sensorwerte durch übergeordnete IT-Komponenten.
  - *Evidenz:* „Die SPS hostet nativ einen OPC-UA-Server, ueber den sich die Sensorwerte grundsaetzlich auslesen liessen; genutzt wird die Schnittstelle derzeit nicht.“

- **`control.send_signals_to_actuators`**: **Erfüllt**.
  - *Begründung:* Das Steuerungsprogramm sendet die Schaltsignale direkt und automatisch an die relevanten Aktoren.
  - *Evidenz:* „Die Aktoren werden von der SPS geschaltet, Heizer und Nebenaggregate haengen als Ein-/Aus-Variablen im SPS-Code. Manuell vor Ort bedienen muessen wir nichts...“

- **`control.receive_automatic_commands`**: **Nicht erfüllt**.
  - *Begründung:* Da der geplante Demo-Case eine vollautomatische Fahrplanausführung vorsieht, müsste die SPS Sollwerte und Befehle von außen empfangen können. Dies ist im aktuellen Steuerungsprogramm nicht implementiert.
  - *Evidenz:* „In das laufende Steuerungsprogramm lassen sich von aussen keine Werte schreiben. Von aussen geht nur das Starten und Beenden des Programms.“

- **`control.predict_energy_from_state_and_setpoints`**: **Erfüllt**.
  - *Begründung:* Der Energiebedarf der Kolonne kann anhand des gesteuerten Betriebszustands (Heizer Ein/Aus) präzise und zuverlässig für die Betriebsplanung vorhergesagt werden.
  - *Evidenz:* „Die Zuordnung der Schaltzustaende zur elektrischen Leistung gilt bei uns als ausreichend zuverlaessig; der Volllastwert liegt bei etwa 200 W.“

---

## Stage: Actuators (`actuators`)

## Erhobene Informationen und fachlicher Kontext

*   **Aktorsteuerung & Betriebsweise:** Die Labor-Destillationskolonne wird ausschließlich diskret im Ein-/Aus-Betrieb gesteuert. Es ist keine kontinuierliche Leistungsregelung vorhanden.
*   **Unabhängigkeit der Aktoren:** Der Heizer (Hauptverbraucher, ca. 200 W Volllast) und die Nebenaggregate lassen sich unabhängig voneinander über die SPS schalten.
*   **Logische Aggregation:** Die Nebenaggregate (Pumpe, Mischer und Kühlung) verfügen zwar physisch über drei getrennte SPS-Ausgänge, sind steuerungstechnisch jedoch an eine einzige, gemeinsame Ein-/Aus-Variable gekoppelt und schalten somit stets gemeinsam.
*   **Eignung für den Use Case:** Für den geplanten Intraday-Handels-Demo-Case (Forschungs- und Entwicklungsfokus) ist diese diskrete Betriebsweise vollkommen ausreichend. Der Fahrplan basiert auf der zeitlichen Verschiebung von Betriebsfenstern (diskrete Ein- und Ausschaltzeiten). Eine kontinuierliche Leistungsregelung wird für das Erreichen des Tagesproduktionsziels im Rahmen des Demos nicht benötigt.

## Offene Punkte

*   Keine. Alle Fragen der Checkliste wurden vollständig beantwortet und das Fazit vom Nutzer freigegeben.

## Finale Anforderungsbewertung

*   **`actuators.execute_control_signals`**: **Erfüllt**. Die Aktoren führen die über das Steuerungsprogramm gesetzten binären Schaltsignale direkt und automatisch aus, um den Energiewandlungsprozess (Heizung) und die Hilfsmedien zu steuern. 
    * *Evidenz:* Heizer und Nebenaggregate werden direkt über Ein-/Aus-Variablen im SPS-Code geschaltet, ohne dass manuelle Eingriffe vor Ort nötig sind. Zudem lassen sich Heizer und Nebenaggregate unabhängig voneinander ansteuern.
*   **`actuators.use_case_suitability`**: **Erfüllt**. Die diskreten Aktoren sind für den spezifischen Demo-Anwendungsfall (zeitliche Verschiebung von Betriebszyklen anhand von Intraday-Preisen) vollkommen geeignet. 
    * *Evidenz:* Der Nutzer bestätigte ausdrücklich: „Für unseren Demo-Case reicht das diskrete Ein-/Aus-Schalten aus: Der Fahrplan besteht genau aus solchen Ein- und Ausschaltzeiten, und der Verbrauch wird über die zeitliche Verschiebung der Betriebsfenster verlagert.“ Eine kontinuierliche Regelung ist prozessual nicht erforderlich.
