# Median of Two Sorted Arrays

The base problem is to find the middle of two sorted arrays without building
their full merged copy. The key is to search for a rank-preserving cut, not
for the median value.

## 1. Understand

**Contract.** Both inputs are ascending integer arrays; equal values count as
separate observations. Either array may be empty, but not both. Ranks are
one-based. An odd total returns its single central value; an even total returns
the arithmetic mean of its two central values. The public median returns a
`float`, so its magnitude must fit the platform's finite floating-point range.
Sortedness is a precondition unless `validate=True` is requested.

For a total of `N` values, the one-based central ranks are `(N+1)//2` and
`(N+2)//2`; they coincide for odd `N` and are adjacent for even `N`.

This is the series' base contract. Later articles will state when they change
the number of inputs, access model, ordering, or statistic.

The median is the central rank or ranks in the logical merged order; duplicate
values are not removed. For example, `[1, 3]` and `[2]` have median `2.0`:

```python
from median_variants_polya import find_median_sorted_arrays

print(find_median_sorted_arrays([1, 3], [2]))
```

## 2. Plan

A full merge is a simple baseline: compare and copy all `m+n` values, taking
`O(m+n)` time and `O(m+n)` extra space.

A tempting shortcut is to average the individual array medians. For
`[1, 2, 3]` and `[4, 5, 6, 7]`, that gives `3.75`, but the merged order is
`[1, 2, 3, 4, 5, 6, 7]` and its median is `4.0`. The individual medians do
not tell us how many values from each array precede the combined middle rank.

```python
from statistics import median

from median_variants_polya import find_median_sorted_arrays

left = [1, 2, 3]
right = [4, 5, 6, 7]
shortcut = (median(left) + median(right)) / 2
actual = find_median_sorted_arrays(left, right)

assert (shortcut, actual) == (3.75, 4.0)
print(shortcut, actual)
```

Instead, swap the arrays if needed so `nums1` is shorter, and let `m` and `n`
be their lengths. If the left partition needs `L = (m+n+1)//2` values, choose
a cut `i` in `nums1`; the complementary cut is forced to be `j = L-i` in
`nums2`. Search only `i`.

The cut is valid exactly when both cross-boundary inequalities hold:
`left1 <= right2` and `left2 <= right1`. Missing edge values act like
`-inf` on the left and `+inf` on the right, so empty sides use the same checks.

| Failed check | What it means | Move the `nums1` cut |
| :--- | :--- | :--- |
| `left2 > right1` | Too few `nums1` values are on the left | Right |
| `left1 > right2` | Too many `nums1` values are on the left | Left |

As `i` increases, `left1` rises and `right2` falls. Thus a cut that is too far
right stays too far right at every larger `i`; a cut too far left stays too
far left at every smaller `i`. The violations are monotone, so binary search
can discard half the candidate cuts after each failed check.

## 3. Carry Out

At a valid cut, the largest value on the left is the median for an odd total.
For an even total, average that value with the smallest value on the right.
The following input is chosen so the first cut is too far left and the next
cut is valid; the trace verifies the boundary values and movement:

```python
from median_variants_polya import find_median_sorted_arrays, trace_median_sorted_arrays

nums1 = [1, 2, 3, 10]
nums2 = [4, 5, 6, 7, 8]
trace = trace_median_sorted_arrays(nums1, nums2)
decisions = [(step.i, step.j, step.valid, step.direction) for step in trace]

assert decisions == [(2, 3, False, "right"), (3, 2, True, "stop")]
assert (trace[0].left2, trace[0].right1) == (6, 3)
assert (trace[1].left1, trace[1].left2) == (3, 5)
assert find_median_sorted_arrays(nums1, nums2) == 5.0
print(decisions)
print(find_median_sorted_arrays(nums1, nums2))
```

The first attempt has `left2 = 6 > right1 = 3`, so move `i` right. At the
second cut, both boundary checks hold and the largest value on the left is
`5`; the odd-length median is `5.0`.

The implementations are in [`median_partition.py`](../src/median_variants_polya/median_partition.py).
The [full-merge reference](../src/median_variants_polya/merge_reference.py)
and [rank-selection variants](../src/median_variants_polya/selection_variants.py)
provide comparison implementations.

## 4. Look Back

| Method | Cost driver | Time | Extra space |
| :--- | :--- | :--- | :--- |
| Full merge | Compare and copy all values | `O(m+n)` | `O(m+n)` |
| Partition, default | Boundary reads and comparisons | `O(1 + log(min(m,n)+1))` | `O(1)` |
| Partition with `validate=True` | Sortedness scan plus cut search | `O(m+n)` | `O(1)` |
| Partition trace | Cut search and stored steps | `O(1 + log(min(m,n)+1))` | `O(1 + log(min(m,n)+1))` |

The default partition search trusts sorted input; validation adds a full
`O(m+n)` scan. The trace stores its decisions, unlike the median function,
which keeps constant auxiliary state. The repository test suite includes
seeded differential cases against the full-merge reference, plus empty-side
and duplicate cases.

**What later articles carry over from this base:** the median is a rank, and
the even-length convention uses both central ranks. **What may not carry over:**
the two-array partition search depends on two sorted, random-access inputs.
For failures mapped to regression tests, use the
[common-failures index](../docs/bug-museum.md); for changed assumptions, use
the [problem-recognition catalogue](../docs/problem-recognition.md).

## Next

Continue with [more sequences and access models](02-many-sequences-and-access-models.md).
