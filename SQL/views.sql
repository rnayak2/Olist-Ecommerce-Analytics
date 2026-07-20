use olist_ecommerce_analytics;

create view sales_data as select
	o.order_id,
    o.order_purchase_timestamp,
    o.order_status,

    c.customer_id,
    c.customer_city,
    c.customer_state,

    oi.product_id,
    oi.seller_id,
    oi.price,
    oi.freight_value,

    p.product_category_name,

    pct.product_category_name_english,

    s.seller_city,
    s.seller_state,

    op.payment_type,
    op.payment_value,

    r.review_score

FROM orders o

JOIN customers c
    ON o.customer_id = c.customer_id

JOIN order_items oi
    ON o.order_id = oi.order_id

JOIN products p
    ON oi.product_id = p.product_id

LEFT JOIN product_category_translation pct
    ON p.product_category_name = pct.product_category_name

JOIN sellers s
    ON oi.seller_id = s.seller_id

LEFT JOIN order_payments op
    ON o.order_id = op.order_id

LEFT JOIN order_reviews r
    ON o.order_id = r.order_id;
    
select * from sales_data limit 20;
select count(*) from sales_data;