# Verification - Nashville Budget to Actual Expenses brief, 2026-12-01

Python environment: system python3 (pandas 2.1.4, numpy, requests, matplotlib, Pillow verified importing together in one interpreter at run start).

## Thesis (story gate 13.1, recorded BEFORE analysis, in reviewer-notes.md)
Across FY2010-FY2025, Nashville's actual expenses land close to budget in total in most years, but that aggregate closeness is produced by offsetting line-level variances, while a persistent set of fund, department, and object-account lines overshoots or undershoots budget in the same direction year after year, and the largest variances in the most recent completed years are concentrated in a few funds, departments, and accounts. REFINEMENT (recorded after analysis, per section 13.1 - the thesis changes, never the numbers): the data do not support "close in most years." The comparable total is under budget in all 16 years, by -1.00 to -11.35 percent (16-year total -7.19 percent), and the line-level pattern is one-sided rather than offsetting (62.36 percent of comparable line-years under budget, 33.64 percent over, median absolute miss 31.38 percent). The brief is ordered to serve the refined thesis: a persistent, one-directional undershoot in the totals, carried by persistent same-direction lines, with the excluded-unbudgeted-actuals caveat printed as the strongest alternative explanation.

## Pre-flight audit
Script: code/audit.py. Output: data/audit_output.txt. Result: AUDIT PASS, run before build_stats, charts, and prose.

- Sign convention / polarity check (the critical check for this dataset): expenses are recorded predominantly as POSITIVE numbers - the opposite sign convention from the companion revenue view. Of nonzero cells, budgeted is positive in 99.85% (n=182,627) and actual in 98.98% (n=230,248); negative nonzero cells are 267 budgeted and 2,360 actual. There are NO nulls in any year column; a zero encodes no recorded figure (362,173 of 544,800 budgeted cells and 314,552 of 544,800 actual cells are zero). DECISION, printed in the brief and stats.json: all variances use absolute magnitudes, variance = actual_mag - budgeted_mag, variance_pct = 100 * variance / budgeted_mag. Positive variance = overshoot; negative = undershoot. Matched-vs-excluded sample for the sign rule: audit prints the first 3 raw rows and the FY2024 minority-sign sample (292 rows with any negative raw value). abs() is sign-symmetric, so no row is dropped for its sign.
- Zero/null sentinel handling: a line-year is comparable only when budgeted is recorded, |budgeted| > 0, and actual is recorded. Per-year comparable counts run 10,608-12,031 of 34,050 lines (full table in data/audit_output.txt). "Unknown" (no recorded budget) line-years are excluded from every variance numerator AND denominator and counted; actual recorded on no-budget lines is totaled separately per year in stats.json (FY2024 $247,816,532; FY2025 $440,113,885).
- Numerator/denominator unit agreement: every variance_pct is dollars over dollars for the same line-year or the same stated aggregate population; asserted in audit and reproduced by the independent verifier.
- Categorical exhaustiveness: audit records Counters for Fund (6), Fund_Description (6), Department (54), Department_Description (54), Business_Unit (1,275), Business_Unit_Description (1,275), Object_Account (449), Object_Account_Description (443). Code-to-description mapping is one-to-one for every code (0 codes with more than one description on all four pairs). Object-account descriptions are NOT unique to a code (443 descriptions for 449 codes), so account groups aggregate by description label; the brief's Methods state this. All 34,050 rows carry distinct Fund/Department/Business_Unit/Object_Account keys; duplicate key rows = 0.
- Year-column pairing: field names are uniform (FY<year>_Budgeted_Expenses / FY<year>_Actual_Expenses for all 16 years); the pairing in code/years.py is asserted against the pulled columns in the audit.

## Join hygiene (Section 10.2)
- No external join is performed; all groupings are internal to the single service.
- Physical scale: 34,050 expense lines, 16 fiscal years, $37,164,168,609 budgeted and $34,491,534,016 actual on the 182,627 comparable line-years - printed alongside the shares in the brief.
- Built-in internal control group: the independent verifier's fund-group sums reproduce the overall comparable totals exactly for both the recent window and all years (control_fund_sum_recent, control_fund_sum_all in data/verify_independent_output.json), i.e. the parts sum to the whole under an independent implementation.

## Methods checklist (Section 3)
- Base rates and exposure: variances are dollar-weighted population totals over the comparable population, not samples; no external exposure denominator exists or is implied. Line-level percentages always carry their line-year counts.
- Direction of causality: no causal claim is made; persistence is described, and the "What this might mean" section carries the strongest alternative explanations (the comparable-population recording split and the budgeted-column assembly) alongside the reading.
- Category and definition changes over the window: checked. Code/description mappings are stable and one-to-one across the file; no rename pair comparable to the revenue view's BEP/TISA pattern was found in the headline figures. Whether the budgeted column is adopted, amended, or final is NOT stated in the service - flagged prominently in the brief and Methods; INCOMPLETE CHECK (cannot be completed from this dataset).
- Exact date range: fiscal years 2010-2025, stated in the brief, stats.json, and Methods.
- Joins: none. Match-rate item not applicable; internal classification covers all 34,050 lines.
- Small counts: percentages on groups built from fewer than 30 comparable line-years are flagged at the point of use (the three recent debt-service funds at 10-12 line-years, and Pnsn-Service at 2 line-years in the recent account table). The +4,463.79 percent consistent-over figure is printed with its budgeted base ($409,600) because the base is small.
- Official definitions: fund, department, business unit, and account labels are the service's own descriptions; "budgeted" and "actual" are the service's own column labels, with the adopted/amended limit stated.
- Recording artifacts (found by the audit/build, printed in the brief): no FY2010 budget-matching pattern in this service (4.38 percent of comparable FY2010 lines within 0.01 percent, inside the 1.69-5.77 percent range of the other years) - the check the revenue brief's FY2010 finding required, run and negative here. A second recording pattern is printed in the brief: named lines record a budget and a $0 actual in all of their comparable years (e.g. ADM Benefit Adjustments / Employer Group Health, $109,289,040 budgeted and $0 actual over 15 years); the brief prints the pattern and the limit on what it can mean.

## Independent verification
Script: code/verify_independent.py (separate csv-only implementation, standard library; shares only the years.py column map). Output: data/verify_independent_output.json. PASS: all 54 checks pass - rows 34,050; per-year budgeted and actual totals and comparable counts for all 16 years; fund-table reproduction for recent and all years; fund-sum internal controls; sign-split checks.

## Sync gate (Section 10.3)
- README dependency list matches code imports (requests/pandas for pull; pandas/numpy for audit and build; matplotlib for charts; Pillow for hero composite; standard library only for the verifier, plus years.py).
- Every number in brief-draft.md cross-checked against stats.json after the final build_stats run, including derived figures (-388,344,188 / 3,423,011,200 = -11.35%; -2,672,634,593 / 37,164,168,609 = -7.19%; 468 / 10,673 = 4.38%; -388,344,188 / 365 = -1,063,957 per day).

## Story gate (Section 13)
- Thesis: above, recorded before analysis, with the data-driven refinement recorded.
- Cold reader: COMPLETED 2026-12-01 (fresh re-read of the finished brief only, no stats file or builder notes). Return:
  1. Point: "Nashville's actual expenses have come in under budget in every one of the 16 recorded years - FY2025 by $388.3 million - while the typical individual line misses its budget by about a third and a named set of personnel, benefit, and holiday-pay lines misses in the same direction in nearly every year, though a large block of actual spending recorded on unbudgeted lines means part of the gap may be recording, not spending."
  2. Most memorable number: "-$388,344,188 - the FY2025 variance, about -$1,063,957 per day."
  3. Bored/lost: "'The sixteen years' - the 16-item year-by-year list blurs together; the list is the auditable year table, and the all-years-under pattern is stated before it, but a reader skimming will lose the thread there. A secondary snag: the -100 percent lines raise a question the brief answers only in the following section and again in the alternative-explanations section."
  Story gate PASS against the refined thesis: the returned point matches in substance (all-years undershoot, FY2025 headline, persistent same-direction lines, unbudgeted-actuals caveat), and the memorable number is the headline finding. The bored point is recorded; no figure was changed.
- Human-scale conversion: headline carries one, labeled derived - the FY2025 variance of -$388,344,188 is about -$1,063,957 per day of the fiscal year (stats.json human_scale_derived).

## Hero check
hero.png was viewed after compositing (and again after a text-position fix): generated illustration (open city ledger and balance scale with a tall budgeted coin stack against a short actual stack, tall amber bar and short teal bar, municipal building behind, charcoal/amber/teal palette), headline composited over a gradient scrim in the clean top field, fully legible, no clipping, no overlap with the art. PASS. Source art in hero_source/.

## Chart check
All four charts were viewed after rendering. Two rendering defects were found and fixed during the build: fund-chart annotations overlapping axis labels (fixed with in-bar labels and axis headroom) and a consistent-missers chart whose categorical axis collapsed under text annotations in this matplotlib version (fixed by plotting on numeric positions with explicit tick labels in both horizontal charts). Final renders are clean, with all labels and footnotes inside the frame.

## Privacy check
The brief names only aggregate figures and Metro's own fund, department, business unit, and account labels from a public budget dataset. No individual or personal data appears anywhere in the package.
