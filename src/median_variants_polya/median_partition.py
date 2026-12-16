from collections.abc import Iterator
from dataclasses import dataclass
from typing import Literal

from ._numeric import _mean_of_two_ints, _require_sorted


@dataclass(frozen=True, slots=True)
class PartitionStep:
    i: int
    j: int
    candidate_count: int
    left1: int | float
    right1: int | float
    left2: int | float
    right2: int | float
    valid: bool
    direction: Literal["stop", "left", "right"]


def _partition_steps(
    nums1: list[int],
    nums2: list[int],
    *,
    validate: bool,
) -> Iterator[PartitionStep]:
    if not nums1 and not nums2:
        raise ValueError("the median of two empty arrays is undefined")
    if validate:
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
        valid = left1 <= right2 and left2 <= right1
        direction: Literal["stop", "left", "right"] = "stop" if valid else ("left" if left1 > right2 else "right")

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


def trace_median_sorted_arrays(
    nums1: list[int],
    nums2: list[int],
    *,
    validate: bool = False,
) -> list[PartitionStep]:
    """Return each partition-search decision for two sorted integer arrays.

    Sortedness is a caller precondition. Set ``validate=True`` to check it at
    an additional O(m+n) cost.
    """
    return list(_partition_steps(nums1, nums2, validate=validate))


def find_median_sorted_arrays(
    nums1: list[int],
    nums2: list[int],
    *,
    validate: bool = False,
) -> float:
    """Return the median of two ascending integer arrays.

    The default search takes O(1 + log(min(m, n) + 1)) time and O(1)
    auxiliary space.
    Sortedness is a caller precondition; ``validate=True`` checks both arrays
    first at an additional O(m+n) cost. The result is a float, so its
    magnitude must fit the platform's finite floating-point range.
    """
    total_length = len(nums1) + len(nums2)
    for step in _partition_steps(nums1, nums2, validate=validate):
        if not step.valid:
            continue

        left_middle = max(step.left1, step.left2)
        if not isinstance(left_middle, int):
            raise AssertionError("a non-empty left partition must contain an input value")
        if total_length % 2:
            return float(left_middle)

        right_middle = min(step.right1, step.right2)
        if not isinstance(right_middle, int):
            raise AssertionError("a non-empty right partition must contain an input value")
        return _mean_of_two_ints(left_middle, right_middle)

    raise AssertionError("partition search failed for sorted inputs")
