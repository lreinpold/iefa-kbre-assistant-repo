from __future__ import annotations

import errno
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from agent.state import AgentState, build_stage_regression_state, load_state, save_state


class SaveStateTests(unittest.TestCase):
    def _state(self, content: str) -> AgentState:
        state = AgentState(current_stage_id="sensors", current_stage_index=3)
        state.current_conversation = [{"role": "assistant", "content": content}]
        return state

    def test_save_state_round_trips_unicode_and_leaves_no_temp_file(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            logs_dir = Path(temp_dir)

            path = save_state(
                logs_dir=logs_dir,
                session_id="cold_storage",
                state=self._state("Kühlraum −24 °C"),
            )

            loaded = load_state(logs_dir=logs_dir, session_id="cold_storage")
            self.assertEqual(
                loaded.current_conversation,
                [{"role": "assistant", "content": "Kühlraum −24 °C"}],
            )
            self.assertEqual(
                list(logs_dir.glob(f".{path.name}.*.tmp")),
                [],
            )

    def test_stage_regression_state_keeps_only_prefix_and_resets_runtime_data(self) -> None:
        stage_ids = (
            "subsystems",
            "benefit_strategy",
            "constraints",
            "sensors",
            "operational_planning",
            "planning_model",
            "execution",
        )
        source = AgentState(current_stage_id="execution", current_stage_index=6)
        source.completed_stage_ids = list(stage_ids)
        source.stage_summaries = {stage_id: f"summary-{stage_id}" for stage_id in stage_ids}
        source.stage_summaries["prioritization"] = "old priorities"
        source.current_conversation = [{"role": "assistant", "content": "old conversation"}]
        source.pending_background_reasoning = "old reasoning"
        source.prioritization_started = True
        source.last_prioritization_proposal = "old proposal"

        forked = build_stage_regression_state(
            source_state=source,
            stage_ids=stage_ids,
            source_session_id="source",
            from_stage_id="operational_planning",
            stop_after_stage_id="planning_model",
        )

        expected_prefix = list(stage_ids[:4])
        self.assertEqual(forked.completed_stage_ids, expected_prefix)
        self.assertEqual(list(forked.stage_summaries), expected_prefix)
        self.assertEqual(forked.current_stage_id, "operational_planning")
        self.assertEqual(forked.current_stage_index, 4)
        self.assertEqual(forked.current_conversation, [])
        self.assertIsNone(forked.pending_background_reasoning)
        self.assertFalse(forked.prioritization_started)
        self.assertIsNone(forked.last_prioritization_proposal)
        self.assertEqual(forked.regression_source_session_id, "source")
        self.assertEqual(forked.regression_stop_after_stage_id, "planning_model")
        self.assertFalse(forked.regression_range_complete)
        self.assertIn("prioritization", source.stage_summaries)
        self.assertIn("execution", source.stage_summaries)

    def test_stage_regression_rejects_incomplete_source_checkpoint(self) -> None:
        source = AgentState(current_stage_id="sensors", current_stage_index=1)
        source.completed_stage_ids = ["subsystems"]
        source.stage_summaries = {"subsystems": "summary"}

        with self.assertRaisesRegex(ValueError, "not a complete checkpoint"):
            build_stage_regression_state(
                source_state=source,
                stage_ids=("subsystems", "sensors", "operational_planning"),
                source_session_id="source",
                from_stage_id="operational_planning",
                stop_after_stage_id="operational_planning",
            )

    def test_stage_regression_rejects_reverse_range(self) -> None:
        source = AgentState(current_stage_id="planning_model", current_stage_index=2)
        with self.assertRaisesRegex(ValueError, "must be the start stage or a later stage"):
            build_stage_regression_state(
                source_state=source,
                stage_ids=("sensors", "operational_planning", "planning_model"),
                source_session_id="source",
                from_stage_id="planning_model",
                stop_after_stage_id="operational_planning",
            )

    def test_save_state_retries_transient_replace_failure(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            logs_dir = Path(temp_dir)
            real_replace = os.replace
            calls = 0

            def flaky_replace(source: Path, destination: Path) -> None:
                nonlocal calls
                calls += 1
                if calls == 1:
                    raise OSError(errno.EINVAL, "transient Windows error")
                real_replace(source, destination)

            with (
                mock.patch("agent.state.os.replace", side_effect=flaky_replace),
                mock.patch("agent.state.time.sleep"),
            ):
                save_state(
                    logs_dir=logs_dir,
                    session_id="retry",
                    state=self._state("recovered"),
                )

            self.assertEqual(calls, 2)
            loaded = load_state(logs_dir=logs_dir, session_id="retry")
            self.assertEqual(loaded.current_conversation[0]["content"], "recovered")
            self.assertEqual(list(logs_dir.glob(".state_retry.json.*.tmp")), [])

    def test_failed_replace_preserves_previous_state_and_cleans_temp_files(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            logs_dir = Path(temp_dir)
            save_state(
                logs_dir=logs_dir,
                session_id="preserve",
                state=self._state("original"),
            )

            with (
                mock.patch(
                    "agent.state.os.replace",
                    side_effect=PermissionError(errno.EACCES, "locked"),
                ),
                mock.patch("agent.state.time.sleep"),
            ):
                with self.assertRaises(PermissionError):
                    save_state(
                        logs_dir=logs_dir,
                        session_id="preserve",
                        state=self._state("replacement"),
                    )

            loaded = load_state(logs_dir=logs_dir, session_id="preserve")
            self.assertEqual(loaded.current_conversation[0]["content"], "original")
            self.assertEqual(
                list(logs_dir.glob(".state_preserve.json.*.tmp")),
                [],
            )


if __name__ == "__main__":
    unittest.main()
