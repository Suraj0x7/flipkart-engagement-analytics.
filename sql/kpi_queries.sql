-- ============================================================
-- kpi_queries.sql
-- Key Performance Indicator SQL Queries
-- Flipkart-Style E-Commerce Analytics (Demo)
-- ============================================================

-- ─────────────────────────────────────────────────────────────
-- 1. DAILY ACTIVE USERS (DAU)
--    Count distinct users who had at least one event per day
-- ─────────────────────────────────────────────────────────────
SELECT
    DATE(event_date)   AS activity_date,
    COUNT(DISTINCT user_id) AS dau
FROM events
GROUP BY DATE(event_date)
ORDER BY activity_date;


-- ─────────────────────────────────────────────────────────────
-- 2. MONTHLY ACTIVE USERS (MAU)
-- ─────────────────────────────────────────────────────────────
SELECT
    event_month,
    COUNT(DISTINCT user_id) AS mau
FROM events
GROUP BY event_month
ORDER BY event_month;


-- ─────────────────────────────────────────────────────────────
-- 3. TOTAL REVENUE (delivered orders only)
-- ─────────────────────────────────────────────────────────────
SELECT
    ROUND(SUM(revenue_after_discount), 2) AS total_revenue
FROM orders
WHERE order_status = 'Delivered';


-- ─────────────────────────────────────────────────────────────
-- 4. AVERAGE ORDER VALUE (AOV)
-- ─────────────────────────────────────────────────────────────
SELECT
    ROUND(AVG(total_amount), 2) AS avg_order_value
FROM orders
WHERE order_status = 'Delivered';


-- ─────────────────────────────────────────────────────────────
-- 5. CONVERSION RATE
--    (unique users who placed an order / unique users who had events)
-- ─────────────────────────────────────────────────────────────
SELECT
    ROUND(
        CAST(buyers.total_buyers AS REAL) /
        CAST(visitors.total_visitors AS REAL) * 100, 2
    ) AS conversion_rate_pct
FROM
    (SELECT COUNT(DISTINCT user_id) AS total_buyers  FROM orders)  AS buyers,
    (SELECT COUNT(DISTINCT user_id) AS total_visitors FROM events) AS visitors;


-- ─────────────────────────────────────────────────────────────
-- 6. CART ABANDONMENT RATE
--    Users who added to cart but never completed payment_success
-- ─────────────────────────────────────────────────────────────
SELECT
    ROUND(
        CAST((cart_users - paid_users) AS REAL) /
        CAST(cart_users AS REAL) * 100, 2
    ) AS cart_abandonment_rate_pct
FROM (
    SELECT
        COUNT(DISTINCT CASE WHEN event_type = 'add_to_cart'    THEN user_id END) AS cart_users,
        COUNT(DISTINCT CASE WHEN event_type = 'payment_success' THEN user_id END) AS paid_users
    FROM events
) t;


-- ─────────────────────────────────────────────────────────────
-- 7. CATEGORY-WISE REVENUE
-- ─────────────────────────────────────────────────────────────
SELECT
    p.category,
    ROUND(SUM(o.revenue_after_discount), 2) AS category_revenue
FROM orders o
JOIN events e   ON o.user_id = e.user_id
JOIN products p ON e.product_id = p.product_id
WHERE o.order_status = 'Delivered'
  AND e.event_type   = 'payment_success'
GROUP BY p.category
ORDER BY category_revenue DESC;


-- ─────────────────────────────────────────────────────────────
-- 8. TOP 10 PRODUCTS BY REVENUE (using event joins as proxy)
-- ─────────────────────────────────────────────────────────────
SELECT
    p.product_id,
    p.product_name,
    p.category,
    COUNT(e.event_id) AS total_purchases
FROM events e
JOIN products p ON e.product_id = p.product_id
WHERE e.event_type = 'payment_success'
GROUP BY p.product_id, p.product_name, p.category
ORDER BY total_purchases DESC
LIMIT 10;


-- ─────────────────────────────────────────────────────────────
-- 9. DEVICE-WISE ENGAGEMENT
-- ─────────────────────────────────────────────────────────────
SELECT
    device,
    COUNT(session_id)                            AS total_sessions,
    ROUND(AVG(session_duration_minutes), 2)      AS avg_duration_min,
    ROUND(AVG(pages_viewed), 1)                  AS avg_pages_viewed
FROM sessions
GROUP BY device
ORDER BY total_sessions DESC;


-- ─────────────────────────────────────────────────────────────
-- 10. TRAFFIC SOURCE PERFORMANCE
-- ─────────────────────────────────────────────────────────────
SELECT
    traffic_source,
    COUNT(session_id)                       AS sessions,
    ROUND(AVG(session_duration_minutes), 2) AS avg_duration_min,
    ROUND(AVG(pages_viewed), 1)             AS avg_pages
FROM sessions
GROUP BY traffic_source
ORDER BY sessions DESC;


-- ─────────────────────────────────────────────────────────────
-- 11. REPEAT PURCHASE USERS
--    Users who placed more than one delivered order
-- ─────────────────────────────────────────────────────────────
SELECT
    COUNT(*) AS repeat_purchase_users
FROM (
    SELECT user_id, COUNT(order_id) AS order_count
    FROM orders
    WHERE order_status = 'Delivered'
    GROUP BY user_id
    HAVING order_count > 1
) t;


-- ─────────────────────────────────────────────────────────────
-- 12. RETENTION RATE (monthly cohort, simple version)
--    Compare users active in month M who were also active in M-1
-- ─────────────────────────────────────────────────────────────
WITH monthly_users AS (
    SELECT DISTINCT
        event_month,
        user_id
    FROM events
)
SELECT
    a.event_month                                AS current_month,
    COUNT(DISTINCT b.user_id)                    AS retained_users,
    COUNT(DISTINCT a.user_id)                    AS total_users_prev,
    ROUND(
        CAST(COUNT(DISTINCT b.user_id) AS REAL) /
        CAST(COUNT(DISTINCT a.user_id) AS REAL) * 100, 2
    )                                            AS retention_rate_pct
FROM monthly_users a
LEFT JOIN monthly_users b
    ON a.user_id = b.user_id
    AND b.event_month = SUBSTR(a.event_month, 1, 4) ||
        '-' ||
        PRINTF('%02d', CAST(SUBSTR(a.event_month, 6) AS INTEGER) + 1)
GROUP BY a.event_month
ORDER BY a.event_month;


-- ─────────────────────────────────────────────────────────────
-- 13. FUNNEL ANALYSIS
--    Step counts for each stage of the purchase funnel
-- ─────────────────────────────────────────────────────────────
SELECT
    'app_open'        AS funnel_step, 1 AS step_order,
    COUNT(DISTINCT user_id) AS users
FROM events WHERE event_type = 'app_open'
UNION ALL
SELECT 'search',           2, COUNT(DISTINCT user_id) FROM events WHERE event_type = 'search'
UNION ALL
SELECT 'product_view',     3, COUNT(DISTINCT user_id) FROM events WHERE event_type = 'product_view'
UNION ALL
SELECT 'add_to_cart',      4, COUNT(DISTINCT user_id) FROM events WHERE event_type = 'add_to_cart'
UNION ALL
SELECT 'checkout_start',   5, COUNT(DISTINCT user_id) FROM events WHERE event_type = 'checkout_start'
UNION ALL
SELECT 'payment_success',  6, COUNT(DISTINCT user_id) FROM events WHERE event_type = 'payment_success'
ORDER BY step_order;
