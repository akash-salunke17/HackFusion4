# Repo root commands
validate:
	python contracts/validate.py
test:
	PYTHONPATH=.:backend pytest backend agents intelligence -q
api:
	PYTHONPATH=.:backend uvicorn app.main:app --reload --port 8000
