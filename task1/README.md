# Retail Transaction Cleaning — Task 01

## Project context
This is a simulated retail profitability practice project. The supplied data is treated as fictional practice data, not a real client dataset.

## Input files
- `retail-sales-raw.csv` — original supplied input (525 records, 8 fields).
- `data-dictionary.xlsx` — field definitions used to interpret the columns.
- `validation-template.csv` — supplied validation structure, completed as `validation-results.csv`.

The original input file has not been modified.

## Tools
- Python
- pandas
- NumPy
- CSV and Excel file handling

## Cleaning workflow
1. Loaded the original CSV into a separate in-memory working copy.
2. Identified exact duplicate rows using all input columns. Kept the first occurrence and removed subsequent exact copies.
3. Inspected repeated `order_id` values. In the raw file, repeated order IDs were associated with exact duplicate transaction rows; after exact duplicate removal, no repeated order IDs remained.
4. Parsed `date` strictly using the `YYYY-MM-DD` format. Invalid dates were quarantined rather than guessed or repaired.
5. Quarantined rows with missing `unit_price`; no prices were imputed.
6. Trimmed category and region whitespace and standardized labels to title case in the accepted output.
7. Kept only records with valid dates and non-missing prices in the clean output.
8. Calculated `sales_amount = quantity × unit_price` only for valid, non-returned transactions. Returned transactions have a blank `sales_amount`.
9. Reconciled input, duplicate, quarantined, and accepted row counts in `quality-log.csv`.

## Results
| Measure | Result |
|---|---:|
| Input rows | 525 |
| Exact duplicate rows removed | 25 |
| Rows after exact duplicate removal | 500 |
| Duplicate order IDs before exact deduplication | 25 |
| Duplicate order IDs after exact deduplication | 0 |
| Invalid-date rows after deduplication | 10 |
| Missing-price rows after deduplication | 8 |
| Rows quarantined (union of issues) | 17 |
| Accepted clean rows | 483 |

Reconciliation: 525 input rows = 25 exact duplicate rows removed + 17 quarantined rows + 483 accepted rows.

## Output files
- `retail-sales-clean.csv` — cleaned accepted transactions, including `sales_amount`.
- `quality-log.csv` — row counts and quality observations.
- `quarantined-records.csv` — rows excluded due to invalid dates and/or missing prices, with a reason column.
- `exact-duplicates-removed.csv` — exact duplicate copies removed; the first copy was retained.
- `validation-results.csv` — three validation cases with expected result, observed result, status, and evidence.
- `clean_transactions.py` — reproducible cleaning and validation script.
- `README.md` — this report.

## Assumptions and limitations
- A duplicate is defined as an exact match across all original input fields. The first copy is retained.
- Repeated order IDs were inspected. No distinct non-identical records sharing an order ID remained after exact duplicate removal.
- Dates are accepted only when they match the supplied `YYYY-MM-DD` format.
- Missing prices and invalid dates are quarantined, not filled or inferred.
- `returned` values are expected to be 0 or 1 in this practice dataset. Sales amount is calculated only when `returned = 0`.
- This task does not define a currency, so `sales_amount` is reported as a numeric amount without a currency symbol.
- The validation constraint test uses a temporary synthetic negative-price example and does not alter the original input.

## Reproducibility
Run from the folder containing the original `retail-sales-raw.csv`:

```bash
python clean_transactions.py
```

Required Python packages: `pandas` and `numpy`.

## Validation summary
See `validation-results.csv` for the normal-input test, empty-input test, and negative-price constraint test. Tests are marked PASS only where the observed result supports the expected result.
