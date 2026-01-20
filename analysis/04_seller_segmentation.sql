-- Analysis 4: Seller Segmentation

WITH seller_base AS (
    SELECT
        foi.seller_id,
        COUNT(DISTINCT fo.order_id) AS n_orders,
        SUM(fo.gmv) AS total_gmv,
        ROUND(SUM(fo.gmv) / COUNT(DISTINCT fo.order_id), 2) AS avg_order_value,
        ROUND(AVG(fo.delivery_days), 1) AS avg_delivery_days,
        ROUND(AVG(fo.review_score), 2) AS avg_review_score
    FROM fact_orders_agg fo
    JOIN fact_order_items foi
        ON fo.order_id = foi.order_id
    WHERE fo.order_status = 'delivered'
    GROUP BY foi.seller_id
),

benchmarks AS (
    SELECT
        AVG(total_gmv) AS gmv_benchmark,
        AVG(avg_review_score) AS review_benchmark
    FROM seller_base
),

seller_segmented AS (
    SELECT
        sb.*,
        CASE
            WHEN sb.total_gmv >= b.gmv_benchmark AND sb.avg_review_score >= b.review_benchmark THEN 'Star Sellers'
            WHEN sb.total_gmv >= b.gmv_benchmark AND sb.avg_review_score < b.review_benchmark THEN 'Risk Sellers'
            WHEN sb.total_gmv < b.gmv_benchmark AND sb.avg_review_score >= b.review_benchmark THEN 'Hidden Gems'
            ELSE 'Low Impact Sellers'
        END AS seller_segment
    FROM seller_base sb
    CROSS JOIN benchmarks b
)

SELECT
    seller_segment,
    COUNT(*) AS n_sellers,
    ROUND(SUM(total_gmv), 0) AS segment_gmv,
    ROUND(AVG(avg_delivery_days), 1) AS avg_delivery_days,
    ROUND(AVG(avg_review_score), 2) AS avg_review_score
FROM seller_segmented
GROUP BY seller_segment
ORDER BY segment_gmv DESC;