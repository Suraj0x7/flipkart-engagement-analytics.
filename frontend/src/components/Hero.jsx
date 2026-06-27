// Hero.jsx — Landing hero section with animated headline and CTA
export default function Hero() {
  return (
    <section style={{
      minHeight:      '100vh',
      display:        'flex',
      alignItems:     'center',
      justifyContent: 'center',
      textAlign:      'center',
      padding:        '120px 24px 80px',
      position:       'relative',
      overflow:       'hidden',
    }}>
      {/* Animated background blobs */}
      <div style={{
        position: 'absolute', top: '15%', left: '10%',
        width: 400, height: 400, borderRadius: '50%',
        background: 'radial-gradient(circle, rgba(88,166,255,0.12), transparent 70%)',
        filter: 'blur(40px)',
        animation: 'float 6s ease-in-out infinite',
      }} />
      <div style={{
        position: 'absolute', bottom: '15%', right: '10%',
        width: 350, height: 350, borderRadius: '50%',
        background: 'radial-gradient(circle, rgba(247,129,102,0.12), transparent 70%)',
        filter: 'blur(40px)',
        animation: 'float 8s ease-in-out infinite reverse',
      }} />

      {/* Content */}
      <div style={{ maxWidth: 780, position: 'relative', zIndex: 1 }}>
        {/* Badge */}
        <div style={{
          display:       'inline-flex',
          alignItems:    'center',
          gap:           8,
          padding:       '6px 18px',
          borderRadius:  99,
          background:    'rgba(88,166,255,0.1)',
          border:        '1px solid rgba(88,166,255,0.25)',
          color:         '#58a6ff',
          fontSize:      13,
          fontWeight:    600,
          marginBottom:  28,
          letterSpacing: 0.5,
        }}>
          🛒 Flipkart-Style E-Commerce Demo
        </div>

        {/* Headline */}
        <h1 style={{
          fontSize:    'clamp(2.2rem, 6vw, 4rem)',
          fontWeight:  900,
          lineHeight:  1.15,
          marginBottom: 24,
        }}>
          <span style={{
            background: 'linear-gradient(90deg, #e6edf3, #8b949e)',
            WebkitBackgroundClip: 'text',
            WebkitTextFillColor:  'transparent',
          }}>User Engagement &amp;</span>
          <br />
          <span style={{
            background: 'linear-gradient(90deg, #58a6ff, #d2a8ff)',
            WebkitBackgroundClip: 'text',
            WebkitTextFillColor:  'transparent',
          }}>Sales Analytics Dashboard</span>
        </h1>

        {/* Sub-headline */}
        <p style={{
          fontSize:    '1.15rem',
          color:       '#8b949e',
          marginBottom: 40,
          lineHeight:  1.7,
        }}>
          A professional end-to-end data analytics project — Python ETL, SQLite database,
          interactive Streamlit dashboard and this React showcase. Ideal for data analyst
          and business analyst roles.
        </p>

        {/* CTA buttons */}
        <div style={{ display: 'flex', gap: 16, justifyContent: 'center', flexWrap: 'wrap' }}>
          <a href="#overview" style={{
            display:        'inline-flex',
            alignItems:     'center',
            gap:            8,
            padding:        '14px 32px',
            borderRadius:   10,
            fontWeight:     700,
            fontSize:       '1rem',
            background:     'linear-gradient(90deg, #58a6ff, #d2a8ff)',
            color:          'white',
            textDecoration: 'none',
            transition:     'opacity 0.2s',
          }}
          onMouseEnter={e => (e.currentTarget.style.opacity = '0.9')}
          onMouseLeave={e => (e.currentTarget.style.opacity = '1')}
          >
            Explore Project →
          </a>
          <a href="#tech" style={{
            display:        'inline-flex',
            alignItems:     'center',
            gap:            8,
            padding:        '14px 32px',
            borderRadius:   10,
            fontWeight:     600,
            fontSize:       '1rem',
            background:     'transparent',
            color:          '#e6edf3',
            border:         '1px solid #30363d',
            textDecoration: 'none',
            transition:     'border-color 0.2s, color 0.2s',
          }}
          onMouseEnter={e => { e.currentTarget.style.borderColor = '#58a6ff'; e.currentTarget.style.color = '#58a6ff' }}
          onMouseLeave={e => { e.currentTarget.style.borderColor = '#30363d'; e.currentTarget.style.color = '#e6edf3' }}
          >
            Tech Stack
          </a>
        </div>

        {/* Quick stats */}
        <div style={{
          display:       'flex',
          justifyContent:'center',
          gap:           40,
          marginTop:     56,
          flexWrap:      'wrap',
        }}>
          {[
            { value: '5K+',  label: 'Synthetic Users' },
            { value: '100K', label: 'Events Tracked'  },
            { value: '12K',  label: 'Orders Analyzed' },
            { value: '6',    label: 'Dashboard Pages' },
          ].map(({ value, label }) => (
            <div key={label} style={{ textAlign: 'center' }}>
              <div style={{
                fontSize:   '2rem',
                fontWeight: 800,
                background: 'linear-gradient(90deg, #58a6ff, #3fb950)',
                WebkitBackgroundClip: 'text',
                WebkitTextFillColor:  'transparent',
              }}>{value}</div>
              <div style={{ color: '#8b949e', fontSize: '0.85rem', marginTop: 4 }}>{label}</div>
            </div>
          ))}
        </div>
      </div>
    </section>
  )
}
