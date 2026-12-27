def exact_match(prediction: str, reference: str) -> float:

    normalized_prediction = prediction.strip().lower()
    normalized_reference = reference.strip().lower()

    return float(normalized_prediction == normalized_reference)


def exact_match_accuracy(
    predictions: list[str],
    references: list[str]
) -> float:

    if len(predictions) != len(references):
        raise ValueError(
            "Predictions and references must have the same length."
        )

    if not predictions:
        raise ValueError("Cannot evaluate an empty dataset.")

    scores = [
        exact_match(prediction, reference)
        for prediction, reference in zip(predictions, references)
    ]

    return sum(scores) / len(scores)