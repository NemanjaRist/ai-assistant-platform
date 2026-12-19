from collections.abc import AsyncIterator

from fastapi import Depends
from openai import AsyncOpenAI

from app.core.config import Settings, get_settings
from app.providers.base import LLMProvider
from app.providers.mock_provider import MockProvider
from app.providers.ollama_provider import OllamaProvider
from app.services.chat_service import ChatService
from app.services.document_service import DocumentService
from app.services.assistant_service import AssistantService


async def get_llm_provider(
        settings: Settings = Depends(get_settings)
) -> AsyncIterator[LLMProvider]:
    if settings.llm_provider == "mock":
        yield MockProvider(settings)
        return

    if settings.llm_provider == "ollama":
        async with AsyncOpenAI(
                base_url=settings.llm_base_url,
                api_key="ollama",
                timeout=settings.llm_timeout,
                max_retries=0
        ) as client:
            yield OllamaProvider(settings, client)

        return

    raise ValueError("Unsupported LLM provider")


def get_chat_service(
        provider: LLMProvider = Depends(get_llm_provider)
) -> ChatService:
    return ChatService(provider)


def get_document_service(
        provider: LLMProvider = Depends(get_llm_provider)
) -> DocumentService:
    return DocumentService(provider)


def get_assistant_service(
        provider: LLMProvider = Depends(get_llm_provider),
        document_service: DocumentService = Depends(get_document_service)
) -> AssistantService:
    return AssistantService(provider, document_service)
