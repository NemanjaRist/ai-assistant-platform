from fastapi import FastAPI

from app.api.chat import router as chat_router
from app.core.config import get_settings
from app.api.documents import router as documents_router
from app.api.assistant import router as assistant_router

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    description="Backend platform for AI-powered applications",
    version=settings.app_version
)

app.include_router(chat_router)
app.include_router(documents_router)
app.include_router(assistant_router)


@app.get("/health")
def health_check():
    return {"status": "UP"}
