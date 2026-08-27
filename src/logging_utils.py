import json, logging
from pathlib import Path

def get_logger(name="aavail",path="logs/app.log"):
    Path(path).parent.mkdir(parents=True,exist_ok=True)
    logger=logging.getLogger(name); logger.setLevel(logging.INFO)
    if not logger.handlers:
        h=logging.FileHandler(path); h.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s")); logger.addHandler(h)
    return logger

def log_prediction(record,path="logs/predictions.jsonl"):
    Path(path).parent.mkdir(parents=True,exist_ok=True)
    with open(path,"a",encoding="utf-8") as f: f.write(json.dumps(record,default=str)+"\n")
