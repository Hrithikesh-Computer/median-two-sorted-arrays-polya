from collections.abc import Sequence


def _mean_of_two_ints(left: int, right: int) -> float:
    # Halve before adding so the intermediate sum cannot overflow a float.
    return left / 2.0 + right / 2.0


def _require_sorted(values: Sequence[int], name: str = "array") -> None:
    if any(values[index] > values[index + 1] for index in range(len(values) - 1)):
        raise ValueError(f"{name} must be sorted in non-decreasing order")
