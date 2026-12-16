# 4. Weighted and Changing Data

## Understand

Article 1 assumes one static query over two sorted arrays. Here, weights change
how many observations each value represents, or values are inserted and
removed between queries.

**Contract.** Values are integers and duplicates count separately. Weighted
inputs are ascending `(value, weight)` pairs with positive integer weights;
at least one pair is required. This article uses the **lower weighted median**:
the first value whose cumulative weight reaches at least half the total
weight. For ordinary dynamic medians, every inserted value has weight one,
ranks are one-based, and an even-sized collection returns the mean of its two
central values. Empty collections have no median; a sliding-window size must
be between one and the input length. Unlike article 1, the data may change,
and weighted ties return a data value rather than the ordinary arithmetic
mean.

## Plan

**A tempting shortcut that fails.** Take the ordinary median of the distinct
listed values and ignore their weights. For `(1, 3)`, `(5, 1)`, and `(7, 1)`,
that shortcut returns `5`, while the lower weighted median is `1`: the three
copies of `1` already reach half of the total weight.

```python
from statistics import median

from median_variants_polya import weighted_median_two_sorted

left = [(1, 3)]
right = [(5, 1), (7, 1)]
shortcut = median([value for value, _ in left + right])
actual = weighted_median_two_sorted(left, right)

assert (shortcut, actual) == (5, 1)
print(shortcut, actual)
```

For already-sorted weighted inputs, merge by value while accumulating weight.
For repeated updates, keep an ordered collection; for a sliding window, remove
the outgoing value and insert the incoming one before reading the median.
A sorted list is a clear baseline, but its insertions and removals shift
`O(w)` values in a window of width `w`.

## Carry Out

[`weighted_variants.py`](../src/median_variants_polya/weighted_variants.py) and
[`dynamic_variants.py`](../src/median_variants_polya/dynamic_variants.py) implement:

- `weighted_median_two_sorted`, with positive integer weights and ascending
  value order.
- `MedianCollection`, with `add`, `remove`, and `median`.
- `TwoHeapMedianCollection`, with lazy deletion and periodic heap rebuilding.
- `sliding_window_medians`, using the two-heap collection.

This sorted-list example starts with the window `[2, 4, 7]`, removes the
outgoing `2`, and adds the incoming `9`:

```python
from bisect import bisect_left, insort
from statistics import median

window = [2, 4, 7]
outgoing_value = 2
incoming_value = 9

index = bisect_left(window, outgoing_value)
window.pop(index)
insort(window, incoming_value)

assert window == [4, 7, 9]
assert median(window) == 7
print(window, median(window))
```

`bisect_left` finds the location in logarithmic comparisons, but Python list
shifts still make insertion and removal linear.

## Look Back

Let `N` be the number of weighted entries, `n` the number of input values,
and `w` the sliding-window width.

| Method | Time and cost driver | Extra space |
| :--- | :--- | :--- |
| Weighted median | `O(N)` validation and merge reads | `O(1)` |
| `MedianCollection` update | `O(w)` list shifts; median read `O(1)` | `O(w)` |
| Two-heap update | `O(log(w+1))` amortized heap operations; stale entries are pruned/rebuilt | `O(w)` |
| Two-heap sliding windows | `O(n log(w+1))` amortized updates | `O(w)` auxiliary + `O(n-w+1)` output |
| Sorted-list sliding-window baseline | `O(nw)` total shifts | `O(w)` |

The weighted algorithm chooses the lower value when a prefix lands exactly at
half the weight. The ordinary dynamic median instead averages the two central
values when the live collection has even size. The two-array partition from
article 1 solves one static query and does not maintain state across updates.

**What carries over from article 1:** duplicates remain observations, and a
median is defined by the central rank or ranks. **What changes:** weights
replace one-observation-per-value, or updates require maintaining those ranks
over time.

## Next

Previous: [input order and data quality](03-input-order-and-data-quality.md).
Compare these tradeoffs with [approximation and problem boundaries](05-approximation-and-boundaries.md),
or return to [the transfer map](../docs/transfer-map.md).
