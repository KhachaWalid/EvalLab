from evaluation.schemas import TestCase
from models.base import ModelProvider

from experiments.schemas import ExperimentResult


def run_experiment(
    dataset: list[TestCase],
    provider: ModelProvider
) -> list[ExperimentResult]:

    results = []

    for test_case in dataset:

        response = provider.generate(test_case.input)

        result = ExperimentResult(
            test_case_id=test_case.id,
            category=test_case.category,
            input=test_case.input,
            reference_answer=test_case.reference_answer,
            model_response=response
        )

        results.append(result)

    return results