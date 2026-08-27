from src.data_ingestion import make_demo_data
from src.features import build_features
from src.train import train

def test_features():
    d=build_features(make_demo_data(30)); assert not d.empty; assert "revenue_lag_7" in d

def test_multiple_models(tmp_path):
    r=train(model_dir=tmp_path); assert len(r["results"])>=3
