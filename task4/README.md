# Task 04 — Present Quantified Recommendations

## Deliverables
- `decision_memo.pdf` — decision requested, quantified findings, ranked actions, assumptions, risks and next steps.
- `task4_presentation.pptx` — 7-slide presentation following the supplied outline.
- `working_analysis.xlsx` — executive summary, included analysis population, category/region summaries, recommendations, validation and data dictionary.
- `cleaned_analysis.csv` — deduplicated and standardized data with calculated fields and inclusion flag.
- `analysis_population.csv` — rows used for profitability calculations.
- `ranked_recommendations.csv` — quantified independent scenarios.
- `validation_results.csv` and `evidence/validation-log.txt` — three executed validation cases.
- `task4_analysis.py` — reproducible transformation/validation script.
- `retail-sales-raw_original.csv`, `validation-template_original.csv`, `data_dictionary.csv` — source copies/reference.

## Business question
Rank three practical gross-margin improvements and estimate illustrative impact using the supplied fictional retail dataset.

## Tools and steps
1. Python 3 with pandas and numpy was used for validation, transformation and calculations.
2. Exact duplicate rows were removed (25 rows).
3. Category labels were trimmed and normalized to title case.
4. Dates were parsed; invalid dates are retained as missing parsed dates and not used for time trends.
5. Returned records and records with missing selling price are excluded from the main profitability population.
6. Calculations: sales = quantity × unit_price; cost = quantity × unit_cost; gross profit = sales − cost; gross margin = gross profit ÷ sales.
7. Summaries and scenario estimates were exported to CSV and Excel; memo and presentation were generated from those outputs.

## Key observed results
- Raw records: 525; after exact deduplication: 500; eligible analysis rows: 452.
- Sales: 716,540.00; cost: 465,111.83; gross profit: 251,428.17; gross margin: 35.09%.
- Currency is not specified in the source. Amounts are in source currency units.

## Ranked illustrative scenarios
- **1. Test a 2% price increase in the Office category** — impact 3,546.40. Assumption: 2% realized price uplift with unchanged unit volume and no added discounting or demand loss.\n- **2. Negotiate Office-category supplier costs down 3%** — impact 3,528.07. Assumption: 3% reduction in unit cost across the same Office volume; selling prices and mix unchanged.\n- **3. Improve South-region Accessories margin by 3 percentage points** — impact 987.60. Assumption: Raise gross margin from current level to +3 percentage points through mix, sourcing or discount controls; sales held constant.\n
## Assumptions and limitations
- Each scenario is independent; do not add impacts as a combined forecast.
- Price uplift assumes unchanged volume and no additional discounting/demand loss.
- Supplier savings assume the cost reduction is realized across the same Office volume.
- South Accessories margin uplift is a 3-percentage-point improvement at unchanged sales.
- No currency, operating expense, tax, freight, promotion or return-refund treatment is provided.
- Returned rows are excluded; no return-recovery benefit is estimated.
- Gross profit is not net profit or operating profit.

## Validation
- T01 normal input: processed source file and checked eligible row count.
- T02 empty input: verified clear rejection.
- T03 constraint violation: verified rejection of quantity <= 0.
See `validation_results.csv` and `evidence/validation-log.txt`.

## Reproduce
Place `retail-sales-raw_original.csv` beside `task4_analysis.py`, then run:
```bash
python solve.py
```
Requires `pandas` and `numpy`. The script writes the transformed analysis outputs to the current directory.

## Data handling
The supplied data is described as fictional practice data. No real customer records or credentials were added.
