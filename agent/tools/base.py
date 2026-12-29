from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any

from ..state import AgentState


@dataclass
class ToolResult:
    content: str
    metadata: dict[str, Any] | None = None


class BaseTool:
    name: str
    description: str
    parameters: dict[str, Any]

    def execute(self, *, state: AgentState, arguments: dict[str, Any]) -> ToolResult:
        raise NotImplementedError

    def openai_tool_schema(self) -> dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.parameters,
            },
        }

def safe_json_loads(raw: str) -> dict[str, Any]:
    try:
        parsed = json.loads(raw) if raw else {}
        if isinstance(parsed, dict):
            return parsed
        return {"_": parsed}
    except Exception:
        return {"_raw": raw}
