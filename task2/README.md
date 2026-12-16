# Retail Sales & Margins — Task 02

## Objective
Analyze the fictional retail practice data and compute net sales and gross profit by month and category, with region-level detail and return-rate reporting.

## Files
- `retail-sales-raw-original.csv` — unchanged supplied input.
- `retail-sales-cleaned.csv` — deduplicated and valid transaction rows used for analysis.
- `retail-sales-analysis-detail.csv` — cleaned rows with calculated sales, cost, profit, margin and month.
- `Retail_Sales_Analysis.xlsx` — analysis workbook (monthly/category output, KPI summary, monthly totals, category totals, month-region-category detail, cleaned detail, validation and findings).
- `validation-results.csv` — three executed validation cases.
- `run_analysis.py` — reproducible analysis script.
- `findings-report.md` — short findings and methodology.

## Method and cleaning decisions
Input contained 525 rows and 8 fields. Exact duplicate records were removed (25 rows). Then 17 additional rows were excluded because at least one required field failed validation (invalid/missing date, missing required numeric value, non-positive quantity, negative price/cost, invalid return flag, or missing region/category). No values were imputed. Category and region labels were trimmed and title-cased for consistent grouping. The original file is retained unchanged.

The source has 25 exact duplicate rows, 10 rows with invalid dates after deduplication, and 8 rows with missing unit price after deduplication. Some excluded rows may contain more than one issue; the exclusion count is row-based and not additive across issue types.

## KPI definitions
- Net sales = quantity × unit price for valid non-returned rows.
- Cost = quantity × unit cost for the same non-returned rows.
- Gross profit = net sales − cost.
- Gross margin % = gross profit / net sales; shown as N/A if net sales is zero.
- Return rate = returned valid transactions / all valid transactions. Returned transactions remain in the return-rate denominator but contribute zero to net sales and cost, as directed by the learning guide.

## Results
- Valid transactions analyzed: 483
- Returned valid transactions: 39
- Net sales: 699,180.00
- Cost of sales: 454,517.12
- Gross profit: 244,662.88
- Gross margin: 34.99%
- Return rate: 8.07%

## Findings
- Across 483 valid transactions, net sales were 699,180.00 and gross profit was 244,662.88, producing a gross margin of 35.0%.
- 2026-03 was the highest-sales month, with net sales of 150,400.00.
- Home generated the highest category net sales (190,450.00).
- Home recorded the highest category gross margin (36.0%).
- The return rate was 8.1% (39 returned transactions out of 483 valid transactions).

## Validation
`validation-results.csv` documents the normal case, empty-input case and zero-quantity constraint violation. Expected and observed outputs are recorded with evidence. All tests are executed by the accompanying script.

## Reproduce
Requires Python 3.10+ and `pandas`, `numpy`, `openpyxl`.
```bash
pip install pandas numpy openpyxl
python solve.py
```

## Assumptions and limitations
- The practice input is fictional and represents a simulated case, not a real client.
- Exact duplicate rows are treated as accidental duplicate transactions and removed.
- Rows with invalid/missing dates or required numeric/dimension fields are excluded rather than guessed or imputed.
- Returned rows are excluded from sales and cost but counted in return-rate denominator.
- Currency is not specified in the supplied dictionary; values are reported in source units, without a currency symbol.
- The supplied template is populated at month/category level; the workbook also includes region-level breakdowns.
