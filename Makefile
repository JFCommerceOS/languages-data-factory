install:
	pip install -r requirements/dev.txt

api:
	uvicorn apps.api.main:app --reload --host 0.0.0.0 --port 8000

worker:
	celery -A workers.celery_app worker --loglevel=info

ui:
	streamlit run apps/review_ui/Home.py --server.port 8501

test:
	pytest -q

lint:
	ruff check .

format:
	ruff format .
