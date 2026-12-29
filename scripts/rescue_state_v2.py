import json
from pathlib import Path
import sys

# Add current directory to path so we can import from agent
sys.path.append(str(Path.cwd()))

from agent.state import load_state, save_state
from agent.core import build_system_prompt
from config import AppConfig

config = AppConfig()
session_id = "testing_constraints"
logs_dir = config.logs_dir

# 1. Load state
state = load_state(logs_dir=logs_dir, session_id=session_id)

# 2. Finish benefit_strategy
if "benefit_strategy" not in state.completed_stage_ids:
    state.completed_stage_ids.append("benefit_strategy")

summary_text = """## 1) Zusammenfassung der erhobenen Informationen
- System: Destillationskolonne (Labormaßstab).  
- Geplante Strategie (fest): Demo‑Case — echte Intraday‑Börsenpreise nutzen, günstige Zeitfenster identifizieren und die Kolonne in diesen Fenstern betreiben; Tagesproduktionsziel soll weiterhin eingehalten werden.  
- Primäres Ziel: Senkung der Energiekosten.  
- Zeithorizont: Quick‑Wins innerhalb von Wochen/Monaten (Demo).  
- Verbrauch / Last: Volllast ≈ 200 W; elektrische Bodenheizung verursacht >80 % des Stromverbrauchs (zentraler Flexibilitätshebel).  
- Steuerbarkeit: Heizung und Hilfsaggregate sind über On/Off‑Variablen schaltbar; Heizung ist unabhängig steuerbar.  
- Fahrpläne / Präzision: Optimierungsmodell mit RMSE < 5 % zur Fahrplanerzeugung; Fahrpläne können an die SPS gesendet werden.  
- Rückmeldung / Telemetrie: Es fehlt aktuell eine automatisierte Rückmeldung zur Erkennung von Abweichungen (keine automatische Abweichungsmeldung implementiert).  
- Energieversorgung / Beschaffung: Strombezug über externen Lieferanten; für den Demo‑Case wird angenommen, dass dynamische Intraday‑Preise verfügbar bzw. nutzbar sind (Simulation).  
- Sonstiges: Keine Vor‑Ort‑Erzeugung; Speichermengen (Sumpf 1,5 l, Produktbehälter 1 l) sehr klein; Peak‑Lastmanagement nicht relevant.

## 2) Nicht erfüllte und teilweise erfüllte Anforderungen (konkret)
1) Requirement: Für produktiven Intraday‑Handel muss Energie über den Intraday‑Markt beschafft werden (oder es muss ein Liefervertrag bestehen, der Intraday‑Preise 1:1 durchreicht).  
   - Status: Nicht erfüllt für produktiven Handel. Simulation für Demo-Case ausreichend.
2) Requirement: Präzise Ausführung von vorgegebenen Fahrplänen inklusive automatischer Erkennung/Meldung von Abweichungen.
   - Status: Teilweise erfüllt. RMSE < 5%, aber keine automatische Abweichungsmeldung.
3) Requirement: Durchschnittliche elektrische Leistung ≥ 1 MW.
   - Status: Nicht erfüllt (200 W).
4) Requirement: Vor‑Ort‑Erzeugung vorhanden.
   - Status: Nicht erfüllt.

## Kurz-Fazit
- Der gewählte Demo‑Case (Intraday‑Preise nutzen) ist als Startpunkt gut geeignet und praktikabel.
- Wichtigste operative Lücke: Fehlende automatische Abweichungsmeldung/Telemetrie."""

state.stage_summaries["benefit_strategy"] = summary_text

# 3. Transition to constraints
state.current_stage_id = "constraints"
state.current_stage_index = 2

# 4. Properly re-initialize conversation for the new stage
# This uses the same logic as CliAgent._apply_stage_transition
system_prompt = build_system_prompt(config=config, state=state)
state.reinitialize_conversation(system_prompt)
state.current_conversation.append({"role": "user", "content": "Begin by asking the first question for this stage."})

# 5. Save state
save_state(logs_dir=logs_dir, session_id=session_id, state=state)

print(f"State '{session_id}' manually finished and transitioned to 'constraints' with proper initialization.")
