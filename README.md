# Median Variants Through Pólya's Method

A focused study of median and order-statistic variants using Pólya's four
steps: **Understand, Plan, Carry Out, Look Back**. The canonical LeetCode 4
solution and problem notes live in
[`hard-problems-polya`](https://github.com/Hrithikesh-Computer/hard-problems-polya/tree/main/leetcode/0004-median-of-two-sorted-arrays).
This companion keeps an independent partition implementation for comparison
with genuinely different variants.

## Start here

Start with the [canonical LeetCode 4 solution](https://github.com/Hrithikesh-Computer/hard-problems-polya/tree/main/leetcode/0004-median-of-two-sorted-arrays),
then read the [variant study](articles/01-partition-and-order-statistics.md).
Run `python -m pytest` to compare implementations with the
merge reference. For a guided exercise, use the [learning path](docs/learning-path.md);
for changed assumptions, use the [problem-recognition catalogue](docs/problem-recognition.md).

## What is here

| Article | Distinct problems |
|---|---|
| [01. Partition and order statistics](articles/01-partition-and-order-statistics.md) | Partition-search derivation, order statistics, prompt recognition, and variant catalogue |
| [02. More sequences and access models](articles/02-many-sequences-and-access-models.md) | `k` arrays, iterators, linked-list-like inputs, remote/distributed rank queries |
| [03. Input order and data quality](articles/03-input-order-and-data-quality.md) | Unsorted, descending, nearly sorted, missing values, frequency counts |
| [04. Weighted and changing data](articles/04-weighted-and-changing-data.md) | Weighted median, repeated updates, sliding windows |
| [05. Approximation and problem boundaries](articles/05-approximation-and-boundaries.md) | Quantile conventions, approximate answers, requirements that must be specified |

## Code and tests

- [`src/median_variants_polya/`](src/median_variants_polya/): installable implementation package.
- [`api.py`](src/median_variants_polya/api.py): curated public API re-exported by the package.
- [`median_partition.py`](src/median_variants_polya/median_partition.py): independent teaching implementation of partition search.
- [`merge_reference.py`](src/median_variants_polya/merge_reference.py): inspectable full merge and median oracle.
- [`selection_variants.py`](src/median_variants_polya/selection_variants.py): rank, lower/upper medians, prefix elimination, quantile, partition, and key-based selection.
- [`access_variants.py`](src/median_variants_polya/access_variants.py): k-way rank selection, iterables, and count-query selection.
- [`data_quality_variants.py`](src/median_variants_polya/data_quality_variants.py): unsorted, displaced, descending, missing, and frequency inputs.
- [`weighted_variants.py`](src/median_variants_polya/weighted_variants.py): weighted median.
- [`dynamic_variants.py`](src/median_variants_polya/dynamic_variants.py): reference and two-heap dynamic medians, plus sliding windows.
- [`tests/`](tests/): deterministic and randomized tests.

Run from the repository root:

```text
python -m pip install -e ".[test]"
python -m pytest
```

The implementations use Python's standard library; the optional `test`
dependency installs `pytest` and Ruff.

## Project layout

```text
src/median_variants_polya/  # implementation package
tests/                      # deterministic and differential tests
articles/                   # derivations and changed-problem studies
docs/                       # focused learner exercises
```

The package has no runtime dependencies beyond the Python standard library.
The binary-partition solver trusts sorted input by default and takes
`O(log(min(m,n)))` time with `O(1)` auxiliary space. The trace shares the
search and returns typed dictionaries using `O(log(min(m,n)))` output space.
Pass `validate=True` to either function to check sortedness first, adding
`O(m+n)` time.

For learning, the static two-array path progresses from a fully materialized
merge, to partial merge, to recursive kth-rank elimination, and finally to the
shorter-array binary partition.

## Shared assumptions

Unless an article says otherwise:

- Data values are Python integers, inputs are ordered ascending, and duplicates
  count as separate observations. Type annotations define this contract;
  sortedness validation checks order, not value types.
- At least one value is present.
- The conventional even-length median is the arithmetic mean of the two
  central values.
- A rank `k` is one-based.
- Public median functions return `float`; inputs and their final median must
  fit the platform's finite floating-point range.

Floating-point data values, including NaN and infinities, are outside the
contract. `rank_bounds` accepts an integer or floating-point threshold,
including either infinity, but rejects NaN. Record keys may be integers,
floats, or strings when mutually comparable; floating-point NaN keys are
rejected. `quantile_linear` accepts a fraction in `[0, 1]` and rejects NaN.

When a variant changes one of these assumptions, the article states the new
contract before choosing an algorithm. Rewordings that preserve the contract
share one implementation; they are not duplicated as separate solutions.

## Contributing and validation

Every algorithm documents its input contract and complexity. Add focused
examples plus a differential test against a simple reference where possible.
Run pytest and Ruff locally before opening a pull request; CI runs the same
checks on Python 3.12 and 3.13. CI also builds a wheel and smoke-tests the
public package from a fresh virtual environment.

See [CONTRIBUTING.md](CONTRIBUTING.md) for repository-specific variant,
documentation, and validation requirements.
