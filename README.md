# 01 · Executive Business Dashboard

> **Datos ficticios.** *Andes Retail Co.* es una empresa inventada y los datos son sintéticos (generados con `data/generate_data.py`, semilla fija). Ninguna cifra corresponde a una empresa o cliente real.

![Dashboard](dashboard/executive_dashboard.png)

## Problema de negocio
La dirección quiere saber, en una sola página, **cómo va el negocio frente a la meta de 2025 (+18% en ingresos)**, dónde está el problema y qué merece atención.

## Datos y origen
| Archivo | Contenido |
|---|---|
| `data/orders.csv` | ~28.500 pedidos (2024-2025): fecha, cliente, región, segmento, categoría, canal, descuento, ingresos, costo, utilidad bruta |
| `data/customers.csv`, `data/products.csv` | Dimensiones de clientes y productos |
| `data/targets.csv` | Meta mensual de ingresos 2025 (+18% vs mismo mes 2024) |

Origen: **sintético** (`data/generate_data.py`). Se incluyeron a propósito tres patrones de negocio para poder analizarlos: descuentos agresivos en Moda en el T4, una región (Barranquilla) en caída y una categoría de bajo margen (Tecnología).

## Herramientas y metodología
Python (pandas, matplotlib) · SQL (SQLite) · Power Query y DAX (carpeta `powerbi/`).
1. Generación y validación de datos. 2. Consultas SQL (`sql/queries.sql`) para KPIs, cumplimiento de meta, región y categoría. 3. Cálculo y gráficos (`analysis/analysis.py`, `dashboard/build_dashboard.py`). 4. Lectura ejecutiva: resumen, KPIs, tendencias, comparativos, alertas, insights y recomendaciones.

## Hallazgos principales
1. **Se creció, pero no lo suficiente:** ingresos +9,7% vs 2024, **93% de la meta**. El ticket promedio se mantuvo (-0,6%), así que la brecha es de **volumen**, no de precio.
2. **Moda sacrificó margen en el T4:** el descuento promedio subió ~11 pp y el margen de la categoría cayó de ~31% a ~21%. Presionó el margen total (-0,8 pp).
3. **Barranquilla cae 8,3%** mientras las demás regiones crecen (Bogotá +16%, Eje Cafetero +21%).
4. **Concentración en Tecnología:** 48% de los ingresos con margen de ~5,6%.

## Recomendaciones
- Poner tope al descuento en Moda y evaluar campañas por **margen**, no solo por volumen.
- Hacer un diagnóstico comercial en Barranquilla (disponibilidad, precio, canal).
- Revisar precios y mix en Tecnología y fijar una meta de margen.

## Cómo reproducirlo
```bash
pip install -r requirements.txt
python data/generate_data.py
python analysis/analysis.py          # KPIs en analysis/kpis.json
python dashboard/build_dashboard.py  # dashboard/executive_dashboard.png
```
Para Power BI Desktop: carga los CSV con `powerbi/power_query.m`, relaciona las tablas y crea las medidas de `powerbi/measures.dax`.

## Limitaciones
Datos sintéticos: sirven para demostrar proceso y criterio analítico, no para sacar conclusiones sobre ningún mercado real.
