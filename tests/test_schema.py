
import pytest
from pydantic import ValidationError

from evaluation.schemas import TestCase


def test_valid_test_case():
    test_case = TestCase(
        id="knowledge_001",
        category="networking",
        input="What is TCP?",
        reference_answer="TCP is a connection-oriented protocol.",
        evaluation_type="semantic",
        difficulty="easy"
    )

    assert test_case.id == "knowledge_001"


def test_invalid_difficulty():
    with pytest.raises(ValidationError):
        TestCase(
            id="knowledge_002",
            category="networking",
            input="What is UDP?",
            reference_answer="UDP is connectionless.",
            evaluation_type="semantic",
            difficulty="extreme"
        )


def test_invalid_evaluation_type():
    with pytest.raises(ValidationError):
        TestCase(
            id="knowledge_003",
            category="networking",
            input="What is TCP?",
            reference_answer="TCP is connection-oriented.",
            evaluation_type="sematic",
            difficulty="easy"
        )


def test_whitespace_input():
    with pytest.raises(ValidationError):
        TestCase(
            id="knowledge_004",
            category="networking",
            input="   ",
            reference_answer="TCP is connection-oriented.",
            evaluation_type="semantic",
            difficulty="easy"
        )
