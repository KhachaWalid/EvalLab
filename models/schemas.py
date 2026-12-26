
from pydantic import BaseModel, Field


class ModelResponse(BaseModel):
    content: str
    model: str
    provider: str

    latency_seconds: float = Field(ge=0)

    input_tokens: int | None = Field(default=None, ge=0)
    output_tokens: int | None = Field(default=None, ge=0)
