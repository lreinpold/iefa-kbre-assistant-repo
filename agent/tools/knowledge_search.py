from __future__ import annotations

from typing import Any

from ..llm_handler import KnowledgeStoreRef, LLMHandler
from ..state import AgentState
from .base import BaseTool, ToolResult


class KnowledgeSearchTool(BaseTool):
    name = "knowledge_search"
    description = (
        "Searches the uploaded PDF knowledge base for relevant information and returns concise excerpts. "
        "Use this when you need factual background from the knowledge base."
    )
    parameters: dict[str, Any] = {
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "Search query to run against the knowledge base."}
        },
        "required": ["query"],
        "additionalProperties": False,
    }

    def __init__(self, *, llm: LLMHandler, model: str, knowledge_store: KnowledgeStoreRef | None, service_tier: str = "default"):
        self._llm = llm
        self._model = model
        self._knowledge_store = knowledge_store
        self._service_tier = service_tier

    def execute(self, *, state: AgentState, arguments: dict[str, Any]) -> ToolResult:
        query = (arguments or {}).get("query")
        if not query:
            return ToolResult(content="Fehler: query fehlt.")
        if not self._knowledge_store:
            return ToolResult(content="Knowledge Search ist nicht initialisiert (kein Knowledge Store).")

        content = self._llm.search_knowledge(
            model=self._model,
            store=self._knowledge_store,
            query=str(query),
            service_tier=self._service_tier,
        )
        return ToolResult(content=content)

