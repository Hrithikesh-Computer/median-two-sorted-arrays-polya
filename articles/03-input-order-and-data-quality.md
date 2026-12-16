# 3. Input Order and Data Quality

## Understand

Article 1 assumes two ascending arrays. This article changes that promise:
values may be unsorted, descending, nearly sorted, represented as records,
missing, or compressed into frequencies.

**Contract.** Values are integers unless records are selected by a key.
Duplicates count as separate observations; ranks are one-based, and the
ordinary even-length median averages its two central values. At least one
usable observation is required. Unlike article 1, sorted ascending input is
not a universal precondition; each method below requires its own promise.

- `None` is ignored only by `median_ignoring_missing`; it is not imputed.
- `median_k_displaced` requires the caller's maximum-displacement bound to be
  true. The function does not verify it.
- Record selection returns central records, not an average. Equal keys are
  allowed; use a tie-breaker in the key if record identity must be determined.
- Frequency counts must be non-negative integers with a positive total.

Empty input, all-missing input, and zero-total frequency maps raise
`ValueError`.

## Plan

**A tempting shortcut that fails.** Treat a nearly sorted sequence as fully
sorted, or use `d=0` without proving the displacement bound. For
`[2, 1, 3, 5, 4, 6]`, the true median is `3.5`; the implementation returns
`4.0` under the false `d=0` promise. The sequence does satisfy `d=1`, which is
the bound needed by the heap selection method.

The method must match the input promise. Sorting handles arbitrary order.
Reversing a descending input restores ascending order. A bounded heap can
select from a sequence only when its displacement guarantee is known. A key
defines record order; a missing-value policy defines which observations count;
and a frequency map uses cumulative counts instead of expanding duplicates.

For displacement `d`, before emitting sorted position `p`, the next value must
be among the first `p+d+1` input items. A min-heap over that prefix therefore
finds the next value. The median implementation stops after the central rank
or ranks; it does not restore the full sequence.

## Carry Out

[`data_quality_variants.py`](../src/median_variants_polya/data_quality_variants.py)
implements sorting, mixed directions, bounded-displacement selection,
missing-value filtering, and frequency counts.
[`selection_variants.py`](../src/median_variants_polya/selection_variants.py)
implements key-based rank selection and central-record selection.

The following values are within one position of their sorted positions.
`d=0` is deliberately incorrect; `d=1` is the valid bound:

```python
from median_variants_polya import median_k_displaced, median_unsorted

values = [2, 1, 3, 5, 4, 6]
sorted_positions = {value: index for index, value in enumerate(sorted(values))}
assert all(abs(sorted_positions[value] - index) <= 1 for index, value in enumerate(values))

assumed_sorted = median_k_displaced(values, 0)
bounded_heap = median_k_displaced(values, 1)
sort_reference = median_unsorted(values, [])

assert (assumed_sorted, bounded_heap, sort_reference) == (4.0, 3.5, 3.5)
print(assumed_sorted, bounded_heap, sort_reference)
```

The output exposes the failed assumption: a plausible-looking heap result is
wrong when the supplied displacement bound is false.

## Look Back

Let `N` be the number of input values, `M` the number remaining after ignoring
missing values, `R` the number of values in inputs explicitly reversed, and
`u` the number of distinct frequency keys. For a displacement bound `d`, let
`h = min(N,d+1)` be the heap capacity and
`q = min(N,floor(N/2)+d+1)` the number of values pushed before the median is
selected. For key-sorted records, let `m` and `n` be the array lengths.

| Input promise | Method | Time and cost driver | Extra space |
| :--- | :--- | :--- | :--- |
| Arbitrary order, optionally ignoring `None` | `median_unsorted` / `median_ignoring_missing` | `O(N log N)` worst-case sorting time | `O(N)` |
| Ascending or descending arrays | `median_with_mixed_directions` | `O(N)` validation and reads | `O(R)` reversed copies |
| Maximum displacement `d` | `median_k_displaced` | `O(q log(h+1))` heap operations | `O(h)` |
| Arrays sorted by record key | `kth_smallest_two_sorted_by_key` / `central_records_by_key` | `O(m+n)` key calls for validation; then `O(1 + log(min(m,n)+1))` partition probes | `O(1)` |
| Frequency map with `u` distinct keys | `median_from_frequencies` | `O(u log u)` to sort keys, then a cumulative scan | `O(u)` |

`median_with_mixed_directions` copies only arrays marked descending; its
partial merge still validates the full inputs, so it remains linear time.
Key-based selection also validates both arrays before its partition search,
which is why its total cost is linear rather than logarithmic. The bounded
heap reads only the prefix needed to reach the middle, but its worst-case work
can still be linear when `d` is large.

**What carries over from article 1:** duplicates remain observations, and the
ordinary median is determined by the central rank or ranks. **What does not:**
the two-array partition search cannot be applied unchanged when its ascending
input precondition is absent.

For broader prompt families, see the
[problem-recognition catalogue](../docs/problem-recognition.md).

## Next

Previous: [more sequences and access models](02-many-sequences-and-access-models.md).
Continue with [weighted and changing data](04-weighted-and-changing-data.md).
