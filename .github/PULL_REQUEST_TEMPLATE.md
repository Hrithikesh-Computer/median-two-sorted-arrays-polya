## Summary

Describe the contract, behavior, or documentation change.

## Evidence

- [ ] Tests cover the changed contract and relevant boundaries.
- [ ] A reference/differential check is included where applicable.
- [ ] Time and extra-space costs are stated; validation/data-access costs are
      included.
- [ ] Documentation and examples match the implementation.
- [ ] `python -m ruff check .` and `python -m pytest` pass.

## Risk and review

- [ ] Input, ordering, rank, and empty-input contracts are stated.
- [ ] Validation cost and unsupported data are explicit.
- [ ] No private data or local paths are included.
- [ ] Documentation and public exports match the implementation.

## Limitations

State assumptions and unsupported cases. Do not claim broader numeric or
performance guarantees than the evidence supports.
