# Principles

## How I Decide

Define the input, ordering, rank, output, and empty-input contract before
choosing or extending an algorithm. A changed access or data model can require
a genuinely different method.

## How I Review

Review public API, algorithm invariant, complexity, validation cost, examples,
and differential tests together. Reject undocumented broadening of a contract.

## How I Test

Use boundary cases and independent merge, sorted, or selection references where
contracts permit. Test the documented validation behavior and fixed-seed
counterexamples; finite tests do not prove every input.

## How I Trade Off

Prefer a fast method only with an explicit data promise. Pay for validation
when callers need it, and state its cost instead of hiding it behind the base
partition result.
