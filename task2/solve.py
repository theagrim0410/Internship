import pandas as pd
import numpy as np
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "retail-sales-raw-original.csv"

def prepare_data(path=SOURCE):
    raw = pd.read_csv(path)
    d = raw.copy()
    d["date_parsed"] = pd.to_datetime(d["date"], errors="coerce")
    d = d.drop_duplicates().copy()
    for c in ["quantity", "unit_price", "unit_cost"]:
        d[c] = pd.to_numeric(d[c], errors="coerce")
    valid = (d.date_parsed.notna() & d.quantity.notna() & d.unit_price.notna()
             & d.unit_cost.notna() & d.quantity.gt(0) & d.unit_price.ge(0)
             & d.unit_cost.ge(0) & d.returned.isin([0, 1])
             & d.region.notna() & d.category.notna())
    x = d.loc[valid].copy()
    x["date"] = x.date_parsed
    x["month"] = x.date.dt.to_period("M").astype(str)
    x["region"] = x.region.astype(str).str.strip().str.title()
    x["category"] = x.category.astype(str).str.strip().str.title()
    x["net_sales"] = np.where(x.returned.eq(0), x.quantity*x.unit_price, 0.0)
    x["cost"] = np.where(x.returned.eq(0), x.quantity*x.unit_cost, 0.0)
    x["gross_profit"] = x.net_sales-x.cost
    x["margin_pct"] = np.where(x.net_sales.ne(0), x.gross_profit/x.net_sales, np.nan)
    return raw, x

def aggregate(x, keys):
    g=x.groupby(keys).agg(transactions=("order_id","count"),
        returned_transactions=("returned","sum"), net_sales=("net_sales","sum"),
        cost=("cost","sum"), gross_profit=("gross_profit","sum")).reset_index()
    g["margin_pct"]=np.where(g.net_sales.ne(0),g.gross_profit/g.net_sales,np.nan)
    g["return_rate"]=g.returned_transactions/g.transactions
    return g

def validate_quantity(frame):
    q=pd.to_numeric(frame["quantity"],errors="coerce")
    if q.isna().any() or q.le(0).any():
        raise ValueError("Constraint violation: quantity must be a positive number")

def main():
    raw,x=prepare_data()
    x.to_csv(ROOT/"retail-sales-analysis-detail.csv",index=False)
    x.drop(columns=["date_parsed","month","net_sales","cost","gross_profit","margin_pct"]).to_csv(ROOT/"retail-sales-cleaned.csv",index=False)
    with pd.ExcelWriter(ROOT/"analysis_rebuilt.xlsx",engine="openpyxl") as w:
        aggregate(x,["month","category"]).to_excel(w,sheet_name="Month-Category",index=False)
        aggregate(x,["month"]).to_excel(w,sheet_name="Monthly",index=False)
        aggregate(x,["category"]).to_excel(w,sheet_name="Category",index=False)
        aggregate(x,["month","region","category"]).to_excel(w,sheet_name="Region Detail",index=False)
    print(f"Source rows={len(raw)}; valid rows={len(x)}; net sales={x.net_sales.sum():.2f}; gross profit={x.gross_profit.sum():.2f}")

if __name__=="__main__":
    main()
