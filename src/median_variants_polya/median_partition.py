from collections.abc import Iterator, Sequence
from dataclasses import dataclass
from typing import Literal

from ._numeric import _mean_of_two_ints, _require_sorted

Boundary = int | float
SearchDirection = Literal["left", "right", "stop"]


@dataclass(frozen=True, slots=True)
class PartitionStep:
    """One typed state of the binary search over partition indices."""

    i: int
    j: int
    candidate_count: int
    left1: Boundary
    right1: Boundary
    left2: Boundary
    right2: Boundary
    valid: bool
    direction: SearchDirection


def _partition_steps(nums1: Sequence[int], nums2: Sequence[int]) -> Iterator[PartitionStep]:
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
        valid = left1 <= right2 and left2 <= right1
        direction: SearchDirection = "stop" if valid else ("left" if left1 > right2 else "right")

        yield PartitionStep(
            i=i,
            j=j,
            candidate_count=right - left + 1,
            left1=left1,
            right1=right1,
            left2=left2,
            right2=right2,
            valid=valid,
            direction=direction,
        )

        if valid:
            return
        if left1 > right2:
            right = i - 1
        else:
            left = i + 1
    raise AssertionError("no valid partition found; inputs must be sorted in non-decreasing order")


def trace_median_sorted_arrays(
    nums1: Sequence[int],
    nums2: Sequence[int],
    *,
    validate: bool = False,
) -> list[PartitionStep]:
    """Return each partition decision; set validate=True to check sortedness."""
    if not nums1 and not nums2:
        raise ValueError("the median of two empty arrays is undefined")
    if validate:
        _require_sorted(nums1, "nums1")
        _require_sorted(nums2, "nums2")
    return list(_partition_steps(nums1, nums2))


def find_median_sorted_arrays(
    nums1: Sequence[int],
    nums2: Sequence[int],
    *,
    validate: bool = False,
) -> float:
    """Return the median of two ascending integer arrays.

    Sortedness is a precondition. By default, the search takes
    O(log(min(m, n))) time and O(1) auxiliary space. Set ``validate=True``
    to check both inputs, which adds O(m + n) time.

    Inputs must be integers; floats, including NaN, are not supported. The
    returned median must fit the platform's finite floating-point range.
    """
    if not nums1 and not nums2:
        raise ValueError("the median of two empty arrays is undefined")
    if validate:
        _require_sorted(nums1, "nums1")
        _require_sorted(nums2, "nums2")

    step = next((step for step in _partition_steps(nums1, nums2) if step.valid), None)
    if step is None:
        raise AssertionError("partition search ended without a valid cut")
    if (len(nums1) + len(nums2)) % 2:
        return float(max(step.left1, step.left2))
    return _mean_of_two_ints(max(step.left1, step.left2), min(step.right1, step.right2))
