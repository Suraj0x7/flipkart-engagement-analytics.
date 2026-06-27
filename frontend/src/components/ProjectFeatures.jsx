// ProjectFeatures.jsx — Showcases key project features
export default function ProjectFeatures() {
  const features = [
    {
      title: "Python Data Generation",
      desc: "Simulates a full-scale Flipkart-style e-commerce dataset (5K users, 25K sessions, 100K events, 12K orders) with clean relational structure and realistic trends.",
      badge: "Python & Pandas",
      badgeClass: "badge-blue"
    },
    {
      title: "ETL Cleaning Pipeline",
      desc: "Cleans missing values, eliminates duplicates, validates foreign keys, and creates derived dimensions (tenure, month, net revenue) using Pandas.",
      badge: "Data Engineering",
      badgeClass: "badge-orange"
    },
    {
      title: "SQLite Database",
      desc: "Models and stores the structured relational e-commerce tables. Ready for standard SQL and analytical query optimization.",
      badge: "SQL Database",
      badgeClass: "badge-green"
    },
    {
      title: "Analytical KPI Queries",
      desc: "Pre-written, interview-style SQL queries that compute complex KPIs like DAU/MAU, Cart Abandonment Rate, and user purchase funnel steps.",
      badge: "Business Analytics",
      badgeClass: "badge-purple"
    },
    {
      title: "Interactive Streamlit UI",
      desc: "A gorgeous, multi-page business intelligence dashboard featuring executive overview, user behavior, product analytics, funnel drop-off, sales, and retention.",
      badge: "Dashboard UI",
      badgeClass: "badge-blue"
    },
    {
      title: "Business Insights Engine",
      desc: "Translates charts and statistics into clear, actionable business recommendations directly underneath the visualizations.",
      badge: "Product Management",
      badgeClass: "badge-orange"
    }
  ];

  return (
    <section id="features" className="section" style={{ borderTop: '1px solid #30363d' }}>
      <div className="container">
        <h2 className="section-title">Core Project Features</h2>
        <p className="section-subtitle">
          An end-to-end framework simulating a complete business intelligence workflow.
        </p>

        <div className="grid-3">
          {features.map((f, i) => (
            <div key={i} className="card" style={{ display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
              <div>
                <span className={`badge ${f.badgeClass}`} style={{ marginBottom: 16 }}>{f.badge}</span>
                <h3 style={{ fontSize: '1.25rem', marginBottom: 12, fontWeight: 700 }}>{f.title}</h3>
                <p style={{ color: '#8b949e', fontSize: '0.9rem', lineHeight: 1.6 }}>{f.desc}</p>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
