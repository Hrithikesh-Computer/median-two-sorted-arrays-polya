from ._numeric import _mean_of_two_ints, _require_sorted


def trace_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> list[dict[str, int | float | str | bool]]:
    """Trace the partition-search decisions without changing the median contract."""
    if not nums1 and not nums2:
        raise ValueError("the median of two empty arrays is undefined")
    _require_sorted(nums1, "nums1")
    _require_sorted(nums2, "nums2")
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1

    m, n = len(nums1), len(nums2)
    left, right = 0, m
    trace: list[dict[str, int | float | str | bool]] = []
    while left <= right:
        i = (left + right) // 2
        j = (m + n + 1) // 2 - i
        left1 = nums1[i - 1] if i else float("-inf")
        right1 = nums1[i] if i < m else float("inf")
        left2 = nums2[j - 1] if j else float("-inf")
        right2 = nums2[j] if j < n else float("inf")
        valid = left1 <= right2 and left2 <= right1
        direction = "stop" if valid else ("left" if left1 > right2 else "right")

        trace.append(
            {
                "i": i,
                "j": j,
                "candidate_count": right - left + 1,
                "left1": left1,
                "right1": right1,
                "left2": left2,
                "right2": right2,
                "valid": valid,
                "direction": direction,
            }
        )

        if valid:
            break
        if left1 > right2:
            right = i - 1
        else:
            left = i + 1
    return trace


def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    """Return the median of ascending integer arrays in logarithmic time.

    The arrays must be sorted in non-decreasing order. The result is a float,
    so its magnitude must fit the platform's finite floating-point range.
    """
    if not nums1 and not nums2:
        raise ValueError("the median of two empty arrays is undefined")
    _require_sorted(nums1, "nums1")
    _require_sorted(nums2, "nums2")
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1

    m, n = len(nums1), len(nums2)
    left, right = 0, m
    while left <= right:
        i = (left + right) // 2
        j = (m + n + 1) // 2 - i

        left1 = nums1[i - 1] if i else float("-inf")
        right1 = nums1[i] if i < m else float("inf")
        left2 = nums2[j - 1] if j else float("-inf")
        right2 = nums2[j] if j < n else float("inf")

        if left1 <= right2 and left2 <= right1:
            if (m + n) % 2:
                return float(max(left1, left2))
            return _mean_of_two_ints(max(left1, left2), min(right1, right2))
        if left1 > right2:
            right = i - 1
        else:
            left = i + 1
    raise ValueError("arrays are not sorted or not valid")
