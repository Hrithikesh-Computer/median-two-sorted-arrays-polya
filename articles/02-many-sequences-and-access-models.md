# 2. More Sequences and Access Models

## Understand

There are several distinct problems hidden behind “two sorted lists”:

- Several random-access arrays can be queried by index.
- Linked lists and iterators may only move forward.
- A file or remote array may support indexed access, but each access has a
  nontrivial I/O or network cost.
- A distributed system may provide count queries on each partition rather
  than the values themselves.

The data structure and access cost are part of the problem statement.

## Plan

For `k` sorted arrays, use a min-heap containing the smallest remaining value
from each non-empty array. Pop in sorted order until the middle rank. This
uses `O(k)` heap space and avoids materializing all values.

For forward-only inputs with known lengths, a two-way merge iterator can stop
at the middle. It uses constant state for two inputs, but may read a linear
number of values. If an iterator's length is unknown and it cannot be rewound,
the exact middle rank is not known until the stream ends; buffering or external
storage is then required.

For bounded integer values split across machines, each partition can answer
`count(values <= x)`. Sum those counts and binary-search the integer value
domain for the first `x` whose count reaches the desired rank.

## Carry Out

The implementations are split by concern:

- [`access_variants.py`](../src/median_variants_polya/access_variants.py) contains:
  - `median_k_sorted_arrays`: heap-based selection across sorted arrays.
  - `kth_smallest_k_sorted_arrays` and `kth_largest_k_sorted_arrays`: one-based
    rank selection across any number of sorted arrays.
  - `median_from_sorted_iterables`: forward merge with caller-supplied lengths.
  - `kth_value_by_distributed_counts` and `median_by_distributed_counts`:
    exact rank search over a bounded integer domain.

A local stand-in for the distributed count service:

```python
values_on_partitions = [[1, 3], [3, 9]]


def count_at_most(pivot: int) -> int:
    return sum(value <= pivot for part in values_on_partitions for value in part)


median = median_by_distributed_counts(count_at_most, 4, 1, 9)
```

The exact result is `3.0`: three observations are at most `3`, making `3`
the first value whose cumulative count reaches either central rank.

The callback represents one aggregate request: each partition counts locally,
then the counts are summed. The real distributed implementation must define
timeouts, retries, stale partitions, and request batching.

## Look Back

The median heap approach costs `O(t log k)` time for `t` values consumed and
`O(k)` space. The k-way rank selectors stop after the requested rank, using
`O(k + r log k)` time and `O(k)` heap space for rank `r`. The forward-only
approach costs `O(t)` comparisons and `O(1)` state for two sources. A
bounded-domain count search needs `O(log(U-L+1))` aggregate count requests per
selected rank, where `[L, U]` is the known integer domain.

The count-query method does not apply directly to arbitrary records, unbounded
floats, or a service that cannot count values at or below a pivot. In those
cases, a rank-selection protocol or a different access contract is required.
Treat every remote read as a request in the cost analysis; RAM comparison
counts alone can be misleading.

## Next

Continue with [input quality and ordering](03-input-order-and-data-quality.md),
then compare [weighted and changing data](04-weighted-and-changing-data.md).
