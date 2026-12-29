"""Executive Business Dashboard - análisis y generación de gráficos.
Uso: python analysis/analysis.py   (desde la raíz del repo, después de data/generate_data.py)
"""
import sqlite3, json, pandas as pd, numpy as np
con = sqlite3.connect(":memory:")
for t in ["orders","targets"]:
    pd.read_csv(f"data/{t}.csv").to_sql(t, con, index=False)
q = lambda s: pd.read_sql(s, con)
o = pd.read_csv("data/orders.csv", parse_dates=["order_date"])
o["ym"] = o.order_date.dt.to_period("M").astype(str); o["year"]=o.order_date.dt.year

y = o.groupby("year").agg(rev=("revenue","sum"), gp=("gross_profit","sum"), orders=("order_id","count"), cust=("customer_id","nunique"))
y["margin"]=y.gp/y.rev; y["aov"]=y.rev/y.orders
k = {
 "rev_2025": float(y.loc[2025,"rev"]), "rev_2024": float(y.loc[2024,"rev"]),
 "growth_pct": float((y.loc[2025,"rev"]/y.loc[2024,"rev"]-1)*100),
 "margin_2025": float(y.loc[2025,"margin"]*100), "margin_2024": float(y.loc[2024,"margin"]*100),
 "orders_2025": int(y.loc[2025,"orders"]), "orders_2024": int(y.loc[2024,"orders"]),
 "aov_2025": float(y.loc[2025,"aov"]), "aov_2024": float(y.loc[2024,"aov"]),
 "cust_2025": int(y.loc[2025,"cust"]), "cust_2024": int(y.loc[2024,"cust"]),
}
tg = pd.read_csv("data/targets.csv")
m25 = o[o.year==2025].groupby("ym").revenue.sum().reset_index()
att = tg.merge(m25, left_on="month", right_on="ym")
k["target_2025"]=float(att.revenue_target.sum()); k["attainment_pct"]=float(att.revenue.sum()/att.revenue_target.sum()*100)

reg = q("""SELECT region,
 SUM(CASE WHEN order_date>='2025' THEN revenue END) r25, SUM(CASE WHEN order_date<'2025' THEN revenue END) r24,
 SUM(CASE WHEN order_date>='2025' THEN gross_profit END)*1.0/SUM(CASE WHEN order_date>='2025' THEN revenue END) m25 FROM orders GROUP BY region""")
reg["yoy"]=(reg.r25/reg.r24-1)*100; reg=reg.sort_values("yoy")
cat = q("""SELECT category,
 AVG(CASE WHEN order_date>='2025-10' THEN discount END) d_q4, AVG(CASE WHEN order_date>='2025-01' AND order_date<'2025-10' THEN discount END) d_rest,
 SUM(CASE WHEN order_date>='2025-10' THEN gross_profit END)*1.0/SUM(CASE WHEN order_date>='2025-10' THEN revenue END) m_q4,
 SUM(CASE WHEN order_date>='2025-01' AND order_date<'2025-10' THEN gross_profit END)*1.0/SUM(CASE WHEN order_date>='2025-01' AND order_date<'2025-10' THEN revenue END) m_rest
 FROM orders GROUP BY category""")
cat["d_delta_pp"]=(cat.d_q4-cat.d_rest)*100; cat["m_delta_pp"]=(cat.m_q4-cat.m_rest)*100
ch = o[o.year==2025].groupby("channel").revenue.sum()
seg = o[o.year==2025].groupby("segment").agg(rev=("revenue","sum"), cust=("customer_id","nunique"), n=("order_id","count"))
k["worst_region"]=reg.iloc[0].region; k["worst_region_yoy"]=float(reg.iloc[0].yoy)
k["best_region"]=reg.iloc[-1].region; k["best_region_yoy"]=float(reg.iloc[-1].yoy)
fash=cat[cat.category=="Moda"].iloc[0]; k["moda_disc_delta_pp"]=float(fash.d_delta_pp); k["moda_margin_delta_pp"]=float(fash.m_delta_pp)
k["q4_share_2025"]=float(o[(o.year==2025)&(o.order_date.dt.month>=11)].revenue.sum()/y.loc[2025,"rev"]*100)
k["online_share"]=float(ch["Tienda online"]/ch.sum()*100)
json.dump(k, open("analysis/kpis.json","w"), indent=2, ensure_ascii=False)
reg.to_csv("analysis/region_summary.csv", index=False); cat.to_csv("analysis/category_summary.csv", index=False)
att.to_csv("analysis/target_attainment_2025.csv", index=False)
print(json.dumps(k, indent=1, ensure_ascii=False)); print(reg.round(2)); print(cat.round(3)); print(att.assign(p=att.revenue/att.revenue_target).round(3)[["month","revenue","revenue_target","p"]])
