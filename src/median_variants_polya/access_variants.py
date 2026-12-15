from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence
from heapq import merge
from itertools import islice

from ._numeric import _mean_of_two_ints, _require_sorted


def kth_smallest_k_sorted_arrays(arrays: Sequence[Sequence[int]], k: int) -> int:
    """Select a one-based rank from sorted arrays using a lazy heap merge."""
    for index, array in enumerate(arrays):
        _require_sorted(array, f"arrays[{index}]")
    total = sum(len(array) for array in arrays)
    if not 1 <= k <= total:
        raise ValueError("k must be between 1 and the combined length")
    return next(islice(merge(*arrays), k - 1, k))


def kth_largest_k_sorted_arrays(arrays: Sequence[Sequence[int]], k: int) -> int:
    """Select a one-based kth-largest value from sorted arrays."""
    total = sum(len(array) for array in arrays)
    if not 1 <= k <= total:
        raise ValueError("k must be between 1 and the combined length")
    return kth_smallest_k_sorted_arrays(arrays, total - k + 1)


def median_k_sorted_arrays(arrays: Sequence[Sequence[int]]) -> float:
    """Heap-merge through the middle; every array must be ascending."""
    for index, array in enumerate(arrays):
        _require_sorted(array, f"arrays[{index}]")
    total = sum(len(array) for array in arrays)
    if total == 0:
        raise ValueError("the median of empty arrays is undefined")

    middle = total // 2
    lower = upper = 0
    for position, value in enumerate(merge(*arrays)):
        if position == middle - 1:
            lower = value
        if position == middle:
            upper = value
            break
    return float(upper) if total % 2 else _mean_of_two_ints(lower, upper)


def median_from_sorted_iterables(
    left: Iterable[int],
    right: Iterable[int],
    left_length: int,
    right_length: int,
) -> float:
    """Forward-merge known-length ascending streams through the middle rank.

    The declared lengths must exactly match the streams. An iterator that
    cannot be rewound cannot be checked for extra trailing values without
    consuming the rest of the stream.
    """
    total = left_length + right_length
    if left_length < 0 or right_length < 0 or total == 0:
        raise ValueError("non-negative lengths with at least one value are required")

    middle = total // 2
    sentinel = object()
    left_iterator = iter(left)
    right_iterator = iter(right)
    left_value = next(left_iterator, sentinel)
    right_value = next(right_iterator, sentinel)
    left_previous: int | object = sentinel
    right_previous: int | object = sentinel
    left_count = right_count = position = 0
    lower = upper = 0

    while left_value is not sentinel or right_value is not sentinel:
        if left_value is not sentinel and (right_value is sentinel or left_value <= right_value):
            value = left_value
            if left_previous is not sentinel and value < left_previous:
                raise ValueError("left iterable must be sorted in non-decreasing order")
            left_previous = value
            left_count += 1
            left_value = next(left_iterator, sentinel)
        else:
            value = right_value
            if right_previous is not sentinel and value < right_previous:
                raise ValueError("right iterable must be sorted in non-decreasing order")
            right_previous = value
            right_count += 1
            right_value = next(right_iterator, sentinel)
        if position == middle - 1:
            lower = value
        if position == middle:
            upper = value
        position += 1

    if left_count != left_length:
        raise ValueError("left iterator length does not match its declared length")
    if right_count != right_length:
        raise ValueError("right iterator length does not match its declared length")

    return float(upper) if total % 2 else _mean_of_two_ints(lower, upper)


def kth_value_by_distributed_counts(
    count_at_most: Callable[[int], int],
    k: int,
    minimum_value: int,
    maximum_value: int,
) -> int:
    """Select a one-based rank from a bounded integer domain using a monotone count query."""
    if minimum_value > maximum_value or k < 1:
        raise ValueError("valid integer bounds and a positive rank are required")
    if count_at_most(minimum_value - 1) != 0:
        raise ValueError("the declared minimum does not bound all values")
    if count_at_most(maximum_value) < k:
        raise ValueError("k exceeds the number of values in the declared domain")

    low, high = minimum_value, maximum_value
    while low < high:
        middle = (low + high) // 2
        if count_at_most(middle) >= k:
            high = middle
        else:
            low = middle + 1
    return low


def median_by_distributed_counts(
    count_at_most: Callable[[int], int],
    total: int,
    minimum_value: int,
    maximum_value: int,
) -> float:
    """Find an exact median via monotone counts over a bounded integer domain."""
    if total < 1:
        raise ValueError("total must be positive")
    if count_at_most(minimum_value - 1) != 0 or count_at_most(maximum_value) != total:
        raise ValueError("the declared domain and total must cover all values")

    lower = kth_value_by_distributed_counts(count_at_most, (total + 1) // 2, minimum_value, maximum_value)
    if total % 2:
        return float(lower)
    upper = kth_value_by_distributed_counts(count_at_most, total // 2 + 1, minimum_value, maximum_value)
    return _mean_of_two_ints(lower, upper)
