# Nashville Budget Expenses - Budget vs Actual, FY2010-FY2025 (Machine Readable brief, 2026-12-01)

Analysis of Metro Nashville's budget-to-actual expense service (34,050 expense lines, pulled 2026-12-01): how far actual expenses land from budgeted, by year, fund, department, and object account, which lines miss most consistently, and the recording patterns inside the totals. All amounts are computed on absolute magnitudes; the source records expenses predominantly as positive numbers (see stats.json sign_convention). Spending-side companion to the 2026-11-29 revenues brief.

## Contents
- brief-draft.md - the brief
- stats.json - every figure in the brief
- sources.md - per-figure source audit
- verification.md - pre-flight audit record, methods checklist, verification ledger, story gate
- reviewer-notes.md - thesis (recorded before analysis) and challenge list
- charts/ - four data charts (matplotlib)
- hero.png - generated illustration with composited headline
- code/ - pull_data.py, years.py, audit.py, build_stats.py, charts.py, verify_independent.py, hero_composite.py
- data/ - expenses_raw.csv (34,050 rows), audit_output.txt, pull_log.json, verify_independent_output.json

## Dependencies (matches code imports, sync gate section 10.3)
- pull_data.py: requests, pandas (plus standard library json, time)
- audit.py: pandas, numpy (plus standard library json, collections)
- build_stats.py: pandas, numpy (plus standard library json)
- charts.py: matplotlib (plus standard library json)
- verify_independent.py: standard library only (csv, json, collections), plus the package's own years.py column map
- hero_composite.py: Pillow (plus standard library glob)
- years.py: no imports (shared fiscal-year column map)

## Reproduce
python3 code/pull_data.py && python3 code/audit.py && python3 code/build_stats.py && python3 code/verify_independent.py && python3 code/charts.py

## License
Brief text and derived data products: CC BY 4.0 (see LICENSE). Underlying records are Metro Nashville government open data.

## Reuse and citation
Please cite: Machine Readable, "Nashville's spending ledger" (2026-12-01), https://github.com/adowlen/nashville-budget-expenses-data-brief

Part of Machine Readable: https://adowlen.github.io/machine-readable/
