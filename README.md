# Median Variants Through Pólya's Method

[![Tests](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/workflows/tests.yml/badge.svg)](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/workflows/tests.yml)
[![Security](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/workflows/security.yml/badge.svg)](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/workflows/security.yml)
[![CodeQL](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/workflows/security.yml/badge.svg?job=codeql)](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/workflows/security.yml)

Median selection is not one algorithm: this study explores contract-specific
median and order-statistic variants, with differential tests against simpler
merge or sorted references.

> **Portfolio role — supporting engineering capability:** contract precision, rank invariants, differential testing, and correctness arguments that support reliability and evaluation work.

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

The `median-variants-polya` distribution is built and published by the
`.github/workflows/publish.yml` workflow when a GitHub Release is published.
The workflow uses PyPI Trusted Publishing (OIDC), but the account-side pending
publisher configuration has not been independently verified and the package
has not been published. Before creating a release, confirm the PyPI project
name is available and configure the pending publisher for owner
`Hrithikesh-Computer`, repository `median-two-sorted-arrays-polya`, workflow
`publish.yml`, and GitHub environment `pypi`. Publishing a GitHub Release
triggers the PyPI workflow. After a successful first release, install it with
`python -m pip install median-variants-polya`.

This repository teaches median selection as order-statistic reasoning: define
the contract, then preserve ranks while choosing a partition, merge, or count
search. It studies one base problem deeply and shows how changed access,
ordering, weights, updates, or error guarantees require a different method.

## Quick reference: partition invariant

For sorted arrays `A` and `B`, choose cuts `i` and `j` so the left side contains exactly `floor((m+n+1)/2)` values:

```text
i + j = floor((m + n + 1) / 2)

leftA  <= rightB
leftB  <= rightA
```

The two cross-boundary inequalities are the complete validity condition because each input array is already sorted. Search the shorter array:

- If `leftA > rightB`, move the cut in `A` left.
- If `leftB > rightA`, move the cut in `A` right.
- Otherwise the partition is valid.

At a valid partition, an odd total returns the maximum left boundary; an even total averages the maximum left and minimum right boundaries. The sentinels `-inf` and `inf` represent empty partition edges, not actual input values.

**Fast review path:** read the [partition derivation](articles/01-partition-and-order-statistics.md), inspect the [canonical implementation](src/median_variants_polya/median_partition.py), then run `uv run --locked --extra test python -m pytest`.

## Learn it

Start with the [partition derivation](articles/01-partition-and-order-statistics.md)
for [LeetCode 4](https://leetcode.com/problems/median-of-two-sorted-arrays/).
It develops the two-array contract and the shorter-array partition search.

This repository is the deeper focused study for that one problem: it keeps the
canonical partition implementation, merge reference, traces, variants caused
by changed contracts, and differential evidence together. The broader
[hard-problems-polya](https://github.com/Hrithikesh-Computer/hard-problems-polya)
repository demonstrates the repeatable Pólya workflow across many algorithm
problems: understand, plan, carry out, look back, and re-solve. Use
hard-problems-polya to see how this study is applied as one entry in a wider
problem-solving practice, and use this repository for the complete median
contract and variant analysis.

## How the partition-based median works

### Why not merge both arrays?

A full merge is easy to understand: copy values from both ascending arrays
until all values are in one sorted sequence, then inspect the central position.
This requires reading every one of the \(m+n\) values and copying the result,
so it takes \(O(m+n)\) time and \(O(m+n)\) auxiliary space.

The partition method avoids the merge. It identifies two cut points that
recreate the central rank in the logical merged sequence, even though that
sequence is never constructed.

### Partition the two arrays

Let \(A\) and \(B\) be the two ascending arrays. Let \(m=|A|\) and \(n=|B|\).
Choose a cut \(i\) in \(A\), with \(0 \le i \le m\), and a cut \(j\) in \(B\).
The cut \(i\) places \(A[0\ldots i-1]\) on the left and \(A[i\ldots m-1]\) on
the right. Likewise, \(j\) places \(B[0\ldots j-1]\) on the left and
\(B[j\ldots n-1]\) on the right.

For a combined length \(N=m+n\), the cuts must leave exactly
\(L=\left\lfloor(N+1)/2\right\rfloor\) values on the left. Therefore the
cut in \(B\) is forced:

\[
L=\left\lfloor\frac{N+1}{2}\right\rfloor,\qquad j=L-i.
\]

The implementation chooses \(j=(m+n+1)//2-i\), which is the same value.
This cut is not based on a median value in either array; it preserves the
required left-side rank.

The two largest values on the left are compared using these boundary values:

\[
\text{leftA} = \begin{cases}
A[i-1] & i>0\\
-\infty & i=0
\end{cases}
\qquad
\text{leftB} = \begin{cases}
B[j-1] & j>0\\
-\infty & j=0
\end{cases}
\]

The first values on the right are:

\[
\text{rightA} = \begin{cases}
A[i] & i<m\\
\infty & i=m
\end{cases}
\qquad
\text{rightB} = \begin{cases}
B[j] & j<n\\
\infty & j=n
\end{cases}
\]

The sentinel values represent the missing edge of an empty partition side.

### A valid partition

A partition is valid exactly when every value on the left is no greater than
every value on the right:

\[
\text{leftA} \le \text{rightB}
\quad\text{and}\quad
\text{leftB} \le \text{rightA}.
\]

It is enough to test these two cross-boundary comparisons. The values within
each array are already sorted, so an in-boundary violation cannot hide another
violation.

If `leftB > rightA`, there are too few values from `A` on the left; increase
`i`. If `leftA > rightB`, there are too many values from `A` on the left;
decrease `i`. At a valid cut:

\[
leftMax=\max(\text{leftA},\text{leftB}),\qquad
rightMin=\min(\text{rightA},\text{rightB}).
\]

If \(N\) is odd, the left partition has the central rank by itself, so the
median is `leftMax`.

If \(N\) is even, the right partition starts with the upper central value, so
the median is the arithmetic mean:

\[
\text{median}=\frac{leftMax+rightMin}{2}.
\]

The implementation uses \(leftMax/2+rightMin/2\). In fixed-width languages,
this avoids constructing an overflowing intermediate sum. Python integers do
not have fixed-width addition overflow, but converting an extremely large
result to a floating-point value can introduce its own limits.

### Why search the smaller array?

Binary search is applied to the candidate cuts of the shorter array. Without
this step, a valid \(j=L-i\) can be outside \(B\); searching the shorter array
keeps the \(i\) range small and makes \(j\) easier to maintain in bounds.

In addition, the number of possible cuts is \(m+1\). By swapping the arrays
when necessary, the search range has only \(\min(m,n)+1\) candidates.
The algorithm therefore performs \(O(\log(\min(m,n)+1))\) cut iterations rather
than scanning or merging both arrays.

After every invalid cut, at least one half of the candidate range can be
discarded:

- `leftB > rightA`: increase `low`, because the current cut has too few
  values from `A` on the left.
- `leftA > rightB`: decrease `high`, because the current cut has too many
  values from `A` on the left.
- Valid cut: stop.

As \(i\) increases, the largest value in `A`'s left side never decreases while
the corresponding right-side boundary in `B` never increases. The two
inequalities are therefore monotone, which makes binary search valid.

### Worked example

Consider:

\[
A=[1,2,3,10],\qquad B=[4,5,6,7,8].
\]

Both arrays are ascending and the combined length is
\(N=4+5=9\). The implementation searches the shorter array \(A\). The required
left size is:

\[
L=\left\lfloor\frac{9+1}{2}\right\rfloor=5.
\]

The second cut in the trace is \(i=3\), so:

\[
j=L-i=5-3=2.
\]

The chosen partitions are:

\[
A_{\text{left}}=[1,2,3],\quad A_{\text{right}}=[10],
\]
\[
B_{\text{left}}=[4,5],\quad B_{\text{right}}=[6,7,8].
\]

The combined logical partition is therefore:

\[
[1,2,3,4,5]\mid[6,7,8,10].
\]

The boundary values are:

\[
\text{leftA}=3,\quad\text{rightA}=10,\quad
\text{leftB}=5,\quad\text{rightB}=6.
\]

Both validity conditions hold:

\[
3\le6
\quad\text{and}\quad
5\le10.
\]

Because \(N\) is odd, the median is:

\[
leftMax=\max(3,5)=5,
\]

so `find_median_sorted_arrays([1, 2, 3, 10], [4, 5, 6, 7, 8])` returns
`5.0`.

For an even-length example, `[1, 2]` and `[3, 4]` have a valid partition
`[1,2] | [3,4]`, with `leftMax=2` and `rightMin=3`. Their median is
\((2+3)/2=2.5\).

### Boundary cases and assumptions

- If one array is empty, the cut search uses `-inf` or `inf` for missing edges.
- If both arrays are empty, the median is undefined and raises `ValueError`.
- Duplicates remain in both partition sides and are not removed.
- Negative values are ordinary comparisons.
- Equal boundary values satisfy `<=` and form valid partitions.
- Odd totals use `leftMax`; even totals use `leftMax` and `rightMin`.
- The default method trusts the ascending sortedness promise. `validate=True`
  checks it with a linear \(O(m+n)\) scan.
- The search does not replace the contract: unsorted inputs are outside the
  default method's correctness guarantee.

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

### Latest local verification
Remote CI run
[#34](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50054580159)
passed on Python 3.12 and 3.13 with 86 tests and 94.62% statement coverage.
The checkout also has a historical dirty-worktree local run of 86 tests and
94.53% coverage; that result is separate from hosted CI.

### Contract comparison

| Variant | Input assumptions | Access model | Output | Base partition sufficient? |
|---|---|---|---|---|
| Base partition | Ascending integer arrays | Random index | Median or exact mean contract | Yes |
| Approximation | Ordered numeric values | Random index | Result within a stated error bound | It depends on rank and tolerance |
| Weighted median | Ordered values with weights | Random index | Split-weight median | No; weights require an aggregate search state |
| Limited access | Ordered values | Restricted reads or iterator access | Median | No or partially; access guarantees may require merge/counting |
| Updates | Dynamic ordered values | Insert/delete plus query | Current median or rank | No; use indexed or balanced structures |
| Input-quality study | Unsorted or invalid inputs | Random index | Contract-specific validation or method | No until sorting or validation changes the contract |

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

- [hard-problems-polya](https://github.com/Hrithikesh-Computer/hard-problems-polya) demonstrates the broader Pólya-style methodology across many problems. This repository is the deeper study of one problem and supplies the median-specific implementation and evidence.
- [llm-api-resilience](https://github.com/Hrithikesh-Computer/llm-api-resilience) is a separate public proof of concept for vendor-independent API contracts.
- [production-agentic-ai](https://github.com/Hrithikesh-Computer/production-agentic-ai) extends the same contract-first reasoning into bounded agent authority, approval, and recovery evidence.

## How this repository connects to the wider research portfolio

This repository is the focused, detailed study of median selection and contract-specific order-statistic variants. Its broader companion, [Hard Problems, Pólya's Way](https://github.com/Hrithikesh-Computer/hard-problems-polya), demonstrates the repeatable problem-solving workflow across many problems and links here for the canonical median-specific analysis. Keep the detailed derivation, implementation, traces, and differential evidence here rather than duplicating them in the broader tracker.

[Research Prerequisites](https://github.com/Hrithikesh-Computer/research-prerequisites) provides complementary guidance on research design, evidence appraisal, and reproducibility.

For the maintained cross-repository catalog and relationship contract, see the [ecosystem integration guide](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/ECOSYSTEM_INTEGRATION.md).

## Citing this work

If you use this study in research, teaching, or engineering work, cite the software. GitHub can render the citation metadata from [CITATION.cff](CITATION.cff).

**BibTeX (repository version):**

```bibtex
@software{nimje_median_variants_polya,
  author  = {Ritikesh Nimje},
  title   = {Median Variants Through Polya's Method},
  url     = {https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya},
  version = {0.1.0}
}
```

No DOI is claimed for the moving repository branch. Cite a DOI-bearing archived release when one is available. This is an educational algorithm study, not a peer-reviewed publication or universal performance guarantee.

## Portfolio presentation

Public-facing portfolio copy follows the [canonical brand system](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/blob/main/docs/BRAND_SYSTEM.md). The algorithm contract, proof, and test evidence in this repository remain authoritative for the implementation.


## Verified technical note

See [median-partition-case-study.md](docs/engineering-notes/median-partition-case-study.md) for the inspected architecture, test evidence, failure modes, and measurement boundaries.