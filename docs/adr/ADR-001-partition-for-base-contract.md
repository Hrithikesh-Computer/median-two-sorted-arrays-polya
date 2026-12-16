# ADR-001: Use partition search for the base contract

- Status: Accepted
- Date: 2026-12-16

## Context

The base problem asks for the median of two ascending integer arrays, with duplicates retained and either array allowed to be empty. A full merge is simple but uses linear time and space.

## Decision

Use binary search over a partition of the shorter array as the primary implementation. Keep the full-merge implementation as a clear reference for comparison and testing.

## Alternatives

- Merge both arrays fully for every query.
- Select the central values by repeated elimination.

## Consequences

- The base implementation uses logarithmic boundary comparisons in the shorter array and constant auxiliary search space.
- Sortedness is trusted by default; optional validation costs linear time.
- The merge reference remains simpler but uses linear time and space.

## Evidence

See the base contract and complexity discussion in the [README](../../README.md#base-contract), [`median_partition.py`](../../src/median_variants_polya/median_partition.py), and [`merge_reference.py`](../../src/median_variants_polya/merge_reference.py).
