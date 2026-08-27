from pathlib import Path
import time, joblib, numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from src.train import train
from src.logging_utils import log_prediction

if not Path("models/model.joblib").exists(): train()
model=joblib.load("models/model.joblib")
app=FastAPI(title="AAVAIL Revenue Forecast API",version="1.0.0")

class PredictionRequest(BaseModel):
    country:str
    target_date:str
    previous_revenue:list[float]=Field(...,min_length=7)
    purchases:float=50.0
    stream_views:float=800.0

@app.get("/health")
def health(): return {"status":"ok"}

@app.post("/predict")
def predict(req:PredictionRequest):
    start=time.perf_counter()
    try:
        v=req.previous_revenue
        x=np.array([[v[-1],v[-7],float(np.mean(v[-7:])),req.purchases,req.stream_views]])
        pred=float(model.predict(x)[0]); runtime=(time.perf_counter()-start)*1000
        log_prediction({"status":"success","request_type":"prediction","country":req.country,"target_date":req.target_date,"prediction":pred,"runtime_ms":runtime,"model_version":"1.0.0"})
        return {"country":req.country,"target_date":req.target_date,"predicted_revenue":round(max(0,pred),2),"model_version":"1.0.0"}
    except Exception as e:
        runtime=(time.perf_counter()-start)*1000; log_prediction({"status":"error","runtime_ms":runtime,"error":str(e)})
        raise HTTPException(status_code=400,detail=str(e))
