from fastapi import Depends

from app.core.config import Settings, get_settings
from app.services.chat_service import ChatService
from app.services.external_api_service import ExternalApiService


def get_chat_service(
    settings: Settings = Depends(get_settings)
) -> ChatService:

    return ChatService(settings)

def get_external_api_service() -> ExternalApiService:

    return ExternalApiService()