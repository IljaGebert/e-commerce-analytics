-- Analysis 3: Seller Performance Over Time

SELECT
    foi.seller_id,
    strftime('%Y-%m', fo.order_purchase_timestamp) AS order_month,

    COUNT(DISTINCT fo.order_id) AS n_orders,
    SUM(fo.gmv) AS total_gmv,
    ROUND(SUM(fo.gmv) / COUNT(DISTINCT fo.order_id), 2) AS avg_order_value,
    ROUND(AVG(fo.delivery_days), 1) AS avg_delivery_days

FROM fact_orders_agg fo
JOIN fact_order_items foi
    ON fo.order_id = foi.order_id

WHERE fo.order_status = 'delivered'
  AND strftime('%Y', fo.order_purchase_timestamp) >= '2017'

GROUP BY
    foi.seller_id,
    order_month

ORDER BY
    total_gmv DESC;