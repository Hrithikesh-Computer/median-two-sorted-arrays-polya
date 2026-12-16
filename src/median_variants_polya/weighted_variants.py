from __future__ import annotations

from collections.abc import Sequence
from itertools import chain


def weighted_median_two_sorted(
    values1: Sequence[tuple[int, int]],
    values2: Sequence[tuple[int, int]],
) -> int:
    """Return the lower weighted median for positive-weight, value-sorted inputs."""
    weights = (weight for _, weight in chain(values1, values2))
    if any(not isinstance(weight, int) or isinstance(weight, bool) or weight <= 0 for weight in weights):
        raise ValueError("weights must be positive integers")
    if any(
        values[index][0] > values[index + 1][0] for values in (values1, values2) for index in range(len(values) - 1)
    ):
        raise ValueError("each input must be sorted by value")

    total_weight = sum(weight for _, weight in chain(values1, values2))
    if total_weight == 0:
        raise ValueError("at least one weighted value is required")

    i = j = cumulative = 0
    while i < len(values1) or j < len(values2):
        if j == len(values2) or (i < len(values1) and values1[i][0] <= values2[j][0]):
            value, weight = values1[i]
            i += 1
        else:
            value, weight = values2[j]
            j += 1
        cumulative += weight
        if 2 * cumulative >= total_weight:
            return value
    raise AssertionError("positive total weight was not reached during the merge")
