# 4. Weighted and Changing Data

## Understand

A weighted median is not the ordinary median with decorative weights. Each
value contributes a specified amount of mass. Dynamic and sliding-window
medians add another change: values are inserted or removed between queries.

Define ties explicitly. This project returns the **lower weighted median**:
the first value whose cumulative weight is at least half the total.

## Plan

- **Weighted sorted inputs:** merge by value while accumulating weights. The
  first prefix reaching half the total weight is the lower weighted median.
- **Repeated updates:** maintain an ordered collection so the center can be
  read after each mutation. A sorted Python list is simple, though insertion
  and deletion are `O(n)`.
- **Sliding window:** remove the outgoing value, insert the incoming value,
  then read the center. Two heaps with lazy deletion keep inserts and removals
  logarithmic amortized; a sorted list is useful as a simple baseline.

## Carry Out

[`weighted_variants.py`](../src/median_variants_polya/weighted_variants.py) and
[`dynamic_variants.py`](../src/median_variants_polya/dynamic_variants.py) implement:

- `weighted_median_two_sorted`, with positive integer weights and ascending
  value order.
- `MedianCollection`, with `add`, `remove`, and `median`.
- `TwoHeapMedianCollection`, with lazy deletion and periodic heap rebuilding.
- `sliding_window_medians`, using the two-heap collection.

The sorted-list update pattern is:

```python
index = bisect_left(window, outgoing_value)
window.pop(index)
insort(window, incoming_value)
```

`bisect_left` finds the location in logarithmic comparisons, but Python list
shifts still make insertion and removal linear. The simple code is a useful
reference implementation, not a claim of optimal dynamic performance.

## Look Back

The weighted algorithm is linear in the number of weighted entries when both
inputs are already sorted. Exact-half ties can admit multiple valid weighted
medians; this contract selects the lower value.

For a window of width `w`, the two-heap implementation takes `O(n log w)`
amortized time and `O(w)` space over `n` input values. Lazy deletion
bookkeeping distinguishes stale heap entries from live values; rebuilding
occasionally bounds the accumulation of stale entries. `MedianCollection`
remains the simpler sorted-list oracle, with `O(nw)` total window-update time.

For example, after inserting `2, 9, 4, 7`, the lower heap contains `2, 4`
and the upper heap contains `7, 9`; their roots yield `(4 + 7) / 2 = 5.5`.

Do not use the two-array partition unchanged for repeated updates: it answers
one static query, not a dynamic data-structure problem.

## Next

Compare these tradeoffs with [approximation and problem boundaries](05-approximation-and-boundaries.md),
or return to [the transfer map](../docs/transfer-map.md).
