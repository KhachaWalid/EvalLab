from evaluation.dataset_loader import load_dataset
from models.mock import MockModelProvider
from experiments.runner import run_experiment


def main():

    dataset = load_dataset("datasets/knowledge.jsonl")

    provider = MockModelProvider()

    results = run_experiment(dataset, provider)

    print(f"\nExperiment completed!")
    print(f"Total test cases: {len(results)}\n")

    for result in results:

        print(f"ID: {result.test_case_id}")
        print(f"Question: {result.input}")
        print(f"Reference: {result.reference_answer}")
        print(f"Model answer: {result.model_response.content}")
        print(f"Latency: {result.model_response.latency_seconds:.6f}s")

        print("-" * 60)


if __name__ == "__main__":
    main()