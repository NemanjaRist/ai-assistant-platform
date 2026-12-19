import json
from unittest.mock import AsyncMock

import pytest

from app.providers.base import LLMProvider, LLMResponseError
from app.schemas.document import DocumentAnalysis
from app.services.assistant_service import AssistantService
from app.services.document_service import DocumentService


@pytest.fixture
def provider():
    return AsyncMock(spec=LLMProvider)


@pytest.fixture
def document_service():
    return AsyncMock(spec=DocumentService)


@pytest.fixture
def assistant_service(provider, document_service):
    return AssistantService(
        provider,
        document_service
    )


@pytest.mark.asyncio
async def test_execute_document_analysis(
    assistant_service,
    document_service
):
    document_service.analyze.return_value = DocumentAnalysis(
        title="PostgreSQL Documentation",
        document_type="technical",
        summary="PostgreSQL is a relational database.",
        keywords=["PostgreSQL", "SQL"]
    )

    result = await assistant_service.execute_tool(
        name="analyze_document",
        arguments=json.dumps({
            "content": "PostgreSQL is a relational database."
        })
    )

    data = json.loads(result)

    assert data["document_type"] == "technical"
    assert "PostgreSQL" in data["keywords"]

    document_service.analyze.assert_awaited_once()

    request = document_service.analyze.call_args.args[0]

    assert request.content == (
        "PostgreSQL is a relational database."
    )


@pytest.mark.asyncio
async def test_reject_unknown_tool(
    assistant_service,
    document_service
):
    with pytest.raises(LLMResponseError, match="Unknown tool"):

        await assistant_service.execute_tool(
            name="delete_document",
            arguments="{}"
        )

    document_service.analyze.assert_not_awaited()


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "arguments",
    [
        "{}",
        '{"content": ""}',
        '{"content": 123}',
        "invalid json"
    ]
)
async def test_reject_invalid_arguments(
    assistant_service,
    document_service,
    arguments
):
    with pytest.raises(
        LLMResponseError,
        match="Invalid tool arguments"
    ):

        await assistant_service.execute_tool(
            name="analyze_document",
            arguments=arguments
        )

    document_service.analyze.assert_not_awaited()