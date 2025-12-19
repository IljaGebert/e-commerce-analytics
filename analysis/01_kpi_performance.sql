-- Analysis 1: KPI Performance Overview

SELECT
    strftime('%Y-%m', order_purchase_timestamp) AS order_month,
    COUNT(order_id) AS n_orders,
    SUM(gmv) AS total_gmv,
    ROUND(SUM(gmv) / COUNT(order_id), 2) AS avg_order_value,
    ROUND(AVG(delivery_days), 1) AS avg_delivery_days
FROM fact_orders_agg
WHERE order_status = 'delivered'
    AND strftime('%Y', order_purchase_timestamp) >= '2017'
GROUP BY order_month
ORDER BY order_month;