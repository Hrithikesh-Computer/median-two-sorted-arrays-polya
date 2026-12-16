# 5. Approximation and Problem Boundaries

## Understand

Article 1 assumes two sorted, randomly accessible arrays and asks for an exact
median. This article marks the boundary of that contract: exact count queries
can replace array access in one bounded setting, while approximate methods
need an explicit error guarantee before an algorithm can be selected.

**Contract.** For the exact count-query method, inputs form a non-empty
multiset of integers within a declared inclusive domain; duplicates count
separately, ranks are one-based, and an even total returns the mean of the two
central values. The caller supplies the exact positive total. The count oracle
must return exact counts for values at most a given integer, with zero below
the minimum and the supplied total at the maximum. Invalid totals or bounds
raise `ValueError`. This differs from article 1: the service need not expose
two sorted arrays or random access. Approximation is not one additional input
type; its guarantee must be defined before choosing a method.

For an approximate result, specify:

- rank error or value error;
- confidence level, if the method is randomized;
- whether the stream is finite or continues to receive updates;
- memory budget and whether summaries must be mergeable.

For a distributed exact result, specify the available operation (such as
fetch-by-index, count `<= x`, or sequential scan), request and transfer
budgets, consistency, timeouts, retries, and partition failures.

## Plan

**A tempting shortcut that fails.** Return a pivot as soon as its count reaches
the requested rank. For `[1, 4, 9]`, `count_at_most(5)` reaches rank 2, but `5`
is not the second value; the exact answer is `4`. A count reaching the rank
only says the pivot is at or above the selected value.

```python
from median_variants_polya import median_by_distributed_counts

values = [1, 4, 9]


def count_at_most(pivot: int) -> int:
    return sum(value <= pivot for value in values)


# There are 3 values in [1, 9]; rank 2 is the target and 5 is a trial pivot.
shortcut = 5 if count_at_most(5) >= 2 else None
exact = median_by_distributed_counts(count_at_most, 3, 1, 9)

assert count_at_most(5) == 2
assert (shortcut, exact) == (5, 4.0)
print(shortcut, exact)
```

For bounded integer values, the exact implementation searches for the first
domain value whose count reaches the rank. Article 2 explains that search and
compares local random-access and distributed count oracles. For general
distributed values, a rank-selection protocol or merge contract is needed.

## Carry Out

[`median_by_distributed_counts`](../src/median_variants_polya/access_variants.py)
implements the exact bounded-domain case. For domain width
`D = maximum_value - minimum_value + 1`, each rank takes
`O(1 + log D)` aggregate count requests and `O(1)` coordinator space. An even
total needs two rank searches; this request count excludes work inside each
count callback. No approximate sketch is bundled: without a stated error
guarantee, data model, and memory budget, adding one would imply that an
unspecified method fits every prompt.

## Look Back

The exact count search depends on a bounded discrete domain and a monotone
count oracle; it is not the index-partition search from article 1. An
approximate answer is only meaningful when its error measure and operating
constraints are part of the contract.

**What carries over from article 1:** ranks and a monotone decision can locate
the requested middle. **What does not:** the partition invariant relied on
two sorted arrays and indexed boundary values; a count oracle searches a value
domain instead.

## Next

Previous: [weighted and changing data](04-weighted-and-changing-data.md).

This is the final article. Revisit
[more sequences and access models](02-many-sequences-and-access-models.md) for
the exact bounded-count method, or use the
[problem-recognition catalogue](../docs/problem-recognition.md).
