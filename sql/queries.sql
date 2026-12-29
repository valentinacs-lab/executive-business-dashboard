-- Consultas SQL (SQLite) usadas en el análisis. Tablas: orders, targets.
-- 1) Ingresos, utilidad bruta y pedidos por año
SELECT substr(order_date,1,4) AS year, ROUND(SUM(revenue),0) AS revenue, ROUND(SUM(gross_profit),0) AS gross_profit,
       COUNT(*) AS orders, ROUND(SUM(gross_profit)*100.0/SUM(revenue),1) AS margin_pct
FROM orders GROUP BY 1;

-- 2) Cumplimiento de meta mensual 2025
SELECT t.month, ROUND(SUM(o.revenue),0) AS revenue, ROUND(t.revenue_target,0) AS target,
       ROUND(SUM(o.revenue)*100.0/t.revenue_target,1) AS attainment_pct
FROM targets t JOIN orders o ON substr(o.order_date,1,7)=t.month GROUP BY t.month ORDER BY t.month;

-- 3) Crecimiento y margen por región (2025 vs 2024)
SELECT region,
  ROUND(SUM(CASE WHEN order_date>='2025' THEN revenue END),0) AS rev_2025,
  ROUND(SUM(CASE WHEN order_date<'2025' THEN revenue END),0) AS rev_2024,
  ROUND((SUM(CASE WHEN order_date>='2025' THEN revenue END)*1.0/SUM(CASE WHEN order_date<'2025' THEN revenue END)-1)*100,1) AS yoy_pct,
  ROUND(SUM(CASE WHEN order_date>='2025' THEN gross_profit END)*100.0/SUM(CASE WHEN order_date>='2025' THEN revenue END),1) AS margin_pct_2025
FROM orders GROUP BY region ORDER BY yoy_pct;

-- 4) Margen y descuento por categoría, 2025 T4 vs resto del año
SELECT category,
  ROUND(AVG(CASE WHEN order_date>='2025-10' THEN discount END)*100,1) AS avg_discount_q4,
  ROUND(AVG(CASE WHEN order_date>='2025-01' AND order_date<'2025-10' THEN discount END)*100,1) AS avg_discount_q1_q3,
  ROUND(SUM(CASE WHEN order_date>='2025-10' THEN gross_profit END)*100.0/SUM(CASE WHEN order_date>='2025-10' THEN revenue END),1) AS margin_q4,
  ROUND(SUM(CASE WHEN order_date>='2025-01' AND order_date<'2025-10' THEN gross_profit END)*100.0/SUM(CASE WHEN order_date>='2025-01' AND order_date<'2025-10' THEN revenue END),1) AS margin_q1_q3
FROM orders GROUP BY category;

-- 5) Clientes activos y recompra por segmento (2025)
SELECT segment, COUNT(DISTINCT customer_id) AS active_customers, ROUND(COUNT(*)*1.0/COUNT(DISTINCT customer_id),2) AS orders_per_customer
FROM orders WHERE order_date>='2025' GROUP BY segment;
