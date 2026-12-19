from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock

import pytest

from app.core.config import Settings
from app.providers.base import LLMResponseError
from app.providers.ollama_provider import OllamaProvider
from app.schemas.document import DocumentAnalysis


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "content",
    [
        "This is not JSON",
        '{"title": "Test"}',
        """
        {
            "title": "Test",
            "document_type": "invalid_category",
            "summary": "Test summary",
            "keywords": []
        }
        """
    ]
)
async def test_invalid_structured_output(content):

    client = Mock()

    client.chat.completions.create = AsyncMock(
        return_value=SimpleNamespace(
            choices=[
                SimpleNamespace(
                    finish_reason="stop",
                    message=SimpleNamespace(content=content)
                )
            ]
        )
    )

    settings = Settings(
        llm_model="test-model"
    )

    provider = OllamaProvider(settings, client)

    with pytest.raises(
        LLMResponseError,
        match="Invalid structured output"
    ):

        await provider.generate_structured(
            "Analyze document",
            DocumentAnalysis
        )