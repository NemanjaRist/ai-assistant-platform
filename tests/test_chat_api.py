from unittest.mock import AsyncMock

import pytest
from fastapi.testclient import TestClient

from app.core.dependencies import get_chat_service
from app.main import app
from app.schemas.chat import ChatResponse
from app.services.chat_service import ChatService


@pytest.fixture
def mock_chat_service():
    service = AsyncMock(spec=ChatService)

    service.chat.return_value = ChatResponse(
        message="Mock AI response",
        model="test-model"
    )

    return service


@pytest.fixture
def client(mock_chat_service):
    app.dependency_overrides[get_chat_service] = (
        lambda: mock_chat_service
    )

    try:
        with TestClient(app) as test_client:
            yield test_client

    finally:
        app.dependency_overrides.pop(get_chat_service, None)


def test_chat_endpoint(client, mock_chat_service):
    response = client.post(
        "/api/chat",
        json={"message": "Hello AI"}
    )

    assert response.status_code == 200

    assert response.json() == {
        "message": "Mock AI response",
        "model": "test-model",
        "usage": None
    }

    mock_chat_service.chat.assert_awaited_once()

    request = mock_chat_service.chat.call_args.args[0]

    assert request.message == "Hello AI"


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"message": ""},
        {"message": 123},
        {"message": None},
        {"message": "a" * 4001},
    ]
)
def test_chat_validation(client, mock_chat_service, payload):
    response = client.post(
        "/api/chat",
        json=payload
    )

    assert response.status_code == 422

    mock_chat_service.chat.assert_not_awaited()
