# Task 03 — Build Management KPI Dashboard

## Deliverables
- `Management_KPI_Dashboard.xlsx`: dashboard, filters, four KPI cards, monthly trend, category margin comparison, regional comparison, supporting detail, reconciliation and validation.
- `Dashboard_Validation_Completed.xlsx`: supplied validation workbook populated with regional net-sales checks.
- `validation-results.csv` and `reconciliation.csv`.
- Original, cleaned and enriched CSVs; data dictionary; blank validation template; findings report; reproducibility script.

## Use the dashboard
Open the Excel workbook in desktop Microsoft Excel. On the Dashboard sheet select Region in B4 and Month in E4. Select All in both cells to reset. KPI cards and analysis tables/charts respond to the selections. Data and supporting summaries are on separate sheets.

## KPIs
Net sales = quantity × unit price for valid non-returned rows. Gross profit = net sales less quantity × unit cost for the same rows. Gross margin = gross profit / net sales. Return rate = returned valid transactions / all valid transactions. Returned rows are excluded from sales/cost but counted in return-rate denominator.

## Preparation and assumptions
Source: fictional retail practice CSV with 525 records and 8 fields. Exact duplicates removed: 25. Additional invalid rows excluded: 17. Required dates/numbers/region/category must be present; quantity must be positive; price/cost nonnegative; returned must be 0 or 1. No imputation. Currency is not specified, so values are in source units. Date range: 2026-01-01 to 2026-05-30.

## Results
Valid rows: 483; net sales: 699,180.00; gross profit: 244,662.88; gross margin: 34.99%; return rate: 8.07%.

## Task 02 reconciliation
Prior Task 02 baseline: 483 valid rows, net sales 699,180.00, gross profit 244,662.88. Current Task 03 recomputation: 483 valid rows, net sales 699,180.00, gross profit 244,662.88. Differences: rows 0, net sales 0.00, gross profit 0.00. Review the Reconciliation sheet.

## Validation
Three cases are recorded: normal all-data totals; no-data filter combination; manually calculated North + January 2026 subset. Reset both dropdowns to All to restore full totals.

## Reproduce
Install Python 3.10+, pandas, numpy, openpyxl. Run `python solve.py`.

## Limitations
Dropdowns are Excel data-validation filters, not Power BI slicers. Formula recalculation is best supported in desktop Excel. All source data is synthetic practice data.
