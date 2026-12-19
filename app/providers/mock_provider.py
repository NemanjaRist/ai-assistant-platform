from app.core.config import Settings
from app.providers.base import LLMProvider
from app.schemas.chat import ChatResponse
from app.providers.base import T, LLMResponseError

from collections.abc import Awaitable, Callable

from app.schemas.chat import AssistantResponse


class MockProvider(LLMProvider):

    def __init__(self, settings: Settings):
        self._settings = settings

    async def generate(self, message: str) -> ChatResponse:
        return ChatResponse(
            message=f"You said: {message}",
            model=self._settings.llm_model
        )

    async def generate_structured(
            self,
            prompt: str,
            response_model: type[T]
    ) -> T:
        raise LLMResponseError(
            "Structured generation is unavailable in mock mode"
        )

    async def generate_with_tools(
            self,
            message: str,
            tools: list[dict],
            execute_tool: Callable[[str, str], Awaitable[str]]
    ) -> AssistantResponse:
        raise LLMResponseError(
            "Tool calling is unavailable in mock mode"
        )