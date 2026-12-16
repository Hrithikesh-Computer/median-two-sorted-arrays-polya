# Engineering Principles

## Decide

- Define the input and output contract before choosing an algorithm, including
  ordering, duplicates, rank convention, empty inputs, and validation.
- Treat changes to access model, value quality, weights, or updates as possible
  contract changes rather than minor variations of the base problem.
- Keep public exports intentional; an internal experiment is not automatically
  part of the package API.

## Review and test

- State the invariant and complexity, including validation and data-access
  costs.
- Compare against an independent merge, sort, or selection reference when the
  contracts match; add counterexamples for tempting but invalid shortcuts.
- Test boundary conditions and preserve documented behavior such as the
  default partition path not scanning inputs.
- Do not infer universal correctness or production performance from a finite
  test set.

## Keep the work reproducible

- Use the locked development environment, CI checks, and fixed seeds for
  randomized tests.
- Keep articles, examples, tests, and public API contracts aligned.
- Record known limitations instead of silently broadening input guarantees.

## Version and release

Use semantic versions (`MAJOR.MINOR.PATCH`) for releases and matching `vX.Y.Z`
Git tags. Update `CHANGELOG.md` from verified changes. Create a release only
from a reviewed, clean commit; the package version in `pyproject.toml` does not
by itself mean a GitHub release exists.
