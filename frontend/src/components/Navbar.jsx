// Navbar.jsx — Top navigation bar for the showcase page
import { useState, useEffect } from 'react'

export default function Navbar() {
  const [scrolled, setScrolled] = useState(false)

  useEffect(() => {
    const handler = () => setScrolled(window.scrollY > 20)
    window.addEventListener('scroll', handler)
    return () => window.removeEventListener('scroll', handler)
  }, [])

  return (
    <nav style={{
      position:        'fixed',
      top:             0,
      width:           '100%',
      zIndex:          1000,
      backdropFilter:  'blur(12px)',
      background:      scrolled ? 'rgba(13,17,23,0.95)' : 'transparent',
      borderBottom:    scrolled ? '1px solid #30363d' : 'none',
      transition:      'all 0.3s ease',
      padding:         '0 24px',
    }}>
      <div style={{
        maxWidth:       '1200px',
        margin:         '0 auto',
        height:         '64px',
        display:        'flex',
        alignItems:     'center',
        justifyContent: 'space-between',
      }}>
        {/* Logo */}
        <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
          <span style={{ fontSize: 26 }}>🛒</span>
          <span style={{
            fontWeight: 800,
            fontSize:   '1.1rem',
            background: 'linear-gradient(90deg, #58a6ff, #d2a8ff)',
            WebkitBackgroundClip: 'text',
            WebkitTextFillColor:  'transparent',
          }}>
            Flipkart Analytics
          </span>
        </div>

        {/* Nav links */}
        <div style={{ display: 'flex', gap: 32, alignItems: 'center' }}>
          {[
            { label: 'Overview',  href: '#overview'  },
            { label: 'Features',  href: '#features'  },
            { label: 'Tech Stack',href: '#tech'      },
            { label: 'KPIs',      href: '#kpis'      },
            { label: 'Interview', href: '#interview' },
          ].map(({ label, href }) => (
            <a
              key={label}
              href={href}
              style={{
                color:      '#8b949e',
                fontWeight: 500,
                fontSize:   '0.9rem',
                transition: 'color 0.2s',
              }}
              onMouseEnter={e => (e.target.style.color = '#e6edf3')}
              onMouseLeave={e => (e.target.style.color = '#8b949e')}
            >
              {label}
            </a>
          ))}
          <a
            href="https://github.com"
            target="_blank"
            rel="noreferrer"
            style={{
              background:   'linear-gradient(90deg, #58a6ff, #d2a8ff)',
              color:        'white',
              padding:      '8px 20px',
              borderRadius: '8px',
              fontWeight:   600,
              fontSize:     '0.85rem',
              textDecoration: 'none',
            }}
          >
            GitHub ↗
          </a>
        </div>
      </div>
    </nav>
  )
}
