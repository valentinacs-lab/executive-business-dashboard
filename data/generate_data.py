"""Genera un conjunto de datos FICTICIO (sintético) para una empresa minorista llamada 'Andes Retail Co.'.
Ningún dato corresponde a una empresa o cliente real. Semilla fija para que el análisis sea reproducible.
"""
import numpy as np, pandas as pd
rng = np.random.default_rng(2026)

regions = {"Bogotá":0.34,"Medellín":0.22,"Cali":0.16,"Barranquilla":0.12,"Bucaramanga":0.08,"Eje Cafetero":0.08}
cats = {  # categoría: (precio medio, margen base, descuento medio, peso)
 "Hogar":(95,0.38,0.06,0.26),"Tecnología":(310,0.18,0.12,0.22),"Moda":(70,0.46,0.18,0.24),
 "Deportes":(120,0.34,0.08,0.14),"Belleza":(45,0.52,0.05,0.14)}
channels = {"Tienda online":0.46,"Tiendas físicas":0.38,"Marketplace":0.16}

# Productos
prods=[]
for c,(p,m,d,w) in cats.items():
    for i in range(1,9):
        prods.append({"product_id":f"{c[:3].upper()}-{i:02d}","category":c,
                      "unit_price":round(p*rng.uniform(0.6,1.5),2),"unit_cost_ratio":round(1-m*rng.uniform(0.85,1.1),3)})
products=pd.DataFrame(prods)

# Clientes
n_cust=6500
cust=pd.DataFrame({"customer_id":[f"C{i:05d}" for i in range(1,n_cust+1)],
  "region":rng.choice(list(regions),n_cust,p=list(regions.values())),
  "segment":rng.choice(["Nuevo","Recurrente","Premium"],n_cust,p=[0.45,0.40,0.15]),
  "signup_date":pd.to_datetime("2023-01-01")+pd.to_timedelta(rng.integers(0,1095,n_cust),unit="D")})

# Pedidos 2024-01 a 2025-12
dates=pd.date_range("2024-01-01","2025-12-31")
month_season={1:0.85,2:0.88,3:0.95,4:0.95,5:1.05,6:1.0,7:0.98,8:0.95,9:0.98,10:1.05,11:1.35,12:1.5}
rows=[]
oid=1
for d in dates:
    yearly=1.0 if d.year==2024 else 1.13           # crecimiento orgánico 2025
    dow=1.12 if d.weekday()>=4 else 1.0
    lam=34*month_season[d.month]*yearly*dow
    n=rng.poisson(lam)
    for _ in range(n):
        c=rng.choice(list(cats),p=[v[3] for v in cats.values()])
        ch=rng.choice(list(channels),p=list(channels.values()))
        cu=cust.iloc[rng.integers(0,n_cust)]
        # Barranquilla: menor conversión a partir de 2025 (señal de negocio)
        if cu.region=="Barranquilla" and d.year==2025 and rng.random()<0.22: continue
        pr=products[products.category==c].iloc[rng.integers(0,8)]
        qty=int(rng.choice([1,1,1,2,2,3],p=[.35,.2,.1,.18,.1,.07]))
        disc_mean=cats[c][2]
        if c=="Moda" and d.year==2025 and d.month in (9,10,11,12): disc_mean+=0.12   # promociones agresivas en Moda
        disc=float(np.clip(rng.normal(disc_mean,0.04),0,0.5))
        revenue=round(pr.unit_price*qty*(1-disc),2)
        cost=round(pr.unit_price*pr.unit_cost_ratio*qty,2)
        rows.append((f"O{oid:07d}",d.date(),cu.customer_id,cu.region,cu.segment,pr.product_id,c,ch,qty,round(disc,3),revenue,cost))
        oid+=1
orders=pd.DataFrame(rows,columns=["order_id","order_date","customer_id","region","segment","product_id","category","channel","quantity","discount","revenue","cost"])
orders["gross_profit"]=(orders.revenue-orders.cost).round(2)

# Metas mensuales (objetivo de ingresos = +18% vs mismo mes 2024)
m=orders.assign(month=pd.to_datetime(orders.order_date).dt.to_period("M").astype(str)).groupby("month").revenue.sum()
tg=[]
for mo in pd.period_range("2025-01","2025-12",freq="M"):
    base=m[str(mo-12)]
    tg.append({"month":str(mo),"revenue_target":round(base*1.18,2)})
targets=pd.DataFrame(tg)

orders.to_csv("data/orders.csv",index=False)
cust.to_csv("data/customers.csv",index=False)
products.to_csv("data/products.csv",index=False)
targets.to_csv("data/targets.csv",index=False)
print(len(orders),"pedidos | ingresos",round(orders.revenue.sum()))
