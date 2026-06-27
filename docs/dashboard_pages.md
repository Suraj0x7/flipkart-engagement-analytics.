# Streamlit Dashboard Pages Guide

Our multi-page Streamlit application [app.py](file:///f:/Vit_Placement/UBS/Automated_User_Engagement_Analytics_Dashboard/app.py) is organized into 6 focused pages:

## 1. 🏠 Executive Overview
- **Goal**: Present a high-level summary of the entire business health.
- **Key Metrics**: Total Users, Total Sessions, Orders placed, Net Revenue, Average Order Value (AOV), and overall conversion.
- **Visuals**:
  - Net Revenue area chart showing day-over-day growth.
  - Category revenue breakdown pie chart.
  - Session breakdowns grouped by device.
- **Insights**: Evaluates standard top-line commercial health.

## 2. 👥 User Engagement
- **Goal**: Analyze how active and committed users are on the platform.
- **Key Metrics**: DAU, MAU, Average Session Length, and Pages viewed per session.
- **Visuals**:
  - Daily Active Users (DAU) trend line.
  - Session duration trend.
  - Traffic source scatter chart (linking sessions count with deep user engagement).
  - Geographic user acquisition map showing metro concentrations.
- **Insights**: Tells product teams if user stickiness is growing.

## 3. 📦 Product Analytics
- **Goal**: Evaluate catalog performance, catalog item ratings, and reviews.
- **Key Metrics**: Catalog product count, top category, highest viewed item, and catalog rating averages.
- **Visuals**:
  - Top 10 viewed products and top 10 revenue-generating products side by side.
  - Rating averages grouped by brand names.
- **Insights**: Pinpoints top-selling inventories and reveals brands with declining sentiments.

## 4. 🔽 Funnel & Drop-off Analysis
- **Goal**: Highlight transaction friction and point out where users drop out of checkout.
- **Key Metrics**: Top of funnel traffic, transaction converters count, and checkout conversion percentage.
- **Visuals**:
  - Multi-stage purchase funnel chart (`App Open` → `Search` → `Product View` → `Add to Cart` → `Checkout Start` → `Payment Success`).
  - Conversion loss rates bar chart mapping step-by-step drop-offs.
- **Insights**: Helps UI/UX teams find layout bugs or payment friction issues.

## 5. 💰 Sales & Revenue Analysis
- **Goal**: Analyze transaction values, promotional discount impacts, and payment methods.
- **Key Metrics**: Gross Revenue, discounts issued, delivered orders count vs cancelled/returned volumes.
- **Visuals**:
  - Monthly net revenue bars.
  - UPI/Credit Card/COD order share charts.
  - Cancellation rates vs delivery successes.
- **Insights**: Informs sales planners if discounts are eroding margins.

## 6. 🔁 Customer Retention
- **Goal**: Gauge buyer loyalty and count returning transactions.
- **Key Metrics**: First-time buyer count, returning customer count, and repeat purchase ratios.
- **Visuals**:
  - Returning customer ratios.
  - Customer retention rates grouped by loyalty tier (Gold, Platinum, Silver, Free).
  - Cohort-style monthly customer retention table.
- **Insights**: Measures brand stickiness and loyalty program effectiveness.
