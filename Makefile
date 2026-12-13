.PHONY: install test backend frontend
install:
	pip install -r backend/requirements.txt
	cd frontend && npm install
test:
	cd backend && python3 -m pytest -q
backend:
	cd backend && uvicorn app.main:app --port 8000
frontend:
	cd frontend && npm run build && npm start
