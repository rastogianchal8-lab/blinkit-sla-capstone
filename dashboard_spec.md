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

## W3 Worst N
- Data source: cluster_band_cells.csv (same as W2)
- Parameter: N, integer, current value 3, allowed range 3 to 7
- Columns shelf: compliance_pct
- Rows shelf: cell_label
- Marks card: bar; colour red; mark labels shown
- Filter / sort: Top-and-Bottom filter on cell_label, Bottom N by compliance_pct, using parameter N; sorted ascending
- Annotations: none
- Values displayed: at N = 3: Whitefield - Lunch 42.63, Andheri - Evening 48.49, Koramangala - Evening 59.54. At N = 5: those three plus Powai - Evening 74.26 and Powai - Lunch 77.87

## W4 Category
- Data source: category_compliance.csv
- Columns shelf: compliance_pct
- Rows shelf: category
- Marks card: bar; Fruits & Vegetables red, the other four categories grey; mark labels shown
- Filter / sort: sorted ascending by compliance_pct
- Annotations: none
- Values displayed: Fruits & Vegetables 62.4; Household 81.63; Snacks & Beverages 83.56; Personal Care 84.57; Dairy & Bread 84.74

## W5 Big Numbers
- Data source: kpi_summary.csv
- Three separate views, each with a text mark, enlarged font, no axes
- View 1: overall_compliance_pct, shows 79.01
- View 2: first_7_days_pct, shows 80.97
- View 3: last_7_days_pct, shows 76.14
- Filter / sort: none
- Colour: all three numbers grey; no red, because W5 shows overall figures, not a single problem cell