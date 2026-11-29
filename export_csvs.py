import sqlite3, csv

conn = sqlite3.connect("blinkit_sla.db")
cur = conn.cursor()

def export(filename, sql):
    cur.execute(sql)
    cols = [d[0] for d in cur.description]
    rows = cur.fetchall()
    with open(filename, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        w.writerows(rows)
    print(filename, len(rows), "rows")

CELLS = """
WITH cells AS (
    SELECT d.city, d.cluster, h.band,
           d.cluster || ' - ' || h.band AS cell_label,
           COUNT(o.delivery_minutes) AS delivered_orders,
           SUM(o.within_sla) AS within_sla_orders,
           ROUND(SUM(o.within_sla) * 100.0 / COUNT(o.delivery_minutes), 2) AS compliance_pct,
           ROUND(AVG(o.delivery_minutes), 2) AS avg_minutes
    FROM orders o
    INNER JOIN dark_stores d ON o.store_id = d.store_id
    INNER JOIN hour_bands h ON STRFTIME('%H', o.order_ts) = h.hour_text
    WHERE o.status = 'Delivered'
    GROUP BY d.city, d.cluster, h.band
    HAVING COUNT(o.delivery_minutes) >= 150
),
ranked AS (
    SELECT city, cluster, band, cell_label, delivered_orders, within_sla_orders,
           compliance_pct, avg_minutes,
           RANK() OVER (PARTITION BY city ORDER BY compliance_pct ASC) AS rank_in_city,
           RANK() OVER (ORDER BY compliance_pct ASC) AS rank_overall
    FROM cells
)
"""

export("cluster_band_cells.csv", CELLS + """
SELECT city, cluster, band, cell_label, delivered_orders, within_sla_orders,
       compliance_pct, avg_minutes, rank_overall
FROM ranked ORDER BY rank_overall;
""")

export("daily_compliance.csv", """
SELECT order_date, COUNT(delivery_minutes) AS delivered_orders,
       ROUND(SUM(within_sla) * 100.0 / COUNT(delivery_minutes), 2) AS compliance_pct
FROM orders GROUP BY order_date ORDER BY order_date;
""")

export("category_compliance.csv", """
SELECT category, COUNT(delivery_minutes) AS delivered_orders,
       ROUND(SUM(within_sla) * 100.0 / COUNT(delivery_minutes), 2) AS compliance_pct
FROM orders GROUP BY category ORDER BY compliance_pct ASC;
""")

export("kpi_summary.csv", """
SELECT
 (SELECT ROUND(SUM(within_sla) * 100.0 / COUNT(delivery_minutes), 2) FROM orders) AS overall_compliance_pct,
 (SELECT ROUND(SUM(within_sla) * 100.0 / COUNT(delivery_minutes), 2) FROM orders
   WHERE order_date BETWEEN '2026-10-05' AND '2026-10-11') AS first_7_days_pct,
 (SELECT ROUND(SUM(within_sla) * 100.0 / COUNT(delivery_minutes), 2) FROM orders
   WHERE order_date BETWEEN '2026-10-26' AND '2026-11-01') AS last_7_days_pct;
""")

export("focus_delivery_minutes.csv", CELLS + """
, focus AS (
    SELECT cluster, band FROM ranked
    WHERE rank_in_city = 1 OR rank_overall = (SELECT MAX(rank_overall) FROM ranked)
)
SELECT o.order_id, d.city, d.cluster, h.band, o.delivery_minutes
FROM orders o
INNER JOIN dark_stores d ON o.store_id = d.store_id
INNER JOIN hour_bands h ON STRFTIME('%H', o.order_ts) = h.hour_text
INNER JOIN focus f ON f.cluster = d.cluster AND f.band = h.band
WHERE o.status = 'Delivered'
ORDER BY d.cluster, h.band, o.order_id;
""")

conn.close()