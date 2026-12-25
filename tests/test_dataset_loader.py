
import json
import pytest

from evaluation.dataset_loader import (
    load_dataset,
    DatasetLoadError
)


def test_load_valid_dataset(tmp_path):
    dataset = [
        {
            "id": "knowledge_001",
            "category": "networking",
            "input": "What is TCP?",
            "reference_answer": "TCP is connection-oriented.",
            "evaluation_type": "semantic",
            "difficulty": "easy"
        },
        {
            "id": "knowledge_002",
            "category": "databases",
            "input": "What is SQL?",
            "reference_answer": "SQL is a database language.",
            "evaluation_type": "semantic",
            "difficulty": "easy"
        }
    ]

    file_path = tmp_path / "knowledge.jsonl"

    with file_path.open("w", encoding="utf-8") as file:
        for record in dataset:
            file.write(json.dumps(record) + "\n")

    result = load_dataset(file_path)

    assert len(result) == 2
    assert result[0].id == "knowledge_001"
    assert result[1].id == "knowledge_002"


def test_duplicate_ids(tmp_path):
    record = {
        "id": "knowledge_001",
        "category": "networking",
        "input": "What is TCP?",
        "reference_answer": "TCP is connection-oriented.",
        "evaluation_type": "semantic",
        "difficulty": "easy"
    }

    file_path = tmp_path / "duplicates.jsonl"

    with file_path.open("w", encoding="utf-8") as file:
        file.write(json.dumps(record) + "\n")
        file.write(json.dumps(record) + "\n")

    with pytest.raises(DatasetLoadError, match="Duplicate"):
        load_dataset(file_path)


def test_invalid_json(tmp_path):
    file_path = tmp_path / "invalid.jsonl"

    file_path.write_text(
        '{"id": "knowledge_001", invalid json}',
        encoding="utf-8"
    )

    with pytest.raises(DatasetLoadError, match="Invalid JSON"):
        load_dataset(file_path)


def test_empty_dataset(tmp_path):
    file_path = tmp_path / "empty.jsonl"
    file_path.write_text("", encoding="utf-8")

    result = load_dataset(file_path)

    assert result == []
