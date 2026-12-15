from pathlib import Path
import pandas as pd
import numpy as np

INPUT = Path("retail-sales-raw.csv")
OUTPUT = Path("retail-sales-clean.csv")

def validate_input(df):
    if df is None or df.empty:
        raise ValueError("Input is empty or missing.")
    required = {"order_id", "date", "region", "category", "quantity", "unit_price", "unit_cost", "returned"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    if (pd.to_numeric(df["quantity"], errors="coerce") <= 0).any():
        raise ValueError("Constraint violation: quantity must be greater than zero.")
    if (pd.to_numeric(df["unit_price"], errors="coerce").dropna() < 0).any():
        raise ValueError("Constraint violation: unit_price cannot be negative.")

def main():
    if not INPUT.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT}")
    raw = pd.read_csv(INPUT)
    validate_input(raw)

    exact_dup_mask = raw.duplicated(keep="first")
    exact_dups = raw.loc[exact_dup_mask].copy()
    work = raw.loc[~exact_dup_mask].copy()

    parsed_dates = pd.to_datetime(work["date"], format="%Y-%m-%d", errors="coerce")
    invalid_date = parsed_dates.isna()
    missing_price = work["unit_price"].isna()
    quarantine_mask = invalid_date | missing_price

    quarantine = work.loc[quarantine_mask].copy()
    quarantine["quarantine_reason"] = [
        "; ".join(reason for reason, flag in [
            ("invalid_date", bool(invalid_date.loc[i])),
            ("missing_unit_price", bool(missing_price.loc[i]))
        ] if flag)
        for i in quarantine.index
    ]

    clean = work.loc[~quarantine_mask].copy()
    clean["date"] = parsed_dates.loc[clean.index].dt.strftime("%Y-%m-%d")
    clean["category"] = clean["category"].astype("string").str.strip().str.title()
    clean["region"] = clean["region"].astype("string").str.strip().str.title()
    clean["sales_amount"] = np.where(
        clean["returned"].eq(0),
        (clean["quantity"] * clean["unit_price"]).round(2),
        np.nan
    )
    clean = clean[["order_id", "date", "region", "category", "quantity",
                   "unit_price", "unit_cost", "returned", "sales_amount"]]

    clean.to_csv(OUTPUT, index=False)
    quarantine.to_csv("quarantined-records.csv", index=False)
    exact_dups.to_csv("exact-duplicates-removed.csv", index=False)

    metrics = [
        ("input_rows", len(raw)),
        ("exact_duplicate_rows_removed", len(exact_dups)),
        ("rows_after_deduplication", len(work)),
        ("invalid_date_rows", int(invalid_date.sum())),
        ("missing_unit_price_rows", int(missing_price.sum())),
        ("quarantined_rows", len(quarantine)),
        ("accepted_clean_rows", len(clean)),
    ]
    pd.DataFrame(metrics, columns=["metric", "value"]).to_csv("quality-log.csv", index=False)
    print("Cleaning complete.")
    print(f"Input: {len(raw)} | Duplicates removed: {len(exact_dups)} | "
          f"Quarantined: {len(quarantine)} | Accepted: {len(clean)}")

if __name__ == "__main__":
    main()
