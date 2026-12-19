from fastapi import APIRouter, Depends, HTTPException
from openai import APIError, APITimeoutError

from app.core.dependencies import get_chat_service
from app.providers.base import LLMResponseError
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import ChatService

router = APIRouter(
    prefix="/api/chat",
    tags=["Chat"]
)


@router.post("", response_model=ChatResponse)
async def chat(
        request: ChatRequest,
        chat_service: ChatService = Depends(get_chat_service)
) -> ChatResponse:
    try:
        return await chat_service.chat(request)

    except APITimeoutError as exc:
        raise HTTPException(
            status_code=504,
            detail="AI provider timeout"
        ) from exc

    except (APIError, LLMResponseError) as exc:
        raise HTTPException(
            status_code=502,
            detail="AI provider error"
        ) from exc
