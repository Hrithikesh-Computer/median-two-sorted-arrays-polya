from collections.abc import Sequence


def _mean_of_two_ints(left: int, right: int) -> float:
    """Return the arithmetic mean of two integers as a float.

    The integer inputs and result must fit the supported finite-float range.
    >>> _mean_of_two_ints(2, 4)
    3.0

    Time and extra space are O(1); two values are converted and combined.
    """
    # Halve before adding so the intermediate sum cannot overflow a float.
    return left / 2.0 + right / 2.0


def _require_sorted(values: Sequence[int], name: str = "array") -> None:
    """Raise ``ValueError`` unless integer values are in non-decreasing order.

    Equal neighboring values are allowed.
    >>> _require_sorted([1, 2, 2]) is None
    True

    Time is O(n) adjacent comparisons for n values. Extra space is O(1).
    """
    if any(values[index] > values[index + 1] for index in range(len(values) - 1)):
        raise ValueError(f"{name} must be sorted in non-decreasing order")
