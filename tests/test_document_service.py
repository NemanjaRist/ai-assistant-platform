from unittest.mock import AsyncMock

import pytest

from app.providers.base import LLMProvider
from app.schemas.document import (
    DocumentAnalysis,
    DocumentAnalysisRequest
)
from app.services.document_service import DocumentService


@pytest.mark.asyncio
async def test_analyze_document():

    provider = AsyncMock(spec=LLMProvider)

    provider.generate_structured.return_value = DocumentAnalysis(
        title="Spring Boot Documentation",
        document_type="technical",
        summary="Spring Boot simplifies application development.",
        keywords=["Java", "Spring Boot"]
    )

    service = DocumentService(provider)

    request = DocumentAnalysisRequest(
        content="Spring Boot simplifies application development."
    )

    result = await service.analyze(request)

    assert result.document_type == "technical"
    assert result.title == "Spring Boot Documentation"
    assert "Java" in result.keywords

    provider.generate_structured.assert_awaited_once()

    prompt, response_model = (
        provider.generate_structured.call_args.args
    )

    assert request.content in prompt
    assert response_model is DocumentAnalysis