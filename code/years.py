"""Shared year-column map. Field names are uniform in this service:
FY<year>_Budgeted_Expenses / FY<year>_Actual_Expenses for every year 2010-2025.
This map is the single place that pairing is defined, and audit.py verifies
every name exists in the pulled columns."""
YEARS = {y: (f"FY{y}_Budgeted_Expenses", f"FY{y}_Actual_Expenses") for y in range(2010, 2026)}
