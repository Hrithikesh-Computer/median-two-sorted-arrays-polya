from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from heapq import heappop, heappush
from itertools import chain

from ._numeric import _mean_of_two_ints
from .selection_variants import median_by_partial_merge


def median_unsorted(values1: Iterable[int], values2: Iterable[int]) -> float:
    """Sort once, then inspect the middle; O(N log N) time and O(N) space."""
    values = sorted(chain(values1, values2))
    if not values:
        raise ValueError("the median of two empty inputs is undefined")
    middle = len(values) // 2
    if len(values) % 2:
        return float(values[middle])
    return _mean_of_two_ints(values[middle - 1], values[middle])


def median_k_displaced(values: Sequence[int], max_displacement: int) -> float:
    """Select the middle when each item is at most k ranks from sorted order."""
    if not values:
        raise ValueError("the median of an empty sequence is undefined")
    if max_displacement < 0:
        raise ValueError("max_displacement must be non-negative")

    middle = len(values) // 2
    heap: list[int] = []
    next_input = 0
    lower = upper = 0
    for position in range(middle + 1):
        while next_input < len(values) and next_input <= position + max_displacement:
            heappush(heap, values[next_input])
            next_input += 1
        value = heappop(heap)
        if position == middle - 1:
            lower = value
        if position == middle:
            upper = value
    return float(upper) if len(values) % 2 else _mean_of_two_ints(lower, upper)


def median_with_mixed_directions(
    values1: Sequence[int],
    values2: Sequence[int],
    descending1: bool = False,
    descending2: bool = False,
) -> float:
    """Reverse inputs marked descending, then use a forward partial merge."""
    ascending1 = list(reversed(values1)) if descending1 else values1
    ascending2 = list(reversed(values2)) if descending2 else values2
    return median_by_partial_merge(ascending1, ascending2)


def median_ignoring_missing(
    values1: Iterable[int | None],
    values2: Iterable[int | None],
) -> float:
    """Ignore None by explicit policy, then sort the remaining observations."""
    present = sorted(value for value in chain(values1, values2) if value is not None)
    if not present:
        raise ValueError("no non-missing values are available")
    middle = len(present) // 2
    if len(present) % 2:
        return float(present[middle])
    return _mean_of_two_ints(present[middle - 1], present[middle])


def median_from_frequencies(frequencies: Mapping[int, int]) -> float:
    """Select central ranks from value counts without expanding repeated values."""
    counts = tuple(frequencies.values())
    if any(not isinstance(count, int) or isinstance(count, bool) or count < 0 for count in counts):
        raise ValueError("frequencies must be non-negative integers")
    total = sum(counts)
    if total == 0:
        raise ValueError("frequencies must be non-negative with a positive total")

    ordered_frequencies = sorted(frequencies.items())

    def select(rank: int) -> int:
        for value, count in ordered_frequencies:
            if rank <= count:
                return value
            rank -= count
        raise AssertionError("rank exceeded the validated total frequency")

    middle = total // 2
    if total % 2:
        return float(select(middle + 1))
    return _mean_of_two_ints(select(middle), select(middle + 1))
