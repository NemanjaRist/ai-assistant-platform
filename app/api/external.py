import httpx

from fastapi import APIRouter, Depends, HTTPException

from app.core.dependencies import get_external_api_service
from app.schemas.external import PostResponse
from app.services.external_api_service import ExternalApiService


router = APIRouter(
    prefix="/api/external",
    tags=["External API"]
)


@router.get("/posts/{post_id}", response_model=PostResponse)
async def get_post(
    post_id: int,
    service: ExternalApiService = Depends(get_external_api_service)
) -> PostResponse:

    try:
        data = await service.get_post(post_id)

    except httpx.TimeoutException as exc:
        raise HTTPException(
            status_code=504,
            detail="External API timeout"
        ) from exc

    except httpx.HTTPStatusError as exc:
        if exc.response.status_code == 404:
            raise HTTPException(
                status_code=404,
                detail="Post not found"
            ) from exc

        raise HTTPException(
            status_code=502,
            detail="External API error"
        ) from exc

    except httpx.RequestError as exc:
        raise HTTPException(
            status_code=502,
            detail="External API unavailable"
        ) from exc

    return PostResponse.model_validate(data)