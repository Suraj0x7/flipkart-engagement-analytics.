# Flipkart-Style User Engagement & Sales Analytics Dashboard

A professional, showcase-ready end-to-end data analytics project simulating a high-traffic e-commerce portal in the Indian market. This project incorporates Python ETL data engineering, SQLite database modeling, custom analytical SQL queries, an interactive Streamlit BI application, and a React Vite portfolio presentation site.

---

## 🚀 Architecture Diagram

```
Synthetic E-commerce Data (Users, Sessions, Products, Events, Orders, Reviews)
                     ↓
           Python Data Generation (scripts/generate_data.py)
                     ↓
         ETL Cleaning & Transformation (scripts/etl_pipeline.py)
                     ↓
               SQLite Database (database/ecommerce_analytics.db)
                     ↓
               SQL KPI Queries (sql/kpi_queries.sql)
                     ↓
         Streamlit Analytics Dashboard (app.py)
                     ↓
          React Project Showcase Page (frontend/)
```

---

## 📂 Project Folder Structure

```
flipkart-engagement-analytics/
│
├── app.py                      # Main Streamlit dashboard app
├── requirements.txt            # Python package dependencies
├── README.md                   # Project documentation
├── .gitignore                  # Git excluded file list
│
├── data/
│   ├── raw/                    # Raw synthetic CSV records
│   └── processed/              # Cleaned ETL-output CSV records
│
├── database/
│   └── ecommerce_analytics.db  # Local SQLite database file
│
├── scripts/
│   ├── generate_data.py        # Dataset simulator script
│   ├── etl_pipeline.py         # Cleaning & transformation script
│   ├── load_to_sqlite.py       # SQL table loader script
│   └── run_all.py              # Coordinator script
│
├── sql/
│   ├── create_tables.sql       # Database schema definition
│   ├── kpi_queries.sql         # Standard analytic KPI queries
│   └── sample_interview_queries.sql # Interview preparation queries
│
├── assets/
│   ├── style.css               # Dashboard custom CSS template
│   └── dashboard_preview.txt   # Offline layout representation
│
├── frontend/                   # React showcase website
│   ├── package.json
│   ├── index.html
│   └── src/
│       ├── App.jsx
│       ├── main.jsx
│       ├── styles.css
│       └── components/
│           ├── Navbar.jsx
│           ├── Hero.jsx
│           ├── ProjectFeatures.jsx
│           ├── MetricsCards.jsx
│           └── Footer.jsx
│
└── docs/
    ├── project_explanation.md   # Non-technical explainer
    ├── interview_qa.md         # 13 detailed interview QA
    ├── architecture.md         # System design explanation
    └── dashboard_pages.md      # Streamlit pages guide
```

---

## 🛠️ Installation & Execution Guide

Ensure you have Python (version 3.8+) and Node.js (version 18+) installed.

### 🐍 Set Up the Python Dashboard

1. **Create and Activate a Virtual Environment**:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   ```
2. **Install Dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```
3. **Execute the Data & Database Pipeline**:
   ```powershell
   python scripts/run_all.py
   ```
4. **Launch the Streamlit Dashboard App**:
   ```powershell
   streamlit run app.py
   ```

### ⚛️ Set Up the React Showcase Page

1. **Navigate to the Frontend Directory**:
   ```powershell
   cd frontend
   ```
2. **Install Dependencies**:
   ```powershell
   npm install
   ```
3. **Start the Vite Development Server**:
   ```powershell
   npm run dev
   ```

---

## 📊 Key Metrics & KPIs Tracked

- **Top-line Sales**: Net Revenue, Gross Revenue, Average Order Value (AOV), and total discounts.
- **Acquisition & Activity**: Daily Active Users (DAU), Monthly Active Users (MAU), average session length, page views.
- **Conversion Optimization**: Checkout conversion rates and cart abandonment rates.
- **Retention**: Repeat purchase rates, monthly active cohort retention, and membership tier loyalty splits.

---

## 📝 Resume Bullet Points

- **Data Pipeline Engineering**: *Designed and built a Python ETL data pipeline processing 100K+ transaction and event logs, using Pandas to filter out anomalies and construct derived dimensions like user tenure and net revenue metrics.*
- **Relational Storage Modeling**: *Engineered an SQLite schema mapping users, sessions, purchases, and product catalogs with robust foreign-key constraints and indexes to query performance analytics.*
- **Interactive BI Analytics**: *Developed an interactive, multi-page business intelligence dashboard using Streamlit, Plotly, and custom CSS to highlight checkout drop-off steps, traffic performance, and user retention.*
- **Actionable Business Insights**: *Translated visualizations into automated business recommendations, helping identify a friction step in the checkout funnel to guide UI/UX improvements.*

---

## 🔮 Future Scope

1. **Real-time Pipeline**: Implement event streaming via Apache Kafka or Spark Streaming to ingest active purchase logs.
2. **Predictive Models**: Train machine learning models using Scikit-Learn to forecast customer lifetime value (CLV) or identify churn risks.
3. **Automated Alerting**: Integrate Slack Webhooks or SMTP alerts to send weekly PDF performance reports to business teams.
