# 5. Approximation and Problem Boundaries

## Understand

“Approximate median,” “distributed median,” and “median of imperfect data” do
not uniquely specify an algorithm. A usable contract needs more than the word
“approximate” or “distributed.”

For approximation, specify:

- rank error or value error;
- confidence level, if randomized;
- stream size or whether updates continue indefinitely;
- memory budget and merge requirements.

For distributed computation, specify:

- whether partitions are static and sorted;
- available operations (fetch-by-index, count `<= x`, or sequential scan);
- network request and transfer budgets;
- consistency, timeout, and failure behavior.

## Plan

When values are bounded integers and every partition can answer a count query,
exact median selection is possible by binary-searching the value domain. This
has a concrete implementation in this project. For general distributed values,
the contract may instead require rank queries, multi-round selection, or a
merge protocol.

For approximate quantiles, choose a sketch only after the error and merge
requirements are known. KLL-style sketches target rank error; t-digest is
often used when tail accuracy matters. These have different guarantees and
should not be presented as interchangeable exact-median implementations.

## Carry Out

`median_by_distributed_counts` in
[`access_variants.py`](../src/median_variants_polya/access_variants.py) is an exact, executable example
under the bounded-integer/count-query contract. It finds each central rank
with a monotone predicate:

```text
count_at_most(x) >= requested_rank
```

The first integer satisfying that predicate is the selected value. For even
length, the function performs the two required rank selections and averages
them.

No approximate sketch is bundled because selecting one without an error
guarantee, data model, and memory budget would falsely imply that one method
fits every prompt. The earlier categories for equivalent wording, changed
rank, changed input model, and implementation questions are recognition aids,
not separate algorithms.

## Look Back

Exactness depends on the assumptions. A binary search over values works for a
bounded discrete domain and a monotone count operation; it is not an index
partition and is not appropriate for arbitrary unbounded numeric values.
Likewise, an approximate answer is only meaningful with a stated error
measure.

The practical rule is: first name the requested statistic, ordering, duplicate
policy, data-access operations, and resource bound. Then choose an algorithm
whose proof and complexity match that contract.

## Next

Recheck the [problem-recognition catalogue](../docs/problem-recognition.md),
then practice the invariant in [the partition laboratory](../docs/partition-lab.md).
