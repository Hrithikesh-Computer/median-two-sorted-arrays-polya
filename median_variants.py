from __future__ import annotations

from bisect import bisect_left, insort
from collections.abc import Callable, Iterable, Mapping, Sequence
from heapq import heappop, heappush, merge
from itertools import chain
from math import ceil, floor


def median_by_partial_merge(nums1: Sequence[int], nums2: Sequence[int]) -> float:
    """Visit only through the middle; O(m+n) time and O(1) extra space."""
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
    """Return the one-based kth value by binary-searching a rank partition."""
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
    """Convert a one-based kth-largest request to the corresponding kth-smallest rank."""
    total = len(nums1) + len(nums2)
    if not 1 <= k <= total:
        raise ValueError("k must be between 1 and the combined length")
    return kth_smallest_two_sorted(nums1, nums2, total - k + 1)


def central_values_two_sorted(nums1: Sequence[int], nums2: Sequence[int]) -> tuple[int, ...]:
    """Return one central value for odd length, or both central values for even length."""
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
    """Return the minimum and maximum from non-empty ascending inputs."""
    if not nums1 and not nums2:
        raise ValueError("at least one value is required")
    first_values = [array[0] for array in (nums1, nums2) if array]
    last_values = [array[-1] for array in (nums1, nums2) if array]
    return min(first_values), max(last_values)


def rank_bounds(nums1: Sequence[int], nums2: Sequence[int], target: int) -> tuple[int, int]:
    """Return the counts of combined values strictly less than and at most target."""
    return (
        bisect_left(nums1, target) + bisect_left(nums2, target),
        bisect_left(nums1, target + 1) + bisect_left(nums2, target + 1),
    )


def quantile_linear(nums1: Sequence[int], nums2: Sequence[int], p: float) -> float:
    """Use linear interpolation at position p * (N - 1), a stated quantile convention."""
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


def median_k_sorted_arrays(arrays: Sequence[Sequence[int]]) -> float:
    """Merge only as far as the middle; O((N/2) log k) time and O(k) heap space."""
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
    return float(upper) if total % 2 else (lower + upper) / 2.0


def median_from_sorted_iterables(
    left: Iterable[int],
    right: Iterable[int],
    left_length: int,
    right_length: int,
) -> float:
    """Select by forward-only merge when both iterator lengths are already known."""
    total = left_length + right_length
    if left_length < 0 or right_length < 0 or total == 0:
        raise ValueError("non-negative lengths with at least one value are required")

    middle = total // 2
    lower = upper = 0
    for position, value in enumerate(merge(left, right)):
        if position == middle - 1:
            lower = value
        if position == middle:
            upper = value
            break
    else:
        raise ValueError("an iterator contained fewer values than its declared length")

    return float(upper) if total % 2 else (lower + upper) / 2.0


def median_unsorted(values1: Iterable[int], values2: Iterable[int]) -> float:
    """Sort once, then take the middle; O(N log N) time and O(N) space."""
    values = sorted(chain(values1, values2))
    if not values:
        raise ValueError("the median of two empty inputs is undefined")
    middle = len(values) // 2
    if len(values) % 2:
        return float(values[middle])
    return (values[middle - 1] + values[middle]) / 2.0


def median_k_displaced(values: Sequence[int], max_displacement: int) -> float:
    """Select the middle of a sequence whose items are at most k ranks from sorted order."""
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
    return float(upper) if len(values) % 2 else (lower + upper) / 2.0


def median_with_mixed_directions(
    values1: Sequence[int],
    values2: Sequence[int],
    descending1: bool = False,
    descending2: bool = False,
) -> float:
    """Normalize ascending/descending inputs, then merge through the middle."""
    ascending1 = list(reversed(values1)) if descending1 else values1
    ascending2 = list(reversed(values2)) if descending2 else values2
    return median_by_partial_merge(ascending1, ascending2)


def kth_value_by_distributed_counts(
    count_at_most: Callable[[int], int],
    k: int,
    minimum_value: int,
    maximum_value: int,
) -> int:
    """Binary-search a bounded integer domain using a distributed count(<= x) query."""
    if minimum_value > maximum_value or k < 1:
        raise ValueError("valid integer bounds and a positive rank are required")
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
    """Find an exact median via count queries when all values are bounded integers."""
    if total < 1:
        raise ValueError("total must be positive")
    lower = kth_value_by_distributed_counts(count_at_most, (total + 1) // 2, minimum_value, maximum_value)
    if total % 2:
        return float(lower)
    upper = kth_value_by_distributed_counts(count_at_most, total // 2 + 1, minimum_value, maximum_value)
    return (lower + upper) / 2.0


def kth_smallest_two_sorted_by_key(
    items1: Sequence[object],
    items2: Sequence[object],
    k: int,
    key: Callable[[object], int | float | str],
) -> object:
    """Select by a shared sortable key; for records, return the record at the requested rank."""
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
        else:
            if not i:
                return items2[j - 1]
            if not j:
                return items1[i - 1]
            return items1[i - 1] if key(items1[i - 1]) >= key(items2[j - 1]) else items2[j - 1]
    raise ValueError("inputs must be sorted by key in non-decreasing order")


def central_records_by_key(
    items1: Sequence[object],
    items2: Sequence[object],
    key: Callable[[object], int | float | str],
) -> tuple[object, ...]:
    """Return one central record for odd length, or both for even length."""
    total = len(items1) + len(items2)
    if total == 0:
        raise ValueError("the median of two empty arrays is undefined")
    if total % 2:
        return (kth_smallest_two_sorted_by_key(items1, items2, total // 2 + 1, key),)
    return (
        kth_smallest_two_sorted_by_key(items1, items2, total // 2, key),
        kth_smallest_two_sorted_by_key(items1, items2, total // 2 + 1, key),
    )


def median_ignoring_missing(
    values1: Iterable[int | None],
    values2: Iterable[int | None],
) -> float:
    """Ignore None values by explicit policy, then sort the remaining observations."""
    present = sorted(value for value in chain(values1, values2) if value is not None)
    if not present:
        raise ValueError("no non-missing values are available")
    middle = len(present) // 2
    if len(present) % 2:
        return float(present[middle])
    return (present[middle - 1] + present[middle]) / 2.0


def median_from_frequencies(frequencies: Mapping[int, int]) -> float:
    """Select central ranks from value counts without expanding repeated values."""
    total = sum(frequencies.values())
    if total == 0 or any(count < 0 for count in frequencies.values()):
        raise ValueError("frequencies must be non-negative with a positive total")

    def select(rank: int) -> int:
        for value, count in sorted(frequencies.items()):
            if rank <= count:
                return value
            rank -= count
        raise ValueError("rank exceeds the total frequency")

    middle = total // 2
    if total % 2:
        return float(select(middle + 1))
    return (select(middle) + select(middle + 1)) / 2.0


def weighted_median_two_sorted(
    values1: Sequence[tuple[int, int]],
    values2: Sequence[tuple[int, int]],
) -> int:
    """Return the lower weighted median; each pair is (value, positive integer weight)."""
    if any(weight <= 0 for _, weight in chain(values1, values2)):
        raise ValueError("weights must be positive integers")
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
    raise ValueError("inputs must be sorted by value")


class MedianCollection:
    """Maintain an exact median with a sorted list; updates take O(n) time."""

    def __init__(self) -> None:
        self._values: list[int] = []

    def __len__(self) -> int:
        return len(self._values)

    def add(self, value: int) -> None:
        insort(self._values, value)

    def remove(self, value: int) -> None:
        index = bisect_left(self._values, value)
        if index == len(self._values) or self._values[index] != value:
            raise KeyError(value)
        self._values.pop(index)

    def median(self) -> float:
        if not self._values:
            raise ValueError("the median of an empty collection is undefined")
        middle = len(self._values) // 2
        if len(self._values) % 2:
            return float(self._values[middle])
        return (self._values[middle - 1] + self._values[middle]) / 2.0


def sliding_window_medians(values: Sequence[int], window_size: int) -> list[float]:
    """Use a sorted window; simple O(n * window_size) updates."""
    if not 1 <= window_size <= len(values):
        raise ValueError("window_size must be between 1 and the input length")

    window: list[int] = []
    for value in values[:window_size]:
        insort(window, value)

    def current_median() -> float:
        middle = window_size // 2
        if window_size % 2:
            return float(window[middle])
        return (window[middle - 1] + window[middle]) / 2.0

    result = [current_median()]
    for index in range(window_size, len(values)):
        old_value = values[index - window_size]
        window.pop(bisect_left(window, old_value))
        insort(window, values[index])
        result.append(current_median())
    return result
