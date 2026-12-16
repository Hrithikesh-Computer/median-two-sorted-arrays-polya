from __future__ import annotations

from bisect import bisect_left, bisect_right
from collections.abc import Callable, Sequence
from math import ceil, floor, isnan
from typing import TypeVar

from ._numeric import _mean_of_two_ints, _require_sorted

_Record = TypeVar("_Record")


def median_by_partial_merge(nums1: Sequence[int], nums2: Sequence[int]) -> float:
    """Return the median by reading the two ascending arrays in order.

    Duplicates count, and at least one array must be non-empty.
    >>> median_by_partial_merge([1, 3], [2, 4])
    2.5

    Time is O(m+n), where m and n are the input lengths: sortedness checks
    scan both arrays before middle values are read. Extra space is O(1).
    """
    total = len(nums1) + len(nums2)
    if total == 0:
        raise ValueError("the median of two empty arrays is undefined")
    _require_sorted(nums1, "nums1")
    _require_sorted(nums2, "nums2")

    middle = total // 2
    i = j = 0
    lower = upper = 0
    for position in range(middle + 1):
        if i < len(nums1) and (j == len(nums2) or nums1[i] <= nums2[j]):
            value = nums1[i]
            i += 1
        else:
            value = nums2[j]
            j += 1
        if position == middle - 1:
            lower = value
        if position == middle:
            upper = value

    if total % 2:
        return float(upper)
    return _mean_of_two_ints(lower, upper)


def kth_smallest_two_sorted(nums1: Sequence[int], nums2: Sequence[int], k: int) -> int:
    """Return rank ``k`` from two ascending integer arrays; rank 1 is smallest.

    Duplicates count, and ``k`` must be in the combined length.
    >>> kth_smallest_two_sorted([1, 3], [2, 4], 3)
    3

    Time is O(m+n+log(min(m,n)+1)), where m and n are the input lengths:
    validation scans both arrays, then the shorter-array cut is searched.
    Extra space is O(1).
    """
    if not 1 <= k <= len(nums1) + len(nums2):
        raise ValueError("k must be between 1 and the combined length")
    _require_sorted(nums1, "nums1")
    _require_sorted(nums2, "nums2")
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1

    m, n = len(nums1), len(nums2)
    low, high = max(0, k - n), min(k, m)
    while low <= high:
        i = (low + high) // 2
        j = k - i
        left1 = nums1[i - 1] if i else float("-inf")
        right1 = nums1[i] if i < m else float("inf")
        left2 = nums2[j - 1] if j else float("-inf")
        right2 = nums2[j] if j < n else float("inf")

        if left1 > right2:
            high = i - 1
        elif left2 > right1:
            low = i + 1
        else:
            return int(max(left1, left2))
    raise AssertionError("rank selection failed for validated sorted inputs")


def kth_largest_two_sorted(nums1: Sequence[int], nums2: Sequence[int], k: int) -> int:
    """Return the one-based kth-largest value from two ascending arrays.

    Duplicates count, and ``k`` must be in the combined length.
    >>> kth_largest_two_sorted([1, 3], [2, 4], 2)
    3

    Time is O(m+n+log(min(m,n)+1)), where m and n are the input lengths.
    Validation scans both arrays; the cut search uses boundary reads.
    Extra space is O(1).
    """
    total = len(nums1) + len(nums2)
    if not 1 <= k <= total:
        raise ValueError("k must be between 1 and the combined length")
    return kth_smallest_two_sorted(nums1, nums2, total - k + 1)


def kth_smallest_two_sorted_by_elimination(nums1: Sequence[int], nums2: Sequence[int], k: int) -> int:
    """Return rank ``k`` by discarding prefixes that cannot contain it.

    Inputs must be ascending integer arrays; rank 1 is the smallest value.
    >>> kth_smallest_two_sorted_by_elimination([1, 3], [2, 4], 3)
    3

    Time is O(m+n+log(k+1)), where m and n are input lengths and k is the
    requested rank. Checks scan inputs; each recursive step discards a prefix.
    The recursion stack uses O(log(k+1)) space.
    """
    if not 1 <= k <= len(nums1) + len(nums2):
        raise ValueError("k must be between 1 and the combined length")
    _require_sorted(nums1, "nums1")
    _require_sorted(nums2, "nums2")

    def select(start1: int, start2: int, rank: int) -> int:
        if start1 == len(nums1):
            return nums2[start2 + rank - 1]
        if start2 == len(nums2):
            return nums1[start1 + rank - 1]
        if rank == 1:
            return min(nums1[start1], nums2[start2])

        prefix = rank // 2
        take1 = min(prefix, len(nums1) - start1)
        take2 = min(prefix, len(nums2) - start2)
        if nums1[start1 + take1 - 1] <= nums2[start2 + take2 - 1]:
            return select(start1 + take1, start2, rank - take1)
        return select(start1, start2 + take2, rank - take2)

    return select(0, 0, k)


def kth_largest_two_sorted_by_elimination(nums1: Sequence[int], nums2: Sequence[int], k: int) -> int:
    """Return rank ``k`` from the largest end using prefix elimination.

    Inputs must be ascending integer arrays; ``k`` starts at 1.
    >>> kth_largest_two_sorted_by_elimination([1, 3], [2, 4], 2)
    3

    Time is O(m+n+log(r+1)), where m and n are input lengths, N is their
    combined length, and r=N-k+1 is the converted rank. The recursion stack
    uses O(log(r+1)) space.
    """
    total = len(nums1) + len(nums2)
    if not 1 <= k <= total:
        raise ValueError("k must be between 1 and the combined length")
    return kth_smallest_two_sorted_by_elimination(nums1, nums2, total - k + 1)


def median_by_kth_elimination(nums1: Sequence[int], nums2: Sequence[int]) -> float:
    """Return the median by selecting its central rank or ranks.

    Inputs must be ascending integer arrays, and at least one must be non-empty.
    >>> median_by_kth_elimination([1, 3], [2, 4])
    2.5

    Time is O(m+n+log(N+1)): m and n are input lengths, and N is their total.
    Checks scan inputs; prefix elimination finds at most two ranks. The
    recursion stack uses O(log(N+1)) space.
    """
    total = len(nums1) + len(nums2)
    if total == 0:
        raise ValueError("the median of two empty arrays is undefined")
    if total % 2:
        return float(kth_smallest_two_sorted_by_elimination(nums1, nums2, total // 2 + 1))
    lower = kth_smallest_two_sorted_by_elimination(nums1, nums2, total // 2)
    upper = kth_smallest_two_sorted_by_elimination(nums1, nums2, total // 2 + 1)
    return _mean_of_two_ints(lower, upper)


def central_values_two_sorted(nums1: Sequence[int], nums2: Sequence[int]) -> tuple[int, ...]:
    """Return the central value, or both central values when length is even.

    Inputs must be ascending integer arrays, and at least one must be non-empty.
    >>> central_values_two_sorted([1, 3], [2, 4])
    (2, 3)

    Time is O(m+n+log(min(m,n)+1)), where m and n are input lengths. Each rank
    query validates the arrays and searches a cut. Extra space is O(1).
    """
    total = len(nums1) + len(nums2)
    if total == 0:
        raise ValueError("the median of two empty arrays is undefined")
    if total % 2:
        return (kth_smallest_two_sorted(nums1, nums2, total // 2 + 1),)
    return (
        kth_smallest_two_sorted(nums1, nums2, total // 2),
        kth_smallest_two_sorted(nums1, nums2, total // 2 + 1),
    )


def lower_median_two_sorted(nums1: Sequence[int], nums2: Sequence[int]) -> int:
    """Return the lower central value from two ascending integer arrays.

    Duplicates count; for an odd total this is the ordinary median.
    >>> lower_median_two_sorted([1, 3], [2, 4])
    2

    Time is O(m+n+log(min(m,n)+1)), where m and n are input lengths. Sortedness
    checks scan inputs before one cut search. Extra space is O(1).
    """
    total = len(nums1) + len(nums2)
    if total == 0:
        raise ValueError("the median of two empty arrays is undefined")
    return kth_smallest_two_sorted(nums1, nums2, (total + 1) // 2)


def upper_median_two_sorted(nums1: Sequence[int], nums2: Sequence[int]) -> int:
    """Return the upper central value from two ascending integer arrays.

    Duplicates count; for an odd total this is the ordinary median.
    >>> upper_median_two_sorted([1, 3], [2, 4])
    3

    Time is O(m+n+log(min(m,n)+1)), where m and n are input lengths. Sortedness
    checks scan inputs before one cut search. Extra space is O(1).
    """
    total = len(nums1) + len(nums2)
    if total == 0:
        raise ValueError("the median of two empty arrays is undefined")
    return kth_smallest_two_sorted(nums1, nums2, (total + 2) // 2)


def extremes_two_sorted(nums1: Sequence[int], nums2: Sequence[int]) -> tuple[int, int]:
    """Return the smallest and largest values from ascending integer arrays.

    At least one array must contain a value; duplicates are preserved.
    >>> extremes_two_sorted([2, 4], [1, 5])
    (1, 5)

    Time is O(m+n), where m and n are input lengths, because both arrays are
    checked for sorted order. Extra space is O(1).
    """
    if not nums1 and not nums2:
        raise ValueError("at least one value is required")
    _require_sorted(nums1, "nums1")
    _require_sorted(nums2, "nums2")
    first_values = [array[0] for array in (nums1, nums2) if array]
    last_values = [array[-1] for array in (nums1, nums2) if array]
    return min(first_values), max(last_values)


def rank_bounds(nums1: Sequence[int], nums2: Sequence[int], target: int | float) -> tuple[int, int]:
    """Count integer values below and at-or-below a numeric target.

    Inputs must be ascending integer arrays. Finite or infinite numeric targets
    are accepted, but NaN is not.
    >>> rank_bounds([1, 2, 2], [2, 4], 2)
    (1, 4)

    Time is O(m+n), where m and n are input lengths: sortedness checks scan
    both arrays, followed by two binary searches. Extra space is O(1).
    """
    if isinstance(target, float) and isnan(target):
        raise ValueError("target must not be NaN")
    _require_sorted(nums1, "nums1")
    _require_sorted(nums2, "nums2")
    return (
        bisect_left(nums1, target) + bisect_left(nums2, target),
        bisect_right(nums1, target) + bisect_right(nums2, target),
    )


def _require_sorted_by_key(
    items: Sequence[_Record],
    key: Callable[[_Record], int | float | str],
    name: str,
) -> None:
    """Check that record keys are comparable, non-NaN, and non-decreasing.

    >>> _require_sorted_by_key([{"score": 1}], lambda item: item["score"], "items") is None
    True

    Time is O(n) key calls for n records. Extra space is O(1).
    """
    previous_key: int | float | str | None = None
    for item in items:
        current_key = key(item)
        if isinstance(current_key, float) and isnan(current_key):
            raise ValueError(f"{name} keys must not be NaN")
        if previous_key is not None and previous_key > current_key:
            raise ValueError(f"{name} must be sorted by key in non-decreasing order")
        previous_key = current_key


def quantile_linear(nums1: Sequence[int], nums2: Sequence[int], p: float) -> float:
    """Interpolate between ranks at fraction ``p`` of the sorted observations.

    Inputs must be ascending integer arrays; ``p`` must be from 0 to 1.
    >>> quantile_linear([1, 3], [2, 4], 0.25)
    1.75

    Time is O(m+n+log(min(m,n)+1)), where m and n are input lengths.
    Validation scans both arrays; up to two cuts find adjacent ranks.
    Extra space is O(1).
    """
    if not 0.0 <= p <= 1.0:
        raise ValueError("p must be between 0 and 1")
    total = len(nums1) + len(nums2)
    if total == 0:
        raise ValueError("the quantile of two empty arrays is undefined")

    position = p * (total - 1)
    lower_rank = floor(position) + 1
    upper_rank = ceil(position) + 1
    lower = kth_smallest_two_sorted(nums1, nums2, lower_rank)
    upper = kth_smallest_two_sorted(nums1, nums2, upper_rank)
    fraction = position - floor(position)
    # The weighted form avoids overflowing the intermediate upper - lower.
    return lower * (1.0 - fraction) + upper * fraction


def kth_smallest_two_sorted_by_key(
    items1: Sequence[_Record],
    items2: Sequence[_Record],
    k: int,
    key: Callable[[_Record], int | float | str],
) -> _Record:
    """Return rank ``k`` by comparing shared keys, not whole records.

    Both inputs must be sorted by mutually comparable integer, float, or string
    keys. Duplicate keys count separately, and NaN keys are not supported.
    >>> kth_smallest_two_sorted_by_key([{"score": 1}], [{"score": 2}], 1, lambda item: item["score"])
    {'score': 1}

    Time is O(m+n+log(min(m,n)+1)) key calls, where m and n are input lengths.
    Validation checks every key; the cut search checks boundary keys.
    Extra space is O(1).
    """
    if not 1 <= k <= len(items1) + len(items2):
        raise ValueError("k must be between 1 and the combined length")
    _require_sorted_by_key(items1, key, "items1")
    _require_sorted_by_key(items2, key, "items2")
    if len(items1) > len(items2):
        items1, items2 = items2, items1

    m, n = len(items1), len(items2)
    low, high = max(0, k - n), min(k, m)
    while low <= high:
        i = (low + high) // 2
        j = k - i

        if i and j < n and key(items1[i - 1]) > key(items2[j]):
            high = i - 1
        elif j and i < m and key(items2[j - 1]) > key(items1[i]):
            low = i + 1
        elif not i:
            return items2[j - 1]
        elif not j:
            return items1[i - 1]
        else:
            return items1[i - 1] if key(items1[i - 1]) >= key(items2[j - 1]) else items2[j - 1]
    raise AssertionError("key-based rank selection failed for validated sorted inputs")


def central_records_by_key(
    items1: Sequence[_Record],
    items2: Sequence[_Record],
    key: Callable[[_Record], int | float | str],
) -> tuple[_Record, ...]:
    """Return the central record or records without averaging them.

    Both inputs must be sorted by the same comparable key; at least one record
    is required. Equal keys are allowed.
    >>> central_records_by_key([{"score": 1}, {"score": 3}], [{"score": 2}, {"score": 4}], lambda item: item["score"])
    ({'score': 2}, {'score': 3})

    Time is O(m+n+log(min(m,n)+1)) key calls, where m and n are input lengths.
    Even totals select two ranks. Extra search space is O(1).
    """
    total = len(items1) + len(items2)
    if total == 0:
        raise ValueError("the median of two empty arrays is undefined")
    if total % 2:
        return (kth_smallest_two_sorted_by_key(items1, items2, total // 2 + 1, key),)
    return (
        kth_smallest_two_sorted_by_key(items1, items2, total // 2, key),
        kth_smallest_two_sorted_by_key(items1, items2, total // 2 + 1, key),
    )
