PY=python3
UV?=uv
VENV=.venv

.PHONY: setup run test lint format docker-build compose-up compose-down hooks

setup:
	$(UV) venv || true
	. $(VENV)/bin/activate; $(UV) pip install --upgrade pip; $(UV) pip install -r requirements.txt; $(UV) pip install pre-commit
	cp -n .env.example .env || true
	pre-commit install

run:
	. $(VENV)/bin/activate; uvicorn api.app.main:app --reload --host 0.0.0.0 --port 8080

test:
	. $(VENV)/bin/activate; pytest -q

lint:
	ruff check .
	black --check .
	isort --check-only .

format:
	ruff check . --fix
	black .
	isort .

docker-build:
	docker build -t cis-api:0.1.0 .

compose-up:
	docker compose up --build -d

compose-down:
	docker compose down

hooks:
	pre-commit run --all-files
