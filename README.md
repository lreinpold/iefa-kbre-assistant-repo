# Wissensassistent – Energy Flexibility Assessment Agent (CLI)

Dieses Repo enthält einen **KI-Assistenten** zur Bewertung, wie gut industrielle Produktionssysteme (Maschinen/Anlagen + IT/OT) **energie-flexibel** betrieben werden können (Demand Response).  
Der Assistent stellt dem Nutzer strukturierte Fragen (Stage-basiert) und unterstützt u. a. durch Background-Reasoning, Requirements-Checks und eine Knowledge Base.

## Quickstart

### Voraussetzungen
- Python (empfohlen: 3.10+)
- (Optional) Google-Gemini- oder OpenAI-API-Zugang für den Live-Modus

### Installation

```bash
pip install -r requirements.txt
```

### Live-Modus (mit Gemini oder OpenAI)

Lege eine `.env` im Repo-Root an:

```text
# Für die aktuelle Default-Konfiguration (gemini-3.8-flash):
GEMINI_API_KEY=...

# Nur erforderlich, wenn in config.py ein OpenAI-Modell gewählt wird:
OPENAI_API_KEY=...
OPENAI_PROJECT=...        # optional
OPENAI_ORG=...            # optional (oder OPENAI_ORGANIZATION)
```

Dann starten:

```bash
python main.py
```

Der Provider wird ausschließlich aus dem Modellnamen in `config.py` abgeleitet:
`gemini-*` wird an Google Gemini geroutet, `gpt-*`, `chatgpt-*` und
`o*` an OpenAI. Für einen Providerwechsel müssen die Agenten und Tools nicht
umverdrahtet werden.

### Mock-Modus (ohne LLM-Provider, deterministisch)

```bash
python main.py --mock
```

### Web-UI (Browser)

Die Weboberfläche startet eine Session automatisch beim ersten Öffnen, sodass du sofort mit dem Agenten chatten kannst:

```bash
python web.py
```

Dann im Browser **http://localhost:8000** öffnen. Beim ersten Aufruf wird automatisch eine neue Session erstellt und die erste Frage des Agenten angezeigt. Ohne gespeicherte Session startet bei jedem Besuch direkt eine neue Unterhaltung.

(Optional mit Mock-Backend: Provider-API-Keys können weggelassen werden.)

## Nutzung: 2 Betriebsarten

### 1) Interaktiver CLI-Chat (Default)

Einfach starten und im Terminal antworten:

```bash
python main.py
```

Optional mit Skript-Antworten (eine Zeile = eine Antwort):

```bash
python main.py --mock --script docs/distillation_column_desc.txt
```

### 2) Turn-based Test Mode (für Automation / Cursor-Agent)

**Ein CLI-Aufruf pro Turn**, Ausgabe ist **genau ein JSON-Objekt** pro Call.

Beispiel:

```bash
# Session starten (erste Frage)
python main.py --mock --test-mode --session demo

# Antwort senden (nächste Frage)
python main.py --mock --test-mode --session demo --response "Eine Destillationskolonne"
```

Details: `docs/TEST_MODE.md`

## User Commands (Debugging & Recovery)

You can send deterministic slash-commands either in interactive mode (type them like a normal reply) or in test-mode via `--response`.

- **Help / stage list**
  - `/help`
  - `/stages`
- **Prompt dump**
  - `/dump_prompt --json|--md|--both` → writes files to `logs_v2/`
- **Rollback (stage-local)**
  - `/rollback <x>` → rolls back by `x` turns within the current stage and deterministically repeats the last assistant message
- **Stage control**
  - `/stage set <stage_id>`
  - `/stage reset [stage_id]`

Examples (test-mode):

```bash
python main.py --test-mode --session demo --response "/dump_prompt --both"
python main.py --test-mode --session demo --response "/rollback 2"
python main.py --test-mode --session demo --response "/stage set sensors"
python main.py --test-mode --session demo --response "/stage reset"
```

## Konfiguration

Die Default-Konfiguration liegt in `config.py` (`AppConfig`):
- **Stages** (Reihenfolge, Frage-Dateien, optionale Requirements-Datei)
- **Model-Namen** für Hauptdialog, Reasoning, Summary und Knowledge Search; der
  Provider wird automatisch über `agent/llm_handler.py` ausgewählt
- **OpenAI Service Tier** (wird für Gemini derzeit bewusst nicht übertragen)
- **Pfade** (Prompts, Knowledge PDF, Logs)

## Projektstruktur (wichtigste Ordner)

- `main.py`: CLI Einstiegspunkt
- `agent/`: Agent-Loop, State, Tools
  - `agent/core.py`: Hauptlogik (interaktiv + test-mode)
  - `agent/llm_handler.py`: Modell-/Provider-Routing für OpenAI und Gemini
  - `agent/state.py`: `AgentState` + State-Persistenz für `--test-mode`
  - `agent/tools/`:
    - `background_reasoning.py`: Background Reasoning (async)
    - `requirements_check.py`: Requirements-Check gegen Stage-Requirements
    - `stage_transition.py`: Stage-Abschluss + Summary + Übergang
    - `knowledge_search.py`: providerabhängige Suche in der PDF-Knowledge-Base
- `prompts/`: System Prompt + Stage-Fragen + Knowledge PDF
- `requirements/`: Requirements-Kataloge (z. B. Sensors, Control, Data Storage, …)
- `logs_v2/`: JSONL Session Logs + State Files (für test-mode)
- `scripts/`: kleine Utilities (z. B. `log_to_markdown.py`)

## Logging & Debugging

- **Session-Logs**: `logs_v2/session_<session_id>.jsonl` (append-only Events)
- **Test-Mode State**: `logs_v2/state_<session_id>.json`
- **Knowledge-Base-Caches**:
  `logs_v2/knowledge_store_openai.json` bzw.
  `logs_v2/knowledge_store_gemini.json`

## Hinweise (Windows / PowerShell)

Wenn deine Antwort Anführungszeichen enthält, musst du sie in PowerShell escapen:

```powershell
python main.py --test-mode --session demo --response "Antwort mit `"Quote`""
```

### UTF-8 für `--response` (damit Umlaute/≈ nicht kaputt gehen)

Wenn du im Test-Mode Antworten über `--response` sendest, kann es unter Windows sonst zu **Mojibake** kommen (z. B. `wÃ¤hrend`, `â‰ˆ`).
Setze deshalb **einmal pro PowerShell-Session** UTF-8:

```powershell
chcp 65001
$utf8 = [System.Text.UTF8Encoding]::new($false)
[Console]::OutputEncoding = $utf8
$OutputEncoding = $utf8
$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"
```

Details: `docs/TEST_MODE.md`

### Tipp: lange Antworten ohne Quoting-Probleme

Für lange Antworten (oder viele Sonderzeichen) kannst du `--response` auch aus einer UTF‑8 Datei lesen lassen:

```powershell
python main.py --test-mode --session demo --response "@docs/answer.txt"
```

## Architektur-Notizen

Ein ausführlicher Architekturplan liegt in `ARCHITECTURE_PLAN.md`.

## Lizenz

MIT, siehe `LICENSE`.
