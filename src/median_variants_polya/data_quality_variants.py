from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from heapq import heappop, heappush
from itertools import chain

from ._numeric import _mean_of_two_ints
from .selection_variants import median_by_partial_merge


def median_unsorted(values1: Iterable[int], values2: Iterable[int]) -> float:
    """Return the median after sorting two integer inputs in any order.

    Duplicates count, and at least one value is required.
    >>> median_unsorted([5, 1], [4, 2, 3])
    3.0

    Time is O(N log N) comparisons to sort N values. Extra space is O(N) for
    the sorted copy.
    """
    values = sorted(chain(values1, values2))
    if not values:
        raise ValueError("the median of two empty inputs is undefined")
    middle = len(values) // 2
    if len(values) % 2:
        return float(values[middle])
    return _mean_of_two_ints(values[middle - 1], values[middle])


def median_k_displaced(values: Sequence[int], max_displacement: int) -> float:
    """Return the median when every value is within the promised displacement.

    The non-negative bound must be true: each value is at most that many ranks
    from its final sorted position. The function does not check the promise.
    >>> median_k_displaced([2, 1, 3], 1)
    2.0

    Time is O(q log(h+1)) heap operations. Here, N is input length, d is the
    bound, h=min(N,d+1), and q is the number pushed through the middle.
    Extra heap space is O(h).
    """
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
    """Return the median after reversing inputs marked as descending.

    Unmarked inputs must be ascending integers; at least one input is non-empty.
    >>> median_with_mixed_directions([1, 3, 5], [8, 6, 4], descending2=True)
    4.5

    Time is O(N) reads and sortedness checks, where N is the combined length.
    Extra space is O(R), where R is the length of inputs copied for reversal.
    """
    ascending1 = list(reversed(values1)) if descending1 else values1
    ascending2 = list(reversed(values2)) if descending2 else values2
    return median_by_partial_merge(ascending1, ascending2)


def median_ignoring_missing(
    values1: Iterable[int | None],
    values2: Iterable[int | None],
) -> float:
    """Return the median after ignoring every ``None`` value.

    All other values must be integers; no missing value is imputed.
    >>> median_ignoring_missing([1, None, 5], [None, 3])
    3.0

    Time is O(N+M log M): N is the number read and M is the number present.
    Extra space is O(M) for the sorted present values.
    """
    present = sorted(value for value in chain(values1, values2) if value is not None)
    if not present:
        raise ValueError("no non-missing values are available")
    middle = len(present) // 2
    if len(present) % 2:
        return float(present[middle])
    return _mean_of_two_ints(present[middle - 1], present[middle])


def median_from_frequencies(frequencies: Mapping[int, int]) -> float:
    """Return the median from integer-value counts without expanding copies.

    Counts must be non-negative integers with a positive total.
    >>> median_from_frequencies({1: 2, 3: 1, 8: 1})
    2.0

    Time is O(u log u) to sort u distinct keys, then scan cumulative counts.
    Extra space is O(u) for the sorted key-count pairs.
    """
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
