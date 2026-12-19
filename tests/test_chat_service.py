from unittest.mock import AsyncMock

import pytest

from app.providers.base import LLMProvider
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import ChatService


@pytest.mark.asyncio
async def test_chat_returns_provider_response():

    provider = AsyncMock(spec=LLMProvider)

    provider.generate.return_value = ChatResponse(
        message="AI response",
        model="test-model"
    )

    service = ChatService(provider)

    response = await service.chat(
        ChatRequest(message="Hello AI")
    )

    assert response.message == "AI response"
    assert response.model == "test-model"

    provider.generate.assert_awaited_once_with("Hello AI")