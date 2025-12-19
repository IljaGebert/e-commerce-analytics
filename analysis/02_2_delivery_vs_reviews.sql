-- Analysis 2.2: Delivery Time vs Review Score

SELECT
    CASE
        WHEN o.delivery_days <= 5 THEN '0–5 days'
        WHEN o.delivery_days <= 10 THEN '6–10 days'
        WHEN o.delivery_days <= 20 THEN '11–20 days'
        ELSE '20+ days'
    END AS delivery_bucket,
    COUNT(DISTINCT o.order_id) AS n_orders,
    ROUND(AVG(r.review_score), 2) AS avg_review_score
FROM fact_orders_agg o
JOIN fact_order_reviews r ON o.order_id = r.order_id
WHERE o.order_status = 'delivered'
GROUP BY delivery_bucket
ORDER BY avg_review_score DESC;