# Median selection as a contract and invariant problem

**Inspected baseline:** [`main` at `55c438f0ac8881162f37e552126082922f054637`](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/commit/55c438f0ac8881162f37e552126082922f054637).

## Problem contract

The base implementation handles two ascending integer arrays, retains duplicates, and allows either input to be empty while rejecting the both-empty case. The accepted [ADR-001](../adr/ADR-001-partition-for-base-contract.md) selects binary search over a partition of the shorter input and retains full merge as a simple reference.

## Invariant and data flow

Choose cuts `i` and `j` such that:

```text
i + j = floor((m + n + 1) / 2)
leftA <= rightB
leftB <= rightA
```

Because each input is sorted, the two cross-boundary inequalities establish a valid partition. Search moves the cut in the shorter array until both hold. Odd totals use the maximum left boundary; even totals combine the maximum left and minimum right boundaries.

`src/median_variants_polya/median_partition.py` exposes `PartitionStep` records with cut indices, boundary values, validity, and direction. The generator documents logarithmic boundary comparisons in the shorter input and constant search state; optional sortedness validation adds a linear scan.

## Counterexamples and regression evidence

[`docs/bug-museum.md`](../bug-museum.md) maps failure classes to tests:
- median of per-input medians is not the combined median;
- moving the partition in the wrong direction or losing edge cases;
- dropping duplicates;
- assuming an unverified displacement bound;
- ignoring weights;
- selecting a pivot merely because its count reaches the rank;
- treating NaN as an ordered rank or record key.

The regression suite is `tests/test_variants.py`. Run:

```sh
uv sync --locked --extra test
uv run --locked --extra test python -m pytest
uv run --locked --extra test python scripts/demo.py
```

`scripts/benchmark_base.py` exists, but this note does not report timing because no current run, environment, or sample is attached to this baseline.

## Non-goals

This is an educational algorithm study, not a universal selection library, hosted service, or production performance guarantee. The default contract trusts sortedness unless validation is requested. Contract-specific variants must not be silently treated as equivalent to the base API.

## Open measurement

Benchmark output, Python version, hardware, input distributions, repetitions, and statistical summary: `PENDING_MEASUREMENT`.

## Proof anchors

- `src/median_variants_polya/median_partition.py`
- `src/median_variants_polya/merge_reference.py`
- `docs/adr/ADR-001-partition-for-base-contract.md`
- `docs/bug-museum.md`
- `tests/test_variants.py`


---

## Editorial provenance

This note is part of the Ritikesh Nimje engineering portfolio. It documents inspected repository artifacts; implementation authorship and third-party attribution remain governed by Git history and the repository's `LICENSE`/`NOTICE` files. The writing convention is consistent across projects: shipped behavior, failure boundary, verification, and open evidence.
