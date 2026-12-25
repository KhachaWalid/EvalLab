
from typing import Literal

from pydantic import BaseModel, Field, field_validator


class TestCase(BaseModel):
    id: str = Field(min_length=1, max_length=100)
    category: str = Field(min_length=1, max_length=100)
    input: str = Field(min_length=1)
    reference_answer: str = Field(min_length=1)

    evaluation_type: Literal[
        "exact_match",
        "semantic",
        "llm_judge"
    ]

    difficulty: Literal["easy", "medium", "hard"]

    @field_validator(
        "id",
        "category",
        "input",
        "reference_answer"
    )
    @classmethod
    def validate_non_empty(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Field cannot be empty or whitespace")

        return value
