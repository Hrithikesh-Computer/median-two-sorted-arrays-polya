# 1. Partition and Order Statistics

## Understand

The base task supplies two ascending arrays and asks for the median of their
combined multiset. The arrays need not be merged, and duplicate occurrences
remain distinct. An even total returns the mean of the two central values.

Many interview phrasings are this same task: “find the middle of the virtual
merge,” “find the central order statistic,” and “find the 50th percentile”
(when its convention matches the median). The wording does not change the
algorithm; a changed output rank or percentile convention does.

## Plan

Start with two-pointer merging. It is an easy correctness reference and takes
`O(m+n)` time. If only the central ranks are needed, stop the merge at the
middle; this keeps `O(1)` extra space but remains linear in the number of
values visited.

For the logarithmic solution, binary-search the cut in the shorter array. If
the cut contributes `i` values from the shorter array, the other cut is forced
by the desired left-side size:

```text
left_size = (m + n + 1) // 2
j = left_size - i
```

The cut is valid exactly when `left1 <= right2` and `left2 <= right1`. A
violated inequality indicates which way to move `i`. The cuts are monotonic,
so half the candidates can be discarded after each check.

For example, with `[1, 4, 7]` and `[2, 3, 8, 9]`, the combined left side
needs four values. A cut at `i = 2`, `j = 2` gives left boundary values `4`
and `3`, and right boundary values `7` and `8`. Both cross-boundary
inequalities hold, so the odd-length median is `max(4, 3) = 4`.

## Carry Out

The production implementation is
[`median_partition.py`](../median_partition.py). The core loop is:

```python
i = (low + high) // 2
j = (m + n + 1) // 2 - i
left1 = nums1[i - 1] if i else float("-inf")
right1 = nums1[i] if i < m else float("inf")
left2 = nums2[j - 1] if j else float("-inf")
right2 = nums2[j] if j < n else float("inf")

if left1 <= right2 and left2 <= right1:
    # Median is max(left1, left2), and also min(right1, right2) if even.
    ...
elif left1 > right2:
    high = i - 1
else:
    low = i + 1
```

[`merge_reference.py`](../merge_reference.py) contains the simple baseline.
[`selection_variants.py`](../selection_variants.py) implements the partial merge,
`kth_smallest_two_sorted`, `kth_largest_two_sorted`,
`central_values_two_sorted`, `rank_bounds`, `extremes_two_sorted`, and
`quantile_linear`.

For the `k`th smallest value, use a cut with exactly `k` values on its left.
For the `k`th largest, convert to the one-based smallest rank `N-k+1`. The
lower and upper medians and the central pair are ordinary rank queries.

For a rank query, `rank_bounds` returns the number of values strictly less than
the target and the number less than or equal to it. The difference is the
target's multiplicity. For min/max, inspect the first/last values of each
ascending input; do not run a median algorithm.

Quantiles require an explicit convention. `quantile_linear` uses position
`p * (N - 1)`, then linearly interpolates between the neighboring ranks. It is
not interchangeable with every statistical package's percentile definition.

For records, there is no meaningful arithmetic average. Use the record's
ordering key to select a central record or the two central records:
`central_records_by_key` provides that behavior.
If keys tie, either tied record can satisfy the selected rank; callers
needing stable tie-breaking should include a unique secondary key.

## Look Back

The partition is correct because each input is already sorted internally and
the two cross-boundary inequalities order the two halves globally. The left
side contains the required number of values, so its maximum is the odd-length
median. For even length, average that maximum with the minimum on the right.

| Method | Time | Extra space |
|---|---:|---:|
| Full merge reference | `O(m+n)` | `O(m+n)` |
| Partial merge | `O(m+n)` worst case | `O(1)` |
| Binary-search partition | `O(log(min(m,n)+1))` | `O(1)` |
| One rank via partition | `O(log(min(m,n)+1))` | `O(1)` |

The main failure cases are empty combined input, an incorrect complementary
cut, and confusing one-based ranks with zero-based indices. The tests compare
the optimized method with the merge oracle on seeded random inputs.
