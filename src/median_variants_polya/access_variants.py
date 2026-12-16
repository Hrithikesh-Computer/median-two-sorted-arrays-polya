from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence
from heapq import merge
from itertools import islice

from ._numeric import _mean_of_two_ints, _require_sorted


def kth_smallest_k_sorted_arrays(arrays: Sequence[Sequence[int]], k: int) -> int:
    """Return rank ``k`` across ascending integer arrays; rank 1 is the smallest.

    Every array must be sorted, and ``k`` must be in the combined length.
    >>> kth_smallest_k_sorted_arrays([[1, 4], [2, 3]], 3)
    3

    Time is O(N + a + k log(a+1)), where N is the combined length and a is
    the number of arrays. Checks scan N values; the heap reads through rank k.
    Extra heap space is O(a).
    """
    for index, array in enumerate(arrays):
        _require_sorted(array, f"arrays[{index}]")
    total = sum(len(array) for array in arrays)
    if not 1 <= k <= total:
        raise ValueError("k must be between 1 and the combined length")
    return next(islice(merge(*arrays), k - 1, k))


def kth_largest_k_sorted_arrays(arrays: Sequence[Sequence[int]], k: int) -> int:
    """Return the one-based kth-largest value from ascending integer arrays.

    Every array must be sorted, and ``k`` must be in the combined length.
    >>> kth_largest_k_sorted_arrays([[1, 4], [2, 3]], 2)
    3

    Time is O(N + a + r log(a+1)): N is the combined length, a the array
    count, and r=N-k+1 the converted rank. Checks scan N values; the heap
    stores one head per array. Extra space is O(a).
    """
    total = sum(len(array) for array in arrays)
    if not 1 <= k <= total:
        raise ValueError("k must be between 1 and the combined length")
    return kth_smallest_k_sorted_arrays(arrays, total - k + 1)


def median_k_sorted_arrays(arrays: Sequence[Sequence[int]]) -> float:
    """Return the median of ascending integer arrays, allowing empty arrays.

    At least one value is required; duplicates count separately.
    >>> median_k_sorted_arrays([[1, 3], [2]])
    2.0

    Time is O(N + a + t log(a+1)): N is the combined length, a the array
    count, and t the values emitted through the middle. Extra heap space is O(a).
    """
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

    Both declared lengths must match their complete streams. At least one
    stream must contain a value, and each stream must be ascending.
    >>> median_from_sorted_iterables(iter([1, 3]), iter([2, 4]), 2, 2)
    2.5

    Time is O(N) reads, where N is the combined declared length, because
    validation consumes both streams. Extra space is O(1): only heads, counts,
    and central values are retained.
    """
    total = left_length + right_length
    if left_length < 0 or right_length < 0 or total == 0:
        raise ValueError("non-negative lengths with at least one value are required")

    middle = total // 2
    left_iterator = iter(left)
    right_iterator = iter(right)
    left_value = next(left_iterator, None)
    right_value = next(right_iterator, None)
    left_previous: int | None = None
    right_previous: int | None = None
    left_count = right_count = position = 0
    lower = upper = 0

    while left_value is not None or right_value is not None:
        if left_value is not None and (right_value is None or left_value <= right_value):
            value = left_value
            if left_previous is not None and value < left_previous:
                raise ValueError("left iterable must be sorted in non-decreasing order")
            left_previous = value
            left_count += 1
            left_value = next(left_iterator, None)
        elif right_value is not None:
            value = right_value
            if right_previous is not None and value < right_previous:
                raise ValueError("right iterable must be sorted in non-decreasing order")
            right_previous = value
            right_count += 1
            right_value = next(right_iterator, None)
        else:
            raise AssertionError("merge loop requires at least one current value")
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
    """Return rank ``k`` using exact counts over a bounded integer domain.

    The callback counts values ``<= x``; all values must lie in the inclusive
    bounds, and ranks start at 1.
    >>> values = [1, 3, 3, 9]
    >>> def count_at_most(x):
    ...     return sum(value <= x for value in values)
    >>> kth_value_by_distributed_counts(count_at_most, 3, 1, 9)
    3

    Time is O(1+log D) aggregate count requests for domain width D. Extra
    coordinator space is O(1).
    """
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
    """Return the exact median from counts over a bounded integer domain.

    The callback must count all values ``<= x`` exactly; duplicates count, and
    the inclusive domain must contain every value.
    >>> values = [1, 3, 3, 9]
    >>> def count_at_most(x):
    ...     return sum(value <= x for value in values)
    >>> median_by_distributed_counts(count_at_most, 4, 1, 9)
    3.0

    Time is O(1+log D) aggregate requests per central rank, where D is the
    domain width. An even total needs two rank searches. Coordinator space is O(1).
    """
    if total < 1:
        raise ValueError("total must be positive")
    if count_at_most(minimum_value - 1) != 0 or count_at_most(maximum_value) != total:
        raise ValueError("the declared domain and total must cover all values")

    lower = kth_value_by_distributed_counts(count_at_most, (total + 1) // 2, minimum_value, maximum_value)
    if total % 2:
        return float(lower)
    upper = kth_value_by_distributed_counts(count_at_most, total // 2 + 1, minimum_value, maximum_value)
    return _mean_of_two_ints(lower, upper)
