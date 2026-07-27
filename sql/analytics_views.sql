-- ==========================================
-- Analytics Views
-- Enterprise Sales Analytics
-- ==========================================

-- Sales by Region
CREATE OR REPLACE VIEW analytics.v_sales_by_region AS
SELECT
    region,
    SUM(sales) AS total_sales
FROM public.orders
GROUP BY region;

-- Sales by State
CREATE OR REPLACE VIEW analytics.v_sales_by_state AS
SELECT
    state,
    SUM(sales) AS total_sales
FROM public.orders
GROUP BY state;

-- Monthly Sales
CREATE OR REPLACE VIEW analytics.v_monthly_sales AS
SELECT
    DATE_TRUNC('month', order_date) AS month,
    SUM(sales) AS total_sales
FROM public.orders
GROUP BY month;

-- Monthly Profit
CREATE OR REPLACE VIEW analytics.v_monthly_profit AS
SELECT
    DATE_TRUNC('month', order_date) AS month,
    SUM(profit) AS total_profit
FROM public.orders
GROUP BY month;

-- Sales by Year
CREATE OR REPLACE VIEW analytics.v_sales_by_year AS
SELECT
    EXTRACT(YEAR FROM order_date) AS year,
    SUM(sales) AS total_sales
FROM public.orders
GROUP BY year;

-- Top Customers
CREATE OR REPLACE VIEW analytics.v_top_customers AS
SELECT
    customer_name,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM public.orders
GROUP BY customer_name
ORDER BY total_sales DESC
LIMIT 10;

-- Top Products
CREATE OR REPLACE VIEW analytics.v_top_products AS
SELECT
    product_name,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM public.orders
GROUP BY product_name
ORDER BY total_sales DESC
LIMIT 10;

-- Category Performance
CREATE OR REPLACE VIEW analytics.v_category_performance AS
SELECT
    category,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM public.orders
GROUP BY category;

-- Sub-Category Performance
CREATE OR REPLACE VIEW analytics.v_subcategory_performance AS
SELECT
    category,
    sub_category,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM public.orders
GROUP BY category, sub_category;

-- Segment Performance
CREATE OR REPLACE VIEW analytics.v_segment_performance AS
SELECT
    segment,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM public.orders
GROUP BY segment;

-- Ship Mode Analysis
CREATE OR REPLACE VIEW analytics.v_ship_mode_analysis AS
SELECT
    ship_mode,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(sales) AS total_sales,
    AVG(sales) AS average_sales
FROM public.orders
GROUP BY ship_mode;

-- Discount vs Profit
CREATE OR REPLACE VIEW analytics.v_discount_profit AS
SELECT
    discount,
    AVG(profit) AS average_profit,
    SUM(sales) AS total_sales
FROM public.orders
GROUP BY discount;

-- Average Order Value
CREATE OR REPLACE VIEW analytics.v_average_order_value AS
SELECT
    AVG(order_total) AS average_order_value
FROM (
    SELECT
        order_id,
        SUM(sales) AS order_total
    FROM public.orders
    GROUP BY order_id
) order_summary;

-- Most Profitable States
CREATE OR REPLACE VIEW analytics.v_profitable_states AS
SELECT
    state,
    SUM(profit) AS total_profit
FROM public.orders
GROUP BY state;

-- Top Cities
CREATE OR REPLACE VIEW analytics.v_top_cities AS
SELECT
    city,
    SUM(sales) AS total_sales
FROM public.orders
GROUP BY city
ORDER BY total_sales DESC
LIMIT 10;

-- Customer Count by Segment
CREATE OR REPLACE VIEW analytics.v_customer_segments AS
SELECT
    segment,
    COUNT(DISTINCT customer_id) AS total_customers
FROM public.orders
GROUP BY segment;

-- Orders by Year
CREATE OR REPLACE VIEW analytics.v_orders_by_year AS
SELECT
    EXTRACT(YEAR FROM order_date) AS year,
    COUNT(DISTINCT order_id) AS total_orders
FROM public.orders
GROUP BY year;

-- Category Sales by Year
CREATE OR REPLACE VIEW analytics.v_category_sales_by_year AS
SELECT
    EXTRACT(YEAR FROM order_date) AS year,
    category,
    SUM(sales) AS total_sales
FROM public.orders
GROUP BY year, category;

-- KPI Summary
CREATE OR REPLACE VIEW analytics.v_kpi_summary AS
SELECT
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers,
    AVG(discount) AS average_discount,
    ROUND(
        ((SUM(profit) / SUM(sales)) * 100)::numeric,
        2
    ) AS profit_margin_percentage
FROM public.orders;