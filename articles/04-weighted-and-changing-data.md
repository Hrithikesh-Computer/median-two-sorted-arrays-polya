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
  then read the center. For large windows, use two heaps with lazy deletion or
  an order-statistics tree instead of a flat sorted list.

## Carry Out

[`median_variants.py`](../median_variants.py) implements:

- `weighted_median_two_sorted`, with positive integer weights and ascending
  value order.
- `MedianCollection`, with `add`, `remove`, and `median`.
- `sliding_window_medians`, using a sorted list for clarity.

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

For a window of width `w`, the included sorted-list implementation takes
`O(nw)` time and `O(w)` space over `n` input values. A two-heap implementation
can support online median queries in logarithmic update time, but deletions
need bookkeeping to distinguish stale heap entries from live values.

Do not use the two-array partition unchanged for repeated updates: it answers
one static query, not a dynamic data-structure problem.
