# Contributing

## Add a variant

1. State the contract before the algorithm: input types and ordering, duplicate
   handling, rank convention, output, and empty-input behavior. Call out what
   differs from the base article.
2. Read the closest implementation and reuse the merge reference when its
   contract matches.
3. Give one tempting shortcut a concrete counterexample. Execute it in a
   runnable example and add a focused regression test.
4. Add boundary tests and, where practical, fixed-seed differential tests
   against an independent reference. Preserve the sortedness-validation
   contract and test that the default partition path does not scan inputs.
5. Report time and extra space separately. Name the cost driver—comparisons,
   values read, key calls, I/O, or aggregate requests—and include validation
   costs.
6. Document the reasoning in the closest article's Understand / Plan / Carry
   Out / Look Back sections. Every Python example must include imports and
   assert or print its stated result. Link to existing explanations instead
   of repeating them.
7. Export a function through `api.py` and the package only when it is intended
   as public API.

## Run checks

The reproducible setup uses GNU Make and uv: run `make setup`, then
`make test` and `make lint`. `uv.lock` records the resolved development
dependencies.

```text
python -m pip install -e ".[test]"
python -m pytest
python -m ruff check .
python -m ruff format --check .
```

CI runs those checks on Python 3.12 and 3.13, then builds and smoke-tests the
wheel in a clean environment.

## Engineering principles and releases

See [the engineering principles](docs/engineering-principles.md) and
[roadmap](ROADMAP.md) for contract, evidence, and scope standards.

Use semantic versions (`MAJOR.MINOR.PATCH`) and matching `vX.Y.Z` tags for
releases. Update [CHANGELOG.md](CHANGELOG.md) from verified changes, and tag
only a reviewed, clean commit. The package version in `pyproject.toml` is not
by itself evidence of a published release.

### Publishing to PyPI

The `Publish to PyPI` workflow runs only when a GitHub Release is published. It
builds the wheel and source distribution, then publishes them using GitHub
Actions OIDC through PyPI Trusted Publishing; no PyPI API token is stored in
GitHub. Before releasing, update the project version and changelog, and make
the release tag match the version (for example, `v0.1.0`).

One-time setup requires a PyPI account with permission to configure publishing:

1. In PyPI account settings, add a **pending publisher** for project
   `median-variants-polya`. Set owner to `Hrithikesh-Computer`, repository to
   `median-two-sorted-arrays-polya`, workflow filename to `publish.yml`, and
   environment to `pypi`.
2. Ensure the GitHub repository has the `pypi` Actions environment. Add any
   desired approval or branch protection rules there.
3. Publish a GitHub Release from the matching version tag to run the workflow.

A pending publisher does not reserve the project name until its first
successful publish. The PyPI project lookup currently returns 404, so confirm
the name is still available when configuring the pending publisher.

## Good first issues

Read `docs/PRINCIPLES.md`, `ROADMAP.md`, and this file first. Start with an
issue labeled `good-first-issue` that has a concrete function, counterexample,
test, or documentation target. The issue should name the command that proves
the change and should not introduce a new public contract by default.
