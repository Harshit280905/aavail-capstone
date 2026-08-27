from src.logging_utils import log_prediction
from src.monitoring import summarize_logs

def test_logging(tmp_path):
    p=tmp_path/"x.jsonl"; log_prediction({"status":"success","runtime_ms":10},p); log_prediction({"status":"error","runtime_ms":20},p)
    s=summarize_logs(p); assert s["requests"]==2 and s["errors"]==1
