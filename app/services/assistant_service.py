from pydantic import ValidationError

from app.providers.base import LLMProvider, LLMResponseError
from app.schemas.chat import ChatRequest, AssistantResponse
from app.schemas.document import DocumentAnalysisRequest
from app.services.document_service import DocumentService
from app.tools.document_tools import ANALYZE_DOCUMENT_TOOL


class AssistantService:

    def __init__(
        self,
        provider: LLMProvider,
        document_service: DocumentService
    ):
        self._provider = provider
        self._document_service = document_service

    async def chat(
        self,
        request: ChatRequest
    ) -> AssistantResponse:

        return await self._provider.generate_with_tools(
            message=request.message,
            tools=[ANALYZE_DOCUMENT_TOOL],
            execute_tool=self.execute_tool
        )

    async def execute_tool(
        self,
        name: str,
        arguments: str
    ) -> str:

        if name != "analyze_document":
            raise LLMResponseError(
                f"Unknown tool: {name}"
            )

        try:
            request = DocumentAnalysisRequest.model_validate_json(arguments)

        except ValidationError as exc:
            raise LLMResponseError(
                "Invalid tool arguments"
            ) from exc

        result = await self._document_service.analyze(request)

        return result.model_dump_json()