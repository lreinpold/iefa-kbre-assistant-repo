from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any, Iterator, Optional

from config import AppConfig, StageConfig
from .llm_handler import (
    KnowledgeStoreRef,
    LLMConfigurationError,
    LLMHandler,
    LLMProviderError,
    LLMRateLimitError,
)
from .logging import JsonlLogger
from .state import AgentState, SessionLock, load_state, save_state, state_path_for_session
from .tools.base import BaseTool, ToolResult, safe_json_loads
from .tools.background_reasoning import BackgroundReasoningTool
from .tools.knowledge_search import KnowledgeSearchTool
from .tools.requirements_check import RequirementsCheckTool
from .tools.persist_stage_summary import PersistStageSummaryTool
from .tools.prioritization import (
    PRIORITIZATION_KEY,
    GeneratePrioritizationTool,
    PersistPrioritizationTool,
)
from .tools.stage_transition import StageTransitionTool


def _format_summaries(stage_summaries: dict[str, str], stages: tuple[StageConfig, ...]) -> str:
    if not stage_summaries:
        return "(noch keine Summaries – dies ist die erste Stage)"
    name_by_id = {s.id: s.name for s in stages}
    lines: list[str] = []
    for stage_id, summary in stage_summaries.items():
        lines.append(f"- {name_by_id.get(stage_id, stage_id)}:\n{summary}".rstrip())
    return "\n\n".join(lines)


def _load_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")

def _format_available_stages(stages: tuple[StageConfig, ...]) -> str:
    lines: list[str] = []
    for s in stages:
        desc = getattr(s, "description", "") or ""
        desc = desc.strip()
        if desc:
            lines.append(f"- {s.id}: {s.name} — {desc}")
        else:
            lines.append(f"- {s.id}: {s.name}")
    return "\n".join(lines)


def build_system_prompt(*, config: AppConfig, state: AgentState) -> str:
    stage = config.stages[state.current_stage_index]
    formatted_summaries = _format_summaries(state.stage_summaries, config.stages)
    available_stages = _format_available_stages(config.stages)
    tmpl = _load_text(config.system_prompt_file)

    current_requirements = ""
    if stage.requirements_file and stage.requirements_file.exists():
        current_requirements = _load_text(stage.requirements_file)
    else:
        current_requirements = "In dieser Stage werden nur Informationen erhoben. Es gibt in dieser Stage daher keine Anforderungen, die zu überprüfen wären."

    return tmpl.format(
        formatted_summaries=formatted_summaries,
        available_stages=available_stages,
        current_stage_name=stage.name,
        current_questions=_load_text(stage.questions_file),
        current_requirements=current_requirements,
    )


def build_prioritization_system_prompt(*, config: AppConfig, state: AgentState) -> str:
    formatted_summaries = _format_summaries(state.stage_summaries, config.stages)
    tmpl = _load_text(config.prioritization_prompt_file)
    return tmpl.format(formatted_summaries=formatted_summaries)


_INTERNAL_START_TRIGGER = "Begin by asking the first question for this stage."
_PRIORITIZATION_START_TRIGGER = (
    "Alle Stages sind abgeschlossen. Informiere den Nutzer und beginne mit der Priorisierung."
)


def _is_internal_start_trigger(text: str | None) -> bool:
    return (text or "").strip() == _INTERNAL_START_TRIGGER


def _format_commands_help() -> str:
    return (
        "Verfügbare Commands:\n"
        "- /help\n"
        "- /stages\n"
        "- /dump_prompt [--json|--md|--both]\n"
        "- /rollback <x>\n"
        "- /stage set <stage_id>\n"
        "- /stage reset [stage_id]\n"
        "\n"
        "Hinweise:\n"
        "- Rollback ist nur innerhalb der aktuellen Stage möglich.\n"
        "- Commands werden nicht als User-Turn gezählt.\n"
    )


class CliAgent:
    def __init__(
        self,
        config: AppConfig,
        *,
        mock: bool = False,
        script_path: Optional[str] = None,
        session_id: Optional[str] = None,
        log_path: Optional[Path] = None,
        emit_session_start: bool = True,
    ):
        self.config = config
        self.mock = mock
        self._script_iter: Optional[Iterator[str]] = None
        if script_path:
            lines = Path(script_path).read_text(encoding="utf-8").splitlines()
            # Keep empty lines as valid answers? Here we skip empties.
            self._script_iter = iter([ln.strip() for ln in lines if ln.strip()])

        # Session + logging
        self.session_id = session_id or datetime.now().strftime("%Y%m%d_%H%M%S")
        resolved_log_path = log_path or (config.logs_dir / f"session_{self.session_id}.jsonl")
        self.logger = JsonlLogger(log_path=resolved_log_path)
        if emit_session_start:
            self.logger.emit("session_start", metadata={"model": config.model, "mock": mock, "script": script_path, "session_id": self.session_id})

        self.llm: LLMHandler | None = None
        self.knowledge_store: KnowledgeStoreRef | None = None

        if not self.mock:
            self.llm = LLMHandler.from_environment(
                dotenv_path=config.project_root / ".env",
                override=True,
            )
            self.llm.validate_models(
                [
                    config.model,
                    config.reasoning_model,
                    config.background_reasoning_model,
                    config.summary_model,
                    config.knowledge_model,
                ]
            )
            self.knowledge_store = self.llm.ensure_knowledge_store(
                model=config.knowledge_model,
                pdf_path=config.knowledge_pdf,
                cache_dir=config.logs_dir,
            )
            provider = self.llm.provider_for_model(config.knowledge_model)
            self.logger.emit(
                "knowledge_init",
                content=(
                    f"provider={provider.value}; "
                    f"store_id={getattr(self.knowledge_store, 'store_id', None)}"
                ),
            )

        # State: start at first stage (test-mode may overwrite via load_state)
        self.state = AgentState(current_stage_id=config.stages[0].id, current_stage_index=0)
        self._refresh_current_stage_texts()
        system_prompt = build_system_prompt(config=config, state=self.state)
        self.state.reinitialize_conversation(system_prompt)

        # Tools (instances; requirements tool is stage-specific → re-created per stage)
        if not self.mock:
            assert self.llm is not None
            self._stage_transition_tool = StageTransitionTool(
                allowed_stage_ids=tuple(stage.id for stage in config.stages)
            )
            self._persist_stage_summary_tool = PersistStageSummaryTool(
                llm=self.llm,
                model=config.summary_model,
                requirements_catalog_file=config.requirements_catalog_file,
                service_tier=config.service_tier,
            )
            self._background_reasoning_tool = BackgroundReasoningTool(
                llm=self.llm,
                model=config.background_reasoning_model,
                service_tier=config.service_tier,
            )
            self._generate_prioritization_tool = GeneratePrioritizationTool(
                llm=self.llm,
                model=config.reasoning_model,
                stages=config.stages,
                service_tier=config.service_tier,
            )
            self._persist_prioritization_tool = PersistPrioritizationTool()
        else:
            self._stage_transition_tool = None
            self._persist_stage_summary_tool = None
            self._background_reasoning_tool = None
            self._generate_prioritization_tool = None
            self._persist_prioritization_tool = None

    def _stage_config(self) -> StageConfig:
        return self.config.stages[self.state.current_stage_index]

    def _stage_name(self) -> str:
        return self._stage_config().name

    def _stage_name_by_id(self, stage_id: str) -> str:
        for s in self.config.stages:
            if s.id == stage_id:
                return s.name
        return stage_id

    def _refresh_current_stage_texts(self) -> None:
        """Refresh stage texts and suggested order without resetting the conversation."""
        # A saved position can be stale after changing the suggested stage order.
        # Keep the active stage identity and the existing conversation on resume.
        idx_by_id = {stage.id: i for i, stage in enumerate(self.config.stages)}
        self.state.current_stage_index = idx_by_id[self.state.current_stage_id]
        header = "Verfügbare Stages (nur diese Stages existieren im Workflow):\n"
        footer = "\n\nWichtig:"
        for message in self.state.current_conversation:
            if message.get("role") != "system":
                continue
            content = message.get("content") or ""
            prefix, found_header, rest = content.partition(header)
            if not found_header:
                continue
            _, found_footer, suffix = rest.partition(footer)
            if found_footer:
                message["content"] = (
                    prefix + header + _format_available_stages(self.config.stages)
                    + footer + suffix
                )
        stage = self._stage_config()
        try:
            self.state.current_stage_questions_text = stage.questions_file.read_text(encoding="utf-8")
        except Exception:
            self.state.current_stage_questions_text = self.state.current_stage_questions_text or ""

        try:
            if stage.requirements_file and stage.requirements_file.exists():
                self.state.current_stage_requirements_text = stage.requirements_file.read_text(encoding="utf-8")
            else:
                self.state.current_stage_requirements_text = "In dieser Stage werden nur Informationen erhoben. Es gibt in dieser Stage daher keine Anforderungen, die zu überprüfen wären."
        except Exception:
            self.state.current_stage_requirements_text = self.state.current_stage_requirements_text or ""

    # --- Prioritization phase (after all stages are completed) ---

    def _log_stage_id(self) -> str:
        """Stage id used in trace logs. During the prioritization phase the regular
        stage id is stale, so the phase reports itself instead."""
        if getattr(self.state, "prioritization_started", False):
            return PRIORITIZATION_KEY
        return self.state.current_stage_id

    def _all_stages_completed(self) -> bool:
        stage_ids = {s.id for s in self.config.stages}
        return stage_ids <= set(self.state.completed_stage_ids or [])

    def _prioritization_done(self) -> bool:
        return bool(((self.state.stage_summaries or {}).get(PRIORITIZATION_KEY) or "").strip())

    def _maybe_enter_prioritization_phase(self) -> None:
        """State-based trigger: enter the prioritization phase when all stages are
        completed and no prioritization has been persisted yet. State-based (rather
        than event-based) so that sessions completed before this feature existed
        enter the phase on their next call."""
        if self.mock:
            return
        if self.state.prioritization_started or self._prioritization_done():
            return
        if not self._all_stages_completed():
            return

        system_prompt = build_prioritization_system_prompt(config=self.config, state=self.state)
        self.state.reinitialize_conversation(system_prompt)
        self.state.prioritization_started = True
        self.state.current_conversation.append(
            {"role": "user", "content": _PRIORITIZATION_START_TRIGGER}
        )
        self.logger.emit(
            "prioritization_phase_start",
            stage_id=PRIORITIZATION_KEY,
            metadata={"completed_stages": list(self.state.completed_stage_ids)},
        )
        try:
            save_state(logs_dir=self.config.logs_dir, session_id=self.session_id, state=self.state)
        except Exception:
            pass

    def _make_prioritization_tools(self) -> dict[str, BaseTool]:
        assert self.llm is not None
        assert self._generate_prioritization_tool is not None
        assert self._persist_prioritization_tool is not None
        knowledge_tool = KnowledgeSearchTool(
            llm=self.llm,
            model=self.config.knowledge_model,
            knowledge_store=self.knowledge_store,
            service_tier=self.config.service_tier,
        )
        return {
            self._generate_prioritization_tool.name: self._generate_prioritization_tool,
            self._persist_prioritization_tool.name: self._persist_prioritization_tool,
            knowledge_tool.name: knowledge_tool,
        }

    def _make_tools(self) -> dict[str, BaseTool]:
        assert self.llm is not None
        if getattr(self.state, "prioritization_started", False):
            return self._make_prioritization_tools()
        assert self._background_reasoning_tool is not None
        assert self._stage_transition_tool is not None
        assert self._persist_stage_summary_tool is not None
        stage = self._stage_config()
        requirements_tool = RequirementsCheckTool(
            llm=self.llm,
            model=self.config.reasoning_model,
            requirements_file=stage.requirements_file,
            requirements_note=getattr(stage, "requirements_note", None),
            service_tier=self.config.service_tier,
        )
        knowledge_tool = KnowledgeSearchTool(
            llm=self.llm,
            model=self.config.knowledge_model,
            knowledge_store=self.knowledge_store,
            service_tier=self.config.service_tier,
        )
        return {
            self._background_reasoning_tool.name: self._background_reasoning_tool,
            requirements_tool.name: requirements_tool,
            self._persist_stage_summary_tool.name: self._persist_stage_summary_tool,
            self._stage_transition_tool.name: self._stage_transition_tool,
            knowledge_tool.name: knowledge_tool,
        }

    def _llm_tools_schema(self) -> list[dict[str, Any]]:
        tools = self._make_tools()
        return [tools[name].openai_tool_schema() for name in tools.keys()]

    def _coalesce_system_messages(self) -> None:
        """Keep exactly one system message for Gemini/OpenAI compatibility."""
        conversation = self.state.current_conversation
        system_indices = [
            index
            for index, message in enumerate(conversation)
            if message.get("role") == "system"
        ]
        if len(system_indices) <= 1:
            return

        primary_index = system_indices[0]
        combined_parts = [
            str(conversation[index].get("content") or "").strip()
            for index in system_indices
            if str(conversation[index].get("content") or "").strip()
        ]
        conversation[primary_index]["content"] = "\n\n".join(combined_parts)
        for index in reversed(system_indices[1:]):
            del conversation[index]

    def _append_to_primary_system_message(self, content: str) -> None:
        content = (content or "").strip()
        if not content:
            return

        self._coalesce_system_messages()
        for message in self.state.current_conversation:
            if message.get("role") != "system":
                continue
            existing = str(message.get("content") or "").rstrip()
            message["content"] = (
                f"{existing}\n\n{content}" if existing else content
            )
            return

        self.state.current_conversation.insert(
            0,
            {"role": "system", "content": content},
        )

    def _inject_background_reasoning_if_ready(self) -> None:
        # Legacy compatibility: older sessions may still have pending_background_reasoning persisted.
        # New behavior: background_reasoning tool returns its result directly as a tool message
        # (no async futures, no deferred reinjection).
        pending = (self.state.pending_background_reasoning or "").strip()
        if not pending:
            return

        if pending.startswith("[Background Reasoning Ergebnis]"):
            msg = pending
        else:
            msg = "[Background Reasoning Ergebnis]\n" + pending

        self._append_to_primary_system_message(msg)
        self.logger.emit("background_reasoning_injected", stage_id=self.state.current_stage_id, content=msg)
        self.state.pending_background_reasoning = None

    def _maybe_run_stage_start_background_reasoning(self) -> None:
        if self.mock:
            return
        if self._background_reasoning_tool is None:
            return
        # Avoid calling stage-start BR when there is no prior information at all
        # (especially at the start of the very first stage).
        try:
            is_first_stage = (self.state.current_stage_id == self.config.stages[0].id)
        except Exception:
            is_first_stage = False
        has_any_prior_info = bool(getattr(self.state, "stage_summaries", {}) or {}) or bool(getattr(self.state, "completed_stage_ids", []) or [])
        if is_first_stage and not has_any_prior_info:
            return
        try:
            br_result = self._background_reasoning_tool.execute(
                state=self.state,
                arguments={
                    "mode": "stage_start",
                    "focus": "At stage start: determine which checklist items are already answered/irrelevant based on previous stage summaries. Recommend the best next checklist question.",
                },
            )
            br_content = (br_result.content or "").strip()
            if br_content:
                self._append_to_primary_system_message(br_content)
                self.logger.emit("background_reasoning_injected", stage_id=self.state.current_stage_id, content=br_content)
        except Exception as e:
            self.logger.emit("background_reasoning_error", stage_id=self.state.current_stage_id, content=str(e))

    def _start_stage_conversation(self, *, stage_id: str) -> None:
        idx_by_id = {s.id: i for i, s in enumerate(self.config.stages)}
        if stage_id not in idx_by_id:
            raise ValueError(f"Unknown stage_id: {stage_id}")
        self.state.current_stage_index = idx_by_id[stage_id]
        self.state.current_stage_id = stage_id
        # Explicitly (re-)entering a stage leaves the prioritization phase.
        self.state.prioritization_started = False
        self._refresh_current_stage_texts()

        system_prompt = build_system_prompt(config=self.config, state=self.state)
        self.state.reinitialize_conversation(system_prompt)
        self._maybe_run_stage_start_background_reasoning()
        if not self.mock:
            self.state.current_conversation.append({"role": "user", "content": _INTERNAL_START_TRIGGER})
        self.logger.emit("internal_trigger", stage_id=self.state.current_stage_id, content="start_stage(command)")

    def _command_dump_prompt(self, *, fmt: str = "json") -> str:
        """
        Dumps the last model prompt/messages into logs_v2 as JSON/MD.
        'Last prompt' is reconstructed as: messages up to (but excluding) the last assistant message.
        """
        conv = list(self.state.current_conversation or [])
        last_assistant_idx: Optional[int] = None
        for i in range(len(conv) - 1, -1, -1):
            if conv[i].get("role") == "assistant":
                last_assistant_idx = i
                break

        if last_assistant_idx is None:
            prompt_messages = conv
            note = "No assistant message found; dumped current conversation as next-call prompt."
        else:
            prompt_messages = conv[:last_assistant_idx]
            note = "Dumped messages sent to the model that produced the last assistant message (excludes that assistant message)."

        system_prompt = ""
        for m in prompt_messages:
            if m.get("role") == "system":
                system_prompt = str(m.get("content") or "")
                break

        ts = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        base = self.config.logs_dir / f"prompt_{self.session_id}_{ts}"
        payload = {
            "timestamp_utc": ts,
            "session_id": self.session_id,
            "stage_id": self.state.current_stage_id,
            "stage_name": self._stage_name(),
            "model": self.config.model,
            "system_prompt": system_prompt,
            "messages": prompt_messages,
            "note": note,
        }

        written: list[str] = []
        fmt = (fmt or "json").lower()
        if fmt in {"json", "both"}:
            p = base.with_suffix(".json")
            p.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
            written.append(str(p))
        if fmt in {"md", "both"}:
            p = base.with_suffix(".md")
            md = []
            md.append(f"## Prompt Dump ({ts} UTC)")
            md.append(f"- session_id: `{self.session_id}`")
            md.append(f"- stage: `{self.state.current_stage_id}` ({self._stage_name()})")
            md.append(f"- model: `{self.config.model}`")
            md.append("")
            md.append("### System Prompt")
            md.append("```")
            md.append(system_prompt.rstrip())
            md.append("```")
            md.append("")
            md.append("### Messages (sent to model)")
            for m in prompt_messages:
                role = m.get("role")
                content = str(m.get("content") or "")
                md.append(f"#### {role}")
                md.append("```")
                md.append(content.rstrip())
                md.append("```")
            md.append("")
            md.append(f"Note: {note}")
            p.write_text("\n".join(md), encoding="utf-8")
            written.append(str(p))

        self.logger.emit("prompt_dump_written", stage_id=self.state.current_stage_id, metadata={"format": fmt, "paths": written})
        if not written:
            return "Fehler: Unbekanntes Format. Nutze `--json`, `--md` oder `--both`."
        return "Prompt-Dump geschrieben:\n" + "\n".join(f"- {w}" for w in written)

    def _command_stage_set(self, *, stage_id: str) -> str:
        stage_id = (stage_id or "").strip()
        if not stage_id:
            return "Fehler: `/stage set <stage_id>` erwartet eine Stage-ID. Nutze `/stages`."
        stage_ids = {s.id for s in self.config.stages}
        if stage_id not in stage_ids:
            return "Fehler: Unbekannte Stage-ID. Nutze `/stages`."

        self.logger.emit("command_received", stage_id=self.state.current_stage_id, metadata={"command": "/stage set", "stage_id": stage_id})
        self._start_stage_conversation(stage_id=stage_id)
        self.logger.emit("command_effect", stage_id=self.state.current_stage_id, metadata={"stage_set": stage_id})

        if self.mock:
            # Deterministic: ask first question without user response.
            return self._run_test_mode_mock(response=None)
        return self._step_until_assistant_text()

    def _command_stage_reset(self, *, stage_id: Optional[str]) -> str:
        target = (stage_id or "").strip() or self.state.current_stage_id
        stage_ids = {s.id for s in self.config.stages}
        if target not in stage_ids:
            return "Fehler: Unbekannte Stage-ID. Nutze `/stages`."

        # Remove completion/summary for the target stage (hard reset).
        try:
            self.state.stage_summaries.pop(target, None)
        except Exception:
            pass
        try:
            self.state.completed_stage_ids = [sid for sid in (self.state.completed_stage_ids or []) if sid != target]
        except Exception:
            pass
        self.state.pending_background_reasoning = None

        self.logger.emit("command_received", stage_id=self.state.current_stage_id, metadata={"command": "/stage reset", "stage_id": target})
        self._start_stage_conversation(stage_id=target)
        self.logger.emit("command_effect", stage_id=self.state.current_stage_id, metadata={"stage_reset": target})

        if self.mock:
            return self._run_test_mode_mock(response=None)
        return self._step_until_assistant_text()

    def _count_stage_turn_user_indices(self) -> list[int]:
        """
        Returns indices of 'real' user answers in the current stage conversation.
        Excludes internal start trigger.
        Commands are not appended to conversation, so they naturally don't appear here.
        """
        indices: list[int] = []
        for i, m in enumerate(self.state.current_conversation or []):
            if m.get("role") != "user":
                continue
            content = str(m.get("content") or "").strip()
            if not content:
                continue
            if _is_internal_start_trigger(content):
                continue
            indices.append(i)
        return indices

    def _command_rollback(self, *, turns: int) -> str:
        if turns <= 0:
            return "Fehler: `/rollback <x>` erwartet x >= 1."

        user_indices = self._count_stage_turn_user_indices()
        if not user_indices:
            # Nothing to rollback => stage reset.
            return self._command_stage_reset(stage_id=self.state.current_stage_id)
        if turns > len(user_indices):
            # Too far => stage reset.
            return self._command_stage_reset(stage_id=self.state.current_stage_id)

        # Identify the x-th last real user answer
        target_user_idx = user_indices[-turns]

        # Find the last assistant message BEFORE that user message.
        assistant_idx: Optional[int] = None
        for i in range(target_user_idx - 1, -1, -1):
            if (self.state.current_conversation[i].get("role") == "assistant"):
                assistant_idx = i
                break
        if assistant_idx is None:
            # Can't safely rollback; reset the stage.
            return self._command_stage_reset(stage_id=self.state.current_stage_id)

        # Truncate conversation so it ends with that assistant message.
        self.state.current_conversation = list(self.state.current_conversation[: assistant_idx + 1])

        # Revert stage-finalization side effects to avoid inconsistencies.
        try:
            self.state.stage_summaries.pop(self.state.current_stage_id, None)
        except Exception:
            pass
        try:
            self.state.completed_stage_ids = [sid for sid in (self.state.completed_stage_ids or []) if sid != self.state.current_stage_id]
        except Exception:
            pass
        self.state.pending_background_reasoning = None

        msg = str(self.state.current_conversation[-1].get("content") or "").strip()
        self.logger.emit("command_effect", stage_id=self.state.current_stage_id, metadata={"rolled_back_turns": turns})
        return msg or "(Rollback durchgeführt; keine Assistant-Message gefunden.)"

    def _maybe_handle_command(self, raw_text: str | None) -> Optional[str]:
        """
        Returns an assistant message to show (deterministic) if a command was handled.
        Returns None if raw_text is not a command.
        """
        text = (raw_text or "").strip()
        if not text.startswith("/"):
            return None

        # Normalize whitespace
        text = re.sub(r"\s+", " ", text).strip()
        parts = text.split(" ")
        cmd = parts[0].lower()
        args = parts[1:]

        self.logger.emit("command_received", stage_id=self.state.current_stage_id, metadata={"raw": text})

        if cmd in {"/help", "/?"}:
            return _format_commands_help()
        if cmd == "/stages":
            lines = ["Verfügbare Stages:"]
            for s in self.config.stages:
                lines.append(f"- {s.id}: {s.name}")
            return "\n".join(lines)
        if cmd == "/dump_prompt":
            fmt = "json"
            if args:
                flag = args[0].lower()
                if flag in {"--json", "json"}:
                    fmt = "json"
                elif flag in {"--md", "md"}:
                    fmt = "md"
                elif flag in {"--both", "both"}:
                    fmt = "both"
                else:
                    return "Fehler: unbekannter Flag. Nutze `/dump_prompt --json|--md|--both`."
            return self._command_dump_prompt(fmt=fmt)
        if cmd == "/rollback":
            if not args:
                return "Fehler: `/rollback <x>` erwartet eine Zahl, z. B. `/rollback 3`."
            try:
                turns = int(args[0])
            except ValueError:
                return "Fehler: `/rollback <x>` erwartet eine ganze Zahl."
            return self._command_rollback(turns=turns)
        if cmd == "/stage":
            if not args:
                return "Fehler: `/stage set <id>` oder `/stage reset [id]`."
            sub = args[0].lower()
            if sub == "set":
                if len(args) < 2:
                    return "Fehler: `/stage set <stage_id>` erwartet eine Stage-ID. Nutze `/stages`."
                return self._command_stage_set(stage_id=args[1])
            if sub == "reset":
                target = args[1] if len(args) >= 2 else None
                return self._command_stage_reset(stage_id=target)
            return "Fehler: unbekannter Subcommand. Nutze `/stage set <id>` oder `/stage reset [id]`."

        return "Unbekannter Command. Nutze `/help`."

    def _call_model(self) -> Any:
        assert self.llm is not None
        self._inject_background_reasoning_if_ready()
        self._coalesce_system_messages()

        try:
            return self.llm.chat_completion(
                model=self.config.model,
                messages=self.state.current_conversation,
                tools=self._llm_tools_schema(),
                task_type="normal",
                service_tier=self.config.service_tier,
            )
        except LLMRateLimitError as e:
            msg = (
                f"{e.provider.value}-RateLimit/Quota-Fehler. "
                "Zum reinen Framework-Test kann `python main.py --mock` "
                "verwendet werden.\n\n"
                f"Details: {e}"
            )
            self.logger.emit(
                "llm_error",
                stage_id=self.state.current_stage_id,
                content=msg,
            )
            raise
        except (LLMProviderError, LLMConfigurationError) as e:
            msg = f"LLM-Fehler: {e}"
            self.logger.emit(
                "llm_error",
                stage_id=self.state.current_stage_id,
                content=msg,
            )
            raise

    @staticmethod
    def _assistant_tool_call_message(msg: Any) -> dict[str, Any]:
        if hasattr(msg, "model_dump"):
            payload = msg.model_dump(exclude_none=True)
            if isinstance(payload, dict):
                payload["role"] = "assistant"
                return payload
        return {
            "role": "assistant",
            "content": getattr(msg, "content", "") or "",
            "tool_calls": [
                {
                    "id": tc.id,
                    "type": tc.type,
                    "function": {
                        "name": tc.function.name,
                        "arguments": tc.function.arguments,
                    },
                }
                for tc in (getattr(msg, "tool_calls", None) or [])
            ],
        }

    def _append_assistant_message(self, msg: Any) -> None:
        content = msg.content or ""
        self.state.current_conversation.append({"role": "assistant", "content": content})
        self.logger.emit("assistant_message", stage_id=self._log_stage_id(), content=content)

    def _append_user_message(self, text: str) -> None:
        self.state.current_conversation.append({"role": "user", "content": text})
        self.logger.emit("user_message", stage_id=self._log_stage_id(), content=text)

    def _append_assistant_text(self, text: str) -> None:
        self.state.current_conversation.append({"role": "assistant", "content": text})
        self.logger.emit("assistant_message", stage_id=self._log_stage_id(), content=text)

    def _append_tool_result(self, *, tool_call_id: str, tool_name: str, result: ToolResult) -> None:
        self.state.current_conversation.append(
            {
                "role": "tool",
                "tool_call_id": tool_call_id,
                "name": tool_name,
                "content": result.content,
            }
        )
        self.logger.emit(
            "tool_result",
            stage_id=self._log_stage_id(),
            content=result.content,
            metadata={"tool": tool_name, **(result.metadata or {})},
        )

    def _regression_stop_reached(self) -> bool:
        stop_stage_id = getattr(self.state, "regression_stop_after_stage_id", None)
        return bool(
            stop_stage_id
            and self.state.current_stage_id == stop_stage_id
            and stop_stage_id in (self.state.completed_stage_ids or [])
        )

    def _regression_transition_allowed(self, next_stage_id: Any) -> bool:
        from_stage_id = getattr(self.state, "regression_from_stage_id", None)
        stop_stage_id = getattr(self.state, "regression_stop_after_stage_id", None)
        if not from_stage_id or not stop_stage_id:
            return True
        stage_ids = tuple(stage.id for stage in self.config.stages)
        if next_stage_id not in stage_ids:
            return True  # The ordinary unknown-stage validation reports this case.
        return stage_ids.index(from_stage_id) <= stage_ids.index(next_stage_id) <= stage_ids.index(stop_stage_id)

    def _handle_tool_calls(self, tool_calls: list[Any]) -> None:
        tools = self._make_tools()
        for tc in tool_calls:
            tool_name = tc.function.name
            args = safe_json_loads(tc.function.arguments)
            self.logger.emit("tool_call", stage_id=self._log_stage_id(), metadata={"tool": tool_name, "args": args})

            tool = tools.get(tool_name)
            if not tool:
                self._append_tool_result(
                    tool_call_id=tc.id,
                    tool_name=tool_name,
                    result=ToolResult(content=f"Unbekanntes Tool: {tool_name}"),
                )
                continue

            requested_next_stage = args.get("next_stage_id") if isinstance(args, dict) else None
            if tool_name == "stage_transition" and self._regression_stop_reached():
                result = ToolResult(
                    content=(
                        "Der konfigurierte Stage-Regressionsbereich ist abgeschlossen. "
                        "Es wird nicht in eine spätere Stage gewechselt."
                    )
                )
            elif tool_name == "stage_transition" and not self._regression_transition_allowed(requested_next_stage):
                result = ToolResult(
                    content=(
                        "Diese Stage liegt außerhalb des konfigurierten "
                        "Stage-Regressionsbereichs. Keine Transition durchgeführt."
                    )
                )
            else:
                result = tool.execute(state=self.state, arguments=args)
            self._append_tool_result(tool_call_id=tc.id, tool_name=tool_name, result=result)

            # If persist_stage_summary returned metadata, apply it immediately after tool resolution.
            if tool_name == "persist_stage_summary" and result.metadata:
                self._apply_persist_stage_summary(result.metadata)

            # If stage_transition returned metadata, apply it immediately after tool resolution.
            if tool_name == "stage_transition" and result.metadata:
                self._apply_stage_transition(result.metadata)

            # If persist_prioritization returned metadata, persist the final prioritization.
            if tool_name == "persist_prioritization" and result.metadata:
                self._apply_persist_prioritization(result.metadata)

    def _apply_stage_transition(self, metadata: dict[str, Any]) -> None:
        next_stage_id = metadata.get("next_stage_id")
        summary = metadata.get("summary", "")
        current_stage_id = self.state.current_stage_id

        if self._regression_stop_reached():
            self.state.regression_range_complete = True
            self.logger.emit(
                "stage_regression_transition_blocked",
                stage_id=current_stage_id,
                metadata={"stop_after_stage_id": current_stage_id},
            )
            return

        if not self._regression_transition_allowed(next_stage_id):
            self.logger.emit(
                "stage_regression_transition_blocked",
                stage_id=current_stage_id,
                content=f"Stage outside regression range: {next_stage_id}",
            )
            return

        # Validate before mutating summaries or completion markers.
        idx_by_id = {s.id: i for i, s in enumerate(self.config.stages)}
        if next_stage_id not in idx_by_id:
            self.logger.emit("stage_transition_error", stage_id=current_stage_id, content=f"Unknown next_stage_id: {next_stage_id}")
            return

        if summary:
            self.state.stage_summaries[current_stage_id] = summary
        if current_stage_id not in self.state.completed_stage_ids:
            self.state.completed_stage_ids.append(current_stage_id)

        # Move to next stage by id (user-chosen).
        self.state.current_stage_index = idx_by_id[next_stage_id]
        self.state.current_stage_id = next_stage_id
        self.state.prioritization_started = False
        self._refresh_current_stage_texts()

        # Reinitialize conversation with only summaries + new stage questions.
        system_prompt = build_system_prompt(config=self.config, state=self.state)
        self.state.reinitialize_conversation(system_prompt)
        self.logger.emit("stage_transition", stage_id=next_stage_id, metadata={"from": current_stage_id, "to": next_stage_id})

        # Intermediate save: persist the updated state (new stage_id, reinitialized conversation)
        # BEFORE running the potentially slow stage-start background reasoning.
        # This prevents a race condition in test-mode where a second CLI call could load
        # stale state (old stage_id) while the BR is still running (~20-30s).
        try:
            save_state(logs_dir=self.config.logs_dir, session_id=self.session_id, state=self.state)
        except Exception:
            pass  # best-effort; the final save_state at the end of run_test_mode will still happen

        # Stage-start background reasoning: once per stage start, based on all previous summaries + new checklist.
        # This helps the chat assistant decide what is already answered/irrelevant before asking Q1.
        self._maybe_run_stage_start_background_reasoning()

        # Kick off next stage by asking first question.
        self.state.current_conversation.append({"role": "user", "content": _INTERNAL_START_TRIGGER})

    def _apply_persist_stage_summary(self, metadata: dict[str, Any]) -> None:
        summary = (metadata or {}).get("summary", "") or ""
        current_stage_id = self.state.current_stage_id
        if summary:
            self.state.stage_summaries[current_stage_id] = summary
        if current_stage_id not in self.state.completed_stage_ids:
            self.state.completed_stage_ids.append(current_stage_id)
        self.logger.emit("persist_stage_summary", stage_id=current_stage_id)
        if self._regression_stop_reached():
            self.state.regression_range_complete = True
            self.logger.emit(
                "stage_regression_complete",
                stage_id=current_stage_id,
                metadata={
                    "from_stage_id": self.state.regression_from_stage_id,
                    "stop_after_stage_id": self.state.regression_stop_after_stage_id,
                },
            )
            return
        # If this was the last open stage, move to the prioritization phase instead of
        # asking the user for a next stage.
        self._maybe_enter_prioritization_phase()

    def _apply_persist_prioritization(self, metadata: dict[str, Any]) -> None:
        prioritization = (metadata or {}).get("prioritization", "") or ""
        if prioritization:
            self.state.stage_summaries[PRIORITIZATION_KEY] = prioritization
        self.logger.emit("persist_prioritization", stage_id=PRIORITIZATION_KEY)

    def _step_until_assistant_text(self) -> str:
        """
        Run the model/tool loop until a normal assistant message (text) is produced.
        Returns that assistant text (may be empty, but will be a text response, not tool calls).
        """
        while True:
            resp = self._call_model()
            msg = resp.choices[0].message

            tool_calls = getattr(msg, "tool_calls", None) or []
            if tool_calls:
                # Append assistant message with tool_calls (content can be empty)
                self.state.current_conversation.append(
                    self._assistant_tool_call_message(msg)
                )
                self.logger.emit("assistant_tool_call", stage_id=self._log_stage_id(), metadata={"count": len(tool_calls)})
                self._handle_tool_calls(tool_calls)
                continue

            # Normal assistant message
            self._append_assistant_message(msg)
            return (msg.content or "").strip()

    def _last_assistant_message(self) -> str:
        for m in reversed(self.state.current_conversation):
            if m.get("role") == "assistant":
                return str(m.get("content") or "").strip()
        return ""

    def _run_test_mode_mock(self, *, response: Optional[str]) -> str:
        """
        Turn-based deterministic runner without LLM-provider calls.
        This is intentionally simple: it advances through the stage question list based on
        how many user answers exist in the current conversation (per stage).
        """
        stage = self._stage_config()
        raw_questions = stage.questions_file.read_text(encoding="utf-8")
        questions = self._parse_questions(raw_questions)

        # If we got a response, record it first.
        if response is not None:
            self._append_user_message(response)

        # If we already have an assistant message and no new response was provided,
        # just return the last assistant message (status-only call).
        if response is None:
            existing = self._last_assistant_message()
            if existing:
                return existing

        # Determine next question index from count of user answers in this stage.
        # (The system prompt is role=system, so user messages are a good proxy.)
        user_answers = [m for m in self.state.current_conversation if m.get("role") == "user" and str(m.get("content") or "").strip()]
        next_idx = len(user_answers) if response is not None else 0

        if next_idx < len(questions):
            q = questions[next_idx]
            self._append_assistant_text(q)
            return q

        done = "[MOCK] Stage-Fragen sind abgeschlossen. (Test-Mode MOCK)"
        self._append_assistant_text(done)
        return done

    def run_test_mode(
        self,
        *,
        session_id: str,
        response: Optional[str],
        initial_regression_state: Optional[AgentState] = None,
    ) -> dict[str, Any]:
        """
        Non-interactive, turn-based mode for automated testing (e.g. Cursor agent).

        - Loads state from `logs_v2/state_<session_id>.json` if present, otherwise creates a new session.
        - If `response` is provided: appends it as user_message and advances the agent by one turn.
        - Returns a single JSON-serializable dict; callers should print it.
        - A session lock prevents concurrent processes from operating on the same session.
        """
        self.session_id = session_id
        st_path = state_path_for_session(logs_dir=self.config.logs_dir, session_id=session_id)
        is_new = not st_path.exists()

        if initial_regression_state is not None and not is_new:
            return {
                "session_id": session_id,
                "stage_id": None,
                "stage_name": None,
                "message": "",
                "status": "error",
                "completed_stages": [],
                "is_new_session": False,
                "error": "Regression target session already exists; choose a new --session id.",
            }

        if is_new and response is not None:
            return {
                "session_id": session_id,
                "stage_id": None,
                "stage_name": None,
                "message": "",
                "status": "error",
                "completed_stages": [],
                "is_new_session": True,
                "error": "New session: call once without --response to receive the first question, then send answers with --response.",
            }

        # Acquire session lock to prevent concurrent access.
        try:
            lock = SessionLock.acquire(logs_dir=self.config.logs_dir, session_id=session_id)
        except RuntimeError as e:
            return {
                "session_id": session_id,
                "stage_id": None,
                "stage_name": None,
                "message": "",
                "status": "locked",
                "completed_stages": [],
                "is_new_session": is_new,
                "error": str(e),
            }

        try:
            return self._run_test_mode_inner(
                session_id=session_id,
                response=response,
                is_new=is_new,
                initial_regression_state=initial_regression_state,
            )
        finally:
            lock.release()

    def _run_test_mode_inner(
        self,
        *,
        session_id: str,
        response: Optional[str],
        is_new: bool,
        initial_regression_state: Optional[AgentState] = None,
    ) -> dict[str, Any]:
        """Core logic of run_test_mode, called while holding the session lock."""

        if initial_regression_state is not None:
            self.state = initial_regression_state
            self.logger.emit(
                "stage_regression_fork",
                stage_id=self.state.current_stage_id,
                metadata={
                    "source_session_id": self.state.regression_source_session_id,
                    "from_stage_id": self.state.regression_from_stage_id,
                    "stop_after_stage_id": self.state.regression_stop_after_stage_id,
                    "retained_stage_ids": list(self.state.completed_stage_ids),
                },
            )
            self._start_stage_conversation(stage_id=self.state.current_stage_id)
        elif not is_new:
            self.state = load_state(logs_dir=self.config.logs_dir, session_id=session_id)
        else:
            # Fresh state for first stage
            self.state = AgentState(current_stage_id=self.config.stages[0].id, current_stage_index=0)
            system_prompt = build_system_prompt(config=self.config, state=self.state)
            self.state.reinitialize_conversation(system_prompt)
            # In real (non-mock) mode, we kick off via internal trigger.
            if not self.mock:
                self.state.current_conversation.append({"role": "user", "content": "Begin by asking the first question for this stage."})
                self.logger.emit("internal_trigger", stage_id=self.state.current_stage_id, content="start_stage(test_mode)")
        # Ensure deterministic stage questions text is available for tools.
        self._refresh_current_stage_texts()
        # Mark runtime mode for tool behavior (not persisted).
        setattr(self.state, "_is_test_mode", True)
        # State-based prioritization trigger: also catches sessions that were completed
        # before the prioritization feature existed.
        self._maybe_enter_prioritization_phase()

        try:
            if self.mock:
                # Commands in test-mode mock should be handled deterministically as well.
                if response is not None:
                    cmd_msg = self._maybe_handle_command(response)
                    if cmd_msg is not None:
                        assistant_text = cmd_msg
                    else:
                        assistant_text = self._run_test_mode_mock(response=response)
                else:
                    assistant_text = self._run_test_mode_mock(response=None)
            else:
                if response is not None:
                    cmd_msg = self._maybe_handle_command(response)
                    if cmd_msg is not None:
                        assistant_text = cmd_msg
                    else:
                        self._append_user_message(response)

                        # Robust stage selection handling (test-mode):
                        # If the assistant just asked the user to choose the next stage id, we should not
                        # rely on the LLM to call stage_transition. Instead, detect a valid stage id
                        # and apply the transition deterministically here.
                        stage_ids = {s.id for s in self.config.stages}
                        chosen = (response or "").strip()
                        last_assistant = self._last_assistant_message()
                        looks_like_stage_choice_prompt = (
                            ("Welche Stage" in last_assistant)
                            and ("Stage" in last_assistant)
                            and ("Bitte" in last_assistant)
                            and ("nennen" in last_assistant or "eingeben" in last_assistant)
                        )
                        if chosen in stage_ids and looks_like_stage_choice_prompt:
                            # Apply transition (summary already persisted by persist_stage_summary).
                            self._apply_stage_transition({"next_stage_id": chosen, "summary": ""})
                            assistant_text = self._step_until_assistant_text()
                        else:
                            assistant_text = self._step_until_assistant_text()
                # If no response and we have a pending assistant question, return it (status-only).
                if response is None:
                    existing = self._last_assistant_message()
                    if existing:
                        assistant_text = existing
                    else:
                        assistant_text = self._step_until_assistant_text()
                else:
                    # assistant_text is computed above for response != None
                    pass

            save_state(logs_dir=self.config.logs_dir, session_id=session_id, state=self.state)

            completed = list(self.state.completed_stage_ids)
            status = "awaiting_input"
            if getattr(self.state, "regression_range_complete", False):
                status = "regression_complete"
            elif self._prioritization_done():
                # Terminal state: all stages completed AND prioritization persisted.
                status = "session_complete"
            elif self.mock and len(completed) >= len(self.config.stages):
                # Mock mode has no LLM and therefore no prioritization phase.
                status = "session_complete"

            stage_id = self.state.current_stage_id
            stage_name = self._stage_name()
            if getattr(self.state, "prioritization_started", False):
                stage_id = PRIORITIZATION_KEY
                stage_name = "Priorisierung"

            return {
                "session_id": session_id,
                "stage_id": stage_id,
                "stage_name": stage_name,
                "message": assistant_text,
                "status": status,
                "completed_stages": completed,
                "is_new_session": is_new,
                "error": None,
            }
        except Exception as e:
            # Best-effort: persist state even on error to aid debugging.
            try:
                save_state(logs_dir=self.config.logs_dir, session_id=session_id, state=self.state)
            except Exception:
                pass
            err_txt = f"{type(e).__name__}: {e}"
            self.logger.emit("test_mode_error", stage_id=getattr(self.state, "current_stage_id", None), content=err_txt)
            return {
                "session_id": session_id,
                "stage_id": getattr(self.state, "current_stage_id", None),
                "stage_name": self._stage_name() if hasattr(self, "state") else None,
                "message": "",
                "status": "error",
                "completed_stages": list(getattr(self.state, "completed_stage_ids", []) or []),
                "is_new_session": is_new,
                "error": err_txt,
            }

    def run(self) -> None:
        if self.mock:
            self._run_mock()
            return

        # State-based prioritization trigger (e.g. resumed session with all stages done).
        self._maybe_enter_prioritization_phase()

        # Kick off: agent asks the first question (internal trigger message) if the conversation is fresh.
        # A conversation is 'fresh' if it only contains the system prompt.
        non_system_messages = [m for m in (self.state.current_conversation or []) if m.get("role") != "system"]
        if not non_system_messages:
            self.state.current_conversation.append({"role": "user", "content": "Begin by asking the first question for this stage."})
            self.logger.emit("internal_trigger", stage_id=self.state.current_stage_id, content="start_stage")
        else:
            # Resuming: show the last assistant message so the user knows where they are.
            last_assistant = self._last_assistant_message()
            if last_assistant:
                print(f"\nResuming at Stage {self.state.current_stage_id}:\n{last_assistant}")

        while True:
            resp = self._call_model()
            msg = resp.choices[0].message

            # Tool calls?
            tool_calls = getattr(msg, "tool_calls", None) or []
            if tool_calls:
                # Append assistant message with tool_calls (content can be empty)
                self.state.current_conversation.append(
                    self._assistant_tool_call_message(msg)
                )
                self.logger.emit("assistant_tool_call", stage_id=self._log_stage_id(), metadata={"count": len(tool_calls)})
                self._handle_tool_calls(tool_calls)
                continue

            # Normal assistant message
            self._append_assistant_message(msg)
            # Persist state after each assistant message to allow resuming.
            try:
                save_state(logs_dir=self.config.logs_dir, session_id=self.session_id, state=self.state)
            except Exception:
                pass

            content = (msg.content or "").strip()
            stage_label = getattr(self.state, "current_stage_id", None) or self._stage_name()
            try:
                print(f"\nASSISTANT - Stage {stage_label}:\n" + content)
            except UnicodeEncodeError:
                # Fallback for Windows terminals with limited encoding
                print(f"\nASSISTANT - Stage {stage_label}:\n" + content.encode('ascii', 'replace').decode('ascii'))

            # If conversation has been reinitialized by stage transition, we may have just asked a first question already.
            # In that case, continue to user input.

            while True:
                user_text = self._next_user_input()
                if user_text.lower() in {"quit", "exit"}:
                    self.logger.emit("session_end", stage_id=self.state.current_stage_id, content="user_exit")
                    return

                cmd_msg = self._maybe_handle_command(user_text)
                if cmd_msg is not None:
                    # Deterministic command response: show it and ask for user input again
                    stage_label = getattr(self.state, "current_stage_id", None) or self._stage_name()
                    try:
                        print(f"\nASSISTANT - Stage {stage_label}:\n" + (cmd_msg or ""))
                    except UnicodeEncodeError:
                        print(f"\nASSISTANT - Stage {stage_label}:\n" + (cmd_msg or "").encode("ascii", "replace").decode("ascii"))
                    continue

                # Normal user message (no command)
                self._append_user_message(user_text)
                # Persist state after each user message to allow resuming.
                try:
                    save_state(logs_dir=self.config.logs_dir, session_id=self.session_id, state=self.state)
                except Exception:
                    pass
                break

    def _next_user_input(self) -> str:
        if self._script_iter is not None:
            try:
                text = next(self._script_iter)
                print("\nYOU (script): " + text)
                return text
            except StopIteration:
                return "quit"
        return input("\nYOU: ").strip()

    @staticmethod
    def _parse_questions(raw: str) -> list[str]:
        questions: list[str] = []
        for line in raw.splitlines():
            stripped = line.strip()
            if not stripped:
                continue
            # Heuristic: your question files indent questions with multiple spaces.
            if line.startswith("     "):
                questions.append(stripped)
        return questions

    def _run_mock(self) -> None:
        """
        Deterministic runner without LLM-provider calls.
        Purpose: test CLI/state/logging/stage transitions without API quota.
        """
        print("MOCK MODE: running without LLM-provider calls.\n")

        while True:
            stage = self._stage_config()
            raw_questions = stage.questions_file.read_text(encoding="utf-8")
            questions = self._parse_questions(raw_questions)
            stage_qa: list[tuple[str, str]] = []

            print(f"\n=== STAGE: {stage.name} ({stage.id}) ===")

            for i, q in enumerate(questions):
                print(f"\nASSISTANT - Stage {stage.id}:\n{q}")
                self.logger.emit("assistant_message", stage_id=stage.id, content=q)

                user_text = self._next_user_input()
                if user_text.lower() in {"quit", "exit"}:
                    self.logger.emit("session_end", stage_id=stage.id, content="user_exit")
                    return
                stage_qa.append((q, user_text))
                self.logger.emit("user_message", stage_id=stage.id, content=user_text)

                # Mock background reasoning every ~2 questions
                if (i + 1) % 2 == 0 and (i + 1) < len(questions):
                    br = (
                        "[Background Reasoning Ergebnis – MOCK]\n"
                        f"Fortschritt: {i+1}/{len(questions)} Fragen beantwortet. Nächste Frage folgt."
                    )
                    print("\n" + br)
                    self.logger.emit("background_reasoning_injected", stage_id=stage.id, content=br)

            # Mock requirements check (only if file exists)
            if stage.requirements_file and stage.requirements_file.exists():
                rc = "[Requirements Check – MOCK]\n(Requirements werden in MOCK MODE nicht automatisch bewertet.)"
                print("\n" + rc)
                self.logger.emit("tool_result", stage_id=stage.id, content=rc, metadata={"tool": "requirements_check"})

            # Mock conclusion
            conclusion = (
                "[Fazit – MOCK]\n"
                "Diese Stage ist abgeschlossen. Wenn du zustimmst, generiere ich eine Summary und wechsle zur nächsten Stage."
            )
            print(f"\nASSISTANT - Stage {stage.id}:\n" + conclusion)
            self.logger.emit("assistant_message", stage_id=stage.id, content=conclusion)

            agree = self._next_user_input().lower()
            if agree in {"quit", "exit"}:
                self.logger.emit("session_end", stage_id=stage.id, content="user_exit")
                return

            # Determine stage options: next default + alternatives excluding completed
            completed = set(self.state.completed_stage_ids + [stage.id])
            remaining = [s for s in self.config.stages if s.id not in completed]
            if not remaining:
                print(f"\nASSISTANT - Stage {stage.id}:\nAlle Stages abgeschlossen. Danke!")
                self.logger.emit("session_end", stage_id=stage.id, content="completed_all")
                return

            default_next = remaining[0]
            options_txt = "\n".join([f"- {s.id}: {s.name}" for s in remaining])
            print(
                f"\nASSISTANT - Stage {stage.id}:\n"
                f"Vorschlag nächste Stage: {default_next.id} ({default_next.name})\n"
                "Alternativen:\n"
                f"{options_txt}\n\n"
                "Bitte gib die gewünschte next_stage_id ein."
            )
            self.logger.emit("assistant_message", stage_id=stage.id, content=f"next_stage_suggestion={default_next.id}")

            next_stage_id = self._next_user_input().strip()
            if next_stage_id.lower() in {"quit", "exit"}:
                self.logger.emit("session_end", stage_id=stage.id, content="user_exit")
                return
            if next_stage_id not in {s.id for s in remaining}:
                next_stage_id = default_next.id

            # Create a simple summary from Q/A.
            summary_lines = ["What exists today / status quo:"]
            for q, a in stage_qa:
                summary_lines.append(f"- {q} -> {a}")
            summary = "\n".join(summary_lines)

            self.state.stage_summaries[stage.id] = summary
            self.state.completed_stage_ids.append(stage.id)

            # Transition
            idx_by_id = {s.id: i for i, s in enumerate(self.config.stages)}
            self.state.current_stage_id = next_stage_id
            self.state.current_stage_index = idx_by_id[next_stage_id]
            self.logger.emit("stage_transition", stage_id=next_stage_id, metadata={"from": stage.id, "to": next_stage_id})

            # Reinitialize conversation (token-saving behaviour is mimicked here as well)
            system_prompt = build_system_prompt(config=self.config, state=self.state)
            self.state.reinitialize_conversation(system_prompt)

