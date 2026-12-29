from __future__ import annotations

import unittest
import tempfile
from pathlib import Path
from types import SimpleNamespace

from agent.core import CliAgent
from agent.llm_handler import (
    GEMINI_OPENAI_BASE_URL,
    KnowledgeStoreRef,
    LLMConfigurationError,
    LLMHandler,
    LLMProvider,
    provider_for_model,
    reasoning_effort_for,
)
from config import AppConfig


class _FakeCompletions:
    def __init__(self) -> None:
        self.calls: list[dict] = []

    def create(self, **kwargs):
        self.calls.append(kwargs)
        return SimpleNamespace(
            choices=[
                SimpleNamespace(
                    message=SimpleNamespace(content="ok"),
                )
            ]
        )


class _FakeOpenAIClient:
    def __init__(self, kwargs: dict) -> None:
        self.init_kwargs = kwargs
        self.chat = SimpleNamespace(completions=_FakeCompletions())


class _FakeOpenAIFactory:
    def __init__(self) -> None:
        self.clients: list[_FakeOpenAIClient] = []

    def __call__(self, **kwargs):
        client = _FakeOpenAIClient(kwargs)
        self.clients.append(client)
        return client


class _FakeGeminiFileSearchStores:
    def __init__(self) -> None:
        self.created: list[dict] = []
        self.uploaded: list[dict] = []

    def create(self, **kwargs):
        self.created.append(kwargs)
        return SimpleNamespace(name="fileSearchStores/test-store")

    def upload_to_file_search_store(self, **kwargs):
        self.uploaded.append(kwargs)
        return SimpleNamespace(done=True)


class _FakeGeminiNativeClient:
    def __init__(self) -> None:
        self.file_search_stores = _FakeGeminiFileSearchStores()
        self.operations = SimpleNamespace(get=lambda operation: operation)
        self.generate_calls: list[dict] = []
        self.models = SimpleNamespace(generate_content=self._generate_content)

    def _generate_content(self, **kwargs):
        self.generate_calls.append(kwargs)
        return SimpleNamespace(text="knowledge answer", candidates=[])


class LLMHandlerTests(unittest.TestCase):
    def _handler(self) -> tuple[LLMHandler, _FakeOpenAIFactory]:
        factory = _FakeOpenAIFactory()
        handler = LLMHandler(
            environment={
                "OPENAI_API_KEY": "openai-test-key",
                "OPENAI_PROJECT": "project-test",
                "GEMINI_API_KEY": "gemini-test-key",
            },
            openai_client_factory=factory,
        )
        return handler, factory

    def test_provider_is_inferred_from_plain_model_name(self) -> None:
        self.assertEqual(
            provider_for_model("gemini-3.5-flash"),
            LLMProvider.GEMINI,
        )
        self.assertEqual(provider_for_model("gpt-5.2"), LLMProvider.OPENAI)
        self.assertEqual(provider_for_model("o3"), LLMProvider.OPENAI)
        with self.assertRaises(LLMConfigurationError):
            provider_for_model("unknown-model")

    def test_gemini_uses_compatibility_endpoint_without_service_tier(self) -> None:
        handler, factory = self._handler()

        handler.chat_completion(
            model="gemini-3.5-flash",
            messages=[{"role": "user", "content": "hello"}],
            service_tier="priority",
        )

        client = factory.clients[0]
        self.assertEqual(client.init_kwargs["api_key"], "gemini-test-key")
        self.assertEqual(
            client.init_kwargs["base_url"],
            GEMINI_OPENAI_BASE_URL,
        )
        call = client.chat.completions.calls[0]
        self.assertNotIn("service_tier", call)
        self.assertEqual(call["reasoning_effort"], "low")

    def test_openai_receives_service_tier_and_openai_metadata(self) -> None:
        handler, factory = self._handler()

        handler.chat_completion(
            model="gpt-5.2",
            messages=[{"role": "user", "content": "hello"}],
            service_tier="priority",
            task_type="requirements_check",
        )

        client = factory.clients[0]
        self.assertEqual(client.init_kwargs["api_key"], "openai-test-key")
        self.assertEqual(client.init_kwargs["project"], "project-test")
        self.assertNotIn("base_url", client.init_kwargs)
        call = client.chat.completions.calls[0]
        self.assertEqual(call["service_tier"], "priority")
        self.assertEqual(call["reasoning_effort"], "high")

    def test_only_the_selected_provider_key_is_required(self) -> None:
        handler = LLMHandler(environment={"GEMINI_API_KEY": "gemini-key"})
        handler.validate_models(["gemini-3.5-flash"])
        with self.assertRaisesRegex(
            LLMConfigurationError,
            "OPENAI_API_KEY",
        ):
            handler.validate_models(["gpt-5.2"])

    def test_provider_mismatch_for_knowledge_store_is_rejected(self) -> None:
        handler, _ = self._handler()
        with self.assertRaises(LLMConfigurationError):
            handler.search_knowledge(
                model="gemini-3.5-flash",
                store=KnowledgeStoreRef(
                    provider=LLMProvider.OPENAI,
                    store_id="vs_test",
                ),
                query="test",
            )

    def test_gemini_knowledge_store_and_search_use_native_file_search(self) -> None:
        native = _FakeGeminiNativeClient()
        handler = LLMHandler(
            environment={"GEMINI_API_KEY": "gemini-key"},
            gemini_native_client_factory=lambda **_: native,
        )
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            pdf_path = root / "knowledge.pdf"
            pdf_path.write_bytes(b"%PDF-test")

            store = handler.ensure_knowledge_store(
                model="gemini-3.5-flash",
                pdf_path=pdf_path,
                cache_dir=root,
            )
            result = handler.search_knowledge(
                model="gemini-3.5-flash",
                store=store,
                query="test",
                service_tier="priority",
            )

            self.assertEqual(store.provider, LLMProvider.GEMINI)
            self.assertEqual(store.store_id, "fileSearchStores/test-store")
            self.assertEqual(result, "knowledge answer")
            self.assertEqual(len(native.file_search_stores.created), 1)
            self.assertEqual(len(native.file_search_stores.uploaded), 1)
            self.assertEqual(len(native.generate_calls), 1)
            self.assertTrue(
                (root / "knowledge_store_gemini.json").exists()
            )

    def test_reasoning_policy_covers_gpt_and_gemini(self) -> None:
        self.assertEqual(
            reasoning_effort_for(
                "gemini-3.5-flash",
                task_type="background_reasoning",
            ),
            "medium",
        )
        self.assertEqual(
            reasoning_effort_for(
                "gemini-3.5-flash",
                task_type="requirements_check",
            ),
            "high",
        )
        self.assertEqual(
            reasoning_effort_for("gemini-3.5-flash", task_type="summary"),
            "medium",
        )
        self.assertEqual(
            reasoning_effort_for("gpt-5.2", task_type="normal"),
            "low",
        )
        self.assertIsNone(reasoning_effort_for("gpt-4o"))

    def test_default_agent_configuration_uses_gemini(self) -> None:
        config = AppConfig()
        self.assertEqual(
            {
                config.model,
                config.reasoning_model,
                config.background_reasoning_model,
                config.summary_model,
                config.knowledge_model,
            },
            {"gemini-3.8-flash"},
        )

    def test_tool_call_serialization_preserves_provider_metadata(self) -> None:
        message = SimpleNamespace(
            model_dump=lambda **_: {
                "content": "",
                "tool_calls": [
                    {
                        "id": "call_1",
                        "type": "function",
                        "function": {
                            "name": "test",
                            "arguments": "{}",
                        },
                        "extra_content": {
                            "google": {"thought_signature": "signature"}
                        },
                    }
                ],
            }
        )

        serialized = CliAgent._assistant_tool_call_message(message)

        self.assertEqual(serialized["role"], "assistant")
        self.assertEqual(
            serialized["tool_calls"][0]["extra_content"]["google"][
                "thought_signature"
            ],
            "signature",
        )


if __name__ == "__main__":
    unittest.main()
