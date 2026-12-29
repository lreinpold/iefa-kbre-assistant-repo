from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from agent.state import AgentState
from agent.tools.persist_stage_summary import PersistStageSummaryTool


class _FakeLLM:
    def __init__(self, responses: list[str]):
        self.responses = list(responses)
        self.calls: list[dict] = []

    def chat_completion(self, **kwargs):
        self.calls.append(kwargs)
        content = self.responses.pop(0)
        return SimpleNamespace(
            choices=[
                SimpleNamespace(
                    message=SimpleNamespace(content=content),
                )
            ]
        )

class PersistStageSummaryCoverageTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.catalog_path = Path(self.temp_dir.name) / "catalog.json"
        self.catalog_path.write_text(
            json.dumps(
                {
                    "stages": [
                        {
                            "stage_id": "forecast",
                            "assessment_mode": "requirements",
                            "entries": [
                                {
                                    "id": "forecast.price",
                                    "kind": "requirement",
                                    "text": "Price forecast is available.",
                                },
                                {
                                    "id": "forecast.ambient",
                                    "kind": "requirement",
                                    "text": "Ambient conditions are forecast.",
                                },
                            ],
                        }
                    ]
                }
            ),
            encoding="utf-8",
        )
        self.state = AgentState(
            current_stage_id="forecast",
            current_stage_index=0,
            current_stage_questions_text="Welche Prognosen sind vorhanden?",
            current_conversation=[
                {"role": "user", "content": "Preis- und Temperaturkurven."}
            ],
        )

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def _tool(self, responses: list[str]) -> tuple[PersistStageSummaryTool, _FakeLLM]:
        llm = _FakeLLM(responses)
        tool = PersistStageSummaryTool(
            llm=llm,
            model="test-model",
            requirements_catalog_file=self.catalog_path,
        )
        return tool, llm

    def test_missing_id_triggers_targeted_complete_reprompt(self) -> None:
        tool, llm = self._tool(
            [
                "forecast.price — Status: erfüllt",
                (
                    "Vollständige Summary\n"
                    "forecast.price — Status: erfüllt\n"
                    "forecast.ambient — Status: teilweise erfüllt"
                ),
            ]
        )

        result = tool.execute(state=self.state, arguments={})

        self.assertIsNotNone(result.metadata)
        self.assertEqual(len(llm.calls), 2)
        reprompt = llm.calls[1]["messages"][1]["content"]
        self.assertIn("forecast.ambient", reprompt)
        self.assertIn("vollständige Ersatz-Summary", reprompt)

    def test_only_id_presence_is_checked(self) -> None:
        tool, llm = self._tool(
            [
                (
                    "forecast.price forecast.price\n"
                    "forecast.ambient\n"
                    "Statusformat absichtlich nicht validiert"
                )
            ]
        )

        result = tool.execute(state=self.state, arguments={})

        self.assertIsNotNone(result.metadata)
        self.assertEqual(len(llm.calls), 1)

    def test_summary_is_not_persisted_after_repeated_missing_id(self) -> None:
        tool, llm = self._tool(
            [
                "forecast.price",
                "forecast.price",
                "forecast.price",
            ]
        )

        result = tool.execute(state=self.state, arguments={})

        self.assertIsNone(result.metadata)
        self.assertEqual(len(llm.calls), 3)
        self.assertIn("forecast.ambient", result.content)


if __name__ == "__main__":
    unittest.main()
