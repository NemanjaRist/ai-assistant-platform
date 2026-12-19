from app.providers.base import LLMProvider
from app.schemas.chat import ChatRequest, ChatResponse


class ChatService:

    def __init__(self, provider: LLMProvider):
        self._provider = provider

    async def chat(self, request: ChatRequest) -> ChatResponse:
        return await self._provider.generate(request.message)