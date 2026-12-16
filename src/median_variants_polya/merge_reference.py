from ._numeric import _mean_of_two_ints, _require_sorted


def merge_sorted_arrays(nums1: list[int], nums2: list[int]) -> list[int]:
    """Return every value from two ascending integer arrays in sorted order.

    Duplicates are retained; either input may be empty.
    >>> merge_sorted_arrays([1, 3], [2])
    [1, 2, 3]

    Time is O(m+n) comparisons and copies, where m and n are input lengths.
    The returned list uses O(m+n) space.
    """
    _require_sorted(nums1, "nums1")
    _require_sorted(nums2, "nums2")
    merged: list[int] = []
    i = j = 0
    while i < len(nums1) and j < len(nums2):
        if nums1[i] <= nums2[j]:
            merged.append(nums1[i])
            i += 1
        else:
            merged.append(nums2[j])
            j += 1
    merged.extend(nums1[i:])
    merged.extend(nums2[j:])
    return merged


def median_by_full_merge(nums1: list[int], nums2: list[int]) -> float:
    """Return the median after building the full sorted merge.

    Inputs must be ascending integers and at least one must contain a value.
    >>> median_by_full_merge([1, 3], [2])
    2.0

    Time is O(m+n) comparisons and copies, where m and n are input lengths.
    The merged list uses O(m+n) space.
    """
    if not nums1 and not nums2:
        raise ValueError("the median of two empty arrays is undefined")
    merged = merge_sorted_arrays(nums1, nums2)
    n = len(merged)
    if n % 2:
        return float(merged[n // 2])
    return _mean_of_two_ints(merged[n // 2 - 1], merged[n // 2])


def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    """Return the full-merge median reference result.

    Inputs must be ascending integers and at least one must contain a value.
    >>> find_median_sorted_arrays([1, 3], [2])
    2.0

    Time is O(m+n) comparisons and copies, where m and n are input lengths.
    The merged list uses O(m+n) space.
    """
    return median_by_full_merge(nums1, nums2)
