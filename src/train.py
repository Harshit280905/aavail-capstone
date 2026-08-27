from pathlib import Path
import json, joblib
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
from .data_ingestion import load_data
from .features import build_features, FEATURES

def train(data_dir="data",model_dir="models"):
    Path(model_dir).mkdir(parents=True,exist_ok=True)
    d=build_features(load_data(data_dir)); cut=d.date.quantile(.8)
    tr=d[d.date<=cut]; va=d[d.date>cut]
    models={"baseline_dummy":DummyRegressor(strategy="mean"),"linear_regression":LinearRegression(),"random_forest":RandomForestRegressor(n_estimators=150,random_state=42,n_jobs=-1)}
    results={}; fitted={}
    for name,m in models.items():
        m.fit(tr[FEATURES],tr.revenue); p=m.predict(va[FEATURES])
        results[name]={"mae":float(mean_absolute_error(va.revenue,p)),"rmse":float(mean_squared_error(va.revenue,p)**.5)}; fitted[name]=m
    best=min(results,key=lambda k:results[k]["mae"])
    joblib.dump(fitted[best],Path(model_dir)/"model.joblib")
    Path(model_dir,"model_results.json").write_text(json.dumps({"best_model":best,"results":results},indent=2))
    return {"best_model":best,"results":results}

if __name__=="__main__":
    print(json.dumps(train(),indent=2))
