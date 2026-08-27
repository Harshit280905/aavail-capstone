import json, statistics
from pathlib import Path

def summarize_logs(path="logs/predictions.jsonl"):
    p=Path(path)
    if not p.exists(): return {"requests":0,"errors":0,"error_rate":0.0,"avg_runtime_ms":0.0}
    rows=[json.loads(x) for x in p.read_text().splitlines() if x.strip()]
    rt=[r["runtime_ms"] for r in rows if "runtime_ms" in r]
    errors=sum(r.get("status")=="error" for r in rows)
    return {"requests":len(rows),"errors":errors,"error_rate":errors/len(rows) if rows else 0.0,"avg_runtime_ms":statistics.mean(rt) if rt else 0.0}
