from fastapi import APIRouter, Depends, HTTPException
from openai import APIError, APITimeoutError

from app.core.dependencies import get_document_service
from app.providers.base import LLMResponseError
from app.schemas.document import (
    DocumentAnalysis,
    DocumentAnalysisRequest
)
from app.services.document_service import DocumentService


router = APIRouter(
    prefix="/api/documents",
    tags=["Documents"]
)


@router.post("/analyze", response_model=DocumentAnalysis)
async def analyze_document(
    request: DocumentAnalysisRequest,
    service: DocumentService = Depends(get_document_service)
) -> DocumentAnalysis:

    try:
        return await service.analyze(request)

    except APITimeoutError as exc:
        raise HTTPException(
            status_code=504,
            detail="AI provider timeout"
        ) from exc

    except (APIError, LLMResponseError) as exc:
        raise HTTPException(
            status_code=502,
            detail="Document analysis failed"
        ) from exc