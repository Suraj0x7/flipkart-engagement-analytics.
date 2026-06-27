# Interview Questions & Answers

### 1. Why Python?
Python is the industry standard for data pipelines due to its rich ecosystem of libraries. Pandas provides efficient in-memory data frame manipulation, NumPy handles fast numeric operations, and SQLAlchemy/Sqlite3 makes database interaction seamless. It allows developers to build data generation, transformation, and ingestion pipelines in a single, readable language.

### 2. Why SQL/SQLite?
SQLite provides a fully-functional, relational SQL engine that reads and writes to a single local file. This eliminates the need to install, configure, and maintain PostgreSQL or MySQL servers on local development environments, making the project highly portable and easy to run. SQLite supports standard SQL syntaxes, CTEs, and window functions needed to test analytical queries.

### 3. Why Streamlit instead of Power BI?
Power BI is excellent for corporate drag-and-drop dashboarding, but Streamlit allows developers to express dashboard designs as clean, version-controlled Python code. Streamlit integrations with Plotly, custom CSS stylesheets, and custom database queries make it a highly interactive and flexible alternative that fits perfectly into a software engineering/data engineering workflow.

### 4. How does the pipeline work?
The pipeline follows the classic ETL (Extract, Transform, Load) pattern:
1. **Extract**: `generate_data.py` writes synthetic tables into raw CSV files.
2. **Transform**: `etl_pipeline.py` filters nulls, clips outlier durations, checks foreign keys, and adds derived columns.
3. **Load**: `load_to_sqlite.py` writes clean tables into the SQLite database file.
All of these steps are executed by the coordinator script: `python scripts/run_all.py`.

### 5. What is DAU?
**Daily Active Users (DAU)** represents the count of unique users who perform at least one action on the application within a single calendar day. It is a critical metric for measuring user engagement, product habit loop strength, and platform stickiness.

### 6. What is MAU?
**Monthly Active Users (MAU)** is the count of unique users who perform at least one action on the application within a 30-day window or calendar month. It is used to gauge high-level brand reach and long-term user retention.

### 7. What is Conversion Rate?
Conversion Rate measures the percentage of visitors who complete a desired action (like purchasing a product). It is calculated as:
$$\text{Conversion Rate} = \frac{\text{Unique Buyers}}{\text{Unique Visitors}} \times 100\%$$

### 8. What is Cart Abandonment?
Cart Abandonment Rate is the percentage of users who add products to their shopping carts but fail to complete the checkout/payment process. It is computed as:
$$\text{Cart Abandonment Rate} = \frac{\text{Users who added to cart} - \text{Users who paid}}{\text{Users who added to cart}} \times 100\%$$

### 9. How do you calculate Revenue?
In this database, Net Revenue is calculated by selecting delivered orders and summing their transaction totals after discount deductions:
```sql
SELECT SUM(revenue_after_discount) FROM orders WHERE order_status = 'Delivered';
```

### 10. How do you find drop-off?
We track drop-off by ordering the purchase funnel steps sequentially:
`App Open` → `Search` → `Product View` → `Add to Cart` → `Checkout Start` → `Payment Success`.
By comparing the count of distinct users in step $N$ to the count in step $N-1$, we compute the step-specific drop-off percentage.

### 11. What business problem does this solve?
It provides e-commerce managers, marketers, and product teams with visual dashboards to identify where user growth is stalling, which products are underperforming, which checkout steps suffer from friction, and which loyalty membership levels require better retention incentives.

### 12. Why is this project useful for a company?
This framework shows that a candidate understands how to structure relational data, write efficient SQL queries for business metrics, build scalable data transformation pipelines, and present raw figures in a gorgeous, user-friendly interactive format that non-technical business leaders can understand.

### 13. What improvements can be added?
- **Real-time Streaming**: Ingestion of active event clicks using a message broker like Kafka.
- **Machine Learning**: A recommender system forecasting customer churn or predicting customer lifetime value (CLV).
- **Scheduled Reports**: Automated Slack alerts or email PDF notifications summarizing weekly dashboard KPIs.
