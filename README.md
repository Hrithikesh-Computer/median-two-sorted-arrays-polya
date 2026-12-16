# Median Variants Through Pólya's Method

This repository teaches median selection as order-statistic reasoning: define
the contract, then preserve ranks while choosing a partition, merge, or count
search. It studies one base problem deeply and shows how changed access,
ordering, weights, updates, or error guarantees require a different method.

## Learn it

Start with the [partition derivation](articles/01-partition-and-order-statistics.md)
for [LeetCode 4](https://leetcode.com/problems/median-of-two-sorted-arrays/).
It develops the two-array contract and the shorter-array partition search.

## Break it

Use the [failure-to-test index](docs/bug-museum.md) to connect common wrong
assumptions to regression tests. Run `python -m pytest` to exercise the
implementations against merge and sorted references.

## Extend it

The [transfer map](docs/transfer-map.md) maps changed contracts to the other
articles. Read [more sequences and access models](articles/02-many-sequences-and-access-models.md),
[input order and data quality](articles/03-input-order-and-data-quality.md),
[weighted and changing data](articles/04-weighted-and-changing-data.md), and
[approximation and problem boundaries](articles/05-approximation-and-boundaries.md).
The [problem-recognition catalogue](docs/problem-recognition.md) is the single
home for prompt families and wording variants.

## Architecture

The package exposes a stable import surface over focused algorithms for distinct input contracts. The binary-partition implementation serves the base two-sorted-array contract; other modules cover selection, access models, data quality, weighted inputs, and changing data. Tests compare implementations with simpler references where applicable.

Source: [`docs/architecture.mmd`](docs/architecture.mmd).

```mermaid
flowchart LR
    subgraph caller["Caller boundary"]
        inputs["Values and selected variant contract"]
    end
    subgraph package["median_variants_polya package"]
        exports["Public exports: __init__.py and api.py"]
        partition["Binary partition search"]
        variants["Selection, access, data-quality, weighted, and dynamic variants"]
        reference["Full-merge reference"]
        numeric["Shared numeric and sortedness helpers"]
        exports --> partition
        exports --> variants
        exports --> reference
        partition --> numeric
        variants --> numeric
    end
    subgraph verification["Local verification and CI boundary"]
        tests["Variant tests and doctests"]
        ci["GitHub Actions: tests, lint, format, wheel smoke test"]
    end
    inputs --> exports
    partition --> tests
    variants --> tests
    reference --> tests
    tests --> ci
```

## Limitations and Non-Goals

- This is an educational library of distinct algorithms, not a single universal median service; each variant has its own input contract.
- The fast partition method trusts the sorted-input promise by default. Its optional validation adds a linear scan; other variants may enforce different conditions.
- The base contract uses ascending integer inputs and finite floating-point median results. It does not define behavior for every numeric type or malformed input.
- The package does not provide persistence, distributed execution, streaming updates from external systems, or production performance guarantees.

## Security

See [SECURITY.md](SECURITY.md) for private vulnerability reporting and [the threat model](docs/threat-model.md) for input, dependency, and repository risks.

## Install and use

For a locked development environment, install GNU Make and uv, then run
`make setup`; use `make test` and `make lint` for the checks. The exact
dependency resolution is recorded in [`uv.lock`](uv.lock).

```text
python -m pip install -e ".[test]"
```

```python
from median_variants_polya import find_median_sorted_arrays, kth_smallest_two_sorted

left = [1, 3]
right = [2, 4]  # Four observations make ranks 2 and 3 central.
median = find_median_sorted_arrays(left, right)
lower = kth_smallest_two_sorted(left, right, 2)  # Ranks are one-based.
upper = kth_smallest_two_sorted(left, right, 3)
assert median == 2.5
assert (lower, upper) == (2, 3)
print(median)
print(lower, upper)
```

Run `python -m pytest`, `python -m ruff check .`, and
`python -m ruff format --check .`. CI tests Python 3.12 and 3.13 and retains
the confirmed wheel-import smoke test.

## Base contract

Data values are ascending integers; duplicates count separately; at least one
value is required. Odd totals return the central value, while even totals
return the mean of the two central values. Ranks are one-based. Public median
results are floats; the inputs and result must fit the platform's finite
floating-point range. These are input promises, not full runtime type checks:
the default partition method does not scan values, and `validate=True` checks
order only. Floating-point data, including NaN and infinities, is outside the
data-value contract. `rank_bounds` accepts integer or float thresholds,
including infinities, but rejects NaN. Record keys may be integers, floats, or
strings when mutually comparable; NaN keys are rejected. `quantile_linear`
accepts `p` in `[0, 1]` and rejects NaN.

The default binary-partition median runs in
`O(1 + log(min(m,n)+1))` time and `O(1)` auxiliary space. Sortedness
validation is opt-in and adds `O(m+n)` time; the trace stores
`O(1 + log(min(m,n)+1))` steps.

See [CONTRIBUTING.md](CONTRIBUTING.md) to add a variant and run project checks.

## Lessons Learned / Trade-offs

- A small change to ordering, access, duplicates, weights, or updates can
  change the contract enough to require a different algorithm.
- The binary partition method is fast because it trusts the sorted-input
  promise; opt-in validation costs linear time, and neither path replaces a
  correctness argument.
- Differential tests against merge or sorted references catch many mistakes,
  but they do not prove every input case or justify performance claims by
  themselves.

See [Engineering Principles](docs/engineering-principles.md),
[ROADMAP.md](ROADMAP.md), and [CHANGELOG.md](CHANGELOG.md) for project
standards and planned work.

## Related Projects

- [hard-problems-polya](https://github.com/Hrithikesh-Computer/hard-problems-polya) provides the broader Pólya-style problem-solving workflow this focused study applies.
- **llm-api-resilience** is a separate, local-only proof of concept for vendor-independent API contracts; it has no public repository link yet.
- [production-agentic-ai](https://github.com/Hrithikesh-Computer/production-agentic-ai/tree/article-crm-local-evidence) extends the portfolio's reliability theme into bounded agent-system architecture and evidence.
