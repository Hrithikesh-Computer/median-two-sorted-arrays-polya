# ADR-003: Reject implicit input normalization

- Status: Accepted
- Date: 2026-12-16

## Context

The algorithms in this package rely on explicit promises about ordering,
missing values, weights, record keys, and update behavior. Silently sorting or
coercing arbitrary caller data could change its meaning and obscure the cost
or assumptions of a selected algorithm.

## Decision

Keep input normalization explicit and variant-specific. The base fast
partition method trusts the sorted-input promise by default; callers can use
its opt-in sortedness validation where applicable. Other variants document
their own validation and data-quality rules.

## Alternatives

- **Rejected: sort or coerce every input inside a universal wrapper.** This
  would add hidden time and memory costs, could discard or reinterpret data,
  and would make the documented algorithmic contract less visible.
- Require every caller to pass prevalidated wrapper objects. This would add a
  second public abstraction without removing the need to check each variant's
  specific assumptions.

## Consequences

- Callers must select a variant that matches their data and validate input
  promises at an appropriate boundary.
- The fast base path remains logarithmic because it does not scan for order;
  opt-in validation costs linear time.
- Tests cover documented contracts but cannot establish validity of arbitrary
  caller data.

## Evidence

See the [base contract](../../README.md#base-contract), [transfer map](../transfer-map.md),
[sortedness helper](../../src/median_variants_polya/_numeric.py), and
[variant tests](../../tests/).
