from pathlib import Path
import json, numpy as np, pandas as pd

COUNTRIES=["USA","UK","Singapore","EIRE","Germany"]

def load_json_records(data_dir="data"):
    rows=[]
    for p in Path(data_dir).rglob("*.json"):
        obj=json.loads(p.read_text())
        rows.extend(obj if isinstance(obj,list) else [obj])
    return pd.DataFrame(rows)

def make_demo_data(n_days=500, seed=42):
    rng=np.random.default_rng(seed)
    dates=pd.date_range("2024-01-01",periods=n_days,freq="D")
    factors={"USA":1.45,"UK":1.15,"Singapore":.95,"EIRE":.75,"Germany":1.05}
    rows=[]
    for d in dates:
        season=1+.2*np.sin(2*np.pi*d.dayofyear/365.25)
        for c in COUNTRIES:
            f=factors[c]
            views=max(1,int(rng.normal(700,80)*f*season))
            purchases=max(0,int(rng.normal(42,7)*f*season))
            revenue=max(0.0,purchases*rng.normal(27,3))
            rows.append({"date":d,"country":c,"stream_views":views,"purchases":purchases,"revenue":revenue})
    return pd.DataFrame(rows)

def load_data(data_dir="data"):
    df=load_json_records(data_dir)
    if df.empty or not {"date","country","revenue"}.issubset(df.columns):
        return make_demo_data()
    df["date"]=pd.to_datetime(df["date"])
    return df
