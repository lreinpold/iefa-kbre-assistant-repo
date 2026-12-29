# Destillationskolonne (Ausgangszustand): Experimente der Dissertation

Fall-Kennung der Pipeline: `distillation_column_raw`. Diese Laeufe sind abgeschlossen und werden in
Kapitel 9 der Dissertation ausgewertet (Verifikation, Abschnitt 9.1). Sie sind eingefroren und
duerfen nicht neu erzeugt oder ueberschrieben werden.

## Laeufe

| Sitzung | Rolle | Zeitstempel | Modell | Beschreibung sha256 (12) | Urteile |
|---|---|---|---|---|---|
| `distraw_20260805_c02` | **Referenzlauf** | 2026-08-04T23:10:24 | gemini-3.5-flash | 30f412716df7 | 120 |
| `distcol_live_20260919_01` | weiterer Lauf | 2026-09-19T20:13:56 | gemini-3.5-flash | 30f412716df7 | 120 |
| `distcol_raw_live_20260919_001` | weiterer Lauf | 2026-09-19T21:05:21 | gemini-3.5-flash | 30f412716df7 | 120 |
| `ua_distraw_20260920_01` | weiterer Lauf | 2026-09-20T10:54:05 | gemini-3.5-flash | 30f412716df7 | 120 |

Der Referenzlauf ist der Lauf, den die Bewerter in der Erhebung vorgelegt bekamen.
Die drei weiteren Laeufe wurden am 19. und 20. September 2026 nachgeholt, mit demselben
Dialogmodell und derselben Anlagenbeschreibung wie der Referenzlauf [LR 2026-09-20]. Hinweis zum
Feld `generation.model` in den Assessments: Es nennt das Modell, das die Urteile nach dem Lauf aus
den Stage-Zusammenfassungen in die JSON-Struktur uebertragen hat, nicht das Dialogmodell.

## Inhalt je Lauf

- `assessment_<sitzung>.json`: die 120 Urteile des Systems, Grundlage der Kappa-Berechnung.
- `logs/session_<sitzung>.jsonl`: vollstaendiges Sitzungsprotokoll, teils zusaetzlich als `.md`.
- `logs/state_<sitzung>.json`: Zustand der Sitzung am Ende.
- `reports/<sitzung>/`: Vergleich gegen die erwartete Bewertung, als Markdown und JSON.

## Eingaben

- Anlagenbeschreibung: `docs/distillation_column_desc_raw.txt` im Wurzelverzeichnis dieses Repositoriums.
- Erwartete Bewertung: `docs/distillation_column_desc_raw.expected.json`.
- Die fuer die Arbeit verbindlichen, eingefrorenen Fassungen beider Dateien liegen im
  Monografie-Repositorium unter `evaluation/stufe2/faelle/<fall>/quellen/`. Bei Abweichungen
  gilt die dortige Fassung.

## Auswertung

Die Auswertung geschieht ausschliesslich im Monografie-Repositorium:
`evaluation/stufe2/_scripts/kappa_verifikation.py` und `vergleiche_laeufe.py` lesen die
Assessments aus diesem Ordner. Ergebnisse in `evaluation/stufe2/auswertung/` und
`evaluation/stufe2/faelle/<fall>/laufvergleich.md`.
