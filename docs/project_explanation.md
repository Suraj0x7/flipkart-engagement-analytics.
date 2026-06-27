# Flipkart-Style User Engagement & Sales Analytics Project Explanation

This project simulates a business intelligence environment within a high-traffic, Indian-market e-commerce site modeled after Flipkart.

## What is this project?
It is an end-to-end analytical application that takes raw consumer interaction data, performs data cleaning, formats structure, imports it into a relational database, and exposes key insights via a multi-page interactive web application dashboard.

## Main Components

### 1. The Data Generator (`generate_data.py`)
- Simulates e-commerce tables using typical parameters:
  - Users with typical Indian name structures, geographical distributions (cities & states), age segments, and membership tiers.
  - Interactive sessions with various durations, devices, and marketing channels (Organic, Social Media, Ads).
  - Purchase orders with discounts, statuses (Delivered, Cancelled, Returned), and payment modes (UPI, Cards, COD).
  - Multi-stage event streams detailing the clickstream funnel from app launch down to checkouts and successful payments.
  - Products catalogued across standard categories like Electronics, Mobiles, Fashion, and Books.
  - Sentiment ratings and review descriptions written by simulated customers.

### 2. ETL Processing Engine (`etl_pipeline.py`)
- Reads raw, unformatted CSV documents from the data directory.
- Filters out broken fields, clears blank inputs, deduplicates values, and standardizes dates.
- Produces calculated dimensions:
  - `user_tenure_days`: Length of time a subscriber has been with the platform.
  - `revenue_after_discount`: Net earnings on each transaction after markdown deductions.
  - `order_month` & `order_week`: Time buckets to enable seasonal analysis.
- Exposes clean, validated data directly to the loading step.

### 3. Relational Storage (`load_to_sqlite.py` & `ecommerce_analytics.db`)
- Houses tables with explicit primary/foreign key relationships.
- Serves as the query target for SQL analytical calculations.

### 4. BI Analytics App (`app.py`)
- Displays core key performance indicators (KPIs) through metric cards and visual Plotly trends.
- Offers interactive custom filters (city, device type, date ranges, categories) that refresh all charts instantly.
- Displays helpful human interpretations under every main graph, guiding decisions on how to address drop-offs and improve retention.
