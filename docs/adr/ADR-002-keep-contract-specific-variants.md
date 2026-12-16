# ADR-002: Keep variants contract-specific

- Status: Accepted
- Date: 2026-12-16

## Context

Changing the number of sorted sequences, access model, data quality, weights, or update pattern changes the assumptions that make a median algorithm correct or efficient.

## Decision

Organize implementations into focused modules and expose them through the package API, while documenting each variant's distinct contract rather than hiding them behind one generalized implementation.

## Alternatives

- Extend the two-array partition implementation to every use case.
- Provide one generic API with implicit input normalization.

## Consequences

- Readers can compare the algorithmic effect of changing one contract dimension.
- The public API is broader and callers must choose the variant whose assumptions match their data.
- Tests and documentation need to preserve those differences explicitly.

## Evidence

See the [articles](../../articles/), [transfer map](../transfer-map.md), and public exports in [`__init__.py`](../../src/median_variants_polya/__init__.py).
