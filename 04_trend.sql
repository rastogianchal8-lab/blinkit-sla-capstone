-- (a) Daily compliance for all 28 days
SELECT order_date, COUNT(delivery_minutes) AS delivered_orders, ROUND(SUM(within_sla) * 100.0 / COUNT(delivery_minutes), 2) AS compliance_pct FROM orders GROUP BY order_date ORDER BY order_date;

-- (b) Overall compliance, first 7 days
SELECT ROUND(SUM(within_sla) * 100.0 / COUNT(delivery_minutes), 2) AS first_7_days_pct FROM orders WHERE order_date BETWEEN '2026-10-05' AND '2026-10-11';

-- (b) Overall compliance, last 7 days
SELECT ROUND(SUM(within_sla) * 100.0 / COUNT(delivery_minutes), 2) AS last_7_days_pct FROM orders WHERE order_date BETWEEN '2026-10-26' AND '2026-11-01';