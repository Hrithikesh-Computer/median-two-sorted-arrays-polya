UV ?= uv

.PHONY: setup test lint format

setup:
	$(UV) sync --locked --extra test

test:
	$(UV) run --locked --extra test python -m pytest

lint:
	$(UV) run --locked --extra test python -m ruff check .

format:
	$(UV) run --locked --extra test python -m ruff format --check .
