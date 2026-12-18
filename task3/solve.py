import pandas as pd, numpy as np
from pathlib import Path
p=Path(__file__).resolve().parent
raw=pd.read_csv(p/"retail-sales-raw-original.csv")
d=raw.drop_duplicates().copy()
for c in ["quantity","unit_price","unit_cost"]: d[c]=pd.to_numeric(d[c],errors="coerce")
d["dt"]=pd.to_datetime(d.date,errors="coerce")
ok=d.dt.notna() & d.quantity.notna() & d.unit_price.notna() & d.unit_cost.notna() & d.quantity.gt(0) & d.unit_price.ge(0) & d.unit_cost.ge(0) & d.returned.isin([0,1]) & d.region.notna() & d.category.notna()
x=d.loc[ok].copy(); x["month"]=x.dt.dt.to_period("M").astype(str)
x["net_sales"]=np.where(x.returned.eq(0),x.quantity*x.unit_price,0); x["cost"]=np.where(x.returned.eq(0),x.quantity*x.unit_cost,0); x["gross_profit"]=x.net_sales-x.cost
x.to_csv(p/"retail-sales-analysis-detail.csv",index=False)
print(f"Source rows={len(raw)}; valid rows={len(x)}; net sales={x.net_sales.sum():.2f}; gross profit={x.gross_profit.sum():.2f}")
