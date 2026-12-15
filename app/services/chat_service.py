import asyncio

from app.core.config import Settings
from app.schemas.chat import ChatRequest, ChatResponse


class ChatService:

    def __init__(self, settings: Settings):
        self._settings = settings

    async def chat(self, request: ChatRequest) -> ChatResponse:

        await asyncio.sleep(3)

        return ChatResponse(
            message=f"You said: {request.message}",
            model=self._settings.llm_model
        )