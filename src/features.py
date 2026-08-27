import pandas as pd
FEATURES=["revenue_lag_1","revenue_lag_7","revenue_rolling_7","purchases","stream_views"]

def aggregate_daily(df):
    return (df.groupby(["date","country"],as_index=False)
              .agg(revenue=("revenue","sum"),purchases=("purchases","sum"),stream_views=("stream_views","sum"))
              .sort_values(["country","date"]))

def build_features(df):
    out=aggregate_daily(df); g=out.groupby("country",group_keys=False)
    out["revenue_lag_1"]=g.revenue.shift(1)
    out["revenue_lag_7"]=g.revenue.shift(7)
    out["revenue_rolling_7"]=g.revenue.transform(lambda s:s.shift(1).rolling(7,min_periods=1).mean())
    return out.dropna(subset=FEATURES+["revenue"]).reset_index(drop=True)
