.PHONY: setup lint test run

setup:
	python -m pip install --upgrade pip
	pip install -r requirements-dev.txt

lint:
	ruff check .

test:
	pytest

run:
	uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
