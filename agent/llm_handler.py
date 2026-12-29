from __future__ import annotations

import hashlib
import json
import os
import re
import time
import uuid
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Any, Callable, Mapping, Sequence

from dotenv import load_dotenv
from openai import APIError, OpenAI, RateLimitError


GEMINI_OPENAI_BASE_URL = (
    "https://generativelanguage.googleapis.com/v1beta/openai/"
)


class LLMProvider(str, Enum):
    OPENAI = "openai"
    GEMINI = "gemini"


class LLMConfigurationError(RuntimeError):
    pass


class LLMProviderError(RuntimeError):
    def __init__(
        self,
        *,
        provider: LLMProvider,
        model: str,
        message: str,
    ) -> None:
        self.provider = provider
        self.model = model
        super().__init__(f"{provider.value}/{model}: {message}")


class LLMRateLimitError(LLMProviderError):
    pass


@dataclass(frozen=True)
class KnowledgeStoreRef:
    provider: LLMProvider
    store_id: str


def provider_for_model(model: str) -> LLMProvider:
    normalized = (model or "").strip().lower()
    if normalized.startswith(("gemini-", "models/gemini-")):
        return LLMProvider.GEMINI
    if normalized.startswith(("gpt-", "chatgpt-")) or re.match(
        r"^o\d", normalized
    ):
        return LLMProvider.OPENAI
    raise LLMConfigurationError(
        f"Kein LLM-Provider für Modell {model!r} registriert. "
        "Unterstützte Präfixe: gpt-/chatgpt-/o… (OpenAI), "
        "gemini- (Google Gemini)."
    )


def reasoning_effort_for(
    model: str,
    *,
    task_type: str = "normal",
) -> str | None:
    normalized = (model or "").strip().lower()
    supports_effort = (
        normalized.startswith(("gpt-5", "gemini-", "models/gemini-"))
        or re.match(r"^o\d", normalized) is not None
    )
    if not supports_effort:
        return None
    # The requirements check is the single decision point of the assessment; it
    # gets the highest effort. The stage summary is the only source the formal
    # artifact is later extracted from, so it must not run below the reasoning
    # tasks it transcribes.
    if task_type == "requirements_check":
        return "high"
    if task_type in {
        "background_reasoning",
        "prioritization",
        "summary",
    }:
        return "medium"
    return "low"


class LLMHandler:
    """Routes model calls and hosted knowledge search by model name."""

    def __init__(
        self,
        *,
        environment: Mapping[str, str] | None = None,
        openai_client_factory: Callable[..., Any] = OpenAI,
        gemini_native_client_factory: Callable[..., Any] | None = None,
    ) -> None:
        self._environment = dict(environment or os.environ)
        self._openai_client_factory = openai_client_factory
        self._gemini_native_client_factory = gemini_native_client_factory
        self._chat_clients: dict[LLMProvider, Any] = {}
        self._gemini_native_client: Any | None = None

    @classmethod
    def from_environment(
        cls,
        *,
        dotenv_path: str | Path = ".env",
        override: bool = True,
    ) -> "LLMHandler":
        load_dotenv(dotenv_path=dotenv_path, override=override)
        return cls()

    @staticmethod
    def provider_for_model(model: str) -> LLMProvider:
        return provider_for_model(model)

    def validate_models(self, models: Sequence[str]) -> None:
        for model in dict.fromkeys(models):
            provider = provider_for_model(model)
            self._api_key_for(provider)

    def _api_key_for(self, provider: LLMProvider) -> str:
        variable = (
            "GEMINI_API_KEY"
            if provider is LLMProvider.GEMINI
            else "OPENAI_API_KEY"
        )
        value = (self._environment.get(variable) or "").strip()
        if not value:
            raise LLMConfigurationError(
                f"{variable} fehlt für den konfigurierten "
                f"{provider.value}-Provider."
            )
        return value

    def _chat_client_for(self, provider: LLMProvider) -> Any:
        cached = self._chat_clients.get(provider)
        if cached is not None:
            return cached

        api_key = self._api_key_for(provider)
        if provider is LLMProvider.GEMINI:
            client = self._openai_client_factory(
                api_key=api_key,
                base_url=GEMINI_OPENAI_BASE_URL,
            )
        else:
            kwargs: dict[str, Any] = {"api_key": api_key}
            project = (self._environment.get("OPENAI_PROJECT") or "").strip()
            organization = (
                self._environment.get("OPENAI_ORG")
                or self._environment.get("OPENAI_ORGANIZATION")
                or ""
            ).strip()
            if project:
                kwargs["project"] = project
            if organization:
                kwargs["organization"] = organization
            client = self._openai_client_factory(**kwargs)

        self._chat_clients[provider] = client
        return client

    def _native_gemini_client(self) -> Any:
        if self._gemini_native_client is not None:
            return self._gemini_native_client

        api_key = self._api_key_for(LLMProvider.GEMINI)
        if self._gemini_native_client_factory is not None:
            client = self._gemini_native_client_factory(api_key=api_key)
        else:
            try:
                from google import genai
            except ImportError as exc:
                raise LLMConfigurationError(
                    "Für Gemini File Search fehlt das Paket google-genai. "
                    "Bitte `pip install -r requirements.txt` ausführen."
                ) from exc
            client = genai.Client(api_key=api_key)

        self._gemini_native_client = client
        return client

    def chat_completion(
        self,
        *,
        model: str,
        messages: list[dict[str, Any]],
        tools: list[dict[str, Any]] | None = None,
        response_format: dict[str, Any] | None = None,
        task_type: str = "normal",
        reasoning_effort: str | None = None,
        service_tier: str | None = None,
        **extra: Any,
    ) -> Any:
        provider = provider_for_model(model)
        client = self._chat_client_for(provider)
        kwargs: dict[str, Any] = {
            "model": model,
            "messages": messages,
            **extra,
        }
        if tools is not None:
            kwargs["tools"] = tools
        if response_format is not None:
            kwargs["response_format"] = response_format

        effort = reasoning_effort
        if effort is None:
            effort = reasoning_effort_for(model, task_type=task_type)
        if effort:
            kwargs["reasoning_effort"] = effort

        # Deliberate initial policy: priority/flex routing is configured only for
        # OpenAI. Gemini calls use the provider default until explicitly enabled.
        if provider is LLMProvider.OPENAI and service_tier:
            kwargs["service_tier"] = service_tier

        exact_request_log_dir = (
            self._environment.get("IEFA_EXACT_REQUEST_LOG_DIR") or ""
        ).strip()
        if exact_request_log_dir:
            log_dir = Path(exact_request_log_dir)
            log_dir.mkdir(parents=True, exist_ok=True)
            timestamp_ns = time.time_ns()
            request_path = log_dir / (
                f"{timestamp_ns}_{os.getpid()}_{uuid.uuid4().hex}_"
                f"{task_type}.json"
            )
            request_payload = {
                "provider": provider.value,
                "task_type": task_type,
                "request_kwargs": kwargs,
            }
            request_path.write_text(
                json.dumps(
                    request_payload,
                    ensure_ascii=False,
                    indent=2,
                )
                + "\n",
                encoding="utf-8",
            )

        try:
            return client.chat.completions.create(**kwargs)
        except RateLimitError as exc:
            raise LLMRateLimitError(
                provider=provider,
                model=model,
                message=str(exc),
            ) from exc
        except APIError as exc:
            raise LLMProviderError(
                provider=provider,
                model=model,
                message=str(exc),
            ) from exc

    @staticmethod
    def _source_sha256(path: Path) -> str:
        return hashlib.sha256(path.read_bytes()).hexdigest()

    @staticmethod
    def _knowledge_cache_path(
        *,
        cache_dir: Path,
        provider: LLMProvider,
    ) -> Path:
        return cache_dir / f"knowledge_store_{provider.value}.json"

    def ensure_knowledge_store(
        self,
        *,
        model: str,
        pdf_path: Path,
        cache_dir: Path,
    ) -> KnowledgeStoreRef | None:
        if not pdf_path.exists():
            return None

        provider = provider_for_model(model)
        cache_dir.mkdir(parents=True, exist_ok=True)
        cache_path = self._knowledge_cache_path(
            cache_dir=cache_dir,
            provider=provider,
        )
        source_sha256 = self._source_sha256(pdf_path)

        if cache_path.exists():
            try:
                cached = json.loads(cache_path.read_text(encoding="utf-8"))
                if (
                    cached.get("provider") == provider.value
                    and cached.get("source_sha256") == source_sha256
                    and cached.get("store_id")
                ):
                    return KnowledgeStoreRef(
                        provider=provider,
                        store_id=str(cached["store_id"]),
                    )
            except (OSError, ValueError, TypeError):
                pass

        try:
            if provider is LLMProvider.OPENAI:
                client = self._chat_client_for(provider)
                vector_store = client.vector_stores.create(
                    name=f"KnowledgeBase:{pdf_path.name}"
                )
                with pdf_path.open("rb") as handle:
                    client.vector_stores.file_batches.upload_and_poll(
                        vector_store_id=vector_store.id,
                        files=[handle],
                    )
                store_id = str(vector_store.id)
            else:
                client = self._native_gemini_client()
                file_search_store = client.file_search_stores.create(
                    config={
                        "display_name": f"KnowledgeBase:{pdf_path.name}",
                    }
                )
                store_id = str(file_search_store.name)
                operation = (
                    client.file_search_stores.upload_to_file_search_store(
                        file=str(pdf_path),
                        file_search_store_name=store_id,
                        config={"display_name": pdf_path.name},
                    )
                )
                deadline = time.monotonic() + 300
                while not operation.done:
                    if time.monotonic() >= deadline:
                        raise TimeoutError(
                            "Gemini File-Search-Upload dauerte länger als "
                            "300 Sekunden."
                        )
                    time.sleep(2)
                    operation = client.operations.get(operation)
        except LLMConfigurationError:
            raise
        except Exception as exc:
            raise LLMProviderError(
                provider=provider,
                model=model,
                message=f"Knowledge-Store konnte nicht initialisiert werden: {exc}",
            ) from exc

        cache_path.write_text(
            json.dumps(
                {
                    "provider": provider.value,
                    "store_id": store_id,
                    "source_path": pdf_path.resolve().as_posix(),
                    "source_sha256": source_sha256,
                },
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        return KnowledgeStoreRef(provider=provider, store_id=store_id)

    def search_knowledge(
        self,
        *,
        model: str,
        store: KnowledgeStoreRef,
        query: str,
        service_tier: str | None = None,
    ) -> str:
        provider = provider_for_model(model)
        if store.provider is not provider:
            raise LLMConfigurationError(
                "Knowledge Store und Suchmodell verwenden unterschiedliche "
                f"Provider ({store.provider.value} vs. {provider.value})."
            )

        prompt = (
            "Search the knowledge base and answer concisely with citations.\n"
            f"Query: {query}"
        )
        try:
            if provider is LLMProvider.OPENAI:
                kwargs: dict[str, Any] = {
                    "model": model,
                    "input": [{"role": "user", "content": prompt}],
                    "tools": [{"type": "file_search"}],
                    "tool_resources": {
                        "file_search": {
                            "vector_store_ids": [store.store_id]
                        }
                    },
                }
                if service_tier:
                    kwargs["service_tier"] = service_tier
                effort = reasoning_effort_for(
                    model,
                    task_type="knowledge_search",
                )
                if effort:
                    kwargs["reasoning"] = {"effort": effort}
                response = self._chat_client_for(
                    provider
                ).responses.create(**kwargs)
                return self._openai_response_text(response)

            try:
                from google.genai import types
            except ImportError as exc:
                raise LLMConfigurationError(
                    "Für Gemini File Search fehlt das Paket google-genai. "
                    "Bitte `pip install -r requirements.txt` ausführen."
                ) from exc
            response = self._native_gemini_client().models.generate_content(
                model=model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    tools=[
                        types.Tool(
                            file_search=types.FileSearch(
                                file_search_store_names=[store.store_id]
                            )
                        )
                    ]
                ),
            )
            return self._gemini_response_text(response)
        except LLMConfigurationError:
            raise
        except RateLimitError as exc:
            raise LLMRateLimitError(
                provider=provider,
                model=model,
                message=str(exc),
            ) from exc
        except Exception as exc:
            raise LLMProviderError(
                provider=provider,
                model=model,
                message=f"Knowledge Search fehlgeschlagen: {exc}",
            ) from exc

    @staticmethod
    def _openai_response_text(response: Any) -> str:
        direct = str(getattr(response, "output_text", "") or "").strip()
        if direct:
            return direct
        parts: list[str] = []
        for item in getattr(response, "output", []) or []:
            if getattr(item, "type", None) != "message":
                continue
            for content in getattr(item, "content", []) or []:
                if getattr(content, "type", None) == "output_text":
                    text = str(getattr(content, "text", "") or "").strip()
                    if text:
                        parts.append(text)
        return "\n\n".join(parts) or "(Keine Knowledge-Search-Antwort erhalten.)"

    @staticmethod
    def _gemini_response_text(response: Any) -> str:
        result = str(getattr(response, "text", "") or "").strip()
        sources: list[str] = []
        candidates = getattr(response, "candidates", []) or []
        if candidates:
            metadata = getattr(candidates[0], "grounding_metadata", None)
            for chunk in getattr(metadata, "grounding_chunks", []) or []:
                context = getattr(chunk, "retrieved_context", None)
                if context is None:
                    continue
                title = str(getattr(context, "title", "") or "").strip()
                page_number = getattr(context, "page_number", None)
                if title:
                    source = title
                    if page_number is not None:
                        source += f", S. {page_number}"
                    if source not in sources:
                        sources.append(source)

        if sources:
            result += "\n\nQuellen: " + "; ".join(sources)
        return result or "(Keine Knowledge-Search-Antwort erhalten.)"
