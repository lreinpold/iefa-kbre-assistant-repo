# Dekanter (Ausgangszustand): Experimente der Dissertation

Fall-Kennung der Pipeline: `decanter_raw`. Diese Laeufe sind abgeschlossen und werden in
Kapitel 9 der Dissertation ausgewertet (Verifikation, Abschnitt 9.1). Sie sind eingefroren und
duerfen nicht neu erzeugt oder ueberschrieben werden.

## Laeufe

| Sitzung | Rolle | Zeitstempel | Modell | Beschreibung sha256 (12) | Urteile |
|---|---|---|---|---|---|
| `decanter_live_20260818_134500` | **Referenzlauf** | 2026-08-17T22:48:42 | gemini-3.5-flash | f017424a9203 | 120 |
| `decanter_live_20260818_001` | weiterer Lauf | 2026-08-17T22:48:33 | gemini-3.5-flash | f017424a9203 | 120 |
| `decanter_20260818_004836` | weiterer Lauf | 2026-08-17T22:48:37 | gemini-3.5-flash | f017424a9203 | 120 |
| `decanter_20260818_01` | weiterer Lauf | 2026-08-17T22:48:46 | gemini-3.5-flash | f017424a9203 | 120 |

Alle vier Laeufe wurden am 18. August 2026 mit demselben Modellstand und derselben
Anlagenbeschreibung gefahren.

Hinweis zum Feld `generation.model` in den Assessments: Es nennt das Modell, das die Urteile nach
dem Lauf aus den Stage-Zusammenfassungen in die JSON-Struktur uebertragen hat, nicht das
Dialogmodell.

## Inhalt je Lauf

- `assessment_<sitzung>.json`: die 120 Urteile des Systems, Grundlage der Kappa-Berechnung.
- `logs/session_<sitzung>.jsonl`: vollstaendiges Sitzungsprotokoll, teils zusaetzlich als `.md`.
- `logs/state_<sitzung>.json`: Zustand der Sitzung am Ende.
- `reports/<sitzung>/`: Vergleich gegen die erwartete Bewertung, als Markdown und JSON.

## Eingaben

- Anlagenbeschreibung: `docs/decanter_desc_raw.txt` im Wurzelverzeichnis dieses Repositoriums.
- Erwartete Bewertung: `docs/decanter_desc_raw.expected.json`.
- Die fuer die Arbeit verbindlichen, eingefrorenen Fassungen beider Dateien liegen im
  Monografie-Repositorium unter `evaluation/stufe2/faelle/<fall>/quellen/`. Bei Abweichungen
  gilt die dortige Fassung.

## Auswertung

Die Auswertung geschieht ausschliesslich im Monografie-Repositorium:
`evaluation/stufe2/_scripts/kappa_verifikation.py` und `vergleiche_laeufe.py` lesen die
Assessments aus diesem Ordner. Ergebnisse in `evaluation/stufe2/auswertung/` und
`evaluation/stufe2/faelle/<fall>/laufvergleich.md`.
