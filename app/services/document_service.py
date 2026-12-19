from app.providers.base import LLMProvider
from app.schemas.document import (
    DocumentAnalysis,
    DocumentAnalysisRequest
)


class DocumentService:

    def __init__(self, provider: LLMProvider):
        self._provider = provider

    async def analyze(
        self,
        request: DocumentAnalysisRequest
    ) -> DocumentAnalysis:

        prompt = f"""
        Analyze the following document.

        Requirements:
        - Extract its title, or null if unavailable.
        - Classify its document type.
        - Provide a concise summary.
        - Extract relevant keywords.

        Document:
        {request.content}
        """

        return await self._provider.generate_structured(
            prompt,
            DocumentAnalysis
        )