.PHONY: install test api web dev
install:
	pip install -r apps/api/requirements.txt pytest
	cd apps/web && npm install
test:
	cd packages/core && PYTHONPATH=. python3 -m pytest -q tests
	cd apps/api && python3 -m pytest -q tests
api:
	cd apps/api && uvicorn main:app --port 8000
web:
	cd apps/web && npm run build && npm start
