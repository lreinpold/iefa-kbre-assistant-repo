# Architektur-Plan: Energy Flexibility Assessment Agent v2

> Stand: 2026-01-22  
> Status: Planungsphase – noch keine Implementierung

> Update 2026-07-28: Die aktive v2-Implementierung routet alle Modellaufrufe
> zentral über `agent/llm_handler.py`. Anhand des Modellnamens werden OpenAI
> (`gpt-*`, `chatgpt-*`, `o*`) oder Google Gemini (`gemini-*`) gewählt.
> `questionGenerator.py` ist Legacy-Code und gehört nicht zum aktiven
> `main.py`-Agentenpfad.

---

## 1. Ziele der Neustrukturierung

- **Skalierbarkeit**: Neue Stages und Tools einfach hinzufügen
- **Nachvollziehbarkeit**: Strukturiertes Logging, klare Abläufe
- **Wartbarkeit**: Prompts und Konfiguration getrennt vom Code
- **Debugging**: Sessions können unterbrochen und fortgesetzt werden

---

## 2. Architektur-Übersicht

### 2.1 Ordnerstruktur

```
project/
├── main.py                      # Einstiegspunkt
├── config.py                    # Zentrale Konfiguration (Stages, Modelle, Pfade, Feature-Flags)
│
├── agent/
│   ├── __init__.py
│   ├── core.py                  # Haupt-Agent-Loop (Chat Completions + Tools)
│   ├── state.py                 # AgentState: Stage, Summaries, Q&A-History, Conversation
│   └── tools/
│       ├── __init__.py
│       ├── base.py              # BaseTool-Interface
│       ├── reasoning.py         # ReasoningTool (finales Assessment einer Stage)
│       ├── background_reasoning.py  # BackgroundReasoningTool (async, alle 2-3 Fragen)
│       ├── stage_transition.py  # StageTransitionTool (Stage beenden, nächste vorschlagen)
│       ├── requirements_check.py    # RequirementsCheckTool (prüft Requirements gegen Antworten)
│       └── knowledge_search.py  # KnowledgeSearchTool (durchsucht PDF-Wissensbasis)
│
├── prompts/
│   ├── system_prompt.txt        # Haupt-System-Prompt (Intro, Rolle, Ablauf)
│   └── stages/
│       ├── subsystems_questions.txt
│       ├── constraints_questions.txt
│       ├── sensors_questions.txt
│       ├── benefit_strategy_questions.txt
│       └── ...                  # Weitere Stage-Fragen
│
├── requirements/                # Requirements-Dateien für RequirementsCheckTool
│   ├── Requirements_Sensors.txt
│   └── ...
│
├── knowledge/                   # Wissensbasis (PDF etc.)
│   └── EnergyFlexibilityKnowledge.pdf
│
└── logs/                        # Strukturierte JSON-Logs (auch für Resume nutzbar)
    └── session_YYYYMMDD_HHMMSS.json
```

### 2.2 Was wurde gestrichen (vs. ursprünglicher Plan)

| Gestrichen | Grund |
|------------|-------|
| `stages/*.py` (separate Stage-Skripte) | Stages sind reine Konfiguration + Text, kein Python-Code nötig |
| `checkpoints/` Ordner | Logs reichen für Resume; weniger Komplexität |
| `prompts/tools/` Ordner | Tool-Prompts sind Teil der Tool-Implementierung |
| `tool_usage_instructions.txt` | Wird direkt im System-Prompt integriert |
| Step-by-Step-Debug-Modus | Nicht für v1 benötigt |

---

## 3. Komponenten im Detail

### 3.1 `config.py` – Zentrale Konfiguration

```python
CONFIG = {
    # Modell
    "MODEL": "gemini-3.8-flash",  # gpt-* wechselt automatisch zu OpenAI
    
    # Feature-Flags
    "BACKGROUND_REASONING_ENABLED": True,
    # Hinweis: Wie oft Background Reasoning aufgerufen wird, entscheidet der Agent selbst
    # (gesteuert über System-Prompt, nicht über harte Config)
    
    # Stage-Konfiguration (Reihenfolge = Default-Ablauf)
    "STAGES": [
        {
            "id": "subsystems",
            "name": "Subsystem Identification",
            "questions_file": "prompts/stages/subsystems_questions.txt",
            "requirements_file": None  # Optional
        },
        {
            "id": "benefit_strategy",
            "name": "Benefit Strategy Assessment",
            "questions_file": "prompts/stages/benefit_strategy_questions.txt",
            "requirements_file": None
        },
        {
            "id": "constraints",
            "name": "Constraints, Restrictions, and Dependencies",
            "questions_file": "prompts/stages/constraints_questions.txt",
            "requirements_file": None
        },
        {
            "id": "sensors",
            "name": "Sensors",
            "questions_file": "prompts/stages/sensors_questions.txt",
            "requirements_file": "requirements/Requirements_Sensors.txt"
        },
        # Weitere Stages hier hinzufügen...
    ],
    
    # Pfade
    "KNOWLEDGE_FILE": "knowledge/EnergyFlexibilityKnowledge.pdf",
    "SYSTEM_PROMPT_FILE": "prompts/system_prompt.txt",
    "LOG_DIR": "logs/",
}
```

### 3.2 `agent/state.py` – AgentState

```python
@dataclass
class AgentState:
    # Aktuelle Stage
    current_stage_id: str
    current_stage_index: int
    
    # Summaries der abgeschlossenen Stages (persistiert über alle Stages hinweg)
    stage_summaries: Dict[str, str]  # stage_id -> summary_text
    
    # Liste der bereits abgeschlossenen Stage-IDs (für Stage-Auswahl)
    completed_stage_ids: List[str]
    
    # Aktive Konversation der aktuellen Stage (wird bei Stage-Wechsel reinitialisiert!)
    # Enthält nur: System-Prompt mit Summaries + Konversation der aktuellen Stage
    current_conversation: List[Dict]  # [{"role": "user/assistant/system/tool", "content": "..."}, ...]
    
    # Background Reasoning (Legacy-Fallback)
    pending_background_reasoning: Optional[str]  # optionales, älteres Feld für nachträgliche Injektion (normalerweise ungenutzt)
    
    # Methoden
    def to_json(self) -> str: ...
    def from_json(cls, json_str: str) -> "AgentState": ...
    def save_to_log(self, log_path: str): ...
    def load_from_log(cls, log_path: str) -> "AgentState": ...
    
    def reinitialize_conversation(self, system_prompt: str):
        """Reinitialisiert die Konversation mit neuem System-Prompt (inkl. Summaries)."""
        self.current_conversation = [{"role": "system", "content": system_prompt}]
```

### 3.3 Tools

#### 3.3.1 Tool-Interface (`agent/tools/base.py`)

```python
class BaseTool:
    name: str           # z.B. "reasoning"
    description: str    # Für OpenAI Function Calling
    parameters: dict    # JSON-Schema
    
    def execute(self, state: AgentState, **kwargs) -> ToolResult:
        """Führt das Tool aus und gibt Ergebnis zurück."""
        raise NotImplementedError
```

#### 3.3.2 `BackgroundReasoningTool`

- **Wann aufrufen**: Agent entscheidet selbst (Prompt: "Rufe alle 2-3 Fragen auf")
- **Ablauf**:
  1. Tool wird aufgerufen → synchroner LLM-Call
  2. Tool gibt das Reasoning-Ergebnis direkt als Tool-Result zurück (als normale `role=tool` Message in der Konversation)
- **Input**: Aktuelle Konversation, aktuelle Stage-Fragen
- **Output**: Analyse (was wurde bisher erfasst, was fehlt noch, Hinweise)

#### 3.3.3 `ReasoningTool`

- **Wann aufrufen**: Wenn Agent meint, alle Fragen der Stage sind beantwortet
- **Ablauf**: Synchroner LLM-Call
- **Input**: Alle Q&A der aktuellen Stage, Stage-Kontext
- **Output**: Strukturiertes Assessment + Fazit-Vorschlag für User

#### 3.3.4 `StageTransitionTool`

- **Wann aufrufen**: Erst NACHDEM der User dem Fazit zugestimmt hat UND eine nächste Stage bestätigt/gewählt wurde
- **Parameter**:
  - `next_stage_id`: String (die vom User bestätigte nächste Stage)
- **Ablauf**:
  1. Tool wird aufgerufen mit der gewählten nächsten Stage
  2. **Summary-Generierung**: Synchroner LLM-Call erstellt kompakte Summary der aktuellen Stage
  3. Summary wird in `state.stage_summaries` gespeichert
  4. Aktuelle Stage wird zu `state.completed_stage_ids` hinzugefügt
  5. **Konversation wird reinitialisiert**: Neue `current_conversation` mit nur System-Prompt (inkl. aller Summaries)
  6. `current_stage_id` wird auf die neue Stage gesetzt
- **Wichtig**: Die volle Konversation wird im Log persistiert, aber der Agent startet mit "frischer" History (nur Summaries als Kontext) → Token-Ersparnis

#### 3.3.5 `RequirementsCheckTool`

- **Wann aufrufen**: Wenn der Agent der Meinung ist, alle Fragen der aktuellen Stage sind beantwortet
- **Parameter**: Keine (wird immer für die aktuelle Stage ausgeführt)
- **Input**: Aktuelle Konversation, Requirements-Text der aktuellen Stage
- **Output**: Strukturierte Bewertung (erfüllt / nicht erfüllt / teilweise erfüllt / unklar pro Requirement)
- **Hinweis**: Nur relevant für Stages, die eine `requirements_file` konfiguriert haben

#### 3.3.6 `KnowledgeSearchTool`

- **Zweck**: Durchsucht die PDF-Wissensbasis
- **Implementierung**: OpenAI File Search API
  - PDF wird einmalig hochgeladen und in einem Vector Store indexiert
  - Tool führt Semantic Search durch und gibt relevante Passagen zurück
- **Parameter**: `query` (Suchanfrage)
- **Output**: Relevante Textpassagen aus der Wissensbasis

---

## 4. Ablauf im Detail

### 4.1 Haupt-Loop (`agent/core.py`)

```
Initialisierung:
    - Config laden
    - State initialisieren (neu oder aus Log)
    - System-Prompt bauen (Intro + aktuelle Stage-Fragen + Prior Summaries)
    - Tools registrieren
    - WICHTIG: Agent ist der aktive Teil → Agent stellt die erste Frage!

Loop:
    1. (Legacy) Prüfen: Gibt es pending_background_reasoning?
       → Ja: Als System-Message einfügen (Kompatibilität mit alten Sessions)
    
    2. API-Call an OpenAI (Chat Completions mit Tools)
       → Agent generiert Frage oder verarbeitet vorherige Antwort
    
    3. Response verarbeiten:
       a) Tool-Call?
          → Tool ausführen
          → Tool-Result als Message anhängen
          → Zurück zu Schritt 2 (OpenAI verarbeitet Tool-Result)
       
       b) Text-Response (Frage an User)?
          → An User ausgeben
          → Loggen
          → User-Input holen
          → User-Input als Message anhängen
          → Weiter zu Schritt 1
    
    4. Abbruchbedingung: User tippt "quit" oder alle Stages abgeschlossen
```

**Wichtig**: Der Agent ist immer der "Fragende", der User ist immer der "Antwortende". Der Loop beginnt damit, dass der Agent die erste Frage stellt.

### 4.2 Ablauf einer Stage

```
1. Stage-Start
   - Fragen der Stage laden
   - System-Prompt bauen (Intro + Prior Summaries + aktuelle Stage-Fragen)
   - Konversation initialisieren (nur System-Prompt, keine alte History!)
   - Agent stellt erste Frage

2. Frage-Antwort-Zyklus (mehrfach)
   - User beantwortet
   - Agent stellt Nachfragen oder nächste Frage
   - Alle 2-3 Fragen: Agent ruft BackgroundReasoningTool auf (Agent entscheidet selbst wann)
   - Background Reasoning läuft parallel, Ergebnis wird eingefügt wenn verfügbar

3. Alle Fragen beantwortet
   - Agent ruft RequirementsCheckTool auf (prüft Requirements gegen Antworten)
   - Agent präsentiert Fazit dem User (basierend auf Requirements-Check)
   - Diskussion (User kann korrigieren/ergänzen)

4. Fazit-Bestätigung & Stage-Auswahl
   - Agent fragt: "Ist das Fazit so in Ordnung?"
   - Agent schlägt proaktiv die nächste Stage vor (gemäß Default-Reihenfolge)
   - Agent nennt Alternativen (alle Stages AUSSER bereits abgeschlossene)
   - User bestätigt Fazit und wählt/bestätigt nächste Stage

5. Stage-Ende
   - Erst wenn User zugestimmt hat: Agent ruft StageTransitionTool auf
   - StageTransitionTool erstellt Summary (synchroner LLM-Call)
   - Summary wird in state.stage_summaries gespeichert
   - Konversation wird reinitialisiert (nur neuer System-Prompt mit allen Summaries)
   - Zurück zu Schritt 1
```

### 4.3 Phasenwechsel – Was passiert?

- **Konversation für Agent**: Wird reinitialisiert (nur System-Prompt mit Summaries → Token-Ersparnis)
- **Volle History**: Wird im Log persistiert (für Debugging/Resume)
- **System-Prompt**: Wird neu gebaut mit:
  - Intro
  - Alle bisherigen Summaries (inkl. der gerade abgeschlossenen Stage)
  - Fragen der neuen Stage
- **State**: `current_stage_id` wird aktualisiert, aktuelle Stage wird zu `completed_stage_ids` hinzugefügt

---

## 5. Logging

### 5.1 Log-Format (JSON)

```json
{
  "session_id": "20260122_143052",
  "events": [
    {
      "timestamp": "2026-01-22T14:30:52.123Z",
      "type": "session_start",
      "stage": "subsystems",
      "config": { ... }
    },
    {
      "timestamp": "...",
      "type": "user_message",
      "stage": "subsystems",
      "content": "Ich betreibe eine Destillationskolonne..."
    },
    {
      "timestamp": "...",
      "type": "assistant_message",
      "stage": "subsystems",
      "content": "Danke für die Beschreibung. Läuft die Kolonne kontinuierlich...?"
    },
    {
      "timestamp": "...",
      "type": "tool_call",
      "stage": "subsystems",
      "tool": "background_reasoning",
      "input": { ... },
      "output": "..."
    },
    {
      "timestamp": "...",
      "type": "stage_transition",
      "from_stage": "subsystems",
      "to_stage": "constraints",
      "summary": "Die Destillationskolonne besteht aus..."
    }
  ]
}
```

### 5.2 Resume aus Log

- Beim Start: Option `--resume logs/session_XYZ.json`
- Log wird gelesen, State wird rekonstruiert
- Konversation wird fortgesetzt

---

## 6. System-Prompt Struktur

**Hinweis**: Tool-Beschreibungen werden von OpenAI automatisch aus den Tool-Definitionen generiert und dem Kontext hinzugefügt. Wir müssen sie NICHT manuell im System-Prompt auflisten.

```
prompts/system_prompt.txt:
---
{introduction}

Du bist ein Experte für industrielle Energieflexibilität und Demand Response...

{workflow_instructions}

Dein Arbeitsablauf in jeder Stage:
1. Stelle dem Nutzer Fragen, um die notwendigen Informationen zu sammeln.
2. Rufe alle 2-3 Fragen das Background Reasoning auf, um den Fortschritt zu analysieren.
3. Wenn alle Fragen beantwortet sind, rufe den Requirements Check auf.
4. Präsentiere dem User das Fazit und diskutiere es mit ihm.
5. Wenn der User dem Fazit zustimmt, schlage die nächste Stage vor und nenne Alternativen.
6. Wenn der User die nächste Stage bestätigt, rufe Stage Transition auf.

Du bist dafür verantwortlich die Konversation zu gestalten – du stellst die Fragen, der User antwortet. Gegenfragen des Nutzers beantwortest du natürlich. 

{prior_summaries}

Bisherige Ergebnisse aus abgeschlossenen Stages:
{formatted_summaries}

{current_stage_context}

Aktuelle Stage: {current_stage_name}

Fragen, die in dieser Stage beantwortet werden müssen:
{current_questions}
---
```

---

## 7. Implementierungs-Reihenfolge

### Phase 1: Grundgerüst
1. Ordnerstruktur anlegen
2. `config.py` mit Stage-Konfiguration
3. `agent/state.py` mit AgentState
4. `prompts/system_prompt.txt` (Basis-Version)
5. Fragen-Dateien von `questions/` nach `prompts/stages/` migrieren

### Phase 2: Minimaler Agent-Loop
1. `agent/core.py` mit einfachem Loop (ohne Tools)
2. Logging-Grundstruktur
3. Erster Test: Agent stellt Fragen, User antwortet

### Phase 3: Tools
1. `agent/tools/base.py` Tool-Interface
2. `KnowledgeSearchTool` (ersetzt Assistants API)
3. `ReasoningTool` (synchron)
4. `StageTransitionTool`
5. `BackgroundReasoningTool` (mit Threading)
6. `RequirementsCheckTool`

### Phase 4: Polish
1. Resume aus Log
2. Robustes Error-Handling
3. Dokumentation

---

## 8. Offene Punkte / Entscheidungen

| Punkt | Status | Entscheidung |
|-------|--------|--------------|
| Assistants API vs Chat Completions | ✅ Entschieden | Chat Completions + Tools |
| Background Reasoning async | ✅ Entschieden | Option B (Platzhalter, Ergebnis beim nächsten Turn) |
| Background Reasoning Frequenz | ✅ Entschieden | Agent entscheidet selbst (via Prompt), keine harte Config |
| Stage-Ende wer entscheidet | ✅ Entschieden | Agent schlägt vor, User bestätigt, dann erst Tool-Call |
| Requirements-Check | ✅ Entschieden | Als Tool, nur für aktuelle Stage, wenn alle Fragen beantwortet |
| PDF-Wissensbasis | ✅ Entschieden | OpenAI File Search als Tool (v1) |
| Separate Stage-Skripte | ✅ Entschieden | Nicht nötig, reine Konfiguration |
| Logs vs Checkpoints | ✅ Entschieden | Nur Logs, State daraus rekonstruierbar |
| Conversation History bei Stage-Wechsel | ✅ Entschieden | Reinitialisieren (nur Summaries), volle History nur im Log |
| Tool-Beschreibungen im Prompt | ✅ Entschieden | Nicht nötig, OpenAI fügt sie automatisch hinzu |
| Wer ist aktiv in der Konversation | ✅ Entschieden | Agent stellt Fragen, User antwortet |

---

## 9. Nächste Schritte

1. [ ] Diesen Plan reviewen und finalisieren
2. [ ] Ordnerstruktur anlegen
3. [ ] `config.py` implementieren
4. [ ] `agent/state.py` implementieren
5. [ ] Minimalen Agent-Loop bauen (Phase 2)
