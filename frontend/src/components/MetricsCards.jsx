// MetricsCards.jsx — Visual dashboard KPI cards overview
export default function MetricsCards() {
  const metrics = [
    { title: "Total Users", value: "5,000", change: "+12.4% vs last month", color: "#58a6ff" },
    { title: "Total Sessions", value: "25,000", change: "+8.2% vs last month", color: "#d2a8ff" },
    { title: "Total Orders", value: "12,000", change: "+14.1% vs last month", color: "#3fb950" },
    { title: "Net Revenue", value: "₹1.48Cr", change: "+11.5% vs last month", color: "#ffa657" },
  ];

  return (
    <section id="kpis" className="section" style={{ borderTop: '1px solid #30363d', background: '#161b22' }}>
      <div className="container">
        <h2 className="section-title">Synthetic E-Commerce KPIs</h2>
        <p className="section-subtitle">
          Key Performance Indicators calculated from the generated synthetic database tables.
        </p>

        <div className="grid-4">
          {metrics.map((m, i) => (
            <div key={i} className="card" style={{ textAlign: 'center', position: 'relative', overflow: 'hidden' }}>
              <div style={{
                position: 'absolute',
                top: 0,
                left: 0,
                width: '4px',
                height: '100%',
                background: m.color
              }} />
              <div style={{ color: '#8b949e', fontSize: '0.8rem', fontWeight: 600, textTransform: 'uppercase', letterSpacing: 0.5, marginBottom: 8 }}>
                {m.title}
              </div>
              <div style={{ fontSize: '2.25rem', fontWeight: 800, color: '#e6edf3', marginBottom: 6 }}>
                {m.value}
              </div>
              <div style={{ fontSize: '0.8rem', color: '#3fb950', fontWeight: 500 }}>
                {m.change}
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
