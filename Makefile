PYTHON ?= $(shell command -v python3.12 || command -v python3)

.PHONY: setup run

setup:
	@test -f backend/.env || install -m 600 backend/.env.example backend/.env
	@test -f frontend/.env || install -m 600 frontend/.env.example frontend/.env
	$(PYTHON) -m venv .venv
	.venv/bin/python -m pip install -q -r backend/requirements.txt -r hackathon/code/requirements.txt
	cd frontend && npm ci
	cd backend && ../.venv/bin/python -m pytest -q
	cd hackathon/code && ../../.venv/bin/python -m pytest -q tests
	cd frontend && npm run build
	@echo "Setup complete. Start both servers with make run."

run:
	@exec bash scripts/run.sh
