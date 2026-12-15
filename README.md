# Median Variants Through Pólya's Method

A focused companion to the Median of Two Sorted Arrays article in
[`hard-problems-polya`](https://github.com/Hrithikesh-Computer/hard-problems-polya).
It groups synonymous prompts together and studies each genuinely different
task with Pólya's four steps: **Understand, Plan, Carry Out, Look Back**.

## What is here

| Article | Distinct problems |
|---|---|
| [01. Partition and order statistics](articles/01-partition-and-order-statistics.md) | Two sorted arrays, merge baselines, kth selection, ranks, extrema, quantiles, records |
| [02. More sequences and access models](articles/02-many-sequences-and-access-models.md) | `k` arrays, iterators, linked-list-like inputs, remote/distributed rank queries |
| [03. Input order and data quality](articles/03-input-order-and-data-quality.md) | Unsorted, descending, nearly sorted, missing values, frequency counts |
| [04. Weighted and changing data](articles/04-weighted-and-changing-data.md) | Weighted median, repeated updates, sliding windows |
| [05. Approximation and problem boundaries](articles/05-approximation-and-boundaries.md) | Quantile conventions, approximate answers, requirements that must be specified |

## Code and tests

- [`median_partition.py`](median_partition.py): optimal partition solution.
- [`merge_reference.py`](merge_reference.py): simple merge oracle.
- [`median_variants.py`](median_variants.py): representative implementations for the distinct variants.
- [`test_variants.py`](test_variants.py): deterministic and randomized tests.

Run from the repository root:

```text
python -m pip install -e ".[test]"
python -m pytest
```

The implementations use Python's standard library; the optional `test`
dependency installs `pytest`.

## Shared assumptions

Unless an article says otherwise:

- Numeric inputs are ordered ascending and duplicates count as separate
  observations.
- At least one value is present.
- The conventional even-length median is the arithmetic mean of the two
  central values.
- A rank `k` is one-based.

When a variant changes one of these assumptions, the article states the new
contract before choosing an algorithm. Rewordings that preserve the contract
share one implementation; they are not duplicated as separate solutions.
