# 3. Input Order and Data Quality

## Understand

The standard partition algorithm requires both arrays to be ascending under
the same ordering. A prompt that changes sortedness, ordering direction,
record type, or missing-value policy is a different contract.

## Plan

- **Unsorted data:** sorting is the simplest exact baseline, `O(N log N)`.
- **Descending data:** reverse each descending input to restore ascending
  order; this takes linear time and additional storage for the reversed view.
- **Nearly sorted data:** a heap of size `d+1` can restore order when each
  element is at most `d` positions from its final sorted position. This is a
  specific promise, not a generic fix for corrupted data.
- **Records:** compare a specified key and return central records; averaging
  records is undefined.
- **Missing values:** define whether to ignore, impute, or reject them before
  computing the median.
- **Frequency tables:** use cumulative counts to reach the central ranks
  without expanding repeated values.

## Carry Out

The representative implementations are in
[`data_quality_variants.py`](../src/median_variants_polya/data_quality_variants.py):

- `median_unsorted` sorts the combined values.
- `median_with_mixed_directions` reverses inputs indicated as descending.
- `median_k_displaced` uses a heap for a sequence with a stated maximum
  displacement.
- `kth_smallest_two_sorted_by_key` and `central_records_by_key` select records
  from arrays ordered by a shared key.
- `median_ignoring_missing` explicitly ignores `None`.
- `median_from_frequencies` accumulates counts in key order.

For an element that is at most one position from sorted order, a min-heap needs
only the next two candidates before emitting the next value. The general
`d`-displaced implementation uses a heap of at most `d+1` candidates and
consumes only through the middle.

For `[2, 1, 3, 5, 4, 6]` with `d = 1`, the heap emits `1, 2, 3, 4` before
stopping. Those are exactly the two central ranks, so their mean is `3.5`;
there is no need to order the remaining suffix.

## Look Back

The implementation must not silently invent data-cleaning rules. Ignoring
missing values changes the population; weighted or repeated observations
change the rank counts; record keys can tie; and “nearly sorted” must define a
bound. The code names these policies so the caller can see the assumption.

| Input promise | Central idea | Typical cost |
|---|---|---:|
| Unsorted | Sort, then inspect the center | `O(N log N)` time, `O(N)` space |
| One/both descending | Reverse then partial merge | `O(N)` time and copied values |
| At most `d` positions displaced | Bounded min-heap | `O((N/2+d) log(min(N,d+1)))` time, `O(min(N,d+1))` space |
| Sorted by key | Partition using key comparisons | `O(log(min(m,n)))` key comparisons |
| Frequency counts | Cumulative rank scan | `O(u log u)` for `u` distinct values |

## Next

Return to [the recognition catalogue](../docs/problem-recognition.md) to
classify whether the contract changed, or continue to
[weighted and changing data](04-weighted-and-changing-data.md).
