# Backlog

## Informationslücken nach Relevanz einordnen

**Status:** Vorgemerkt  
**Bereich:** Nutzersimulation, Gesprächsführung und Requirements-Bewertung

### Problem

Der Assessment-Agent nennt in Fragen teilweise beispielhafte Werte oder Signale, um eine allgemeine Frage zu verdeutlichen. Wenn die simulierte Nutzerrolle nicht weiß, ob jeder dieser Beispielwerte verfügbar ist, darf daraus nicht automatisch eine echte Informationslücke oder eine teilweise nicht erfüllte Anforderung abgeleitet werden.

Beispiel: Drehzahl, Drehmoment, Differenzdrehzahl und FU-Frequenz wurden als typische Aktorsignale genannt. Gefragt war jedoch allgemein, ob die für Betrieb, Sicherheit und Regelung relevanten Größen erfasst werden. Die unbekannte Verfügbarkeit einzelner Beispiele belegt daher kein Messdefizit.

### Backlog-Punkt 1: Anweisungen für die Nutzersimulation präzisieren

- Vom Assessment-Agenten zur Veranschaulichung genannte Beispiele sind nicht automatisch geforderte Informationen.
- Die simulierte Nutzerrolle soll unbekannte Beispielwerte nicht ungefragt als Informationslücken hervorheben.
- Geantwortet werden soll auf der Abstraktionsebene der eigentlichen Frage.
- Erst wenn ein Wert ausdrücklich abgefragt wird oder für ein konkretes Requirement nachweislich erforderlich ist, soll seine Nichtverfügbarkeit als mögliche Informationslücke festgehalten werden.
- Ein unbekanntes Beispieldetail darf für sich allein keine negative oder teilweise erfüllte Bewertung begründen.

### Backlog-Punkt 2: Nachgelagerter Relevanz-Flow

Nach der Erfassung potenziell fehlender Informationen soll ein eigener Prüfschritt deren Relevanz erörtern:

1. Fehlende Information mit Stage, ursprünglicher Frage und betroffenem Requirement erfassen.
2. Ursprung klassifizieren: ausdrücklich gefordert, für ein Requirement erforderlich, lediglich beispielhaft genannt oder optionales Detail.
3. Relevanz einstufen:
   - **Erforderlich:** für Bewertung oder Umsetzung notwendig.
   - **Nützlich:** verbessert die Bewertung, blockiert sie aber nicht.
   - **Nicht relevant:** für den betrachteten Use Case nicht erforderlich.
4. Nur erforderliche Informationen werden als „Hausaufgabe“ für den Nutzer ausgegeben, jeweils mit Zweck und betroffener Bewertung.
5. Nicht relevante Beispielwerte werden aus der Liste der Informationslücken entfernt und dürfen keine Abwertung verursachen.
6. Bei weiterhin unklarer Relevanz soll der Agent zunächst die Relevanz klären, statt unmittelbar weitere technische Details abzufragen.

### Mögliche Einordnung in den Ablauf

Der Relevanz-Flow kann nach dem Requirements-Check einer Stage und vor dem endgültigen Stage-Fazit ausgeführt werden. Kandidaten werden während des Gesprächs gesammelt, aber erst nach dieser Prüfung als echte Informationslücken oder Nutzer-Hausaufgaben ausgewiesen.

### Akzeptanzkriterien

- Abschlussberichte unterscheiden echte Informationslücken von unbekannten Beispieldetails.
- Jede Hausaufgabe enthält Stage, benötigte Information, Zweck und betroffenes Requirement.
- Unbekannte, nicht relevante Beispieldetails führen nicht zu „unklar“, „teilweise erfüllt“ oder „nicht erfüllt“.
- Der Agent kann begründen, warum eine fehlende Information für den konkreten Use Case erforderlich ist.
