-- Analysis 2.1: Seller Delivery Performance

SELECT
    s.seller_id,
    COUNT(DISTINCT o.order_id) AS n_orders,
    ROUND(AVG(o.delivery_days), 1) AS avg_delivery_days,
    ROUND(SUM(o.gmv), 2) AS total_gmv
FROM fact_orders_agg o
JOIN fact_order_items i ON o.order_id = i.order_id
JOIN dim_sellers s ON i.seller_id = s.seller_id
WHERE o.order_status = 'delivered'
GROUP BY s.seller_id
HAVING COUNT(DISTINCT o.order_id) >= 100
ORDER BY avg_delivery_days DESC;
