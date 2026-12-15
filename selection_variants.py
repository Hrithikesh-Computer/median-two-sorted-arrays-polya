from __future__ import annotations

from bisect import bisect_left
from collections.abc import Callable, Sequence
from math import ceil, floor


def median_by_partial_merge(nums1: Sequence[int], nums2: Sequence[int]) -> float:
    """Visit only through the middle; inputs must be ascending integers."""
    total = len(nums1) + len(nums2)
    if total == 0:
        raise ValueError("the median of two empty arrays is undefined")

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
    return (lower + upper) / 2.0


def kth_smallest_two_sorted(nums1: Sequence[int], nums2: Sequence[int], k: int) -> int:
    """Select a one-based rank from ascending integer arrays by binary-searching a cut."""
    if not 1 <= k <= len(nums1) + len(nums2):
        raise ValueError("k must be between 1 and the combined length")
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
    raise ValueError("inputs must be sorted in non-decreasing order")


def kth_largest_two_sorted(nums1: Sequence[int], nums2: Sequence[int], k: int) -> int:
    """Convert kth-largest to the corresponding one-based kth-smallest rank."""
    total = len(nums1) + len(nums2)
    if not 1 <= k <= total:
        raise ValueError("k must be between 1 and the combined length")
    return kth_smallest_two_sorted(nums1, nums2, total - k + 1)


def central_values_two_sorted(nums1: Sequence[int], nums2: Sequence[int]) -> tuple[int, ...]:
    """Return one central value for odd length, or both for even length."""
    total = len(nums1) + len(nums2)
    if total == 0:
        raise ValueError("the median of two empty arrays is undefined")
    if total % 2:
        return (kth_smallest_two_sorted(nums1, nums2, total // 2 + 1),)
    return (
        kth_smallest_two_sorted(nums1, nums2, total // 2),
        kth_smallest_two_sorted(nums1, nums2, total // 2 + 1),
    )


def extremes_two_sorted(nums1: Sequence[int], nums2: Sequence[int]) -> tuple[int, int]:
    """Return minimum and maximum from ascending inputs."""
    if not nums1 and not nums2:
        raise ValueError("at least one value is required")
    first_values = [array[0] for array in (nums1, nums2) if array]
    last_values = [array[-1] for array in (nums1, nums2) if array]
    return min(first_values), max(last_values)


def rank_bounds(nums1: Sequence[int], nums2: Sequence[int], target: int) -> tuple[int, int]:
    """Return counts below and at-or-below target; values must be ascending integers."""
    return (
        bisect_left(nums1, target) + bisect_left(nums2, target),
        bisect_left(nums1, target + 1) + bisect_left(nums2, target + 1),
    )


def quantile_linear(nums1: Sequence[int], nums2: Sequence[int], p: float) -> float:
    """Interpolate at p * (N - 1); other quantile conventions need another rank rule."""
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
    return lower + (upper - lower) * (position - floor(position))


def kth_smallest_two_sorted_by_key(
    items1: Sequence[object],
    items2: Sequence[object],
    k: int,
    key: Callable[[object], int | float | str],
) -> object:
    """Select records by a shared sortable key; both inputs must be key-sorted."""
    if not 1 <= k <= len(items1) + len(items2):
        raise ValueError("k must be between 1 and the combined length")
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
    raise ValueError("inputs must be sorted by key in non-decreasing order")


def central_records_by_key(
    items1: Sequence[object],
    items2: Sequence[object],
    key: Callable[[object], int | float | str],
) -> tuple[object, ...]:
    """Return the central record(s); records are not arithmetically averaged."""
    total = len(items1) + len(items2)
    if total == 0:
        raise ValueError("the median of two empty arrays is undefined")
    if total % 2:
        return (kth_smallest_two_sorted_by_key(items1, items2, total // 2 + 1, key),)
    return (
        kth_smallest_two_sorted_by_key(items1, items2, total // 2, key),
        kth_smallest_two_sorted_by_key(items1, items2, total // 2 + 1, key),
    )
