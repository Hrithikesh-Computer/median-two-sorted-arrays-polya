# Median Variants Through Pólya's Method

[![Tests](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/workflows/tests.yml/badge.svg)](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/workflows/tests.yml)
[![Security](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/workflows/security.yml/badge.svg)](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/workflows/security.yml)
[![CodeQL](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/workflows/security.yml/badge.svg?job=codeql)](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/workflows/security.yml)

Median selection is not one algorithm: this study explores contract-specific
median and order-statistic variants, with differential tests against simpler
merge or sorted references.

**At a glance**
- **Is:** an educational study of how changing the input contract changes the
  right median-selection method.
- **Is not:** a universal algorithm, hosted service, or production performance
  guarantee.

```sh
uv sync --locked --extra test
uv run --locked --extra test python -m pytest
uv run --locked --extra test python scripts/demo.py
uv run --locked --extra test python scripts/benchmark_base.py
```

## Package release

The `median-variants-polya` distribution is configured for PyPI Trusted
Publishing, but it has not been published. After a reviewed GitHub Release,
install it with `python -m pip install median-variants-polya`.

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

The optional benchmark compares the base partition method with a full-merge
reference on deterministic inputs. Its timings are local observations, not a
portable performance guarantee or a comparison of every variant.

## Architecture

The package exposes a stable import surface over focused algorithms for distinct input contracts. The binary-partition implementation serves the base two-sorted-array contract; other modules cover selection, access models, data quality, weighted inputs, and changing data. Tests compare implementations with simpler references where applicable.

Caller-supplied values and contract declarations are untrusted until validated;
the package itself does not call a model, execute tools, or contact a provider.

Source: [`docs/architecture.mmd`](docs/architecture.mmd).

```mermaid
flowchart LR
    subgraph untrusted["UNTRUSTED CALLER INPUT"]
        inputs["Arrays, thresholds, records,<br/>and selected variant contract"]
    end
    subgraph package["median_variants_polya package"]
        exports["Public exports: __init__.py and api.py"]
        partition["Binary partition search<br/>(assumes sorted input by default)"]
        variants["Contract-specific selection,<br/>access, quality, weighted,<br/>and dynamic variants"]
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

### Deliberately Not Built

- **One algorithm for every median-like problem:** changing order, access,
  weights, or updates changes the contract and can change the correct method.
- **Implicit sorting or broad input coercion:** silently normalizing caller
  data would hide contract violations and add work that callers may not want.
- **A production service or performance promise:** this is an educational
  package with local tests, not a hosted API or workload-specific benchmark.

### How This Fails

| Failure mode | Detection | What happens next |
|---|---|---|
| Inputs are not sorted, but the fast base method is called with its default assumptions. | Use the optional sortedness validation where supported, or test the caller's data preparation separately; the default method does not scan inputs. | Reject or repair the input upstream. Do not treat an output from invalid input as evidence of algorithm correctness. |
| Both arrays are empty or a rank/quantile is outside its documented domain. | Boundary tests cover empty inputs and rank/probability edges; the public contract documents nonempty total input and one-based ranks. | Reject the call at the API boundary and correct the caller's arguments; do not silently substitute a value. |
| A caller chooses a variant whose ordering, weighting, or update assumptions do not match its data. | Compare the data contract to the variant documentation and transfer map; tests cover named contracts, not arbitrary caller data. | Select the matching variant or stop and define a new contract before implementation. |
| A non-finite or unsupported numeric value crosses the stated integer/finite-result contract. | Validate values at the caller boundary; the base contract excludes floating-point data, NaN, and infinities. | Reject unsupported values explicitly or convert them under a separately documented domain rule. |
| A regression breaks rank boundaries or a simpler reference comparison. | Unit/doctests and differential tests compare selected cases against merge/sorted references; CI runs these checks. | Keep the change out until the failing case is fixed and the full relevant suite passes; passing cases do not prove all inputs. |

### Decision Records

- [ADR-001: Use partition search for the base contract](docs/adr/ADR-001-partition-for-base-contract.md)
- [ADR-002: Keep variants contract-specific](docs/adr/ADR-002-keep-contract-specific-variants.md)
- [ADR-003: Reject implicit input normalization](docs/adr/ADR-003-no-implicit-normalization.md)

## Limitations and Non-Goals

- This is an educational library of distinct algorithms, not a single universal median service; each variant has its own input contract.
- The fast partition method trusts the sorted-input promise by default. Its optional validation adds a linear scan; other variants may enforce different conditions.
- The base contract uses ascending integer inputs and finite floating-point median results. It does not define behavior for every numeric type or malformed input.
- The package does not provide persistence, distributed execution, streaming updates from external systems, or production performance guarantees.

## Security

See [SECURITY.md](SECURITY.md) for private vulnerability reporting and [the threat model](docs/threat-model.md) for input, dependency, and repository risks.
See the [evidence ledger](docs/EVIDENCE.md) for claim-to-evidence links and the latest local verification status.

### Security Checks

| Attack or probe | Expected defense | Result |
|---|---|---|
| Unsorted input when validation is requested | Reject the input instead of silently normalizing it. | Covered by [`tests/test_variants.py`](tests/test_variants.py); local suite result is recorded in the evidence ledger. |
| NaN ranks/quantiles and invalid boundaries | Reject undefined values and out-of-contract arguments. | Covered by [`tests/test_variants.py`](tests/test_variants.py). |
| Prompt injection or tool-argument tampering | Not applicable: this package has no model or tool runtime. | No LLM-specific defense is claimed. |
| Secret-like values in repository history | Scan commits with Gitleaks. | Workflow configured; see the linked [Security run history](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/workflows/security.yml) for remote status. |
| Vulnerable locked dependencies | Audit the locked test environment and generate an SBOM in CI. | Local audit status is recorded in the evidence ledger; the median project package itself is skipped by `pip-audit`. See the linked Security workflow for remote status. |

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

Run `python -m pytest --cov=median_variants_polya --cov-report=term-missing
--cov-fail-under=80`, `python -m ruff check .`,
`python -m ruff format --check .`, `python -m mypy src/median_variants_polya`,
and `python -m pip_audit`. CI tests Python 3.12 and 3.13, enforces 80%
package statement coverage, and retains the
confirmed wheel-import smoke test.
For an offline deterministic demonstration, run `make demo`; for a local
partition-versus-reference timing sample, run `make benchmark`.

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

- A previous iterable implementation used an object sentinel with a union that
  was difficult for mypy to narrow. I replaced it with `None` plus explicit
  exhaustion handling, so the merge contract is both readable and type-safe.
- A small change to ordering, access, duplicates, weights, or updates can
  change the contract enough to require a different algorithm.
- The binary partition method is fast because it trusts the sorted-input
  promise; opt-in validation costs linear time, and neither path replaces a
  correctness argument.
- Differential tests against merge or sorted references catch many mistakes,
  but they do not prove every input case or justify performance claims by
  themselves.

See [Engineering Principles](docs/engineering-principles.md),
[Principles](docs/PRINCIPLES.md), [ROADMAP.md](ROADMAP.md), and [CHANGELOG.md](CHANGELOG.md) for project
standards and planned work.

## Related Projects

- [hard-problems-polya](https://github.com/Hrithikesh-Computer/hard-problems-polya) provides the broader Pólya-style problem-solving workflow this focused study applies.
- [llm-api-resilience](https://github.com/Hrithikesh-Computer/llm-api-resilience) is a separate public proof of concept for vendor-independent API contracts.
- [production-agentic-ai](https://github.com/Hrithikesh-Computer/production-agentic-ai) extends the same contract-first reasoning into bounded agent authority, approval, and recovery evidence.
