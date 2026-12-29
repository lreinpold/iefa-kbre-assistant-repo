from __future__ import annotations

import unittest

from agent.core import CliAgent, build_system_prompt
from agent.state import AgentState
from agent.tools.base import ToolResult
from agent.tools.stage_transition import StageTransitionTool
from config import AppConfig


class _RecordingLogger:
    def __init__(self) -> None:
        self.events: list[tuple[str, dict]] = []

    def emit(self, event_type: str, **kwargs) -> None:
        self.events.append((event_type, kwargs))


class _StageAwareBackgroundReasoning:
    def execute(self, *, state: AgentState, arguments: dict) -> ToolResult:
        return ToolResult(
            content=(
                "[Background Reasoning Ergebnis]\n"
                f"reasoning-for-{state.current_stage_id}"
            )
        )


class StageTransitionToolTests(unittest.TestCase):
    def setUp(self) -> None:
        self.allowed = ("subsystems", "benefit_strategy", "constraints")
        self.tool = StageTransitionTool(allowed_stage_ids=self.allowed)
        self.state = AgentState(
            current_stage_id="benefit_strategy",
            current_stage_index=1,
        )
        self.state.stage_summaries["benefit_strategy"] = "saved summary"

    def test_schema_exposes_allowed_stage_ids_as_enum(self) -> None:
        schema = self.tool.openai_tool_schema()

        next_stage_schema = schema["function"]["parameters"]["properties"][
            "next_stage_id"
        ]
        self.assertEqual(next_stage_schema["enum"], list(self.allowed))
        self.assertIn("explicitly enumerated", schema["function"]["description"])

    def test_invalid_stage_id_is_rejected_without_metadata(self) -> None:
        result = self.tool.execute(
            state=self.state,
            arguments={"next_stage_id": "3"},
        )

        self.assertIsNone(result.metadata)
        self.assertIn("Ungültige next_stage_id", result.content)
        self.assertIn("constraints", result.content)

    def test_valid_stage_id_returns_transition_metadata(self) -> None:
        result = self.tool.execute(
            state=self.state,
            arguments={"next_stage_id": "constraints"},
        )

        self.assertEqual(
            result.metadata,
            {
                "next_stage_id": "constraints",
                "summary": "saved summary",
            },
        )


class SystemMessageCompatibilityTests(unittest.TestCase):
    def _agent_with_messages(self, messages: list[dict]) -> CliAgent:
        agent = object.__new__(CliAgent)
        agent.state = AgentState(
            current_stage_id="benefit_strategy",
            current_stage_index=1,
        )
        agent.state.current_conversation = messages
        return agent

    def test_multiple_system_messages_are_coalesced_in_original_order(self) -> None:
        agent = self._agent_with_messages(
            [
                {"role": "system", "content": "workflow"},
                {"role": "user", "content": "question"},
                {"role": "system", "content": "stage reasoning"},
                {"role": "assistant", "content": "answer"},
                {"role": "system", "content": "legacy reasoning"},
            ]
        )

        agent._coalesce_system_messages()

        system_messages = [
            message
            for message in agent.state.current_conversation
            if message["role"] == "system"
        ]
        self.assertEqual(
            system_messages,
            [
                {
                    "role": "system",
                    "content": (
                        "workflow\n\nstage reasoning\n\nlegacy reasoning"
                    ),
                }
            ],
        )
        self.assertEqual(
            [
                message["role"]
                for message in agent.state.current_conversation
            ],
            ["system", "user", "assistant"],
        )

    def test_reasoning_is_appended_to_primary_system_message(self) -> None:
        agent = self._agent_with_messages(
            [
                {"role": "system", "content": "workflow"},
                {"role": "user", "content": "question"},
            ]
        )

        agent._append_to_primary_system_message("stage reasoning")

        self.assertEqual(
            agent.state.current_conversation,
            [
                {
                    "role": "system",
                    "content": "workflow\n\nstage reasoning",
                },
                {"role": "user", "content": "question"},
            ],
        )

    def test_invalid_transition_does_not_complete_or_summarize_stage(self) -> None:
        agent = self._agent_with_messages([])
        agent.config = AppConfig()
        agent.logger = _RecordingLogger()

        agent._apply_stage_transition(
            {
                "next_stage_id": "3",
                "summary": "must not be persisted",
            }
        )

        self.assertEqual(agent.state.current_stage_id, "benefit_strategy")
        self.assertEqual(agent.state.completed_stage_ids, [])
        self.assertEqual(agent.state.stage_summaries, {})
        self.assertEqual(agent.logger.events[0][0], "stage_transition_error")

    def test_new_stage_contains_only_its_own_background_reasoning(self) -> None:
        agent = self._agent_with_messages(
            [
                {
                    "role": "system",
                    "content": (
                        "old workflow\n\n"
                        "[Background Reasoning Ergebnis]\n"
                        "reasoning-for-benefit_strategy"
                    ),
                }
            ]
        )
        agent.config = AppConfig()
        agent.mock = False
        agent.logger = _RecordingLogger()
        agent._background_reasoning_tool = _StageAwareBackgroundReasoning()
        agent.state.pending_background_reasoning = "stale deferred reasoning"
        agent.state.stage_summaries = {"subsystems": "system summary"}
        agent.state.completed_stage_ids = ["subsystems"]

        agent._start_stage_conversation(stage_id="constraints")

        system_messages = [
            message
            for message in agent.state.current_conversation
            if message["role"] == "system"
        ]
        self.assertEqual(len(system_messages), 1)
        content = system_messages[0]["content"]
        self.assertIn("Aktuelle Stage: Constraints", content)
        self.assertIn("reasoning-for-constraints", content)
        self.assertNotIn("reasoning-for-benefit_strategy", content)
        self.assertNotIn("stale deferred reasoning", content)
        self.assertIsNone(agent.state.pending_background_reasoning)

    def test_regression_stop_stage_is_completed_without_transition(self) -> None:
        agent = self._agent_with_messages([])
        agent.config = AppConfig()
        agent.logger = _RecordingLogger()
        agent.state.current_stage_id = "planning_model"
        agent.state.current_stage_index = 5
        agent.state.regression_from_stage_id = "operational_planning"
        agent.state.regression_stop_after_stage_id = "planning_model"

        agent._apply_persist_stage_summary({"summary": "new planning model result"})
        agent._apply_stage_transition({"next_stage_id": "execution", "summary": ""})

        self.assertTrue(agent.state.regression_range_complete)
        self.assertEqual(agent.state.current_stage_id, "planning_model")
        self.assertIn("planning_model", agent.state.completed_stage_ids)
        self.assertNotIn("execution", agent.state.completed_stage_ids)
        self.assertEqual(
            [event for event, _ in agent.logger.events],
            [
                "persist_stage_summary",
                "stage_regression_complete",
                "stage_regression_transition_blocked",
            ],
        )

    def test_regression_rejects_transition_beyond_range_before_stop(self) -> None:
        agent = self._agent_with_messages([])
        agent.config = AppConfig()
        agent.logger = _RecordingLogger()
        agent.state.current_stage_id = "operational_planning"
        agent.state.current_stage_index = 4
        agent.state.regression_from_stage_id = "operational_planning"
        agent.state.regression_stop_after_stage_id = "planning_model"

        agent._apply_stage_transition({"next_stage_id": "execution", "summary": "OP result"})

        self.assertEqual(agent.state.current_stage_id, "operational_planning")
        self.assertNotIn("operational_planning", agent.state.completed_stage_ids)
        self.assertNotIn("operational_planning", agent.state.stage_summaries)
        self.assertEqual(agent.logger.events[0][0], "stage_regression_transition_blocked")


class ReorderedStageResumeTests(unittest.TestCase):
    def test_old_stage_positions_keep_their_questions_and_conversation(self) -> None:
        config = AppConfig()
        stages_by_id = {stage.id: stage for stage in config.stages}
        for stage_id, old_index in (("control", 14), ("operational_planning", 4)):
            with self.subTest(stage_id=stage_id):
                agent = object.__new__(CliAgent)
                agent.config = config
                agent.state = AgentState(
                    current_stage_id=stage_id,
                    current_stage_index=old_index,
                    stage_summaries={"sensors": "confirmed measurements"},
                    completed_stage_ids=["sensors"],
                    current_conversation=[
                        {"role": "user", "content": "Keep this answer."},
                    ],
                )

                agent._refresh_current_stage_texts()

                expected_stage = stages_by_id[stage_id]
                self.assertEqual(agent._stage_config().id, stage_id)
                self.assertEqual(
                    agent.state.current_stage_questions_text,
                    expected_stage.questions_file.read_text(encoding="utf-8"),
                )
                self.assertEqual(
                    agent.state.current_stage_requirements_text,
                    expected_stage.requirements_file.read_text(encoding="utf-8"),
                )
                self.assertEqual(agent.state.stage_summaries, {"sensors": "confirmed measurements"})
                self.assertEqual(agent.state.completed_stage_ids, ["sensors"])
                self.assertEqual(
                    agent.state.current_conversation,
                    [{"role": "user", "content": "Keep this answer."}],
                )

    def test_resumed_prompt_updates_suggestions_without_replacing_context(self) -> None:
        config = AppConfig()
        state = AgentState(current_stage_id="sensors", current_stage_index=3)
        prompt = build_system_prompt(config=config, state=state)
        lines = prompt.splitlines(keepends=True)
        control_line = next(line for line in lines if line.startswith("- control:"))
        lines.remove(control_line)
        lines.insert(next(i for i, line in enumerate(lines) if line.startswith("- actuators:")), control_line)
        old_prompt = "".join(lines)
        self.assertNotEqual(old_prompt, prompt)
        reasoning = "\n\n[Background Reasoning Ergebnis]\nKeep existing stage reasoning."
        state.current_conversation = [
            {"role": "system", "content": old_prompt + reasoning},
            {"role": "assistant", "content": "Was measured power available?"},
            {"role": "user", "content": "Yes, one measurement per second."},
        ]
        agent = object.__new__(CliAgent)
        agent.config = config
        agent.state = state

        agent._refresh_current_stage_texts()

        self.assertEqual(state.current_conversation[0]["content"], prompt + reasoning)
        self.assertEqual(
            state.current_conversation[1:],
            [
                {"role": "assistant", "content": "Was measured power available?"},
                {"role": "user", "content": "Yes, one measurement per second."},
            ],
        )


if __name__ == "__main__":
    unittest.main()
