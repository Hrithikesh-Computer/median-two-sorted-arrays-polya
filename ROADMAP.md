# Roadmap

This roadmap is evidence-led and has no calendar promises. A milestone is
complete only when its referenced artifacts are present and checks pass.

## Milestone 1 — Explicit contracts (Complete)

- State base and variant input contracts, assumptions, and limitations.
- Keep the base partition algorithm distinct from variants with different
  access, ordering, weighting, or update requirements.
- Evidence: [articles](articles/), [variant catalogue](docs/problem-recognition.md),
  and [tests](tests/).

## Milestone 2 — Repeatable verification (Complete)

- Compare implementations with simpler references where contracts permit.
- Keep the locked development environment and CI checks usable from a clean
  checkout.
- Evidence: [Makefile](Makefile), [uv.lock](uv.lock), and
  [GitHub Actions](.github/workflows/tests.yml).

## Milestone 3 — Controlled extension (Ongoing)

- Add a variant only when it answers a distinct input or access contract.
- Require a counterexample for the shortcut it replaces, tests, complexity
  analysis, and documentation before making it public.
- Revisit existing examples when dependencies or supported Python versions
  change; do not add a variant merely to increase the catalogue.

## Deferred

- Streaming and distributed median services are outside the current package
  boundary.
- Broader numeric guarantees require explicit contracts and tests before they
  are advertised.
- A release tag is deferred until a reviewed commit is ready; the current
  package metadata is not evidence of a published release.
