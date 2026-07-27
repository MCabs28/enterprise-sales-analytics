--Total Sales by Region
SELECT
    region,
    SUM(sales) AS total_sales
FROM orders
GROUP BY region
ORDER BY total_sales DESC;

--Total Sales by State
SELECT
    state,
    SUM(sales) AS total_sales
FROM orders
GROUP BY state
ORDER BY total_sales DESC;


--Monthly Sales Trend
SELECT
    DATE_TRUNC('month', order_date) AS month,
    SUM(sales) AS total_sales
FROM orders
GROUP BY month
ORDER BY month;



-- Monthly Profit Trend
SELECT
    DATE_TRUNC('month', order_date) AS month,
    SUM(profit) AS total_profit
FROM orders
GROUP BY month
ORDER BY month;


-- Sales by Year
SELECT
    EXTRACT(YEAR FROM order_date) AS year,
    SUM(sales) AS total_sales
FROM orders
GROUP BY year
ORDER BY year;


--Profit by Year
SELECT
    EXTRACT(YEAR FROM order_date) AS year,
    SUM(profit) AS total_profit
FROM orders
GROUP BY year
ORDER BY year;


-- Top 10 Customers
SELECT
    customer_name,
    SUM(sales) AS total_sales
FROM orders
GROUP BY customer_name
ORDER BY total_sales DESC
LIMIT 10;


--Top 10 Products
SELECT
    product_name,
    SUM(sales) AS total_sales
FROM orders
GROUP BY product_name
ORDER BY total_sales DESC
LIMIT 10;



-- Most Profitable Products
SELECT
    product_name,
    SUM(profit) AS total_profit
FROM orders
GROUP BY product_name
ORDER BY total_profit DESC
LIMIT 10;

-- Category Performance
SELECT
    category,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM orders
GROUP BY category
ORDER BY total_sales DESC;

-- Sub-Category Performance
SELECT
    category,
    sub_category,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM orders
GROUP BY category, sub_category
ORDER BY category, total_sales DESC;


-- Segment Performance
SELECT
    segment,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM orders
GROUP BY segment
ORDER BY total_sales DESC;


-- Ship Mode Analysis
SELECT
    ship_mode,
    COUNT(*) AS total_orders,
    SUM(sales) AS total_sales,
    AVG(sales) AS average_sales
FROM orders
GROUP BY ship_mode
ORDER BY total_sales DESC;

-- Discount vs Profit
SELECT
    discount,
    AVG(profit) AS average_profit,
    SUM(sales) AS total_sales
FROM orders
GROUP BY discount
ORDER BY discount;


--Average Order Value (AOV)
--Since one order can contain multiple products:
SELECT
    AVG(order_total) AS average_order_value
FROM (
    SELECT
        order_id,
        SUM(sales) AS order_total
    FROM orders
    GROUP BY order_id
) AS order_summary;


-- Most Profitable States
SELECT
    state,
    SUM(profit) AS total_profit
FROM orders
GROUP BY state
ORDER BY total_profit DESC
LIMIT 10;


-- Top Cities by Sales
SELECT
    city,
    SUM(sales) AS total_sales
FROM orders
GROUP BY city
ORDER BY total_sales DESC
LIMIT 10;

-- Customer Count by Segment
SELECT
    segment,
    COUNT(DISTINCT customer_id) AS total_customers
FROM orders
GROUP BY segment
ORDER BY total_customers DESC;


-- Orders per Year
SELECT
    EXTRACT(YEAR FROM order_date) AS year,
    COUNT(DISTINCT order_id) AS total_orders
FROM orders
GROUP BY year
ORDER BY year;


--Sales per Category per Year
SELECT
    EXTRACT(YEAR FROM order_date) AS year,
    category,
    SUM(sales) AS total_sales
FROM orders
GROUP BY year, category
ORDER BY year, total_sales DESC;


--KPI Queries


--Total Sales
SELECT
    SUM(sales) AS total_sales
FROM orders;

--Total Profit
SELECT
    SUM(profit) AS total_profit
FROM orders;

--Total Orders
SELECT
    COUNT(DISTINCT order_id) AS total_orders
FROM orders;

--Total Customers
SELECT
    COUNT(DISTINCT customer_id) AS total_customers
FROM orders;

--Average Discount
SELECT
    AVG(discount) AS average_discount
FROM orders;

--Profit Margin (%)
SELECT
    ROUND(
        ((SUM(profit) / SUM(sales)) * 100)::numeric,
        2
    ) AS profit_margin_percentage
FROM orders;