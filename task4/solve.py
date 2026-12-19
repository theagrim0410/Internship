import pandas as pd
import numpy as np

INPUT = "retail-sales-raw_original.csv"

def validate_input(frame):
    required = ["order_id","date","region","category","quantity","unit_price","unit_cost","returned"]
    if frame is None or len(frame) == 0:
        raise ValueError("Input contains no rows.")
    missing_cols = [c for c in required if c not in frame.columns]
    if missing_cols:
        raise ValueError("Missing required columns: " + ", ".join(missing_cols))
    for col in ["quantity","unit_cost","returned"]:
        if frame[col].isna().any():
            raise ValueError(f"Required field {col} contains missing values.")
    if (frame["quantity"] <= 0).any():
        raise ValueError("Quantity must be greater than zero.")
    if (frame["unit_cost"] < 0).any():
        raise ValueError("Unit cost cannot be negative.")
    if (frame["unit_price"].dropna() < 0).any():
        raise ValueError("Unit price cannot be negative.")
    if not set(frame["returned"].dropna().unique()).issubset({0,1}):
        raise ValueError("Returned must be coded as 0 or 1.")
    return True

def transform(frame):
    validate_input(frame)
    x = frame.drop_duplicates().copy()
    x["category"] = x["category"].astype(str).str.strip().str.title()
    x["date_parsed"] = pd.to_datetime(x["date"], errors="coerce")
    x["gross_sales"] = x["quantity"] * x["unit_price"]
    x["gross_cost"] = x["quantity"] * x["unit_cost"]
    x["gross_profit"] = x["gross_sales"] - x["gross_cost"]
    x["gross_margin"] = np.where(x["gross_sales"] > 0, x["gross_profit"]/x["gross_sales"], np.nan)
    x["analysis_included"] = (x["returned"] == 0) & x["unit_price"].notna()
    return x

if __name__ == "__main__":
    raw = pd.read_csv(INPUT)
    result = transform(raw)
    result.to_csv("cleaned_analysis.csv", index=False)
    included = result[result.analysis_included].copy()
    included.to_csv("analysis_population.csv", index=False)
    for dim in ["category","region"]:
        summary = included.groupby(dim).agg(
            lines=("order_id","size"), units=("quantity","sum"),
            sales=("gross_sales","sum"), cost=("gross_cost","sum"),
            profit=("gross_profit","sum")
        ).reset_index()
        summary["gross_margin"] = summary.profit/summary.sales
        summary.to_csv(f"{dim}_summary.csv", index=False)
    # Scenario estimates are intentionally transparent and independent.
    office = included[included.category == "Office"]
    south_acc = included[(included.category == "Accessories") & (included.region == "South")]
    recs = pd.DataFrame([
        {"rank":1, "action":"Office price test (+2%)", "impact":office.gross_sales.sum()*0.02,
         "assumption":"Unchanged Office unit volume and no added discounting/demand loss."},
        {"rank":2, "action":"Office supplier cost reduction (-3%)", "impact":office.gross_cost.sum()*0.03,
         "assumption":"3% reduction in Office unit cost at unchanged volume and price."},
        {"rank":3, "action":"South Accessories margin improvement (+3 pp)", "impact":south_acc.gross_sales.sum()*0.03,
         "assumption":"3-percentage-point margin lift at unchanged South Accessories sales."}
    ])
    recs.to_csv("ranked_recommendations.csv", index=False)
    print(f"Source rows: {len(raw)}; deduplicated rows: {len(result)}; analysis rows: {len(included)}")
