import Navbar from './components/Navbar'
import Hero from './components/Hero'
import ProjectFeatures from './components/ProjectFeatures'
import MetricsCards from './components/MetricsCards'
import Footer from './components/Footer'

export default function App() {
  return (
    <div>
      <Navbar />
      <Hero />

      {/* Overview Section */}
      <section id="overview" className="section" style={{ background: '#161b22', borderTop: '1px solid #30363d' }}>
        <div className="container">
          <div className="grid-2" style={{ alignItems: 'center' }}>
            <div>
              <span className="badge badge-purple" style={{ marginBottom: 16 }}>Overview</span>
              <h2 style={{ fontSize: '2rem', fontWeight: 800, marginBottom: 16 }}>
                Simulating Flipkart's Analytics
              </h2>
              <p style={{ color: '#8b949e', marginBottom: 20, fontSize: '0.95rem', lineHeight: 1.7 }}>
                This project represents a professional business intelligence implementation.
                It models user sessions, e-commerce purchase flows, product reviews, and financial transactions.
                Using realistic synthetic demographic patterns, it analyzes daily active users, purchase drop-offs,
                cohort retention, and product sentiment.
              </p>
              <ul style={{ color: '#8b949e', listStyle: 'inside disc', fontSize: '0.95rem', lineHeight: 1.8 }}>
                <li>Python scripts generate data using customized distributions</li>
                <li>ETL pipelines clean and format dates, user durations, and validation keys</li>
                <li>Database tables structured in SQLite optimize analytical query retrieval</li>
                <li>Streamlit dynamic dashboard updates metrics in real-time</li>
              </ul>
            </div>
            <div style={{
              background: '#0d1117',
              border: '1px solid #30363d',
              borderRadius: 12,
              padding: 24,
              fontFamily: 'monospace',
              fontSize: '0.8rem',
              color: '#58a6ff',
              boxShadow: '0 4px 20px rgba(0,0,0,0.4)'
            }}>
              <span style={{ color: '#8b949e' }}># Run the entire analytical workflow</span>
              <br />
              <span style={{ color: '#f78166' }}>$</span> python scripts/run_all.py
              <br /><br />
              <span style={{ color: '#8b949e' }}># Launch the local Streamlit dashboard</span>
              <br />
              <span style={{ color: '#f78166' }}>$</span> streamlit run app.py
              <br /><br />
              <span style={{ color: '#8b949e' }}># Start the React Vite showcase site</span>
              <br />
              <span style={{ color: '#f78166' }}>$</span> cd frontend &amp;&amp; npm run dev
            </div>
          </div>
        </div>
      </section>

      <ProjectFeatures />

      {/* Tech Stack Section */}
      <section id="tech" className="section" style={{ background: '#161b22', borderTop: '1px solid #30363d' }}>
        <div className="container">
          <h2 className="section-title">Technology Stack</h2>
          <p className="section-subtitle">A robust combination of analytical, backend, database and frontend tools.</p>

          <div className="grid-4">
            <div className="card">
              <h3 style={{ color: '#58a6ff', marginBottom: 12 }}>Python &amp; Pandas</h3>
              <p style={{ color: '#8b949e', fontSize: '0.85rem' }}>Data generation, manipulation, ETL pipeline cleaning, and derived metrics calculations.</p>
            </div>
            <div className="card">
              <h3 style={{ color: '#3fb950', marginBottom: 12 }}>SQLite</h3>
              <p style={{ color: '#8b949e', fontSize: '0.85rem' }}>Local lightweight SQL engine housing demographic, session, event, order, and review tables.</p>
            </div>
            <div className="card">
              <h3 style={{ color: '#d2a8ff', marginBottom: 12 }}>Streamlit</h3>
              <p style={{ color: '#8b949e', fontSize: '0.85rem' }}>Interactive visualization web dashboard with multi-page selectors, filters, and dynamic Plotly charts.</p>
            </div>
            <div className="card">
              <h3 style={{ color: '#ffa657', marginBottom: 12 }}>React &amp; Vite</h3>
              <p style={{ color: '#8b949e', fontSize: '0.85rem' }}>A high-performance modern web framework used to showcase the project portfolio and architecture.</p>
            </div>
          </div>
        </div>
      </section>

      <MetricsCards />

      {/* Dashboard Showcase Section */}
      <section id="showcase" className="section" style={{ background: '#0d1117', borderTop: '1px solid #30363d' }}>
        <div className="container">
          <h2 className="section-title">Dashboard Pages Guide</h2>
          <p className="section-subtitle">A walk-through of the six high-impact pages configured in the Streamlit BI tool.</p>
          
          <div className="grid-3">
            <div className="card">
              <span style={{ fontSize: '2rem' }}>🏠</span>
              <h3 style={{ color: '#58a6ff', margin: '12px 0 8px', fontWeight: 700 }}>Executive Overview</h3>
              <p style={{ color: '#8b949e', fontSize: '0.85rem', lineHeight: 1.6 }}>
                Synthesizes top-level revenue trends, overall conversion rates, AOV, and device sessions into a single view for executive decision-makers.
              </p>
            </div>
            <div className="card">
              <span style={{ fontSize: '2rem' }}>👥</span>
              <h3 style={{ color: '#3fb950', margin: '12px 0 8px', fontWeight: 700 }}>User Engagement</h3>
              <p style={{ color: '#8b949e', fontSize: '0.85rem', lineHeight: 1.6 }}>
                Drills down into DAU/MAU trends, average page views, session duration, and acquisition channels to measure platform activity.
              </p>
            </div>
            <div className="card">
              <span style={{ fontSize: '2rem' }}>📦</span>
              <h3 style={{ color: '#d2a8ff', margin: '12px 0 8px', fontWeight: 700 }}>Product Analytics</h3>
              <p style={{ color: '#8b949e', fontSize: '0.85rem', lineHeight: 1.6 }}>
                Evaluates category demand, product ratings, views, and brand-level consumer sentiment to optimize inventory selection.
              </p>
            </div>
            <div className="card">
              <span style={{ fontSize: '2rem' }}>🔽</span>
              <h3 style={{ color: '#ffa657', margin: '12px 0 8px', fontWeight: 700 }}>Funnel &amp; Drop-off</h3>
              <p style={{ color: '#8b949e', fontSize: '0.85rem', lineHeight: 1.6 }}>
                Visualizes the complete clickstream conversion path to isolate UX friction points and identify checkout abandonment steps.
              </p>
            </div>
            <div className="card">
              <span style={{ fontSize: '2rem' }}>💰</span>
              <h3 style={{ color: '#f78166', margin: '12px 0 8px', fontWeight: 700 }}>Sales &amp; Revenue</h3>
              <p style={{ color: '#8b949e', fontSize: '0.85rem', lineHeight: 1.6 }}>
                Investigates monthly revenue profiles, payment method adoption, discount impacts, and cancellation/return rates.
              </p>
            </div>
            <div className="card">
              <span style={{ fontSize: '2rem' }}>🔁</span>
              <h3 style={{ color: '#e3b341', margin: '12px 0 8px', fontWeight: 700 }}>Customer Retention</h3>
              <p style={{ color: '#8b949e', fontSize: '0.85rem', lineHeight: 1.6 }}>
                Uses monthly cohort tables and membership-tier repeat-purchase analyses to measure long-term platform loyalty.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Interview QA Section */}
      <section id="interview" className="section" style={{ borderTop: '1px solid #30363d', background: '#161b22' }}>
        <div className="container">
          <h2 className="section-title">Interview Guide</h2>
          <p className="section-subtitle">Common technical questions regarding this project design and business impact.</p>

          <div style={{ maxWidth: 800, margin: '0 auto', display: 'flex', flexDirection: 'column', gap: 20 }}>
            <div className="card">
              <h4 style={{ color: '#e6edf3', marginBottom: 8, fontWeight: 700 }}>Q: Why did you choose SQLite over PostgreSQL for this showcase?</h4>
              <p style={{ color: '#8b949e', fontSize: '0.9rem' }}>
                SQLite was chosen to make the project beginner-friendly and showcase-ready without complex PostgreSQL server configuration or docker installations. It runs directly on any computer using a single file, which guarantees seamless local setup during assessments or live presentations.
              </p>
            </div>
            <div className="card">
              <h4 style={{ color: '#e6edf3', marginBottom: 8, fontWeight: 700 }}>Q: What are the primary KPIs analyzed on this e-commerce project?</h4>
              <p style={{ color: '#8b949e', fontSize: '0.9rem' }}>
                The dashboard tracks Daily Active Users (DAU), Monthly Active Users (MAU), Conversion Rate, Cart Abandonment Rate, Average Order Value (AOV), and Customer Cohort Retention. These are standard core metrics used by real retail teams to analyze growth, user acquisition, and churn.
              </p>
            </div>
          </div>
        </div>
      </section>

      <Footer />
    </div>
  )
}
