def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    """Return the median using a straightforward merge for stress testing."""
    if not nums1 and not nums2:
        raise ValueError("the median of two empty arrays is undefined")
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
    n = len(merged)
    if n % 2:
        return float(merged[n // 2])
    return (merged[n // 2 - 1] + merged[n // 2]) / 2.0
