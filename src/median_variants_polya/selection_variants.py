from __future__ import annotations

from bisect import bisect_left, bisect_right
from collections.abc import Callable, Sequence
from math import ceil, floor, isnan

from ._numeric import _mean_of_two_ints, _require_sorted


def median_by_partial_merge(nums1: Sequence[int], nums2: Sequence[int]) -> float:
    """Visit only through the middle; inputs must be ascending integers."""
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
    """Select a one-based rank from ascending integer arrays by binary-searching a cut."""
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
    """Convert kth-largest to the corresponding one-based kth-smallest rank."""
    total = len(nums1) + len(nums2)
    if not 1 <= k <= total:
        raise ValueError("k must be between 1 and the combined length")
    return kth_smallest_two_sorted(nums1, nums2, total - k + 1)


def kth_smallest_two_sorted_by_elimination(nums1: Sequence[int], nums2: Sequence[int], k: int) -> int:
    """Select a one-based rank by recursively discarding an impossible prefix."""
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
    """Select a one-based kth-largest rank using prefix elimination."""
    total = len(nums1) + len(nums2)
    if not 1 <= k <= total:
        raise ValueError("k must be between 1 and the combined length")
    return kth_smallest_two_sorted_by_elimination(nums1, nums2, total - k + 1)


def median_by_kth_elimination(nums1: Sequence[int], nums2: Sequence[int]) -> float:
    """Find a median by selecting one or both central ranks via prefix elimination."""
    total = len(nums1) + len(nums2)
    if total == 0:
        raise ValueError("the median of two empty arrays is undefined")
    if total % 2:
        return float(kth_smallest_two_sorted_by_elimination(nums1, nums2, total // 2 + 1))
    lower = kth_smallest_two_sorted_by_elimination(nums1, nums2, total // 2)
    upper = kth_smallest_two_sorted_by_elimination(nums1, nums2, total // 2 + 1)
    return _mean_of_two_ints(lower, upper)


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


def lower_median_two_sorted(nums1: Sequence[int], nums2: Sequence[int]) -> int:
    """Return the lower central value; for odd totals it is the ordinary median."""
    total = len(nums1) + len(nums2)
    if total == 0:
        raise ValueError("the median of two empty arrays is undefined")
    return kth_smallest_two_sorted(nums1, nums2, (total + 1) // 2)


def upper_median_two_sorted(nums1: Sequence[int], nums2: Sequence[int]) -> int:
    """Return the upper central value; for odd totals it is the ordinary median."""
    total = len(nums1) + len(nums2)
    if total == 0:
        raise ValueError("the median of two empty arrays is undefined")
    return kth_smallest_two_sorted(nums1, nums2, (total + 2) // 2)


def extremes_two_sorted(nums1: Sequence[int], nums2: Sequence[int]) -> tuple[int, int]:
    """Return minimum and maximum from ascending inputs."""
    if not nums1 and not nums2:
        raise ValueError("at least one value is required")
    _require_sorted(nums1, "nums1")
    _require_sorted(nums2, "nums2")
    first_values = [array[0] for array in (nums1, nums2) if array]
    last_values = [array[-1] for array in (nums1, nums2) if array]
    return min(first_values), max(last_values)


def rank_bounds(nums1: Sequence[int], nums2: Sequence[int], target: int | float) -> tuple[int, int]:
    """Count integer values below and at-or-below a numeric target.

    Finite or infinite integer/float targets are accepted; NaN is undefined.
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
    items: Sequence[object],
    key: Callable[[object], int | float | str],
    name: str,
) -> None:
    previous_key: int | float | str | None = None
    for item in items:
        current_key = key(item)
        if isinstance(current_key, float) and isnan(current_key):
            raise ValueError(f"{name} keys must not be NaN")
        if previous_key is not None and previous_key > current_key:
            raise ValueError(f"{name} must be sorted by key in non-decreasing order")
        previous_key = current_key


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
    fraction = position - floor(position)
    # The weighted form avoids overflowing the intermediate upper - lower.
    return lower * (1.0 - fraction) + upper * fraction


def kth_smallest_two_sorted_by_key(
    items1: Sequence[object],
    items2: Sequence[object],
    k: int,
    key: Callable[[object], int | float | str],
) -> object:
    """Select records by shared integer, float, or string keys.

    Both inputs must be key-sorted, key results must be mutually comparable,
    and floating-point NaN keys are not supported.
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
