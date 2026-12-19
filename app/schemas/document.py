from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class DocumentAnalysisRequest(BaseModel):
    content: str = Field(min_length=1, max_length=4000)


class DocumentAnalysis(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str | None

    document_type: Literal[
        "technical",
        "financial",
        "legal",
        "educational",
        "other"
    ]

    summary: str
    keywords: list[str]