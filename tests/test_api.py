from fastapi.testclient import TestClient
from app.api import app
c=TestClient(app)
def payload(country): return {"country":country,"target_date":"2026-01-01","previous_revenue":[100,110,120,130,140,150,160],"purchases":40,"stream_views":700}
def test_health(): assert c.get("/health").json()["status"]=="ok"
def test_country(): assert c.post("/predict",json=payload("USA")).status_code==200
def test_all(): assert c.post("/predict",json=payload("ALL")).json()["country"]=="ALL"
