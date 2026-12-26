
from abc import ABC, abstractmethod

from models.schemas import ModelResponse


class ModelProvider(ABC):

    @abstractmethod
    def generate(self, prompt: str) -> ModelResponse:
        """
        Generate a response from a language model.
        """
        pass
