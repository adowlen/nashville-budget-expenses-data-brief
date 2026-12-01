# Sources - Nashville Metro Budget to Actual Expenses brief, 2026-12-01

Single primary source for every figure: **Metro Budget to Actual Expenses (FY2010 - Present) (Metro_Budget_to_Actual_Expenses_(FY2010_-_Present)_, ArcGIS FeatureServer layer 0)**, Metropolitan Government of Nashville and Davidson County, https://services2.arcgis.com/HdTo6HJqh92wn4D8/ArcGIS/rest/services/Metro_Budget_to_Actual_Expenses_(FY2010_-_Present)_/FeatureServer/0 - pulled 2026-12-01, server count 34,050, pulled rows 34,050 (data/expenses_raw.csv, data/pull_log.json). All variances are derived from this service on absolute magnitudes (sign convention in the brief's Methods) and labeled derived in the brief.

| Figure in brief | Fields | Basis |
|---|---|---|
| 34,050 lines; 182,627 comparable line-years | All 32 year columns (16 budgeted/actual pairs, code/years.py) | Comparable = budgeted recorded and > 0 in magnitude, actual recorded |
| FY2025: $3,423,011,200 budgeted, $3,034,667,012 actual, -11.35% | FY2025_Budgeted_Expenses, FY2025_Actual_Expenses | 10,950 comparable lines |
| FY2024: $3,504,087,300 budgeted, $3,240,546,610 actual, -7.52% | FY2024 pair | 11,619 comparable lines |
| 16-year totals: $37,164,168,609 / $34,491,534,016, -7.19% | All year pairs | Comparable population; total under budget in all 16 years |
| Line-year distribution (median miss 31.38%; 55.08% more than 25% off) | All year pairs | Comparable line-years, magnitudes |
| FY2010 recording check (468 of 10,673 within 0.01%; no artifact) | FY2010 pair | stats.json recording_artifacts_by_year |
| Excluded unbudgeted actuals (FY2024 $247,816,532; FY2025 $440,113,885) | All year pairs | Actual recorded where budgeted is zero/absent |
| Fund / department / account tables, recent and all-years | Fund_Description, Department_Description, Business_Unit_Description, Object_Account_Description | stats.json group tables, line-year counts printed |
| Consistent missers (direction counts by line) | Line key = Fund/Department/Business_Unit/Object_Account | Lines with 5+ comparable years; thresholds in brief |

No second dataset is used. No figure is taken from any other publication. This brief is the spending-side companion to the 2026-11-29 revenues brief (Metro Budget to Actual Revenues view); the two services share no line key, their line populations differ (34,050 expense lines vs 985 revenue lines), and no figure in either brief is joined to the other.
