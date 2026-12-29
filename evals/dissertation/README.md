# Experimente der Dissertation

Dieser Ordner enthaelt die abgeschlossenen Systemlaeufe, die in Kapitel 9 der Dissertation
von Lasse M. Reinpold ausgewertet werden. Je Anwendungsfall liegen vier Laeufe gegen dieselbe
Anlagenbeschreibung vor. Einer davon ist der Referenzlauf, also der Lauf, dessen Ergebnis den
Bewertern in der Erhebung vorgelegt wurde.

| Ordner | Anwendungsfall | Fall-Kennung | Laeufe |
|---|---|---|---|
| `kolonne_distillation_column_raw/` | Destillationskolonne | `distillation_column_raw` | 4 |
| `dekanter_decanter_raw/` | Dekanter | `decanter_raw` | 4 |
| `kuehllager_cold_storage/` | Kuehllager | `cold_storage` | 4 |

**Diese Dateien sind eingefroren.** Sie werden nicht neu erzeugt, nicht ueberschrieben und nicht
verschoben, solange die Arbeit nicht abgeschlossen ist. Neue Laeufe der laufenden Entwicklung
gehoeren wie bisher nach `evals/cases/<fall>/` und `logs_v2/`.

Details je Fall in der README des jeweiligen Ordners. Ein vollstaendiges Inventar mit allen
Kennwerten liegt im Monografie-Repositorium unter
`evaluation/stufe2/laufinventar_assistenzsystem.md`.
