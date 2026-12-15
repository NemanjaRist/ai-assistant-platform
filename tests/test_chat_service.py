from unittest.mock import AsyncMock, patch

import pytest

from app.core.config import Settings
from app.schemas.chat import ChatRequest
from app.services.chat_service import ChatService


@pytest.mark.asyncio
async def test_chat_returns_expected_response():
    # Arrange
    settings = Settings(llm_model="test-model")
    service = ChatService(settings)

    request = ChatRequest(message="Hello AI")

    # Act
    with patch(
        "app.services.chat_service.asyncio.sleep",
        new_callable=AsyncMock
    ) as mock_sleep:
        response = await service.chat(request)

    # Assert
    assert response.message == "You said: Hello AI"
    assert response.model == "test-model"

    mock_sleep.assert_awaited_once_with(3)