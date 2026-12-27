from evaluation.dataset_loader import load_dataset
from models.mock import MockModelProvider
from experiments.runner import run_experiment
from evaluation.evaluate import evaluate_exact_match


def main():

    dataset = load_dataset("datasets/knowledge.jsonl")

    provider = MockModelProvider()

    results = run_experiment(dataset, provider)

    evaluation = evaluate_exact_match(results)

    print("\nEXPERIMENT RESULTS")
    print(f"Total cases: {evaluation['total_cases']}")

    print("\nEVALUATION")
    print(f"Metric: {evaluation['metric']}")
    print(f"Accuracy: {evaluation['accuracy']:.2%}")

    for score in evaluation["scores"]:
        print(
            f"{score['test_case_id']}: {score['score']}"
        )


if __name__ == "__main__":
    main()