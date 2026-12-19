from abc import ABC, abstractmethod
from typing import TypeVar

from pydantic import BaseModel

from app.schemas.chat import ChatResponse

from collections.abc import Awaitable, Callable

from app.schemas.chat import AssistantResponse

T = TypeVar("T", bound=BaseModel)


class LLMResponseError(Exception):
    pass


class LLMProvider(ABC):

    @abstractmethod
    async def generate(self, message: str) -> ChatResponse:
        pass

    @abstractmethod
    async def generate_structured(
            self,
            prompt: str,
            response_model: type[T]
    ) -> T:
        pass

    @abstractmethod
    async def generate_with_tools(
            self,
            message: str,
            tools: list[dict],
            execute_tool: Callable[[str, str], Awaitable[str]]
    ) -> AssistantResponse:
        pass
