# Tableau Data Exports

This folder contains CSV exports generated from the PostgreSQL analytics views.

These files are intended for Tableau Public dashboards.

Each CSV corresponds to a reporting view in the `analytics` schema.

Examples:
- v_monthly_sales.csv
- v_sales_by_region.csv
- v_top_customers.csv

To recreate the dashboard:

1. Open Tableau Public.
2. Connect to the desired CSV file.
3. Build the visualizations using the exported analytics data.

These exports are generated from the ETL pipeline after the data is loaded into PostgreSQL.