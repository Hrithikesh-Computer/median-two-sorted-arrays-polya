# Evidence ledger — median-two-sorted-arrays-polya

Maturity levels describe the checked-in evidence for each claim, not general
software quality: **L0** proposed but not implemented; **L1** exercised by
local automated tests; **L2** repeatable, bounded local evidence; **L3**
validated in a representative non-production environment. No L3 claim is
made here.

| Claim | Evidence | Maturity | Last verified |
|---|---|---:|---|
| The base ascending-integer, nonempty two-array contract returns the center value or mean, with duplicates counted separately. | [README base contract](../README.md#base-contract), [public API](../src/median_variants_polya/) | L1 | 2026-12-16; contract and API reviewed |
| The base two-sorted-array median uses a binary partition search over the shorter input in logarithmic time and constant auxiliary space; optional sortedness validation is linear. | [implementation](../src/median_variants_polya/), [README complexity statement](../README.md#base-contract), [tests](../tests/) | L1 | 2026-12-16; source and tests reviewed |
| Separate variants address changed access, input quality, weights, updates, and approximation contracts rather than claiming one universal median method. | [variant articles](../articles/), [transfer map](../docs/transfer-map.md), [variant tests](../tests/) | L1 | 2026-12-16; test/source mapping reviewed |
| Differential tests compare implementations with simpler merge or sorted references where applicable; they do not prove all cases. | [tests](../tests/), [README trade-offs](../README.md#lessons-learned--trade-offs) | L1 | 2026-12-16; tests and limitations reviewed |
| The package does not claim support for all numeric types, distributed/streaming execution, or production performance guarantees. | [README base contract](../README.md#base-contract), [README non-goals](../README.md#limitations-and-non-goals) | L1 | 2026-12-16; scope reviewed |
| CI tests Python 3.12 and 3.13, runs Ruff, and smoke-tests a built wheel. | [CI workflow](../.github/workflows/tests.yml) | L2 | 2026-12-16; workflow configuration reviewed |
| The architecture marks caller inputs as untrusted and routes the public variants through contract-specific implementations and reference tests. | [architecture source](architecture.mmd), [README architecture](../README.md#architecture), [transfer map](transfer-map.md) | L1 | 2026-12-16; source and contract links reviewed |
| The README failure table links unsorted and empty inputs, rank boundaries, numeric limits, and contract mismatch to stated validation or testing behavior. | [failure table](../README.md#how-this-fails), [variant tests](../tests/test_variants.py), [base implementation](../src/median_variants_polya/median_partition.py) | L1 | 2026-12-16; tests and handling notes reviewed |
| The accepted ADRs preserve a base partition method and reject implicit sorting/coercion as a universal normalization policy. | [ADR-001](adr/ADR-001-partition-for-base-contract.md), [ADR-003](adr/ADR-003-no-implicit-normalization.md) | L0 | 2026-12-16; design decisions recorded, no universal input validator claimed |
| The test suite enforces an 80% statement-coverage floor for the package, and `pip-audit` skips the median project package itself because it is not on PyPI. | [tests](../tests/), [CI workflow](../.github/workflows/tests.yml), [locked dependencies](../uv.lock) | L2 | Coverage is measured against `median_variants_polya` only |
| The security workflow configures Gitleaks, CodeQL, and SPDX SBOM generation with immutable action references. | [security workflow](../.github/workflows/security.yml), [remote Security runs](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/workflows/security.yml) | L1 | Configuration reviewed; see linked workflow history for remote status |
| The package has a deterministic offline `make demo` entry point that returns the median of a fixed two-array fixture. | [demo script](../scripts/demo.py), [Makefile](../Makefile) | L1 | 2026-12-17; demo and local test suite reviewed |
| Related-project navigation links the Pólya problem-solving repo, public LLM POC, and bounded agent-system research. | [Related Projects](../README.md#related-projects) | L1 | 2026-12-16; README links and repository boundaries reviewed |
| The repository defines decision, review, test, and trade-off principles plus PR/issue contract and evidence checklists and an onboarding path. | [principles](PRINCIPLES.md), [contributing](../CONTRIBUTING.md), [PR template](../.github/PULL_REQUEST_TEMPLATE.md), [issue templates](../.github/ISSUE_TEMPLATE/) | L1 | 2026-12-16; artifacts reviewed locally |

## Latest automated verification

The current local test snapshot was run at HEAD
`4184d0cf44d63e66542b424e6f9a8a46a5f9e719` on Windows.

- **Exact test command:** `.\.venv\Scripts\python.exe -m pytest --cov=median_variants_polya --cov-report=term-missing --cov-fail-under=80`
- **Python:** 3.14.7
- **Date:** 2026-12-17
- **Passed:** 86
- **Failed:** 0
- **Skipped:** 0
- **Expected failures:** 0
- **Coverage:** 94.53% statement coverage

The checkout had uncommitted README and test changes when the suite ran.
The commit SHA identifies the HEAD checkout, not a commit containing those
working-tree changes. This is a local Windows result, not a claim that the
latest commit or an external CI run has already incorporated the changes.

The test runner does not call an external judge. Coverage and dependency audit
are reported as not configured unless the required tools are present in the
locked environment.

The current default branch is verified by
[Tests run #33](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50049940704)
at commit `7373bf331fd6e7e0ebfecf211068e3c6b590dc46`: 86 tests passed on
Python 3.12 and 3.13 with 94.62% statement coverage. This remote CI result
is separate from the earlier dirty-worktree local run described above.

<!-- evidence-status:start -->
| Check | Result | Last verified |
|---|---|---|
| Tests | 86 passed in 0.98s, exit 0 | 2026-12-17 |
| Coverage | 94.53% statement coverage | 2026-12-17 |
| Ruff | PASS | 2026-12-17 |
| Dependency audit | PASS | 2026-12-17 |
<!-- evidence-status:end -->
