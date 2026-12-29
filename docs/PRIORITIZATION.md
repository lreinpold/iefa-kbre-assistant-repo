# Priorisierungsphase (Abschluss-Feature)

**Status:** Entwurf, Stand 2026-08-04 (Feedback-Runde 1 eingearbeitet)

## Zweck

Wenn alle 16 Stages abgeschlossen sind (`completed_stage_ids` enthält alle Stage-IDs
aus `AppConfig.stages`), erhält der Agent eine Benachrichtigung, dass die
Informationserhebung vollständig ist, und wechselt in eine finale
**Priorisierungsphase**. Dort erstellt er aus allen persistierten Stage-Summaries
eine priorisierte Liste an Maßnahmen, die der Betreiber umsetzen sollte, um sein
System energie-flexibel betreiben zu können.

Damit bekommt der Workflow einen definierten Endzustand — bisher konnte der Agent
nach der letzten Stage nur in bereits abgeschlossene Stages zurückwechseln.

## Input

Die einzige fachliche Informationsquelle sind die 16 persistierten Stage-Summaries
(`state.stage_summaries`). Jede Summary enthält:

1. **Erhobene Informationen und fachlicher Kontext** — der Status quo des Systems
   bezüglich des Stage-Aspekts.
2. **Offene Punkte** — explizit als unbekannt/nicht verfügbar markierte Informationen.
3. **Finale Anforderungsbewertung** — pro Requirement-ID ein Status:
   *Erfüllt*, *Teilweise erfüllt*, *Nicht erfüllt*, *Unklar*, *Nicht anwendbar*.

Sonderfälle:
- `subsystems` und `constraints` haben keine Anforderungsbewertung (nur Kontext).
  Die Constraints begrenzen, welche Maßnahmen überhaupt praktikabel sind.
- `benefit_strategy` liefert statt Einzelbewertungen die gewählte Benefit-Strategie.
  Sie definiert das Ziel, auf das alle Maßnahmen einzahlen.

## Rolle des Agenten (wichtig)

Der Agent soll bei der Priorisierung sein eigenes fachliches und logisches Wissen
über Energieflexibilität, Automatisierung und Produktionssysteme aktiv einsetzen.
Die Ebenen und Regeln in diesem Dokument sind Orientierung und Leitplanke — kein
starres Schema, das "stumpf" abzuarbeiten ist. Wo das konkrete System eine
begründete Abweichung nahelegt, soll der Agent abweichen und die Abweichung kurz
begründen.

## Ableitung der Maßnahmen (Grundregeln)

1. **Quelle:** Maßnahmen werden aus Requirements mit Status *Nicht erfüllt* oder
   *Teilweise erfüllt* sowie aus den dokumentierten Defiziten der Summaries
   abgeleitet. Erfüllte und nicht anwendbare Requirements erzeugen keine Maßnahmen.
2. **Klärungsaufgaben:** Unklare Requirements und offene Punkte aus den Summaries
   sind inhaltlich weitgehend dasselbe (offene Punkte sind meist der Grund, warum
   ein Requirement unklar blieb) — sie werden gemeinsam betrachtet, dedupliziert
   und zu **Klärungsaufgaben** ("Hausaufgaben") statt zu Umsetzungs-Maßnahmen:
   Welche Information muss beschafft werden, und wofür wird sie gebraucht?
   Zusätzlich wird ihre **Dringlichkeit** eingestuft: In welche Prioritätsebene
   würde die daraus resultierende Maßnahme fallen? Klärungsaufgaben, deren
   Ergebnis Ebene-1/2-Maßnahmen betrifft, werden als **dringlich** gekennzeichnet;
   Klärungen, die nur Optimierungsthemen (Ebene 4) betreffen, sind nachrangig.
3. **Bündelung:** Mehrere Defizite können in eine Maßnahme münden (z. B. mehrere
   fehlende Messgrößen → eine Maßnahme "Sensorik nachrüsten für X, Y, Z").
   Die Zuordnung zu Requirement-IDs ist rein intern (für Nachvollziehbarkeit und
   Evals in der Tool-Ausgabe) — dem Nutzer gegenüber wird ausschließlich über
   erkannte Defizite in seinem System argumentiert, nie über Requirement-IDs.
4. **Machbarkeit respektieren:** Wenn aus den Summaries hervorgeht, dass eine Größe
   nicht messbar oder eine Nachrüstung nicht praktikabel ist, wird keine
   Sensorik-Maßnahme vorgeschlagen. Stattdessen wird die Lücke als bewusste
   Einschränkung ausgewiesen (ggf. mit Kompensations-Maßnahme, z. B. Schätzung
   über Ersatzgrößen — nur wenn aus den Summaries ableitbar).
5. **Reifegrad berücksichtigen:** Ebenen, deren Ziele laut Summaries bereits erfüllt
   sind, entfallen. Liegt z. B. bereits eine belastbare, historisierte Datenbasis
   vor, gibt es keine Ebene-1/2-Maßnahmen — der Einstieg erfolgt direkt bei Ebene 3.

## Die vier Prioritätsebenen (interne Reifegrad-Logik)

Die Ebenen sind das **interne Ordnungsprinzip des Agenten**. Dem Nutzer werden
sie nicht als Nummern oder Labels präsentiert — er erhält eine durchgängig
priorisierte Liste (siehe Output-Format). Die Zuordnung von Maßnahmen zu Ebenen
erfolgt LLM-basiert anhand der folgenden Beschreibungen; die genannten Stages sind
Orientierungsbeispiele, keine Regeln. Dieselbe Komponente kann in zwei Ebenen
auftauchen (rudimentäre Version früh, Ausbau spät).

### Ebene 1 — Messbarkeit herstellen (Sensorik)

Grundlogik: Ohne Messung keine Daten, ohne Daten keine Flexibilität.

- Fehlende Sensoren für relevante Größen nachrüsten, wo es geeignete Sensoren gibt
  und der Einbau praktikabel ist.
- Zugriff auf bereits vorhandene, aber nicht angebundene Messstellen herstellen
  (z. B. Signal liegt in der SPS, ist aber nicht auslesbar).
- Typische Quellen: `sensors`, teils `actuators` (Rückmeldung von Stellzuständen).

### Ebene 2 — Datenbasis aufbauen

Messwerte müssen aufgezeichnet werden, bevor irgendetwas geplant oder optimiert
werden kann.

- Kontinuierliches Logging/Historisierung der relevanten Größen einrichten
  (Zeitstempel, Granularität, Retention).
- Eine belastbare Datenbasis über einen ausreichenden Zeitraum erheben.
- Grundlegende Datenflüsse intern verfügbar machen.
- Typische Quellen: `data_storage`, `data_and_information_management`.

### Ebene 3 — Strategie ausarbeiten und zum Laufen bringen

Ziel dieser Ebene ist ein grundsätzlich funktionsfähiger Case, mit dem erste
praktische Erfahrungen gesammelt werden können — nicht Perfektion.

- Planungsabläufe definieren: Wie werden Pläne erstellt? Wie wird auf Abweichungen
  reagiert? Wie werden Pläne und Abweichungsreaktionen in der Praxis umgesetzt?
- Ein **erstes einfaches Planungsmodell** erstellen: Es soll grundsätzlich den
  Zusammenhang zwischen Nutzen (Utility) und Energieverbrauch abbilden — ohne
  durchoptimierte Präzision. Die Verfeinerung ist Teil von Ebene 4.
- Umsetzungskette schließen: Plan → Steuerbefehle → Ausführung (auch mit manuellen
  Zwischenschritten akzeptabel).
- Ein **rudimentäres HMI**: Der Bediener sieht insbesondere, wie gut Plan und
  Realität übereinstimmen, und kann eingreifen.
- **Grundsätzliche Analytik**: zeigt ebenfalls die Plan-Ist-Übereinstimmung und
  quantifiziert in gewissen Grenzen die erzielten Benefits bzw. zusätzlichen
  Kosten — ohne dabei besonders präzise sein zu müssen.
- Typische Quellen: `operational_planning`, `planning_model` (Basis-Version),
  `execution`, `control`, `benefit_strategy`-Umsetzung, Basis-Anteile von
  `human_machine_interface` und `analytics`.

### Ebene 4 — Optimierung und Finalisierung

Erst angehen, wenn die grundsätzliche Strategie steht und sich in ersten Tests als
praktikabel erwiesen hat.

- Vollständige Automatisierung aller Zugriffe auf externe Daten (Preise, Prognosen,
  Marktsignale).
- Präzisierung von Prognosewerten, Aufbau eigener Prognosemodelle.
- Verfeinerung des Planungsmodells (Präzision, zusätzliche Constraints/Zustände).
- Simulation zur Validierung/Optimierung von Plänen.
- Ausbau und Feinschliff von HMI und Analytik über das rudimentäre Niveau hinaus.
- Typische Quellen: `forecast`, `simulation`, `communication`, Ausbau-Anteile von
  `planning_model`, `human_machine_interface` und `analytics`.

### Sortierung innerhalb einer Ebene

Innerhalb einer Ebene werden Maßnahmen danach sortiert, wie stark sie die gewählte
Benefit-Strategie blockieren: Was den Kern-Case verhindert, kommt vor dem, was ihn
nur verbessert. Abhängigkeiten zwischen Maßnahmen werden benannt
("setzt voraus: …").

## Output-Format (nutzerorientiert)

Kein formales Schema, keine sichtbaren Ebenen-Labels, keine Requirement-IDs.
Der Nutzer erhält eine **durchgängig priorisierte Maßnahmenliste** in natürlicher
Sprache. Wichtig zur Form: Es ist eine **echte Liste, kein Fließtext** — jede
Maßnahme ist ein eigener, klar abgegrenzter Listenpunkt, und die Reihenfolge der
Punkte entspricht der Priorität (wichtigste Maßnahme zuerst). Pro Maßnahme:

- **Titel** (kurz, imperativ)
- **Beschreibung**: Was ist zu tun, bezogen auf das konkrete System des Nutzers,
  und warum an dieser Stelle der Reihenfolge (Begründung in Alltagssprache, z. B.
  "ohne diese Messwerte fehlt die Grundlage für alles Weitere")
- **Abgeleitet aus**: den im Gespräch erkannten Defiziten (in Nutzersprache)
- **Abhängigkeiten**: Maßnahmen, die vorher erledigt sein müssen (falls vorhanden)

Zusätzlich, als **separate, klar getrennte Listen** (ebenfalls je Punkt ein
eigener Listeneintrag, sortiert nach Priorität/Dringlichkeit):

- **Klärungsaufgaben** (dedupliziert aus unklaren Requirements und offenen
  Punkten): Information, Zweck — dringliche zuerst und als solche gekennzeichnet
- **Bewusste Einschränkungen**: nicht behebbare Lücken (z. B. nicht messbare Größen)

Intern (Tool-Ausgabe/Log, nicht Nutzer-sichtbar) bleibt die Zuordnung
Maßnahme → Ebene → Requirement-IDs erhalten, damit Evals und Nachvollziehbarkeit
möglich sind.

## Ablauf (interaktiv, wie eine Stage)

1. Der Code erkennt deterministisch, dass alle 16 Stages abgeschlossen sind, und
   wechselt statt in die Stage-Auswahl in die Priorisierungsphase (Benachrichtigung
   an den Agenten: "Alle Stages abgeschlossen. Nächster Schritt: Priorisierung.").
   Der Trigger ist **zustandsbasiert** (alle Stages abgeschlossen UND noch keine
   Priorisierung persistiert), nicht ereignisbasiert — damit greifen auch bereits
   abgeschlossene Alt-Sessions beim nächsten Aufruf automatisch in die
   Priorisierungsphase (wichtig fürs Testen mit existierenden Sessions).
2. Der Agent erzeugt den Priorisierungs-Vorschlag über einen **dedizierten
   Tool-Aufruf** (Reasoning-Modell, analog `requirements_check`), der alle
   Stage-Summaries als Input erhält.
3. Der Vorschlag wird mit dem Nutzer diskutiert (wie ein Stage-Fazit): Der Nutzer
   kann Einordnungen korrigieren, Maßnahmen ergänzen oder streichen.
4. Nach Zustimmung des Nutzers wird das Ergebnis persistiert — auf demselben Weg
   wie eine Stage-Summary (Eintrag im State, z. B. unter dem Schlüssel
   `prioritization` in `stage_summaries` bzw. einem analogen Feld). Das ist der
   definierte Endzustand der Session.

## Bewusste Vereinfachungen (entschieden)

- Kein Sonderhandling für `/stage reset` nach Abschluss: Wer eine Stage neu machen
  will, hätte das vor der Priorisierung tun müssen. Experimentelles Tool, kein
  Production-Hardening.
- Persistenz wie bei Stage-Summaries (Markdown-Text im State); kein zusätzliches
  strukturiertes JSON-Artefakt in der ersten Version.
