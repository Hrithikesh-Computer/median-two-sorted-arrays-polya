# Median Variants Through Pólya's Method

A focused companion to the Median of Two Sorted Arrays article in
[`hard-problems-polya`](https://github.com/Hrithikesh-Computer/hard-problems-polya).
It groups synonymous prompts together and studies each genuinely different
task with Pólya's four steps: **Understand, Plan, Carry Out, Look Back**.

## What is here

| Article | Distinct problems |
|---|---|
| [01. Partition and order statistics](articles/01-partition-and-order-statistics.md) | Canonical partition solution, order statistics, prompt recognition, and variant catalogue |
| [02. More sequences and access models](articles/02-many-sequences-and-access-models.md) | `k` arrays, iterators, linked-list-like inputs, remote/distributed rank queries |
| [03. Input order and data quality](articles/03-input-order-and-data-quality.md) | Unsorted, descending, nearly sorted, missing values, frequency counts |
| [04. Weighted and changing data](articles/04-weighted-and-changing-data.md) | Weighted median, repeated updates, sliding windows |
| [05. Approximation and problem boundaries](articles/05-approximation-and-boundaries.md) | Quantile conventions, approximate answers, requirements that must be specified |

## Code and tests

- [`src/median_variants_polya/`](src/median_variants_polya/): installable implementation package.
- [`api.py`](src/median_variants_polya/api.py): curated public API re-exported by the package.
- [`median_partition.py`](src/median_variants_polya/median_partition.py): optimal partition solution.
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

## Architecture

```text
src/
  median_variants_polya/       # installable package
    __init__.py                 # public API
    api.py                      # curated re-exports
    _numeric.py                 # shared overflow-safe midpoint arithmetic
    median_partition.py         # core logarithmic solution
    merge_reference.py          # full-merge example and correctness oracle
    selection_variants.py       # ranks, elimination, quantiles, partition
    access_variants.py          # iterables, many arrays, count queries
    data_quality_variants.py    # input-order and missing-data policies
    weighted_variants.py        # weighted order statistics
    dynamic_variants.py         # mutable and windowed medians
  *_variants.py                 # legacy import shims
  median_partition.py           # legacy import shim
  merge_reference.py            # legacy import shim
tests/                          # behavior and differential tests
articles/                       # explanations linked to implementation
```

The `src/` layout ensures tests and local tooling exercise the same installed
package that downstream users import. `median_variants_polya` is the stable
package boundary: `__init__.py` exposes the curated API from `api.py`, which
gathers functions from focused algorithm modules. The algorithms remain
organized by input and update model; `tests/` validates the public API and
reference implementations, while `articles/` provides the explanatory layer.
The package has no runtime dependencies beyond the Python standard library.

For learning, the static two-array path progresses from a fully materialized
merge, to partial merge, to recursive kth-rank elimination, and finally to the
shorter-array binary partition.

The original top-level module imports remain available as small compatibility
shims. New code should import from `median_variants_polya` (or its focused
submodules); the shims are retained to avoid breaking existing scripts.

## Shared assumptions

Unless an article says otherwise:

- Numeric inputs are ordered ascending and duplicates count as separate
  observations.
- At least one value is present.
- The conventional even-length median is the arithmetic mean of the two
  central values.
- A rank `k` is one-based.
- Public median functions return `float`; inputs and their final median must
  fit the platform's finite floating-point range.

When a variant changes one of these assumptions, the article states the new
contract before choosing an algorithm. Rewordings that preserve the contract
share one implementation; they are not duplicated as separate solutions.

## Contributing and validation

Every algorithm documents its input contract and complexity. Add focused
examples plus a differential test against a simple reference where possible.
Run pytest and Ruff locally before opening a pull request; CI runs the same
checks on Python 3.12 and 3.13.
