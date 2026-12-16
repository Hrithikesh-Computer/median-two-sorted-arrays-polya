# 2. More Sequences and Access Models

## Understand

Article 1 solved one problem: two sorted, randomly accessible arrays. Change
the number of sequences or how you can read them, and the problem changes
with it. The access model is part of the problem statement.

**Contract.** Unless stated otherwise, inputs are sorted ascending, duplicates
count separately, values are integers, ranks are one-based, and at least one
value exists in total. Every sequence may be empty, but not all of them. The
count-query methods additionally require values within a declared inclusive
integer domain. Unlike article 1, this article varies both the number of
sequences and the access operations; random access to exactly two arrays is
not a universal assumption. Let `N` denote the combined number of values.

| Access model | What you can do | Typical approach | Cost driver |
| :--- | :--- | :--- | :--- |
| `k` random-access arrays | Index any position | Heap merge, or search values with counts | Values read, or comparisons |
| Linked lists, iterators | Move forward only | Merge forward to the middle rank | Values read |
| File or remote array | Index, but each read is expensive | Minimize reads, not comparisons | I/O or network requests |
| Distributed partitions | Ask each partition for `count(values <= x)` | Binary-search the value domain | Aggregate count requests |

## Plan

**Seen it before?** Yes, from article 1: the median is a specific rank, and a
count of values at or below a value-domain pivot is enough to locate it.

**A tempting shortcut that fails.** Take each array's median, then take the
median of those. For `[1, 2, 3]`, `[100]`, and `[101]`, the individual medians
are `2`, `100`, and `101`, so their median is `100`. The merged order is
`[1, 2, 3, 100, 101]`, whose median is `3`. A median alone does not say how
many values from that array lie below the global middle.

```python
from statistics import median

from median_variants_polya import median_k_sorted_arrays

arrays = [[1, 2, 3], [100], [101]]
shortcut = median([median(array) for array in arrays])
actual = median_k_sorted_arrays(arrays)

assert (shortcut, actual) == (100, 3.0)
print(shortcut, actual)
```

The singleton arrays are deliberately far above the first array; taking the
median of three per-array medians gives each array equal influence regardless
of its length.

**`k` arrays, simplest correct method.** Keep a min-heap holding the smallest
unread value from each non-empty array and pop in sorted order through the
middle rank. The heap uses `O(k)` space rather than materializing an `O(N)`
merged copy. This is a space improvement, not a time improvement: the merge
still takes `O(k + t log(k+1))` to emit `t` values. In this implementation,
sortedness validation also scans all `N` input values first, so total time is
`O(N + k + t log(k+1))`.

**Forward-only inputs.** With known lengths, a two-way merge needs only
constant state for its two current heads and the central values. The
current iterable implementation validates sortedness and the declared lengths,
so it consumes both streams fully; it takes `O(N)` reads and `O(1)` state.
With unknown lengths and no way to rewind, the middle rank is not known until
the end, so an exact result requires buffering, external storage, or a
rereadable source.

**Search the value domain with counts.** For bounded integers, define
`count_at_most(x)` as the number of values `<= x` across all sequences. It is
non-decreasing, so binary-search the domain for the first `x` whose count
reaches the target rank. A selected rank value is always a real data value:
the count only increases at values present in the data. For an even-sized
input, the median is the mean of the two selected values, which need not itself
be a data value.

**One algorithm, two oracles.** The count oracle can be built two ways:

- With *random access*, each array answers using a local binary search
  (`bisect_right`), so `k` arrays cost `O(k log(n+1))` per count query.
- With *distributed partitions*, each partition counts locally and the
  coordinator sums the results.

The rank-search logic is identical; only the cost and location of one count
query differ.

## Carry Out

The implementations live in
[`access_variants.py`](../src/median_variants_polya/access_variants.py):

- `median_k_sorted_arrays`: heap-based selection across sorted arrays.
- `kth_smallest_k_sorted_arrays` and `kth_largest_k_sorted_arrays`: one-based
  rank selection across any number of sorted arrays.
- `median_from_sorted_iterables`: forward merge with caller-supplied lengths.
- `kth_value_by_distributed_counts` and `median_by_distributed_counts`: exact
  rank search over a bounded integer domain.

A local stand-in for the distributed count service:

```python
from median_variants_polya import median_by_distributed_counts

values_on_partitions = [[1, 3], [3, 9]]


def count_at_most(pivot: int) -> int:
    return sum(value <= pivot for part in values_on_partitions for value in part)


# Counts around the selected value show when the central ranks are reached.
assert count_at_most(2) == 1
assert count_at_most(3) == 3

# Arguments: the count oracle, the total number of values (4),
# and the inclusive integer domain [1, 9].
median = median_by_distributed_counts(count_at_most, 4, 1, 9)
print(median)  # 3.0
```

The merged order is `[1, 3, 3, 9]`, so the central ranks are 2 and 3.
`count_at_most(2)` is `1`, below both ranks, while `count_at_most(3)` is `3`,
which reaches both. Both rank searches select `3`, so their mean is `3.0`.

The same search works for random-access arrays by swapping the oracle:

```python
from bisect import bisect_right

from median_variants_polya import median_by_distributed_counts

arrays = [[1, 3], [3, 9]]


def count_at_most(pivot: int) -> int:
    return sum(bisect_right(array, pivot) for array in arrays)


# There are 4 values in the inclusive domain [1, 9].
median = median_by_distributed_counts(count_at_most, 4, 1, 9)
assert median == 3.0
print(median)
```

The same bounded-domain search accepts this local random-access oracle; the
two arrays each answer with `bisect_right`. The distributed callback above
stands for one aggregate request, where partitions count locally and the
counts are summed. A real distributed implementation must also define
timeouts, retries, stale partitions, and request batching.

## Look Back

Let `N` be the total number of values, `k` the number of arrays, `r` the
selected rank, and `t` the number of values emitted by the heap merge. Let `n`
be the longest array and `D = U-L+1` the number of integers in the declared
domain. The current array APIs validate sortedness, which accounts for the
`O(N)` scan in the heap rows.

| Method | Time | Extra space |
| :--- | :--- | :--- |
| Heap median | `O(N + k + t log(k+1))` | `O(k)` |
| Heap rank selection | `O(N + k + r log(k+1))` | `O(k)` |
| Forward merge, two sources | `O(N)` reads | `O(1)` |
| Count search, random access | `O(k log(n+1) · (1 + log D))` per rank | `O(1)` |
| Count search, distributed | `O(1 + log D)` aggregate requests per rank | `O(1)` coordinator state |

An even total needs two central ranks, so the count search runs twice for the
median. The distributed implementation also makes a constant number of
bound-check requests per median call.

The count method does not apply directly to arbitrary records, unbounded
floats, or a service that cannot count values at or below a pivot. Those cases
need a rank-selection protocol or a different access contract. Count every
remote read as a request in the cost analysis, because RAM comparison counts
alone can mislead.

**What carries over from article 1:** the median is a rank, ranks can be
located by counting, and a failed test tells you which way to move. **What
doesn't:** the partition search relied on random access to both arrays and
exactly two of them.

## Next

Previous: [partition and order statistics](01-partition-and-order-statistics.md).
Continue with [input quality and ordering](03-input-order-and-data-quality.md),
then compare [weighted and changing data](04-weighted-and-changing-data.md).
