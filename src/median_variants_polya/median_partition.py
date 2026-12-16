from collections.abc import Iterator
from dataclasses import dataclass
from typing import Literal

from ._numeric import _mean_of_two_ints, _require_sorted


@dataclass(frozen=True, slots=True)
class PartitionStep:
    """One cut decision, including its indices and boundary values.

    >>> step = PartitionStep(1, 1, 1, 1, 3, 2, 4, True, "stop")
    >>> step.direction
    'stop'
    """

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
    """Yield each candidate cut while searching ascending integer arrays.

    At least one array must contain a value. Set ``validate`` to scan both
    inputs before searching.
    >>> [(step.i, step.j) for step in _partition_steps([1, 3], [2], validate=False)]
    [(0, 2), (1, 1)]

    Time is O(1+log(min(m,n)+1)) boundary comparisons, where m and n are the
    array lengths. Validation adds O(m+n) comparisons. The generator keeps O(1)
    search state.
    """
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
    """Return the cut decisions for two ascending integer arrays.

    Duplicates count, and either array may be empty; both cannot be empty.
    >>> [(step.i, step.j) for step in trace_median_sorted_arrays([1, 3], [2])]
    [(0, 2), (1, 1)]

    Time is O(1+log(min(m,n)+1)) boundary comparisons, where m and n are the
    input lengths. Validation adds O(m+n) comparisons. The trace uses
    O(1+log(min(m,n)+1)) space for its saved steps.
    """
    return list(_partition_steps(nums1, nums2, validate=validate))


def find_median_sorted_arrays(
    nums1: list[int],
    nums2: list[int],
    *,
    validate: bool = False,
) -> float:
    """Return the median of two ascending integer arrays.

    Duplicates count; either array may be empty, but not both. The default
    search trusts sorted input; ``validate=True`` checks sorted order.
    >>> find_median_sorted_arrays([1, 3], [2])
    2.0

    Time is O(1+log(min(m,n)+1)) boundary comparisons, where m and n are the
    input lengths; validation changes this to O(m+n). Extra search space is
    O(1). The result must fit a finite float.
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
