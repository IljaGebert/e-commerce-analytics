-- Analysis 2.3: Order Volume vs Delivery Quality

SELECT
    s.seller_id,
    COUNT(DISTINCT o.order_id) AS n_orders,
    ROUND(AVG(o.delivery_days), 1) AS avg_delivery_days,
    ROUND(AVG(o.avg_review_score), 2) AS avg_review_score,
    ROUND(AVG(o.delivery_days), 1) AS avg_delivery_days
FROM fact_orders_agg o
JOIN fact_order_items i ON o.order_id = i.order_id
JOIN dim_sellers s ON i.seller_id = s.seller_id
WHERE o.order_status = 'delivered'
GROUP BY s.seller_id
HAVING COUNT(DISTINCT o.order_id) >= 100
ORDER BY n_orders DESC;