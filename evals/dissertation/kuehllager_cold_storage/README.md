# Kuehllager (Bestandsanlage): Experimente der Dissertation

Fall-Kennung der Pipeline: `cold_storage`. Diese Laeufe sind abgeschlossen und werden in
Kapitel 9 der Dissertation ausgewertet (Verifikation, Abschnitt 9.1). Sie sind eingefroren und
duerfen nicht neu erzeugt oder ueberschrieben werden.

## Laeufe

| Sitzung | Rolle | Zeitstempel | Modell | Beschreibung sha256 (12) | Urteile |
|---|---|---|---|---|---|
| `cold_storage_20260826_7f3a9c` | **Referenzlauf** | 2026-08-25T22:37:07 | gemini-3.5-flash | 512537fe6f54 | 120 |
| `cold_storage_20260826_7f2c9a` | weiterer Lauf | 2026-08-25T22:37:22 | gemini-3.5-flash | 512537fe6f54 | 120 |
| `cold_storage_20260826_01` | weiterer Lauf | 2026-08-25T22:37:33 | gemini-3.5-flash | 512537fe6f54 | 120 |
| `cold_storage_20260826_codex01` | weiterer Lauf | 2026-08-25T22:37:50 | gemini-3.5-flash | 512537fe6f54 | 120 |

Alle vier Laeufe wurden am 26. August 2026 mit demselben Modellstand und derselben
Anlagenbeschreibung gefahren. Die im Monografie-Repositorium eingefrorene Fassung der
Beschreibung unterscheidet sich von dieser nur in den Zeilenenden.

Hinweis zum Feld `generation.model` in den Assessments: Es nennt das Modell, das die Urteile nach
dem Lauf aus den Stage-Zusammenfassungen in die JSON-Struktur uebertragen hat, nicht das
Dialogmodell.

## Inhalt je Lauf

- `assessment_<sitzung>.json`: die 120 Urteile des Systems, Grundlage der Kappa-Berechnung.
- `logs/session_<sitzung>.jsonl`: vollstaendiges Sitzungsprotokoll, teils zusaetzlich als `.md`.
- `logs/state_<sitzung>.json`: Zustand der Sitzung am Ende.
- `reports/<sitzung>/`: Vergleich gegen die erwartete Bewertung, als Markdown und JSON.

## Eingaben

- Anlagenbeschreibung: `docs/cold_storage_desc.txt` im Wurzelverzeichnis dieses Repositoriums.
- Erwartete Bewertung: `docs/cold_storage_desc.expected.json`.
- Die fuer die Arbeit verbindlichen, eingefrorenen Fassungen beider Dateien liegen im
  Monografie-Repositorium unter `evaluation/stufe2/faelle/<fall>/quellen/`. Bei Abweichungen
  gilt die dortige Fassung.

## Auswertung

Die Auswertung geschieht ausschliesslich im Monografie-Repositorium:
`evaluation/stufe2/_scripts/kappa_verifikation.py` und `vergleiche_laeufe.py` lesen die
Assessments aus diesem Ordner. Ergebnisse in `evaluation/stufe2/auswertung/` und
`evaluation/stufe2/faelle/<fall>/laufvergleich.md`.
