-- ============================================================
-- create_tables.sql
-- SQL schema for the Flipkart-style e-commerce analytics DB
-- (SQLite dialect — no SERIAL, no ENUM constraints)
-- ============================================================

-- Drop old tables if they exist (useful for re-runs)
DROP TABLE IF EXISTS reviews;
DROP TABLE IF EXISTS events;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS sessions;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS users;

-- ─────────────────────────────────────────────────────────────
-- USERS
-- ─────────────────────────────────────────────────────────────
CREATE TABLE users (
    user_id          TEXT    PRIMARY KEY,
    name             TEXT,
    gender           TEXT,
    age_group        TEXT,
    city             TEXT,
    state            TEXT,
    signup_date      TEXT,      -- ISO date string
    membership_type  TEXT,
    preferred_device TEXT,
    user_tenure_days INTEGER
);

-- ─────────────────────────────────────────────────────────────
-- PRODUCTS
-- ─────────────────────────────────────────────────────────────
CREATE TABLE products (
    product_id   TEXT    PRIMARY KEY,
    product_name TEXT,
    category     TEXT,
    sub_category TEXT,
    brand        TEXT,
    price        REAL,
    rating       REAL
);

-- ─────────────────────────────────────────────────────────────
-- SESSIONS
-- ─────────────────────────────────────────────────────────────
CREATE TABLE sessions (
    session_id                TEXT PRIMARY KEY,
    user_id                   TEXT,
    session_start             TEXT,
    session_duration_minutes  REAL,
    device                    TEXT,
    pages_viewed              INTEGER,
    traffic_source            TEXT,
    session_date              TEXT,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- ─────────────────────────────────────────────────────────────
-- EVENTS
-- ─────────────────────────────────────────────────────────────
CREATE TABLE events (
    event_id    TEXT PRIMARY KEY,
    user_id     TEXT,
    session_id  TEXT,
    event_date  TEXT,
    event_type  TEXT,
    page_name   TEXT,
    product_id  TEXT,
    event_month TEXT,
    FOREIGN KEY (user_id)    REFERENCES users(user_id),
    FOREIGN KEY (session_id) REFERENCES sessions(session_id)
);

-- ─────────────────────────────────────────────────────────────
-- ORDERS
-- ─────────────────────────────────────────────────────────────
CREATE TABLE orders (
    order_id                TEXT PRIMARY KEY,
    user_id                 TEXT,
    order_date              TEXT,
    order_status            TEXT,
    payment_method          TEXT,
    total_amount            REAL,
    discount_amount         REAL,
    delivery_city           TEXT,
    order_month             TEXT,
    order_week              INTEGER,
    revenue_after_discount  REAL,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- ─────────────────────────────────────────────────────────────
-- REVIEWS
-- ─────────────────────────────────────────────────────────────
CREATE TABLE reviews (
    review_id   TEXT PRIMARY KEY,
    user_id     TEXT,
    product_id  TEXT,
    review_date TEXT,
    rating      INTEGER,
    review_text TEXT,
    sentiment   TEXT,
    FOREIGN KEY (user_id)    REFERENCES users(user_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);
