# AAVAIL Revenue Forecasting Capstone

Production-style ML workflow: ingestion -> EDA -> feature engineering -> model comparison -> API -> logging -> monitoring -> Docker -> tests.

The project uses a deterministic demo dataset when the official AAVAIL JSON files are absent. For the course submission, put the official lab JSON data in `data/` and rerun `python -m src.train`.

## Run
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m src.train
python run_tests.py
python -m uvicorn app.api:app --host 0.0.0.0 --port 8000
```

## Docker
```bash
docker build -t aavail-capstone .
docker run -p 8000:8000 aavail-capstone
```

API: `/health` and `/predict`. Use `"ALL"` as the country for the combined forecast.

Peer-review coverage: API/model/logging tests, one-command tests, monitoring, isolated test logs, ingestion function, multiple-model comparison, EDA visualization documentation, Docker, and baseline comparison.
