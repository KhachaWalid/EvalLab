import pytest

from evaluation.metrics.exact_match import (
    exact_match,
    exact_match_accuracy
)


def test_exact_match_success():
    assert exact_match("TCP is reliable.", "TCP is reliable.") == 1.0


def test_exact_match_failure():
    assert exact_match("TCP is reliable.", "UDP is connectionless.") == 0.0


def test_exact_match_ignores_case():
    assert exact_match("TCP IS RELIABLE.", "tcp is reliable.") == 1.0


def test_exact_match_ignores_outer_whitespace():
    assert exact_match(" TCP is reliable. ", "TCP is reliable.") == 1.0


def test_accuracy():
    predictions = ["A", "B", "C", "D"]
    references = ["A", "X", "C", "Y"]

    assert exact_match_accuracy(predictions, references) == 0.5


def test_different_list_lengths():
    with pytest.raises(ValueError):
        exact_match_accuracy(["A", "B"], ["A"])


def test_empty_lists():
    with pytest.raises(ValueError):
        exact_match_accuracy([], [])