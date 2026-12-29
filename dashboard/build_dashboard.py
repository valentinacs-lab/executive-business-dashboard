"""Dashboard v2 (diseño ejecutivo). Datos FICTICIOS (Andes Retail Co.). Ejecutar desde la raíz del repo."""
import json, sys, pandas as pd, numpy as np; sys.path.insert(0,"dashboard"); from style import *
k=json.load(open("analysis/kpis.json")); t=pd.read_csv("analysis/target_attainment_2025.csv"); r=pd.read_csv("analysis/region_summary.csv").sort_values("yoy")
fig,bg=new()
header(bg,"01 · Executive Business Dashboard",f"Vendimos {k['growth_pct']:.1f}% más que en 2024, pero quedamos al {k['attainment_pct']:.0f}% de la meta",
 "Andes Retail Co. (empresa ficticia) · ventas 2025 vs 2024 y vs meta · datos sintéticos, ver README")
kpis(bg,[("Ingresos 2025",f"\\${k['rev_2025']/1e6:.2f}M",f"▲ {k['growth_pct']:.1f}% vs 2024",TEAL),("Cumplimiento de meta",f"{k['attainment_pct']:.0f}%",f"▼ {100-k['attainment_pct']:.0f} pp bajo la meta",AMB),
 ("Margen bruto",f"{k['margin_2025']:.1f}%",f"▼ {k['margin_2024']-k['margin_2025']:.1f} pp vs 2024",RED),("Ticket promedio",f"\\${k['aov_2025']:.0f}",f"▼ {abs(k['aov_2025']/k['aov_2024']-1)*100:.1f}% vs 2024",AMB)])
m=pd.Series(["Ene","Feb","Mar","Abr","May","Jun","Jul","Ago","Sep","Oct","Nov","Dic"])[:len(t)]; x=np.arange(len(t)); gap=t.revenue<t.revenue_target
ax=panel(fig,bg,60,370,1060,530,"Ingresos mensuales vs meta (miles USD)",f"{int(gap.sum())} de {len(t)} meses quedaron bajo la meta; el más lejano va en ámbar")
worst=int((t.revenue/t.revenue_target).idxmin()); cols=[BLUE]*len(t); cols[worst]=AMB; ax.bar(x,t.revenue/1e3,color=cols,width=.6); ax.plot(x,t.revenue_target/1e3,color=TXT,lw=2,marker="o",ms=5,label="Meta")
ax.set_xticks(x); ax.set_xticklabels(m); grid(ax); ax.set_ylim(0,t.revenue_target.max()/1e3*1.35); ax.legend(frameon=False,labelcolor=MUT,loc="upper right",fontsize=11)
note(ax,(worst,t.revenue[worst]/1e3),(worst+0.3,t.revenue_target.max()/1e3*1.22),f"{m[worst]}: {t.revenue[worst]/t.revenue_target[worst]*100:.0f}% de la meta",AMB)
ax=panel(fig,bg,1144,370,716,530,"Crecimiento 2025 vs 2024 por región (%)","Una región se contrae mientras otras crecen",pad=(150,86,60,34))
col=[RED if v<0 else TEAL for v in r.yoy]; ax.barh(r.region,r.yoy,color=col,height=.58); ax.axvline(0,color=DIM,lw=1)
for i,v in enumerate(r.yoy): ax.text(v+(.5 if v>=0 else -.5),i,f"{v:+.1f}%",va="center",ha="left" if v>=0 else "right",color=TXT,fontsize=12,fontweight="bold")
ax.set_xlim(-14,26); ax.set_xticks([]); ax.tick_params(labelsize=12.5,colors=TXT)
strip(bg,"Qué haría",f"1) Frenar el descuento en Moda (+{k['moda_disc_delta_pp']:.0f} pp en Q4, margen −{abs(k['moda_margin_delta_pp']):.0f} pp).   2) Plan de recuperación en {k['worst_region']}.   3) Medir meta por categoría.")
footer(bg,"Datos sintéticos generados con data/generate_data.py (semilla fija). Sin relación con empresas o clientes reales.")
fig.savefig("dashboard/executive_dashboard.png",dpi=100,facecolor=BG)
