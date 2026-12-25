
from evaluation.dataset_loader import load_dataset

dataset = load_dataset("datasets/knowledge.jsonl")

print(f"Loaded {len(dataset)} test cases\n")

for test_case in dataset:
    print(f"ID: {test_case.id}")
    print(f"Category: {test_case.category}")
    print(f"Question: {test_case.input}")
    print("-" * 40)
