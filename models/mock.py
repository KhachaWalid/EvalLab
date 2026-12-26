
import time

from models.base import ModelProvider
from models.schemas import ModelResponse


class MockModelProvider(ModelProvider):

    def __init__(self, model_name: str = "mock-model"):
        self.model_name = model_name

    def generate(self, prompt: str) -> ModelResponse:

        start_time = time.perf_counter()

        # Simulated model response
        answer = f"This is a simulated response to: {prompt}"

        latency = time.perf_counter() - start_time

        return ModelResponse(
            content=answer,
            model=self.model_name,
            provider="mock",
            latency_seconds=latency,
            input_tokens=None,
            output_tokens=None
        )
