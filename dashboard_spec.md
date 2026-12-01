# Dashboard Specification

All data sources are the CSV files exported in Part B.

## W1 Daily Trend
- Data source: daily_compliance.csv
- Columns shelf: order_date (day)
- Rows shelf: compliance_pct
- Marks card: line chart; colour grey; the lowest day (2026-10-31) marked in red; labels shown on the first, last and lowest day only
- Filter / sort: none; dates in ascending order
- Annotations:
  - Point annotation on 2026-10-31: "Lowest day: 72.86%"
  - Area annotation over 2026-10-26 to 2026-11-01: "Last 7 days: 76.14%"
- Values displayed: first day (2026-10-05) 76.5; last day (2026-11-01) 73.91; lowest day (2026-10-31) 72.86

## W2 Cluster-Band Cells
- Data source: cluster_band_cells.csv
- Columns shelf: compliance_pct
- Rows shelf: cell_label
- Marks card: bar; colour highlight (red) for the three bottleneck cells, grey for all others; mark labels shown
- Filter / sort: sort cell_label ascending by compliance_pct
- Annotations: none
- Values displayed (highlighted): Whitefield - Lunch 42.63; Andheri - Evening 48.49; Koramangala - Evening 59.54