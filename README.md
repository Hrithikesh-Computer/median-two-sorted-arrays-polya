# Median Variants Through Pólya's Method

A focused companion to the Median of Two Sorted Arrays article in
[`hard-problems-polya`](https://github.com/Hrithikesh-Computer/hard-problems-polya).
It groups synonymous prompts together and studies each genuinely different
task with Pólya's four steps: **Understand, Plan, Carry Out, Look Back**.

## Start here

1. Read the [core partition article](articles/01-partition-and-order-statistics.md)
   and work through its derivation.
2. Run `python -m pytest` to compare the optimized selection with reference
   implementations.
3. Use the [learning path](docs/learning-path.md) for a guided exercise, or the
   [problem-recognition catalogue](docs/problem-recognition.md) when the prompt
   changes an assumption.

## What is here

| Article | Distinct problems |
|---|---|
| [01. Partition and order statistics](articles/01-partition-and-order-statistics.md) | Canonical partition solution, order statistics, prompt recognition, and variant catalogue |
| [02. More sequences and access models](articles/02-many-sequences-and-access-models.md) | `k` arrays, iterators, linked-list-like inputs, remote/distributed rank queries |
| [03. Input order and data quality](articles/03-input-order-and-data-quality.md) | Unsorted, descending, nearly sorted, missing values, frequency counts |
| [04. Weighted and changing data](articles/04-weighted-and-changing-data.md) | Weighted median, repeated updates, sliding windows |
| [05. Approximation and problem boundaries](articles/05-approximation-and-boundaries.md) | Quantile conventions, approximate answers, requirements that must be specified |

## Code and tests

- [`src/median_variants_polya/`](src/median_variants_polya/): installable package and public API.
- [Core partition](src/median_variants_polya/median_partition.py): optimized solution and typed search trace.
- [Merge reference](src/median_variants_polya/merge_reference.py): readable baseline and differential oracle.
- [`tests/`](tests/): deterministic, exhaustive, and randomized tests.

Run from the repository root:

```text
python -m pip install -e ".[test]"
python -m pytest
```

The implementations use Python's standard library; the optional `test`
dependency installs `pytest` and Ruff.

## Project layout

```text
src/median_variants_polya/   # public package and focused algorithms
tests/                       # correctness and differential checks
articles/                    # derivations and variant studies
docs/                        # exercises and learning aids
```

The package has no runtime dependencies beyond the Python standard library.
Import from `median_variants_polya`; focused submodules are available for
studying a particular algorithm family.

The binary-partition API assumes sorted inputs and does not scan them by
default: its search is `O(log(min(m,n)))`. Pass `validate=True` to scan-check
sortedness at an additional `O(m+n)` cost. Its trace returns typed
`PartitionStep` records, produced by the same search generator as the solver.

For learning, the static two-array path progresses from a fully materialized
merge, to partial merge, to recursive kth-rank elimination, and finally to the
shorter-array binary partition.

## Shared assumptions

Unless an article says otherwise:

- Integer inputs are ordered ascending and duplicates count as separate
  observations.
- Floating-point inputs (including NaN) are outside the base API contract.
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
checks on Python 3.12 and 3.13 and smoke-tests the built package.

See [CONTRIBUTING.md](CONTRIBUTING.md) for repository-specific variant,
documentation, and validation requirements.
