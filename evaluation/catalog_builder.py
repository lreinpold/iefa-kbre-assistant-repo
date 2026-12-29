from __future__ import annotations

import hashlib
from dataclasses import dataclass
from pathlib import Path

from .models import (
    CatalogEntry,
    CatalogStage,
    RequirementCatalog,
    SourceLocation,
)


@dataclass(frozen=True)
class EntrySpec:
    entry_id: str
    kind: str = "requirement"


STANDARD_STAGE_SPECS: dict[str, tuple[str, str, list[EntrySpec]]] = {
    "sensors": (
        "Sensors",
        "requirements/Requirements_Sensors.txt",
        [
            EntrySpec("sensors.material_storage_fill_level"),
            EntrySpec("sensors.material_buffer_classification_note", "guidance"),
            EntrySpec("sensors.process_inherent_storage_state"),
            EntrySpec("sensors.energy_storage_state_of_charge"),
            EntrySpec("sensors.storage_measurement_scaling_note", "guidance"),
            EntrySpec("sensors.storage_energy_flows"),
            EntrySpec("sensors.energy_generation_measurement"),
            EntrySpec("sensors.energy_consumption_measurement"),
            EntrySpec("sensors.waste_flow_measurement"),
            EntrySpec("sensors.incoming_material_flow_measurement"),
            EntrySpec("sensors.product_flow_measurement"),
            EntrySpec("sensors.actuator_position_tracking"),
            EntrySpec("sensors.actuator_tracking_scope_note", "guidance"),
            EntrySpec("sensors.process_variable_measurement"),
            EntrySpec("sensors.state_variable_measurement"),
            EntrySpec("sensors.state_variable_scope_note", "guidance"),
            EntrySpec("sensors.grid_state_measurement"),
            EntrySpec("sensors.other_physical_quantity_measurement"),
            EntrySpec("sensors.material_quality_measurement"),
            EntrySpec("sensors.ambient_condition_measurement"),
            EntrySpec("sensors.measurement_dependencies_intro", "guidance"),
            EntrySpec("sensors.measurement_predictability_note", "guidance"),
            EntrySpec("sensors.measurement_precision_note", "guidance"),
            EntrySpec("sensors.measurement_relevance_note", "guidance"),
        ],
    ),
    "operational_planning": (
        "Operational Planning",
        "requirements/Requirements_OperationalPlanning.txt",
        [
            EntrySpec("operational_planning.create_operating_plan"),
            EntrySpec("operational_planning.respect_market_mechanisms"),
            EntrySpec("operational_planning.ensure_production_targets"),
            EntrySpec("operational_planning.ensure_energy_targets"),
            EntrySpec("operational_planning.keep_variables_within_limits"),
            EntrySpec("operational_planning.optimize_target_quantity"),
            EntrySpec("operational_planning.suitable_planning_logic"),
            EntrySpec("operational_planning.multi_objective_weighting"),
            EntrySpec("operational_planning.replanning"),
            EntrySpec("operational_planning.alternative_plans"),
        ],
    ),
    "planning_model": (
        "Planning Model",
        "requirements/Requirements_PlanningModel.txt",
        [
            EntrySpec("planning_model.utility_energy_relationship_definition", "guidance"),
            EntrySpec("planning_model.process_quality_relationship"),
            EntrySpec("planning_model.production_rate_relationship"),
            EntrySpec("planning_model.energy_generation_relationship"),
            EntrySpec("planning_model.external_factors"),
            EntrySpec("planning_model.discrete_operational_states"),
            EntrySpec("planning_model.state_sequences"),
            EntrySpec("planning_model.transition_conditions"),
            EntrySpec("planning_model.state_durations"),
            EntrySpec("planning_model.thermal_dynamics"),
            EntrySpec("planning_model.storage_state"),
            EntrySpec("planning_model.logistic_dependencies"),
            EntrySpec("planning_model.greenhouse_gas_emissions"),
            EntrySpec("planning_model.production_volume"),
            EntrySpec("planning_model.operational_boundaries"),
            EntrySpec("planning_model.relevant_variable_costs"),
            EntrySpec("planning_model.capital_costs"),
            EntrySpec("planning_model.logistics_costs"),
            EntrySpec("planning_model.flexibility_revenue"),
            EntrySpec("planning_model.capacity_charges"),
            EntrySpec("planning_model.salary_costs"),
            EntrySpec("planning_model.emission_costs"),
            EntrySpec("planning_model.production_media_costs"),
            EntrySpec("planning_model.material_costs"),
            EntrySpec("planning_model.energy_carrier_costs"),
            EntrySpec("planning_model.maintenance_costs"),
        ],
    ),
    "execution": (
        "Execution",
        "requirements/Requirements_Execution.txt",
        [
            EntrySpec("execution.scope_definition", "guidance"),
            EntrySpec("execution.replan_or_internal_flex_call"),
            EntrySpec("execution.distribute_reactive_flex_calls"),
            EntrySpec("execution.generate_accurate_control_commands"),
            EntrySpec("execution.automate_control_command_generation"),
            EntrySpec("execution.send_commands_to_control_system"),
            EntrySpec("execution.send_commands_at_appropriate_times"),
        ],
    ),
    "forecast": (
        "Forecast",
        "requirements/Requirements_Forecast.txt",
        [
            EntrySpec("forecast.proactive_context", "guidance"),
            EntrySpec("forecast.precision_depends_on_use_case", "guidance"),
            EntrySpec("forecast.simple_forecasts_note", "guidance"),
            EntrySpec("forecast.high_precision_note", "guidance"),
            EntrySpec("forecast.reactive_elements_note", "guidance"),
            EntrySpec("forecast.market_participation_load"),
            EntrySpec("forecast.self_generation_load"),
            EntrySpec("forecast.peak_load_shaving_load"),
            EntrySpec("forecast.external_actor_load"),
            EntrySpec("forecast.variable_renewable_generation"),
            EntrySpec("forecast.energy_and_market_prices"),
            EntrySpec("forecast.downstream_production_volume"),
            EntrySpec("forecast.upstream_material_flow"),
            EntrySpec("forecast.ambient_and_weather_conditions"),
            EntrySpec("forecast.incoming_material_quality"),
        ],
    ),
    "simulation": (
        "Simulation",
        "requirements/Requirements_Simulation.txt",
        [
            EntrySpec("simulation.predeployment_feasibility"),
            EntrySpec("simulation.development_testing"),
            EntrySpec("simulation.process_understanding"),
        ],
    ),
    "data_and_information_management": (
        "Data and Information Management",
        "requirements/Requirements_DataAndInformationManagement.txt",
        [
            EntrySpec("data_and_information_management.managed_data_exchange"),
            EntrySpec("data_and_information_management.semantic_interoperability"),
            EntrySpec("data_and_information_management.correct_distribution"),
            EntrySpec("data_and_information_management.component_access"),
        ],
    ),
    "analytics": (
        "Analytics",
        "requirements/Requirements_Analytics.txt",
        [
            EntrySpec("analytics.plan_actual_execution_accuracy"),
            EntrySpec("analytics.real_time"),
            EntrySpec("analytics.energy_plan_actual"),
            EntrySpec("analytics.generation_plan_actual"),
            EntrySpec("analytics.production_plan_actual"),
            EntrySpec("analytics.quality_plan_actual"),
            EntrySpec("analytics.deviation_detection"),
            EntrySpec("analytics.operator_notification"),
            EntrySpec("analytics.quantify_benefits_and_drawbacks"),
            EntrySpec("analytics.financial_benefit"),
            EntrySpec("analytics.energy_cost"),
            EntrySpec("analytics.production_volume"),
            EntrySpec("analytics.other_cost_factors"),
            EntrySpec("analytics.ecological_benefit"),
            EntrySpec("analytics.compare_alternative_plans"),
        ],
    ),
    "human_machine_interface": (
        "Human Machine Interface",
        "requirements/Requirements_HumanMachineInterface.txt",
        [
            EntrySpec("human_machine_interface.flexibility_user_input"),
            EntrySpec("human_machine_interface.user_control_commands"),
            EntrySpec("human_machine_interface.configure_planning"),
            EntrySpec("human_machine_interface.adjust_operational_goals"),
            EntrySpec("human_machine_interface.adjust_model_parameters"),
            EntrySpec("human_machine_interface.trigger_planning"),
            EntrySpec("human_machine_interface.save_information"),
            EntrySpec("human_machine_interface.display_measurements"),
            EntrySpec("human_machine_interface.display_external_information"),
            EntrySpec("human_machine_interface.display_flexibility"),
            EntrySpec("human_machine_interface.display_operating_plan"),
            EntrySpec("human_machine_interface.display_forecasts"),
            EntrySpec("human_machine_interface.display_kpis"),
            EntrySpec("human_machine_interface.display_benefits_and_drawbacks"),
        ],
    ),
    "communication": (
        "Communication",
        "requirements/Requirements_Communication.txt",
        [
            EntrySpec("communication.link_scope_context", "guidance"),
            EntrySpec("communication.external_actor_exchange"),
            EntrySpec("communication.market_bids"),
            EntrySpec("communication.communicate_load_and_flexibility_forecasts"),
            EntrySpec("communication.receive_grid_operator_calls"),
            EntrySpec("communication.receive_aggregator_calls"),
            EntrySpec("communication.internal_component_exchange"),
        ],
    ),
    "data_storage": (
        "Data Storage",
        "requirements/Requirements_DataStorage.txt",
        [
            EntrySpec("data_storage.support_engineering_and_evaluation"),
            EntrySpec("data_storage.planning_model_data"),
            EntrySpec("data_storage.operational_planning_data"),
            EntrySpec("data_storage.control_program_data"),
            EntrySpec("data_storage.strategy_evaluation_data"),
        ],
    ),
    "control": (
        "Control",
        "requirements/Requirements_Control.txt",
        [
            EntrySpec("control.higher_level_sensor_access"),
            EntrySpec("control.send_signals_to_actuators"),
            EntrySpec("control.receive_automatic_commands"),
            EntrySpec("control.predict_energy_from_state_and_setpoints"),
            EntrySpec("control.resource_scope_note", "guidance"),
        ],
    ),
    "actuators": (
        "Actuators",
        "requirements/Requirements_Actuators.txt",
        [
            EntrySpec("actuators.assessment_layer_note", "guidance"),
            EntrySpec("actuators.execute_control_signals"),
            EntrySpec("actuators.use_case_suitability"),
        ],
    ),
}


BENEFIT_BLOCKS: list[tuple[str, str, int, int]] = [
    ("benefit_strategy.section_heading", "heading", 1, 1),
    ("benefit_strategy.workflow_deviation", "editorial_instruction", 3, 5),
    ("benefit_strategy.available_strategies_intro", "guidance", 8, 12),
    ("benefit_strategy.variable_tariffs", "strategy_definition", 13, 15),
    ("benefit_strategy.peak_load_shaving", "strategy_definition", 17, 19),
    ("benefit_strategy.voltage_management", "strategy_definition", 21, 24),
    ("benefit_strategy.balancing_services", "strategy_definition", 26, 29),
    ("benefit_strategy.redispatch", "strategy_definition", 31, 34),
    ("benefit_strategy.energy_savings", "strategy_definition", 36, 38),
    ("benefit_strategy.self_consumption", "strategy_definition", 40, 43),
    ("benefit_strategy.ppa_utilization", "strategy_definition", 45, 47),
    ("benefit_strategy.day_ahead_trading", "strategy_definition", 49, 52),
    ("benefit_strategy.intraday_trading", "strategy_definition", 54, 57),
    ("benefit_strategy.demo_case_guidance", "guidance", 59, 61),
    ("benefit_strategy.recommendation_logic_intro", "editorial_instruction", 64, 68),
    ("benefit_strategy.path_a", "editorial_instruction", 70, 79),
    ("benefit_strategy.path_b", "editorial_instruction", 81, 87),
    ("benefit_strategy.path_c", "editorial_instruction", 89, 96),
    ("benefit_strategy.consensus_process", "editorial_instruction", 99, 106),
    ("benefit_strategy.output_format", "editorial_instruction", 109, 117),
]


STAGE_ORDER = [
    "subsystems",
    "benefit_strategy",
    "constraints",
    "sensors",
    "operational_planning",
    "planning_model",
    "execution",
    "forecast",
    "simulation",
    "data_and_information_management",
    "analytics",
    "human_machine_interface",
    "communication",
    "data_storage",
    "control",
    "actuators",
]


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _nonblank_lines(path: Path) -> list[tuple[int, str]]:
    return [
        (line_number, line.strip())
        for line_number, line in enumerate(
            path.read_text(encoding="utf-8").splitlines(),
            start=1,
        )
        if line.strip()
    ]


def _build_standard_stage(
    *,
    project_root: Path,
    stage_id: str,
    title: str,
    source_file: str,
    specs: list[EntrySpec],
) -> CatalogStage:
    source_path = project_root / source_file
    lines = _nonblank_lines(source_path)
    if not lines:
        raise ValueError(f"{source_file} is empty")

    source_title = lines[0][1]
    if source_title != title:
        raise ValueError(
            f"{source_file}: expected title {title!r}, found {source_title!r}"
        )

    body = lines[1:]
    if len(body) != len(specs):
        raise ValueError(
            f"{source_file}: expected {len(specs)} nonblank body lines, "
            f"found {len(body)}"
        )

    entries = [
        CatalogEntry(
            id=f"{stage_id}.section_heading",
            kind="heading",
            text=source_title,
            source=SourceLocation(
                file=source_file,
                start_line=lines[0][0],
                end_line=lines[0][0],
            ),
        )
    ]
    entries.extend(
        CatalogEntry(
            id=spec.entry_id,
            kind=spec.kind,
            text=text,
            source=SourceLocation(
                file=source_file,
                start_line=line_number,
                end_line=line_number,
            ),
        )
        for spec, (line_number, text) in zip(specs, body, strict=True)
    )

    return CatalogStage(
        stage_id=stage_id,
        title=title,
        assessment_mode="requirements",
        source_file=source_file,
        source_sha256=_sha256(source_path),
        entries=entries,
    )


def _build_benefit_stage(project_root: Path) -> CatalogStage:
    source_file = "requirements/Requirements_Benefit_Strategy.txt"
    source_path = project_root / source_file
    lines = source_path.read_text(encoding="utf-8").splitlines()
    entries: list[CatalogEntry] = []
    for entry_id, kind, start_line, end_line in BENEFIT_BLOCKS:
        block = "\n".join(lines[start_line - 1 : end_line]).strip()
        if not block:
            raise ValueError(
                f"{source_file}:{start_line}-{end_line} produced an empty block"
            )
        entries.append(
            CatalogEntry(
                id=entry_id,
                kind=kind,
                text=block,
                source=SourceLocation(
                    file=source_file,
                    start_line=start_line,
                    end_line=end_line,
                ),
            )
        )

    return CatalogStage(
        stage_id="benefit_strategy",
        title="Benefit Strategy",
        assessment_mode="strategy_recommendation",
        source_file=source_file,
        source_sha256=_sha256(source_path),
        entries=entries,
    )


def build_catalog(project_root: Path) -> RequirementCatalog:
    stages_by_id: dict[str, CatalogStage] = {
        "subsystems": CatalogStage(
            stage_id="subsystems",
            title="Systemidentifikation",
            assessment_mode="information_only",
            entries=[],
        ),
        "benefit_strategy": _build_benefit_stage(project_root),
        "constraints": CatalogStage(
            stage_id="constraints",
            title="Constraints",
            assessment_mode="information_only",
            entries=[],
        ),
    }

    for stage_id, (title, source_file, specs) in STANDARD_STAGE_SPECS.items():
        stages_by_id[stage_id] = _build_standard_stage(
            project_root=project_root,
            stage_id=stage_id,
            title=title,
            source_file=source_file,
            specs=specs,
        )

    return RequirementCatalog(
        schema_version="1.0",
        catalog_id="energy-flexibility-requirements",
        title="Energy Flexibility Assessment Requirements Catalog",
        description=(
            "Parallel formal catalog derived from the existing requirement text files. "
            "It preserves requirements, contextual guidance, editorial workflow "
            "instructions, strategy definitions, and their source locations without "
            "replacing or rewriting the source files."
        ),
        stages=[stages_by_id[stage_id] for stage_id in STAGE_ORDER],
    )
