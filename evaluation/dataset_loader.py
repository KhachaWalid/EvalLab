
import json
from pathlib import Path

from pydantic import ValidationError

from evaluation.schemas import TestCase


class DatasetLoadError(Exception):
    """Raised when an evaluation dataset cannot be loaded."""
    pass


def load_dataset(path: str | Path) -> list[TestCase]:
    test_cases: list[TestCase] = []
    seen_ids: set[str] = set()

    path = Path(path)

    with path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):

            # Ignore empty lines
            if not line.strip():
                continue

            # Parse JSON
            try:
                data = json.loads(line)

            except json.JSONDecodeError as error:
                raise DatasetLoadError(
                    f"Invalid JSON at line {line_number}: {error}"
                ) from error

            # Validate the record using Pydantic
            try:
                test_case = TestCase.model_validate(data)

            except ValidationError as error:
                raise DatasetLoadError(
                    f"Invalid test case at line {line_number}: {error}"
                ) from error

            # Check for duplicate IDs
            if test_case.id in seen_ids:
                raise DatasetLoadError(
                    f"Duplicate test case ID '{test_case.id}' "
                    f"at line {line_number}"
                )

            seen_ids.add(test_case.id)
            test_cases.append(test_case)

    return test_cases
