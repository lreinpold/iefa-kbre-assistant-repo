from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass(frozen=True)
class StageConfig:
    id: str
    name: str
    description: str
    questions_file: Path
    requirements_file: Optional[Path] = None
    # If requirements_file is None, this optional note explains why (e.g., "info-only stage").
    requirements_note: Optional[str] = None


@dataclass(frozen=True)
class AppConfig:
    # The LLM handler infers the provider from each model name. Supported
    # prefixes currently include gpt-/o... (OpenAI) and gemini- (Google).
    model: str = "gemini-3.8-flash"
    reasoning_model: str = "gemini-3.8-flash"
    background_reasoning_model: str = "gemini-3.8-flash"
    summary_model: str = "gemini-3.8-flash"
    knowledge_model: str = "gemini-3.8-flash"
    
    # Applied only to OpenAI calls. Gemini currently uses its provider default.
    service_tier: str = "priority"

    # Paths
    project_root: Path = Path(__file__).resolve().parent
    system_prompt_file: Path = project_root / "prompts" / "system_prompt.txt"
    prioritization_prompt_file: Path = project_root / "prompts" / "prioritization_system_prompt.txt"
    knowledge_pdf: Path = project_root / "prompts" / "EnergyFlexibilityKnowledge.pdf"
    logs_dir: Path = project_root / "logs_v2"
    requirements_catalog_file: Path = project_root / "evals" / "requirements_catalog.json"

    # Stage order is the default suggestion order.
    stages: tuple[StageConfig, ...] = (
        # Meta stages (no requirements evaluation)
        StageConfig(
            id="subsystems",
            name="Systemidentifikation",
            description="Identifiziert genau ein System oder Subsystem, das für den energie-flexiblen Betrieb in Frage kommt. Prüft, ob das System Flexibilität bietet, und identifiziert ggf. ein unabhängig betreibbares Subsystem als Analysefokus.",
            questions_file=project_root / "questions" / "Questions_Subsystems.txt",
            requirements_file=None,
            requirements_note="Für diese Stage werden nur Informationen erhoben (keine Anforderungen/Bewertung vorgesehen).",
        ),
        StageConfig(
            id="benefit_strategy",
            name="Benefit Strategy",
            description="Erfasst Ziele/Nutzen der Energieflexibilität (z. B. Kosten, CO₂, Netzsignale) sowie die geplante Benefit-/Vermarktungsstrategie.",
            questions_file=project_root / "questions" / "Questions_Benefit_Strategy.txt",
            requirements_file=project_root / "requirements" / "Requirements_Benefit_Strategy.txt",
        ),
        StageConfig(
            id="constraints",
            name="Constraints",
            description="Erfasst technische, prozessuale und organisatorische Restriktionen/Abhängigkeiten, die Flexibilitätsoptionen begrenzen.",
            questions_file=project_root / "questions" / "Questions_Constraints.txt",
            requirements_file=None,
            requirements_note="Für diese Stage werden nur Informationen erhoben (keine Anforderungen/Bewertung vorgesehen).",
        ),

        # 13 fundamental components (questions + requirements)
        StageConfig(
            id="sensors",
            name="Sensors",
            description="Verfügbarkeit relevanter Messgrößen (Energie, Materialflüsse, Qualität, Ambient) und deren Zugriff/Logging.",
            questions_file=project_root / "questions" / "Questions_Sensors.txt",
            requirements_file=project_root / "requirements" / "Requirements_Sensors.txt",
        ),
        StageConfig(
            id="control",
            name="Control",
            description="Flexibilitäts-spezifische Anforderungen an Steuerungs-/Regelungsprogramme (Setpoints, Modi, Safety, Interlocks).",
            questions_file=project_root / "questions" / "Questions_Control.txt",
            requirements_file=project_root / "requirements" / "Requirements_Control.txt",
        ),
        StageConfig(
            id="operational_planning",
            name="Operational Planning",
            description="Planung und dynamische Re-Planung der Ressourcennutzung (Produktion und ggf. Energieversorgung/-speicher).",
            questions_file=project_root / "questions" / "Questions_OperationalPlanning.txt",
            requirements_file=project_root / "requirements" / "Requirements_OperationalPlanning.txt",
        ),
        StageConfig(
            id="planning_model",
            name="Planning Model",
            description="Modelleigenschaften der Ressourcen für die operative Planung (Constraints, Zustände, Abbildungsgüte, etc.).",
            questions_file=project_root / "questions" / "Questions_PlanningModel.txt",
            requirements_file=project_root / "requirements" / "Requirements_PlanningModel.txt",
        ),
        StageConfig(
            id="execution",
            name="Execution",
            description="Zuverlässige Ausführung von Fahrplänen/Operating Plans im realen System (IT/OT-Integration, Robustheit, Rückmeldungen).",
            questions_file=project_root / "questions" / "Questions_Execution.txt",
            requirements_file=project_root / "requirements" / "Requirements_Execution.txt",
        ),
        StageConfig(
            id="forecast",
            name="Forecast",
            description="Verfügbarkeit und Nutzung relevanter Prognosen (z. B. Preise, Last, Erzeugung, Prozessgrößen).",
            questions_file=project_root / "questions" / "Questions_Forecast.txt",
            requirements_file=project_root / "requirements" / "Requirements_Forecast.txt",
        ),
        StageConfig(
            id="simulation",
            name="Simulation",
            description="Simulationen, die für energie-flexible Operationen relevant sind (What-if, Validierung, Robustheit).",
            questions_file=project_root / "questions" / "Questions_Simulation.txt",
            requirements_file=project_root / "requirements" / "Requirements_Simulation.txt",
        ),
        StageConfig(
            id="data_and_information_management",
            name="Data & Information Management",
            description="Enterprise-interne Daten-/Informationsflüsse: Routing, Verarbeitung, Integration und Datenqualität.",
            questions_file=project_root / "questions" / "Questions_DataAndInformationManagement.txt",
            requirements_file=project_root / "requirements" / "Requirements_DataAndInformationManagement.txt",
        ),
        StageConfig(
            id="analytics",
            name="Analytics",
            description="Auswertungen und Analysen zur Bewertung energie-flexibler Operationen (KPIs, Baselines, Reporting).",
            questions_file=project_root / "questions" / "Questions_Analytics.txt",
            requirements_file=project_root / "requirements" / "Requirements_Analytics.txt",
        ),
        StageConfig(
            id="human_machine_interface",
            name="Human Machine Interface (HMI)",
            description="Informationen/Bedienelemente, die Nutzer für energie-flexiblen Betrieb benötigen (Transparenz, Eingriffe, Alarme).",
            questions_file=project_root / "questions" / "Questions_HumanMachineInterface.txt",
            requirements_file=project_root / "requirements" / "Requirements_HumanMachineInterface.txt",
        ),
        StageConfig(
            id="communication",
            name="External Interfaces / Communication",
            description="Schnittstellen zu externen Parteien (z. B. Energieversorger, Märkte, Aggregatoren, Netzbetreiber).",
            questions_file=project_root / "questions" / "Questions_Communication.txt",
            requirements_file=project_root / "requirements" / "Requirements_Communication.txt",
        ),
        StageConfig(
            id="data_storage",
            name="Data Storage",
            description="Welche Daten/Informationen gespeichert werden (Historian/DB), inklusive Zeitstempel, Granularität, Retention.",
            questions_file=project_root / "questions" / "Questions_DataStorage.txt",
            requirements_file=project_root / "requirements" / "Requirements_DataStorage.txt",
        ),
        StageConfig(
            id="actuators",
            name="Actuators",
            description="Aktoren und Stellmöglichkeiten zur Umsetzung flexibler Fahrpläne (Schalten, Modulieren, Rampen, Limits).",
            questions_file=project_root / "questions" / "Questions_Actuators.txt",
            requirements_file=project_root / "requirements" / "Requirements_Actuators.txt",
        ),
    )

