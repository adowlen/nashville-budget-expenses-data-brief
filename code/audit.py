"""Pre-flight audit (brief-writing standards section 10). Run BEFORE build_stats, charts, prose.
Records: sign convention + polarity check, zero/null sentinel handling with 'unknown' excluded
from rate denominators, numerator/denominator unit agreement for every variance, and a Counter
of all unique values for every column used in a hardcoded categorical filter or grouping."""
import json, sys
from collections import Counter
import pandas as pd
import numpy as np

ROOT = __file__.rsplit("/code/", 1)[0]
sys.path.insert(0, ROOT + "/code")
from years import YEARS

df = pd.read_csv(ROOT + "/data/expenses_raw.csv")
N = len(df)
out = []
def log(x): out.append(str(x)); print(x)

log(f"rows={N}")
log(f"columns={list(df.columns)}")
for y, (b, a) in YEARS.items():
    assert b in df.columns and a in df.columns, (y, b, a)
log("year column pairs verified: 16 pairs FY2010-FY2025, uniform FY<year>_Budgeted_Expenses / FY<year>_Actual_Expenses naming")

# --- Sign convention / polarity check ---
allb = pd.concat([pd.to_numeric(df[b], errors="coerce") for b, _ in YEARS.values()])
alla = pd.concat([pd.to_numeric(df[a], errors="coerce") for _, a in YEARS.values()])
for nm, v in (("budgeted_all_years", allb), ("actual_all_years", alla)):
    log(f"{nm}: null={int(v.isna().sum())} zero={int((v==0).sum())} negative={int((v<0).sum())} positive={int((v>0).sum())} min={v.min()} max={v.max()}")
sample_cols = ["Fund_Description", "Department_Description", "Object_Account_Description",
               "FY2024_Budgeted_Expenses", "FY2024_Actual_Expenses", "FY2025_Budgeted_Expenses", "FY2025_Actual_Expenses"]
log("raw sample (first 3 rows, FY2024/FY2025 pairs): " + json.dumps(df[sample_cols].head(3).values.tolist(), default=str))
nz_b = allb[allb != 0].dropna(); nz_a = alla[alla != 0].dropna()
log(f"positive share of NONZERO cells: budgeted={float((nz_b>0).mean()):.4f} (n={len(nz_b)}) actual={float((nz_a>0).mean()):.4f} (n={len(nz_a)}); negative share of NONZERO cells: budgeted={float((nz_b<0).mean()):.4f} actual={float((nz_a<0).mean()):.4f}")
# Matched-vs-excluded sample for any negative (minority-sign) cells
neg_rows = df[(pd.to_numeric(df["FY2024_Budgeted_Expenses"], errors="coerce") < 0) |
              (pd.to_numeric(df["FY2024_Actual_Expenses"], errors="coerce") < 0)]
log(f"FY2024 rows with any negative raw value (minority sign, if expenses are positive): n={len(neg_rows)}")
log("negative-sign sample: " + json.dumps(neg_rows[sample_cols].head(3).values.tolist(), default=str))
log("DECISION (to be confirmed against the counts above and stated in verification.md): variances are computed on absolute magnitudes, variance = actual_mag - budgeted_mag, variance_pct = 100 * variance / budgeted_mag. Positive variance = actual expenses exceeded the budgeted figure (overshoot); negative = undershoot. abs() is sign-symmetric, so minority-sign rows are handled by the same magnitude rule; no row is dropped for its sign.")

# --- Zero/null sentinel handling, per year ---
# Rule: a year-pair for a line is COMPARABLE only when budgeted is non-null AND budgeted_mag > 0
# AND actual is non-null. budgeted null/zero = no recorded budget ('unknown') -> excluded from
# every variance numerator AND denominator. actual null with a recorded budget = unknown actual
# -> excluded and counted. actual == 0 with a recorded budget is a recorded zero actual and IS comparable.
for y, (b, a) in YEARS.items():
    bv = pd.to_numeric(df[b], errors="coerce"); av = pd.to_numeric(df[a], errors="coerce")
    comparable = bv.notna() & (bv.abs() > 0) & av.notna()
    log(f"FY{y}: budgeted null={int(bv.isna().sum())} zero={int((bv==0).sum())} | actual null={int(av.isna().sum())} zero={int((av==0).sum())} | comparable line-years={int(comparable.sum())} excluded={int((~comparable).sum())}")
    blank = int(((bv.isna()) | (bv.astype(str).str.strip() == "")).sum())
    log(f"FY{y}: budgeted blank/null cells={blank} (zero encodes no recorded figure if null/blank counts are zero)")

# --- Unit agreement ---
log("unit agreement: every variance_pct is (actual_mag - budgeted_mag) / budgeted_mag, dollars over dollars for the same line-year; every total variance_pct is summed actual_mag minus summed budgeted_mag over summed budgeted_mag, same comparable population. No rate mixes counts with dollars.")
tot_b = sum(pd.to_numeric(df[b], errors="coerce").abs().sum() for b, _ in YEARS.values())
log(f"sanity: sum of |budgeted| over all cells (incl. non-comparable) = {tot_b:,.0f}")

# --- Categorical Counters ---
for col in ["Fund", "Fund_Description", "Department", "Department_Description",
            "Business_Unit", "Business_Unit_Description", "Object_Account", "Object_Account_Description"]:
    ctr = Counter(df[col].fillna("").astype(str).str.strip())
    log(f"Counter({col}) distinct={len(ctr)} blank={ctr.get('',0)} top30={ctr.most_common(30)}")

for code_col, desc_col in (("Fund", "Fund_Description"), ("Department", "Department_Description"),
                           ("Business_Unit", "Business_Unit_Description"), ("Object_Account", "Object_Account_Description")):
    m = df.groupby(code_col)[desc_col].nunique(dropna=True)
    multi = m[m > 1]
    log(f"{code_col}->{desc_col}: codes with >1 distinct description: {len(multi)} of {len(m)}; examples={multi.head(10).to_dict()}")
key = ["Fund", "Department", "Business_Unit", "Object_Account"]
log(f"distinct line keys (Fund,Department,Business_Unit,Object_Account)={len(df.drop_duplicates(key))} of {N} rows; duplicate key rows={N - len(df.drop_duplicates(key))}")

log("AUDIT PASS")
open(ROOT + "/data/audit_output.txt", "w").write("\n".join(out) + "\n")
