use olist_ecommerce_analytics;

-- creates a temp table to use for calcucation

with seller_revenue as ( 

select seller_id, sum(price) as revenue 
from sales_data 
group by seller_id


)

select seller_id, revenue, rank() over(order by revenue desc) as revenue_rank from seller_revenue;

-- Compares monthly revenue to previous month
with monthly_revenue as(
select date_format(order_purchase_timestamp, '%Y-%m') as opt, sum(payment_value) as pv from sales_data
group by opt
)

select opt, pv, lag(pv) over (order by opt) as previous_month_revenue from monthly_revenue;

-- Orders per distinct customer

select distinct customer_id, count(order_id) as total_orders from sales_data group by customer_id
order by total_orders desc;


select * from sales_data;

-- What percentage of orders are successfully delivered?

select order_status, count(order_id) as total_orders from sales_data group by order_status order by total_orders desc;

-- Cancellation Rate 

SELECT
    COUNT(CASE WHEN order_status = 'canceled' THEN 1 END) 
    / COUNT(order_id) * 100 AS cancellation_rate
FROM sales_data;

-- Which categories have the happiest customers (Best Reviews) ?

SELECT
    product_category_name_english,
    AVG(review_score) AS avg_rating
FROM sales_data
GROUP BY product_category_name_english
ORDER BY avg_rating DESC;

-- Which categories are expensive to ship? 

SELECT
    product_category_name_english,
    AVG(freight_value) AS avg_shipping_cost
FROM sales_data
GROUP BY product_category_name_english
ORDER BY avg_shipping_cost DESC;





