"""Genera dashboard/executive_dashboard.png (vista ejecutiva de una página). Datos FICTICIOS."""
import json, pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for f in fm.findSystemFonts():
    if "Inter-" in f or "Inter[" in f: fm.fontManager.addfont(f)
plt.rcParams["font.family"]="Inter"
BG,CARD,TXT,MUT="#0B1220","#131C2E","#E8EEF9","#8FA0BD"; BLUE,TEAL,AMB,RED="#4F9DFF","#2DD4BF","#FBBF24","#FB7185"
k=json.load(open("analysis/kpis.json")); reg=pd.read_csv("analysis/region_summary.csv"); cat=pd.read_csv("analysis/category_summary.csv")
o=pd.read_csv("data/orders.csv",parse_dates=["order_date"]); o["m"]=o.order_date.dt.month; o["y"]=o.order_date.dt.year
tg=pd.read_csv("data/targets.csv")
mm=o.groupby(["y","m"]).revenue.sum().unstack(0)

fig=plt.figure(figsize=(19.2,12),facecolor=BG)
def card(x,y,w,h,pad=None,title=None):
    bg=fig.add_axes([x,y,w,h]); bg.set_facecolor(CARD); bg.set_xticks([]); bg.set_yticks([]); [s.set_visible(False) for s in bg.spines.values()]
    if pad is None: return bg
    if title: fig.text(x+.012,y+h-.028,title,fontsize=14,color=TXT,fontweight="bold",va="center")
    l,b,r,t=pad; ax=fig.add_axes([x+w*l,y+h*b,w*(r-l),h*(t-b)]); ax.set_facecolor("none"); [s.set_visible(False) for s in ax.spines.values()]; return ax
fig.text(.03,.955,"Executive Business Dashboard",fontsize=30,fontweight="bold",color=TXT)
fig.text(.03,.925,"Andes Retail Co. (empresa ficticia)  ·  2025 vs 2024  ·  datos sintéticos, ver README",fontsize=13,color=MUT)
# Executive summary
s=fig.add_axes([.03,.845,.94,.065]); s.set_facecolor("#1B2740"); s.set_xticks([]); s.set_yticks([]); [x.set_visible(False) for x in s.spines.values()]
s.text(.01,.62,"EXECUTIVE SUMMARY",fontsize=10,color=AMB,fontweight="bold",va="center")
s.text(.01,.25,f"Los ingresos crecieron {k['growth_pct']:.1f}% pero cerraron en {k['attainment_pct']:.0f}% de la meta (+18%). El margen bajó {k['margin_2024']-k['margin_2025']:.1f} pp: Moda aumentó descuentos {k['moda_disc_delta_pp']:.0f} pp en el T4 y Barranquilla cayó {abs(k['worst_region_yoy']):.0f}%.",fontsize=13.5,color=TXT,va="center")
# KPI cards
kp=[("Ingresos 2025",f"${k['rev_2025']/1e6:.2f}M",f"{k['growth_pct']:+.1f}% vs 2024",BLUE if k['growth_pct']>0 else RED),
    ("Cumplimiento de meta",f"{k['attainment_pct']:.0f}%","meta +18% no alcanzada",RED),
    ("Margen bruto",f"{k['margin_2025']:.1f}%",f"{k['margin_2025']-k['margin_2024']:+.1f} pp vs 2024",RED),
    ("Pedidos",f"{k['orders_2025']:,}",f"{(k['orders_2025']/k['orders_2024']-1)*100:+.1f}% vs 2024",TEAL),
    ("Ticket promedio",f"${k['aov_2025']:.0f}",f"{(k['aov_2025']/k['aov_2024']-1)*100:+.1f}% vs 2024",AMB),
    ("Clientes activos",f"{k['cust_2025']:,}",f"{(k['cust_2025']/k['cust_2024']-1)*100:+.1f}% vs 2024",TEAL)]
for i,(t,v,d,c) in enumerate(kp):
    ax=card(.03+i*.158,.735,.148,.095)
    ax.text(.07,.78,t.upper(),fontsize=9.5,color=MUT,fontweight="bold",transform=ax.transAxes)
    ax.text(.07,.36,v,fontsize=26,color=TXT,fontweight="bold",transform=ax.transAxes)
    ax.text(.07,.11,d,fontsize=11,color=c,transform=ax.transAxes)
# Trend
ax=card(.03,.37,.44,.33,pad=(.1,.1,.97,.8),title="Tendencia mensual de ingresos vs meta")
mn=["E","F","M","A","M","J","J","A","S","O","N","D"]; x=np.arange(12)
ax.plot(x,mm[2024]/1e3,color=MUT,lw=2,label="2024"); ax.plot(x,mm[2025]/1e3,color=BLUE,lw=3,label="2025"); ax.plot(x,tg.revenue_target/1e3,color=AMB,lw=2,ls="--",label="Meta 2025")
ax.fill_between(x,mm[2025]/1e3,tg.revenue_target/1e3,where=tg.revenue_target.values>mm[2025].values,color=RED,alpha=.15)
ax.set_xticks(x); ax.set_xticklabels(mn,color=MUT); ax.tick_params(colors=MUT,length=0); ax.set_ylabel("Miles USD",color=MUT)
ax.grid(axis="y",color="#22304A"); ax.set_axisbelow(True); ax.legend(frameon=False,labelcolor=TXT,loc="upper left",ncol=3)
# Region
ax=card(.485,.37,.235,.33,pad=(.3,.06,.95,.8),title="Crecimiento por región (YoY %)")
cols=[RED if v<0 else (TEAL if v>=k['growth_pct'] else BLUE) for v in reg.yoy]
ax.barh(reg.region,reg.yoy,color=cols,height=.6); ax.axvline(0,color=MUT,lw=1); ax.axvline(k['growth_pct'],color=AMB,ls="--",lw=1)
for i,v in enumerate(reg.yoy): ax.text(v+.6 if v>=0 else 1.0,i,f"{v:+.1f}%",va="center",ha="left",color=TXT,fontsize=11)
ax.set_xlim(-12,30); ax.tick_params(colors=MUT,length=0); ax.set_xticks([])
# Category margin
ax=card(.735,.37,.235,.33,pad=(.3,.06,.93,.8),title="Margen por categoría (%)")
c=cat.sort_values("m_rest"); y=np.arange(len(c)); h=.34
ax.barh(y+h/2,c.m_rest*100,height=h,color=MUT,label="Ene–Sep"); ax.barh(y-h/2,c.m_q4*100,height=h,color=[RED if a<b-.05 else BLUE for a,b in zip(c.m_q4,c.m_rest)],label="Oct–Dic")
ax.set_yticks(y); ax.set_yticklabels(c.category,color=TXT); ax.tick_params(colors=MUT,length=0); ax.set_xticks([])
for i,(a,b) in enumerate(zip(c.m_rest,c.m_q4)): ax.text(a*100+.8,i+h/2,f"{a*100:.0f}",va="center",color=MUT,fontsize=9.5); ax.text(b*100+.8,i-h/2,f"{b*100:.0f}",va="center",color=TXT,fontsize=9.5)
ax.legend(frameon=False,labelcolor=TXT,loc="lower right",fontsize=9)
# Alerts / Insights / Recs
def panel(x,w,title,color,items):
    ax=card(x,.04,w,.3)
    ax.text(.04,.9,title,fontsize=13,color=color,fontweight="bold",transform=ax.transAxes)
    for i,t in enumerate(items): ax.text(.04,.72-i*.24,t,fontsize=12,color=TXT,va="top",transform=ax.transAxes,linespacing=1.45)
panel(.03,.305,"ALERTAS",RED,[f"Barranquilla cae {abs(k['worst_region_yoy']):.1f}% mientras\nel resto de regiones crece.",
  f"Moda: descuento promedio +{k['moda_disc_delta_pp']:.0f} pp\nen T4 y margen {k['moda_margin_delta_pp']:.0f} pp.","Tecnología: 48% de los ingresos con\nmargen de solo 5.6%."])
panel(.345,.305,"INSIGHTS",BLUE,[f"El gap vs meta ({100-k['attainment_pct']:.0f}%) viene de volumen,\nno de precio: ticket estable.",
  f"Noviembre–diciembre concentran\n{k['q4_share_2025']:.0f}% de los ingresos del año.","Bogotá y Eje Cafetero lideran el\ncrecimiento (+16% y +21%)."])
panel(.66,.31,"RECOMENDACIONES",TEAL,["1. Poner tope de descuento en Moda y\n    medir la campaña por margen, no solo volumen.",
  "2. Diagnóstico comercial en Barranquilla\n    (disponibilidad, precio y canal).","3. Revisar precios y mix de Tecnología\n    (48% de ingresos, 5.6% de margen)."])
fig.savefig("dashboard/executive_dashboard.png",dpi=100,facecolor=BG)
