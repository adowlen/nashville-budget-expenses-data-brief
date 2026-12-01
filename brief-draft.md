# Nashville's spending ledger: FY2025 came in $388.3 million under budget, and actual expenses have landed under budget in all 16 recorded years

**One-line summary:** In FY2025, the most recent completed year in Metro's budget-to-actual expense service, actual expenses on the 10,950 comparable expense lines were $3,034,667,012 against $3,423,011,200 budgeted, a variance of -$388,344,188 (-11.35 percent, derived).

Start with how this dataset records money. Machine Readable pulled the full Metro Budget to Actual Expenses service from Metro's ArcGIS service on December 1, 2026; the pulled row count matches the server's own count exactly (34,050). One row is one expense line - a Fund / Department / Business Unit / Object Account combination - carrying a budgeted and an actual expense figure for each fiscal year from FY2010 through FY2025. Expense amounts are recorded predominantly as positive numbers in the source (99.85 percent of nonzero budgeted cells and 98.98 percent of nonzero actual cells are positive), and a zero encodes no recorded figure: the service contains no blank or null year cells. Every figure in this brief is computed on absolute magnitudes, and variance is printed everywhere as actual minus budgeted on those magnitudes: a positive variance means actual expenses exceeded the budgeted figure (overshoot), a negative variance means they fell short (undershoot).

A line-year counts in a variance only when the line records a budget above zero and records an actual for that year (the comparable rule). Across the 16 years that gives 182,627 comparable line-years out of 544,800 line-year cells. Actual expenses recorded on lines with no recorded budget for that year are excluded from every variance figure and are reported separately in the Methods section, because a variance against no recorded budget is not defined in this dataset. This brief is the spending-side companion to the November 29, 2026 revenue brief; the two services have different line populations and no figure joins them.

## The sixteen years

On comparable lines, the 16-year totals are $37,164,168,609 budgeted and $34,491,534,016 actual, a variance of -$2,672,634,593 (-7.19 percent, derived). The comparable total is under budget in every one of the 16 years, by between -1.00 and -11.35 percent. The year-by-year totals (all derived, comparable lines only):

- FY2010: $1,601,413,575 budgeted, $1,519,935,095 actual, -5.09 percent, 10,673 comparable lines.
- FY2011: $1,588,285,250 budgeted, $1,444,519,908 actual, -9.05 percent, 11,929 lines.
- FY2012: $1,659,238,472 budgeted, $1,598,555,051 actual, -3.66 percent, 11,742 lines.
- FY2013: $1,756,733,031 budgeted, $1,668,846,994 actual, -5.00 percent, 11,254 lines.
- FY2014: $1,845,601,371 budgeted, $1,766,860,217 actual, -4.27 percent, 11,725 lines.
- FY2015: $1,969,345,072 budgeted, $1,860,370,722 actual, -5.53 percent, 11,426 lines.
- FY2016: $2,051,798,422 budgeted, $1,918,279,460 actual, -6.51 percent, 11,499 lines.
- FY2017: $2,173,784,817 budgeted, $2,152,040,928 actual, -1.00 percent, 11,543 lines.
- FY2018: $2,335,351,826 budgeted, $2,167,728,301 actual, -7.18 percent, 12,031 lines.
- FY2019: $2,388,192,825 budgeted, $2,197,619,527 actual, -7.98 percent, 11,803 lines.
- FY2020: $2,498,843,149 budgeted, $2,216,161,819 actual, -11.31 percent, 11,502 lines.
- FY2021: $2,460,527,200 budgeted, $2,300,891,115 actual, -6.49 percent, 10,608 lines.
- FY2022: $2,793,792,200 budgeted, $2,582,757,510 actual, -7.55 percent, 11,102 lines.
- FY2023: $3,114,162,900 budgeted, $2,821,753,748 actual, -9.39 percent, 11,221 lines.
- FY2024: $3,504,087,300 budgeted, $3,240,546,610 actual, -7.52 percent, 11,619 lines.
- FY2025: $3,423,011,200 budgeted, $3,034,667,012 actual, -11.35 percent, 10,950 lines.

Recording check on FY2010: unlike the companion revenue view, this service's FY2010 column shows no budget-matching pattern. The recorded actual matches the recorded budget within 0.01 percent on 468 of 10,673 comparable FY2010 lines (4.38 percent, derived), inside the 1.69 to 5.77 percent range recorded for the other 15 years. No year in this service is set aside on recording grounds.

The individual lines sit much farther from budget than the totals do. Across all 182,627 comparable line-years, the median line misses its budget by 31.38 percent in one direction or the other (derived); 16.69 percent of line-years land within 5 percent of budget, 26.23 percent within 10 percent, and 55.08 percent land more than 25 percent away from their budgeted figure. Line-years split 33.64 percent over budget, 62.36 percent under, and 4.00 percent exactly on it. The totals' undershoot is therefore not a small number of lines landing slightly under: most comparable lines record actuals under their budgets, and the median line is about a third away from its budgeted figure.

Human scale (derived): the FY2025 variance of -$388,344,188 is about -$1,063,957 for each day of that fiscal year, against budgeted expenses of about $9,378,113 per day.

## The most recent years: FY2024 and FY2025

By fund, FY2024 and FY2025 combined (derived; comparable line-years in parentheses):

- GSD General: $3,206,291,100 budgeted, $2,902,008,244 actual, -9.49 percent (16,286 line-years).
- MNPS General Purpose: $2,521,946,500 budgeted, $2,234,134,419 actual, -11.41 percent (6,031 line-years).
- USD General: $373,779,900 budgeted, $328,375,809 actual, -12.15 percent (220 line-years).
- GSD Debt Service: $515,499,400 budgeted, $508,367,287 actual, -1.38 percent (10 line-years; group built from fewer than 30 comparable line-years).
- MNPS Debt Service: $269,976,900 budgeted, $263,413,834 actual, -2.43 percent (12 line-years; group built from fewer than 30 comparable line-years).
- USD Debt Service: $39,604,700 budgeted, $38,914,029 actual, -1.74 percent (10 line-years; group built from fewer than 30 comparable line-years).

The two debt-service groups with the smallest percentages rest on 10 to 12 comparable line-years each and are printed with their counts for that reason; the three general funds, which carry most of the dollars, record -9.49 to -12.15 percent.

By department, the largest two-year dollar variances are MNPS at -10.54 percent (-$294,375,147, 6,043 line-years), Administrative at -10.00 percent (-$125,959,962, 293 line-years), Fire at -15.34 percent (-$65,609,711, 574 line-years), and Police at -4.76 percent (-$28,970,728, 2,601 line-years).

By object account, the largest two-year dollar variance is Regular Pay at -17.82 percent (-$451,833,648, 1,103 line-years), followed by Management Consultant at -50.81 percent (-$58,017,055, 290 line-years) and Electric at -31.50 percent (-$28,217,178, 241 line-years). The largest positive account variance is Holiday Pay at +106.79 percent (+$23,962,660, 306 line-years). Account groups aggregate the same account label across funds and business units, so their line-year counts are printed with every percentage. One account entry rests on a small count and is flagged at the point of use: Pnsn-Service records -50.67 percent (-$28,912,780) on 2 comparable line-years.

The largest individual lines in FY2024-FY2025 are personnel and benefit lines whose recorded actuals are far below their recorded budgets, including three lines that record a budget and a $0 actual across the two years: MNPS School Operating Budgets Regular Pay -$155,269,140 (-98.97 percent, 2 line-years), Fire USD Fire Operations Regular Pay -$42,247,996 (-33.49 percent, 2 line-years), Administrative Benefit Adjustments Employer Group Health -$30,992,900 (-100.00 percent, 2 line-years), Administrative PayPlan Improvements Regular Pay -$29,823,900 (-100.00 percent, 2 line-years), and MNPS Human Resources & Org Dev Regular Pay -$28,996,641 (-72.66 percent, 2 line-years). A recorded $0 actual against a recorded budget is a recorded figure in this service, not a missing one; what it records - a line budgeted centrally and spent on other lines, or spending that did not occur - is not stated in the service, and the alternative-explanations section below carries that limit.

## Lines that miss the same way, year after year

Restricting to lines with at least five comparable years (14,290 lines) and counting direction by year, a set of lines records actual under budget in at least 8 years and over budget in at most 2 (totals across each line's comparable years, derived):

- MNPS School Operating Budgets / Regular Pay (MNPS General Purpose): under in 16 of 16 comparable years, total -99.14 percent (-$355,230,982).
- FIR USD Fire Operations / Regular Pay (USD General, Fire): under in 16 of 16 years, total -31.29 percent (-$216,842,374).
- ADM Benefit Adjustments / Employer Group Health (GSD General, Administrative): under in 15 of 15 years, total -100.00 percent (-$109,289,040; recorded actual $0 across those years).
- FIR GSD EMS Operations / Regular Pay (GSD General, Fire): under in 16 of 16 years, total -28.44 percent (-$90,363,995).
- MNPS Human Resources & Org Dev / Regular Pay (MNPS General Purpose): under in 14 of 16 years, total -52.08 percent (-$69,930,114).

And in the other direction (over in at least 8 years, under in at most 2):

- FIR USD Fire Operations / Holiday Pay (USD General, Fire): over in 16 of 16 years, total +537.25 percent (+$32,807,891).
- FIR GSD EMS Operations / Holiday Pay (GSD General, Fire): over in 16 of 16 years, total +4,463.79 percent (+$18,283,667, on $409,600 budgeted across those years; the percentage is printed with its base because the budgeted base is small).
- MNPS Stratford STEM Magnet HS / Regular Pay (MNPS General Purpose): over in 14 of 16 years, total +26.45 percent (+$13,756,809).
- ADM Barnes Affordable HsgTrust / Transfer HOT Short-term Rental (GSD General, Administrative): over in 9 of 10 years, total +146.74 percent (+$12,898,581).
- MNPS John Overton High / Regular Pay (MNPS General Purpose): over in 15 of 16 years, total +7.70 percent (+$8,983,753).

Across all 16 years by fund (derived): GSD General -7.92 percent (-$1,289,582,481), MNPS General Purpose -5.87 percent (-$843,933,388), USD General -12.23 percent (-$254,964,391), GSD Debt Service -4.58 percent (-$120,486,943), MNPS Debt Service -6.56 percent (-$93,713,215), USD Debt Service -19.98 percent (-$69,954,176).

## What this might mean

One reading of the pattern is that the budgeted figures for a recurring set of lines are set from a base that the recorded actuals do not follow: the comparable total is under budget in all 16 years, 62.36 percent of comparable line-years record actuals under budget, and named personnel lines record the same direction in 14 to 16 of their comparable years. On that reading, the undershoot is a property of how the budget is built line by line - centrally held benefit and pay-plan lines that record budgets and $0 actuals, and school and fire operations lines whose budgets sit in one business unit while actuals record across others - as much as it is a property of spending during the year.

The strongest alternative explanation is that the comparable population itself shapes the headline: actual expenses recorded on lines with no recorded budget are excluded by the comparable rule, and they are large - $440,113,885 on 5,859 lines in FY2025 and $247,816,532 on 5,390 lines in FY2024. If a material share of spending is budgeted on one line and recorded as actual on another, the comparable total understates actual spending relative to budget by construction, and part of the -11.35 percent FY2025 figure measures that recording split rather than spending below plan. A second alternative is that the budgeted column may not be the same kind of figure in every year - the service does not state whether each year's budgeted figure is the adopted budget, an amended budget, or a final budget - and a budget that carries contingency, vacancy, or benefit amounts centrally would record undershoots on those lines in every year without any line's operations changing. The dataset alone cannot separate these readings, and this brief does not.

## Who can act

- **Metro Department of Finance (Office of Management and Budget)**, which assembles the budget and publishes this service: the lever is the line-level budget base for the persistent lines - printing, for each line that has missed in the same direction in 8 or more of the last 10 recorded years, the budgeted figure alongside the trailing actuals in the budget document itself, and identifying lines that are budgeted centrally and spent elsewhere. Cost class: low-cost operational change (a tabulation of this same dataset). Outcome measure: the count of same-direction persistent lines and the median line-level variance in this same service on a later pull.
- **Metro Council Budget and Finance Committee**, which adopts the budget: the lever is requesting, for the largest persistent lines, a presentation that pairs each budgeted line with the lines on which its actuals record, so a budget held on one line and spent on another does not read as a -100 percent line beside an unbudgeted actual. Cost class: low-cost operational change. Outcome measure: paired-line presentations identified in this service's documentation on a later pull.
- **Metro Department of Finance**, for the published record itself: the lever is documenting two recording practices in the service's metadata - whether each year's budgeted column is the adopted or a later amended figure, and how actuals recorded on lines with no recorded budget (FY2025: $440,113,885 on 5,859 lines) relate to the lines that carry those budgets. Cost class: low-cost operational change. Outcome measure: the service's field descriptions on a later pull.

## Methods

- Snapshot: Metro Budget to Actual Expenses (FY2010 - Present) (Metro_Budget_to_Actual_Expenses_(FY2010_-_Present)_, ArcGIS FeatureServer layer 0), Metropolitan Government of Nashville and Davidson County, pulled December 1, 2026; server count 34,050, pulled rows 34,050. Exact date range: fiscal years 2010 through 2025, the 16 paired budgeted/actual column pairs in the service (field names are uniform - FY2010_Budgeted_Expenses / FY2010_Actual_Expenses through FY2025 - and the pairing used is recorded in code/years.py and verified in the audit).
- Sign and zeros: amounts are recorded predominantly as positive numbers (99.85 percent of nonzero budgeted cells, 98.98 percent of nonzero actual cells); all figures use absolute magnitudes, which handles the minority-sign cells (267 budgeted and 2,360 actual nonzero cells are negative) by the same rule. A zero in a year column encodes no recorded figure (the service has no blank or null year cells). A line-year is comparable only when the budgeted figure is recorded and above zero and an actual is recorded; a recorded zero actual against a recorded budget is comparable and records a -100 percent variance for that line-year.
- Excluded actuals: actual expenses recorded on lines with no recorded budget for that year are excluded from every variance: $247,816,532 in FY2024 (5,390 lines) and $440,113,885 in FY2025 (5,859 lines), with the full per-year table in stats.json (recording_artifacts_by_year). Readers comparing citywide expense totals from other Metro publications should expect this brief's comparable-line totals to differ from all-lines totals by those amounts.
- Categories: fund, department, business unit, and account labels are the service's own descriptions. Code-to-description mapping is one-to-one for every code in the file (6 funds, 54 departments, 1,275 business units, 449 object accounts; audit Counters in data/audit_output.txt), and all 34,050 rows carry distinct Fund/Department/Business Unit/Object Account keys, so no line is double-counted. Object-account descriptions are not unique to one code (443 descriptions for 449 codes), so account groups in this brief aggregate by description label and can combine more than one code carrying the same label. Whether labels changed in ways that keep the same description string cannot be determined from this service.
- Causality: no causal claim is made. The brief describes recorded variances and their persistence; it does not attribute any year's variance to a policy, an economic condition, or a forecasting practice, because the service records none of those.
- Exposure: variances are dollar-weighted totals over the comparable population, not samples; line-level percentages are printed with their line-year counts, and any group built from fewer than 30 comparable line-years is flagged where it appears.
- Budgeted-figure definition: the service does not state whether the budgeted column is the adopted, amended, or final budget for each year; no figure in this brief depends on which it is, and the limit is stated wherever a reading would.
- Full audit, join-hygiene, and verification records: verification.md and sources.md in this package; every figure reproduces from data/expenses_raw.csv.
