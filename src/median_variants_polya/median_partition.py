from ._numeric import _mean_of_two_ints


def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    """Return the median of ascending integer arrays in logarithmic time.

    The arrays must be sorted in non-decreasing order. The result is a float,
    so its magnitude must fit the platform's finite floating-point range.
    """
    if not nums1 and not nums2:
        raise ValueError("the median of two empty arrays is undefined")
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
