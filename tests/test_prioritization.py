from __future__ import annotations

import dataclasses
import tempfile
import unittest
from pathlib import Path

from agent.core import CliAgent, _PRIORITIZATION_START_TRIGGER
from agent.state import AgentState
from agent.tools.prioritization import (
    PRIORITIZATION_KEY,
    GeneratePrioritizationTool,
    PersistPrioritizationTool,
)
from config import AppConfig


class _RecordingLogger:
    def __init__(self) -> None:
        self.events: list[tuple[str, dict]] = []

    def emit(self, event_type: str, **kwargs) -> None:
        self.events.append((event_type, kwargs))


class _FakeMessage:
    def __init__(self, content: str) -> None:
        self.content = content


class _FakeChoice:
    def __init__(self, content: str) -> None:
        self.message = _FakeMessage(content)


class _FakeResponse:
    def __init__(self, content: str) -> None:
        self.choices = [_FakeChoice(content)]


class _FakeLLM:
    def __init__(self, content: str) -> None:
        self.content = content
        self.calls: list[dict] = []

    def chat_completion(self, **kwargs):
        self.calls.append(kwargs)
        return _FakeResponse(self.content)


def _completed_state(config: AppConfig) -> AgentState:
    state = AgentState(
        current_stage_id=config.stages[-1].id,
        current_stage_index=len(config.stages) - 1,
    )
    for stage in config.stages:
        state.stage_summaries[stage.id] = f"summary-{stage.id}"
        state.completed_stage_ids.append(stage.id)
    return state


def _partial_agent(*, config: AppConfig, state: AgentState, mock: bool = False) -> CliAgent:
    agent = object.__new__(CliAgent)
    agent.config = config
    agent.state = state
    agent.mock = mock
    agent.logger = _RecordingLogger()
    agent.session_id = "prioritization_test"
    return agent


class PrioritizationPhaseTriggerTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.config = dataclasses.replace(AppConfig(), logs_dir=Path(self._tmp.name))

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_enters_phase_when_all_stages_completed(self) -> None:
        agent = _partial_agent(config=self.config, state=_completed_state(self.config))

        agent._maybe_enter_prioritization_phase()

        self.assertTrue(agent.state.prioritization_started)
        system_messages = [
            m for m in agent.state.current_conversation if m["role"] == "system"
        ]
        self.assertEqual(len(system_messages), 1)
        self.assertIn("Priorisierung", system_messages[0]["content"])
        # All stage summaries are part of the phase system prompt.
        for stage in self.config.stages:
            self.assertIn(f"summary-{stage.id}", system_messages[0]["content"])
        self.assertEqual(
            agent.state.current_conversation[-1],
            {"role": "user", "content": _PRIORITIZATION_START_TRIGGER},
        )
        self.assertEqual(agent.logger.events[0][0], "prioritization_phase_start")

    def test_no_phase_while_stages_are_open(self) -> None:
        state = _completed_state(self.config)
        state.completed_stage_ids.remove("actuators")
        agent = _partial_agent(config=self.config, state=state)

        agent._maybe_enter_prioritization_phase()

        self.assertFalse(agent.state.prioritization_started)

    def test_no_phase_when_prioritization_already_persisted(self) -> None:
        state = _completed_state(self.config)
        state.stage_summaries[PRIORITIZATION_KEY] = "final prioritization"
        agent = _partial_agent(config=self.config, state=state)

        agent._maybe_enter_prioritization_phase()

        self.assertFalse(agent.state.prioritization_started)

    def test_no_phase_in_mock_mode(self) -> None:
        agent = _partial_agent(
            config=self.config, state=_completed_state(self.config), mock=True
        )

        agent._maybe_enter_prioritization_phase()

        self.assertFalse(agent.state.prioritization_started)

    def test_persist_stage_summary_of_last_stage_enters_phase(self) -> None:
        state = _completed_state(self.config)
        state.completed_stage_ids.remove("actuators")
        del state.stage_summaries["actuators"]
        state.current_stage_id = "actuators"
        agent = _partial_agent(config=self.config, state=state)

        agent._apply_persist_stage_summary({"summary": "actuators summary"})

        self.assertIn("actuators", agent.state.completed_stage_ids)
        self.assertTrue(agent.state.prioritization_started)

    def test_apply_persist_prioritization_stores_result(self) -> None:
        agent = _partial_agent(config=self.config, state=_completed_state(self.config))

        agent._apply_persist_prioritization({"prioritization": "final list"})

        self.assertEqual(agent.state.stage_summaries[PRIORITIZATION_KEY], "final list")

    def test_stage_transition_leaves_prioritization_phase(self) -> None:
        state = _completed_state(self.config)
        state.prioritization_started = True
        agent = _partial_agent(config=self.config, state=state)
        agent._background_reasoning_tool = None

        agent._apply_stage_transition({"next_stage_id": "sensors", "summary": ""})

        self.assertFalse(agent.state.prioritization_started)


class GeneratePrioritizationToolTests(unittest.TestCase):
    def setUp(self) -> None:
        self.config = AppConfig()
        self.state = _completed_state(self.config)

    def _tool(self, llm: _FakeLLM) -> GeneratePrioritizationTool:
        return GeneratePrioritizationTool(
            llm=llm, model="test-model", stages=self.config.stages
        )

    def test_generates_and_stores_proposal(self) -> None:
        llm = _FakeLLM("proposal v1")
        result = self._tool(llm).execute(state=self.state, arguments={})

        self.assertEqual(result.content, "proposal v1")
        self.assertEqual(self.state.last_prioritization_proposal, "proposal v1")
        call = llm.calls[0]
        self.assertEqual(call["task_type"], "prioritization")
        user_prompt = call["messages"][1]["content"]
        for stage in self.config.stages:
            self.assertIn(f"summary-{stage.id}", user_prompt)
        self.assertNotIn("Überarbeitung angefordert", user_prompt)

    def test_revision_includes_notes_and_previous_proposal(self) -> None:
        llm = _FakeLLM("proposal v2")
        self.state.last_prioritization_proposal = "proposal v1"

        result = self._tool(llm).execute(
            state=self.state, arguments={"revision_notes": "Maßnahme 2 zuerst"}
        )

        self.assertEqual(result.content, "proposal v2")
        self.assertEqual(self.state.last_prioritization_proposal, "proposal v2")
        user_prompt = llm.calls[0]["messages"][1]["content"]
        self.assertIn("Überarbeitung angefordert", user_prompt)
        self.assertIn("Maßnahme 2 zuerst", user_prompt)
        self.assertIn("proposal v1", user_prompt)

    def test_persisted_prioritization_is_excluded_from_summaries_input(self) -> None:
        llm = _FakeLLM("proposal")
        self.state.stage_summaries[PRIORITIZATION_KEY] = "already persisted"

        self._tool(llm).execute(state=self.state, arguments={})

        user_prompt = llm.calls[0]["messages"][1]["content"]
        self.assertNotIn("already persisted", user_prompt)


class PersistPrioritizationToolTests(unittest.TestCase):
    def test_requires_existing_proposal(self) -> None:
        state = AgentState(current_stage_id="actuators", current_stage_index=15)

        result = PersistPrioritizationTool().execute(state=state, arguments={})

        self.assertIsNone(result.metadata)
        self.assertIn("generate_prioritization", result.content)

    def test_persists_latest_proposal_via_metadata(self) -> None:
        state = AgentState(current_stage_id="actuators", current_stage_index=15)
        state.last_prioritization_proposal = "final list"

        result = PersistPrioritizationTool().execute(state=state, arguments={})

        self.assertEqual(result.metadata, {"prioritization": "final list"})


if __name__ == "__main__":
    unittest.main()
