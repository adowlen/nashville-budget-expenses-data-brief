"""Pull the full Metro Budget to Actual Expenses view (layer 0) via ArcGIS REST pagination."""
import json, time
import requests
import pandas as pd

BASE = "https://services2.arcgis.com/HdTo6HJqh92wn4D8/ArcGIS/rest/services/Metro_Budget_to_Actual_Expenses_(FY2010_-_Present)_/FeatureServer/0"
ROOT = __file__.rsplit("/code/", 1)[0]
OUT = ROOT + "/data/expenses_raw.csv"

s = requests.Session()
meta = s.get(BASE, params={"f": "json"}, timeout=60).json()
FIELDS = ",".join(f["name"] for f in meta["fields"])
cnt = s.get(BASE + "/query", params={"where": "1=1", "returnCountOnly": "true", "f": "json"}, timeout=60).json()["count"]
print("server count:", cnt)
rows, offset = [], 0
while True:
    r = s.get(BASE + "/query", params={
        "where": "1=1", "outFields": FIELDS, "returnGeometry": "false",
        "resultOffset": offset, "resultRecordCount": 2000,
        "orderByFields": "OBJECTID", "f": "json"}, timeout=120)
    feats = r.json().get("features", [])
    if not feats:
        break
    rows.extend(f["attributes"] for f in feats)
    offset += len(feats)
    print("pulled", len(rows))
    if len(feats) < 2000:
        break
    time.sleep(0.2)
df = pd.DataFrame(rows)
assert len(df) == cnt, (len(df), cnt)
df.to_csv(OUT, index=False)
json.dump({"server_count": cnt, "pulled_rows": len(df), "pulled_at": "2026-12-01",
           "fields": [f["name"] for f in meta["fields"]]},
          open(ROOT + "/data/pull_log.json", "w"), indent=1)
print("saved", OUT, len(df))
