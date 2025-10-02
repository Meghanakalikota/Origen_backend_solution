.PHONY: fmt lint test run
fmt:
	ruff format .
	black .
lint:
	ruff check .
	mypy app
test:
	pytest -q
run:
	uvicorn app.main:app --reload
