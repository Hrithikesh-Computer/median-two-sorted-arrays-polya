UV ?= uv

.PHONY: setup test lint format demo evidence

setup:
	$(UV) sync --locked --extra test

test:
	$(UV) run --locked --extra test python -m pytest

lint:
	$(UV) run --locked --extra test python -m ruff check .

format:
	$(UV) run --locked --extra test python -m ruff format --check .

demo:
	$(UV) run --locked --extra test python scripts/demo.py

evidence:
	$(UV) run --locked --extra test python scripts/update_evidence.py
