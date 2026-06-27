// Footer.jsx — Simple footer component
export default function Footer() {
  return (
    <footer style={{
      background: '#0d1117',
      borderTop: '1px solid #30363d',
      padding: '40px 0',
      textAlign: 'center',
      color: '#8b949e',
      fontSize: '0.85rem'
    }}>
      <div className="container">
        <div style={{ display: 'flex', justifyContent: 'center', gap: 24, marginBottom: 16 }}>
          <a href="#overview">Overview</a>
          <a href="#features">Features</a>
          <a href="#tech">Tech Stack</a>
          <a href="#kpis">KPIs</a>
        </div>
        <p>© 2026 Flipkart-Style User Engagement &amp; Sales Analytics Portfolio Project.</p>
        <p style={{ marginTop: 8, fontSize: '0.75rem', color: '#484f58' }}>
          Disclaimer: This is a synthetic demo project built for presentation and portfolio purposes only. No official Flipkart data is accessed or used.
        </p>
      </div>
    </footer>
  );
}
