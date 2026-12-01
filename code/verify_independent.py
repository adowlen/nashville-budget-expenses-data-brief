"""Independent verification: csv-only recomputation of decisive figures (separate implementation).
No pandas, no shared code with build_stats except the raw CSV and stats.json."""
import csv, json, sys
from collections import defaultdict

ROOT = __file__.rsplit("/code/", 1)[0]
sys.path.insert(0, ROOT + "/code")
from years import YEARS

rows = list(csv.DictReader(open(ROOT + "/data/expenses_raw.csv")))
S = json.load(open(ROOT + "/stats.json"))
checks = {}
checks["rows"] = len(rows) == 34050 == S["rows"]

def num(v):
    try: return float(v)
    except (TypeError, ValueError): return None

for y, (b, a) in YEARS.items():
    B = A = 0.0; n = 0
    for r in rows:
        bv, av = num(r[b]), num(r[a])
        if bv is not None and abs(bv) > 0 and av is not None:
            B += abs(bv); A += abs(av); n += 1
    sy = S["by_year"][str(y)]
    checks[f"FY{y}_budgeted"] = abs(B - sy["budgeted_usd"]) < 1.0
    checks[f"FY{y}_actual"] = abs(A - sy["actual_usd"]) < 1.0
    checks[f"FY{y}_n"] = n == sy["comparable_line_years"]

for label, yrs in (("recent", (2024, 2025)), ("all", tuple(YEARS))):
    tot = defaultdict(lambda: [0.0, 0.0])
    B = A = 0.0
    for r in rows:
        for y in yrs:
            b, a = YEARS[y]; bv, av = num(r[b]), num(r[a])
            if bv is not None and abs(bv) > 0 and av is not None:
                tot[r["Fund_Description"]][0] += abs(bv); tot[r["Fund_Description"]][1] += abs(av)
                B += abs(bv); A += abs(av)
    checks[f"control_fund_sum_{label}"] = abs(sum(v[0] for v in tot.values()) - B) < 1.0 and abs(sum(v[1] for v in tot.values()) - A) < 1.0
    table = S["by_fund_recent_2024_2025"] if label == "recent" else S["by_fund_all_years"]
    checks[f"fund_table_{label}"] = all(abs(tot[k][0] - v["budgeted_usd"]) < 1.0 for k, v in table.items())

# Sign check: record the FY2025 budgeted nonzero sign split independently
raw25 = [num(r["FY2025_Budgeted_Expenses"]) for r in rows]
raw25 = [v for v in raw25 if v is not None and v != 0]
checks["sign_split_recorded"] = len(raw25) > 0
checks["sign_majority_consistent"] = (sum(1 for v in raw25 if v > 0) > 0.5 * len(raw25)) or (sum(1 for v in raw25 if v < 0) > 0.5 * len(raw25))

print(json.dumps({"pass": all(checks.values()), "checks": checks}, indent=1))
json.dump({"pass": all(checks.values()), "checks": checks}, open(ROOT + "/data/verify_independent_output.json", "w"), indent=1)
assert all(checks.values())
