from pydantic import BaseModel

from models.schemas import ModelResponse


class ExperimentResult(BaseModel):
    test_case_id: str
    category: str
    input: str
    reference_answer: str
    model_response: ModelResponse