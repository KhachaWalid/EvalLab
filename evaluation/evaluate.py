from experiments.schemas import ExperimentResult

from evaluation.metrics.exact_match import exact_match


def evaluate_exact_match(
    results: list[ExperimentResult]
) -> dict:

    if not results:
        raise ValueError("Cannot evaluate empty results.")

    scores = []

    for result in results:

        prediction = result.model_response.content
        reference = result.reference_answer

        score = exact_match(prediction, reference)

        scores.append({
            "test_case_id": result.test_case_id,
            "score": score
        })

    accuracy = sum(item["score"] for item in scores) / len(scores)

    return {
        "metric": "exact_match",
        "accuracy": accuracy,
        "total_cases": len(scores),
        "scores": scores
    }