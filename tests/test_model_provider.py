
import pytest

from models.base import ModelProvider
from models.mock import MockModelProvider
from models.schemas import ModelResponse


def test_mock_provider_generation():

    provider = MockModelProvider("test-model")

    response = provider.generate("What is TCP?")

    assert isinstance(response, ModelResponse)
    assert response.model == "test-model"
    assert response.provider == "mock"
    assert "What is TCP?" in response.content
    assert response.latency_seconds >= 0


def test_provider_implements_interface():

    provider = MockModelProvider()

    assert isinstance(provider, ModelProvider)


def test_abstract_class_cannot_be_instantiated():

    with pytest.raises(TypeError):
        ModelProvider()
