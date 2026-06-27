-- ============================================================
-- sample_interview_queries.sql
-- Interview-style SQL questions with explanations
-- Flipkart-Style E-Commerce Analytics (Demo)
-- ============================================================


-- ─────────────────────────────────────────────────────────────
-- Q1. Find the top 5 cities by number of orders
-- ─────────────────────────────────────────────────────────────
SELECT
    delivery_city,
    COUNT(order_id) AS total_orders
FROM orders
GROUP BY delivery_city
ORDER BY total_orders DESC
LIMIT 5;


-- ─────────────────────────────────────────────────────────────
-- Q2. Which payment method is most popular among Gold members?
-- ─────────────────────────────────────────────────────────────
SELECT
    o.payment_method,
    COUNT(o.order_id) AS orders_count
FROM orders o
JOIN users u ON o.user_id = u.user_id
WHERE u.membership_type = 'Gold'
GROUP BY o.payment_method
ORDER BY orders_count DESC
LIMIT 1;


-- ─────────────────────────────────────────────────────────────
-- Q3. Monthly revenue growth — compare each month to the previous
-- ─────────────────────────────────────────────────────────────
WITH monthly_rev AS (
    SELECT
        order_month,
        ROUND(SUM(revenue_after_discount), 2) AS revenue
    FROM orders
    WHERE order_status = 'Delivered'
    GROUP BY order_month
)
SELECT
    order_month,
    revenue,
    LAG(revenue) OVER (ORDER BY order_month)       AS prev_month_revenue,
    ROUND(
        (revenue - LAG(revenue) OVER (ORDER BY order_month)) /
        LAG(revenue) OVER (ORDER BY order_month) * 100, 2
    )                                              AS growth_pct
FROM monthly_rev
ORDER BY order_month;


-- ─────────────────────────────────────────────────────────────
-- Q4. Users who signed up but NEVER placed an order (churned)
-- ─────────────────────────────────────────────────────────────
SELECT
    u.user_id,
    u.name,
    u.signup_date,
    u.membership_type
FROM users u
LEFT JOIN orders o ON u.user_id = o.user_id
WHERE o.order_id IS NULL
LIMIT 20;


-- ─────────────────────────────────────────────────────────────
-- Q5. Average review rating per category
-- ─────────────────────────────────────────────────────────────
SELECT
    p.category,
    ROUND(AVG(r.rating), 2) AS avg_rating,
    COUNT(r.review_id)      AS total_reviews
FROM reviews r
JOIN products p ON r.product_id = p.product_id
GROUP BY p.category
ORDER BY avg_rating DESC;


-- ─────────────────────────────────────────────────────────────
-- Q6. Identify high-value customers (top 10 by spend)
-- ─────────────────────────────────────────────────────────────
SELECT
    u.user_id,
    u.name,
    u.membership_type,
    ROUND(SUM(o.revenue_after_discount), 2) AS total_spend
FROM orders o
JOIN users u ON o.user_id = u.user_id
WHERE o.order_status = 'Delivered'
GROUP BY u.user_id, u.name, u.membership_type
ORDER BY total_spend DESC
LIMIT 10;


-- ─────────────────────────────────────────────────────────────
-- Q7. Session bounce rate (sessions with only 1 page view)
-- ─────────────────────────────────────────────────────────────
SELECT
    COUNT(CASE WHEN pages_viewed = 1 THEN 1 END) AS bounced_sessions,
    COUNT(session_id)                             AS total_sessions,
    ROUND(
        CAST(COUNT(CASE WHEN pages_viewed = 1 THEN 1 END) AS REAL) /
        CAST(COUNT(session_id) AS REAL) * 100, 2
    )                                             AS bounce_rate_pct
FROM sessions;


-- ─────────────────────────────────────────────────────────────
-- Q8. Day-of-week with highest user activity
-- ─────────────────────────────────────────────────────────────
SELECT
    CASE CAST(strftime('%w', event_date) AS INTEGER)
        WHEN 0 THEN 'Sunday'
        WHEN 1 THEN 'Monday'
        WHEN 2 THEN 'Tuesday'
        WHEN 3 THEN 'Wednesday'
        WHEN 4 THEN 'Thursday'
        WHEN 5 THEN 'Friday'
        WHEN 6 THEN 'Saturday'
    END                     AS day_of_week,
    COUNT(DISTINCT user_id) AS active_users
FROM events
GROUP BY CAST(strftime('%w', event_date) AS INTEGER)
ORDER BY active_users DESC;


-- ─────────────────────────────────────────────────────────────
-- Q9. Percentage of negative reviews per brand
-- ─────────────────────────────────────────────────────────────
SELECT
    p.brand,
    COUNT(r.review_id)                                        AS total_reviews,
    COUNT(CASE WHEN r.sentiment = 'Negative' THEN 1 END)     AS negative_reviews,
    ROUND(
        CAST(COUNT(CASE WHEN r.sentiment = 'Negative' THEN 1 END) AS REAL) /
        CAST(COUNT(r.review_id) AS REAL) * 100, 2
    )                                                         AS negative_pct
FROM reviews r
JOIN products p ON r.product_id = p.product_id
GROUP BY p.brand
HAVING total_reviews > 10
ORDER BY negative_pct DESC
LIMIT 10;


-- ─────────────────────────────────────────────────────────────
-- Q10. Find users who placed orders on the same day they signed up
-- ─────────────────────────────────────────────────────────────
SELECT
    u.user_id,
    u.name,
    u.signup_date,
    COUNT(o.order_id) AS same_day_orders
FROM users u
JOIN orders o ON u.user_id = o.user_id
WHERE DATE(u.signup_date) = DATE(o.order_date)
GROUP BY u.user_id, u.name, u.signup_date
ORDER BY same_day_orders DESC;
