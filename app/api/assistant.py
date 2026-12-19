from fastapi import APIRouter, Depends, HTTPException
from openai import APIError, APITimeoutError

from app.core.dependencies import get_assistant_service
from app.providers.base import LLMResponseError
from app.schemas.chat import ChatRequest, AssistantResponse
from app.services.assistant_service import AssistantService


router = APIRouter(
    prefix="/api/assistant",
    tags=["Assistant"]
)


@router.post("", response_model=AssistantResponse)
async def chat(
    request: ChatRequest,
    service: AssistantService = Depends(get_assistant_service)
) -> AssistantResponse:

    try:
        return await service.chat(request)

    except APITimeoutError as exc:
        raise HTTPException(
            status_code=504,
            detail="AI provider timeout"
        ) from exc

    except (APIError, LLMResponseError) as exc:
        raise HTTPException(
            status_code=502,
            detail="AI assistant error"
        ) from exc