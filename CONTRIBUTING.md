# Contributing

## Add an algorithm variant

1. State the input contract, output convention, access model, and assumptions.
2. Reuse the existing merge implementation as a reference when it matches the
   variant's contract.
3. Add focused examples before broad implementation.
4. Add deterministic edge cases and differential tests where appropriate.
5. Document time and auxiliary-space complexity using the operations the
   implementation actually performs.
6. Link the implementation from the closest article and update the public API
   only when the function is intended for downstream use.

## Add a learning page or exercise

1. Answer who the page is for, prior knowledge, the question, learning outcome,
   and next step.
2. Separate equivalent prompts, changed constraints, changed outputs, and
   materially different problems.
3. Include an objective, expected answer, hint ladder, solution or verification
   method, reasoning explanation, and common wrong answer where useful.
4. Verify every example, smallest counterexample, and relative link.
5. Do not claim a cultural analogy has historical or algorithmic provenance.

## Local validation

```text
python -m pip install -e ".[test]"
python -m pytest
python -m ruff check .
python -m ruff format --check .
```

CI runs pytest and Ruff on Python 3.12 and 3.13.
