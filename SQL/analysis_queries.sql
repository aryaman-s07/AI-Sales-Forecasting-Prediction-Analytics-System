SELECT COUNT(*) FROM sales_data;

SELECT * FROM sales_data LIMIT 10; 

SELECT SUM(sales) AS total_sales,
SUM(profit) AS total_profit
from sales_data;

SELECT month,
SUM(sales) AS total_sales
FROM sales_data
GROUP BY month
ORDER BY month;

SELECT year,
SUM(sales) AS total_sales
FROM sales_data
GROUP BY year
ORDER BY year;

SELECT product_name,
SUM(sales) AS total_sales
FROM sales_data
GROUP BY product_name
ORDER BY total_sales DESC;

SELECT category,
SUM(sales) AS total_sales
FROM sales_data
GROUP BY category
ORDER BY total_sales DESC;

SELECT category,
SUM(profit) AS total_profit 
FROM sales_data 
GROUP BY category
ORDER  BY total_profit DESC;

SELECT product_name, 
SUM(sales) AS total_sales
FROM sales_data
GROUP BY product_name 
ORDER BY total_sales DESC
LIMIT 10;

SELECT region,
SUM(sales) AS total_sales
FROM sales_data
GROUP BY region
ORDER BY total_sales DESC;

SELECT segment,
AVG(discount) as avg_discount
FROM sales_data
GROUP BY segment 
ORDER BY avg_discount DESC;

SELECT
city,
SUM(sales) AS total_sales
FROM sales_data
GROUP BY city
ORDER BY total_sales DESC
LIMIT 5;

SELECT customer_id,
SUM(sales) AS total_sales
FROM sales_data
GROUP BY customer_id
ORDER BY total_sales DESC;


SELECT order_date ,
SUM(sales) AS daily_sales
FROM sales_data
GROUP BY order_date
ORDER BY order_date;

SELECT AVG(sales) AS average_sales
FROM sales_data;

SELECT 
product_name,
COUNT(order_id) AS total_orders
FROM sales_data
GROUP BY product_name
ORDER BY total_orders DESC;

SELECT 
AVG(DATEDIFF(ship_date, order_date)) AS avg_shipping_days
FROM orders;