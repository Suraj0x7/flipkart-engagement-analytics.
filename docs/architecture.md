# E-Commerce Analytics System Architecture

This project implements a classic 3-tier business intelligence and data engineering architecture. Below is the block flow diagram representing the lifecycle of transactional data and product events:

```
+------------------------------------------+
|       Synthetic E-commerce Data          |
|  (User, Session, Event, Order, Review)  |
+------------------------------------------+
                     |
                     v
+------------------------------------------+
|          Python Data Generation          |
|      (scripts/generate_data.py)          |
+------------------------------------------+
                     |
                     v
+------------------------------------------+
|       ETL Cleaning & Transformation      |
|        (scripts/etl_pipeline.py)         |
+------------------------------------------+
                     |
                     v
+------------------------------------------+
|             SQLite Database              |
|   (database/ecommerce_analytics.db)      |
+------------------------------------------+
                     |
                     +---------------------+
                     |                     |
                     v                     v
+-------------------------+   +-------------------------+
|     SQL KPI Queries     |   |   Streamlit Dashboard   |
|   (sql/kpi_queries.sql) |   |        (app.py)         |
+-------------------------+   +-------------------------+
                                           |
                                           v
                              +-------------------------+
                              |   React Showcase Page   |
                              |       (frontend/)       |
                              +-------------------------+
```

## Architectural Components

### 1. Data Generation Tier
- **Scripts**: [generate_data.py](file:///f:/Vit_Placement/UBS/Automated_User_Engagement_Analytics_Dashboard/scripts/generate_data.py)
- **Role**: Simulates a high-performance relational schema. It assigns users to sessions, creates sequence-appropriate events, generates purchases with realistic order distributions, and outputs raw CSV records to allow repeatable pipeline testing.

### 2. ETL Processing Tier
- **Scripts**: [etl_pipeline.py](file:///f:/Vit_Placement/UBS/Automated_User_Engagement_Analytics_Dashboard/scripts/etl_pipeline.py)
- **Role**: Uses Pandas to parse dirty datasets, standardizes strings and date fields, applies foreign key constraint validation, calculates tenure and net transaction numbers, and outputs clean target files.

### 3. Storage Tier
- **Database**: `database/ecommerce_analytics.db` (SQLite)
- **Role**: Lightweight serverless ACID database that serves as the repository for processed e-commerce information. Fully queryable via standard SQL tools and client dashboard.

### 4. Interactive Presentation Tier
- **Frameworks**: Streamlit & React Vite
- **Role**: Streamlit provides custom interactive sliders, charts, and metrics for business analysts. The React Vite app provides a gorgeous, fast landing page for recruiter and client presentation.
