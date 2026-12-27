from evaluation.metrics.semantic_similarity import (
    SemanticSimilarity
)


def test_semantic_similarity():

    evaluator = SemanticSimilarity()

    score = evaluator.calculate(
        "I love programming.",
        "I enjoy writing code."
    )

    assert isinstance(score, float)
    assert -1.0 <= score <= 1.0


def test_identical_sentences():

    evaluator = SemanticSimilarity()

    score = evaluator.calculate(
        "TCP is a reliable protocol.",
        "TCP is a reliable protocol."
    )

    assert score > 0.99


def test_similar_sentences():

    evaluator = SemanticSimilarity()

    score = evaluator.calculate(
        "TCP provides reliable communication.",
        "TCP guarantees reliable data delivery."
    )

    assert score > 0.5