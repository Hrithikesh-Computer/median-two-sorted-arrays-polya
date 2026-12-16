UV ?= uv

.PHONY: setup test coverage lint format demo benchmark evidence

setup:
	$(UV) sync --locked --extra test

test:
	$(UV) run --locked --extra test python -m pytest --cov=median_variants_polya --cov-report=term-missing --cov-fail-under=80

coverage:
	$(UV) run --locked --extra test python -m pytest --cov=median_variants_polya --cov-report=term-missing --cov-fail-under=80

lint:
	$(UV) run --locked --extra test python -m ruff check .

format:
	$(UV) run --locked --extra test python -m ruff format --check .

demo:
	$(UV) run --locked --extra test python scripts/demo.py

benchmark:
	$(UV) run --locked --extra test python scripts/benchmark_base.py

evidence:
	$(UV) run --locked --extra test python scripts/update_evidence.py
