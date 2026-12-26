from evaluation.schemas import TestCase
from models.mock import MockModelProvider
from experiments.runner import run_experiment
from experiments.schemas import ExperimentResult


def test_run_experiment():

    dataset = [
        TestCase(
            id="knowledge_001",
            category="networking",
            input="What is TCP?",
            reference_answer="TCP is connection-oriented.",
            evaluation_type="semantic",
            difficulty="easy"
        ),
        TestCase(
            id="knowledge_002",
            category="databases",
            input="What is SQL?",
            reference_answer="SQL is a database language.",
            evaluation_type="semantic",
            difficulty="easy"
        )
    ]

    provider = MockModelProvider()

    results = run_experiment(dataset, provider)

    assert len(results) == 2

    assert isinstance(results[0], ExperimentResult)

    assert results[0].test_case_id == "knowledge_001"
    assert results[0].category == "networking"

    assert "What is TCP?" in results[0].model_response.content

    assert results[1].test_case_id == "knowledge_002"


def test_empty_dataset():

    provider = MockModelProvider()

    results = run_experiment([], provider)

    assert results == []