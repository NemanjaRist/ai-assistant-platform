from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)


class TokenUsage(BaseModel):
    input_tokens: int
    output_tokens: int
    total_tokens: int


class ChatResponse(BaseModel):
    message: str
    model: str
    usage: TokenUsage | None = None

class AssistantResponse(ChatResponse):
    tools_used: list[str] = Field(default_factory=list)