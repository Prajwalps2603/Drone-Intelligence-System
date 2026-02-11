import React from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import Icons from '../common/Icons';
import './Footer.css';

const Footer = () => {
  const navigate = useNavigate();
  const location = useLocation();

  const quickLinks = [
    { label: 'Home', path: '/' },
    { label: 'AI Chat', path: '/chat' },
    { label: 'Calculators', path: '/calculators' },
    { label: 'Regulations', path: '/regulations' },
    { label: 'Database', path: '/database' },
    { label: 'Analytics', path: '/analytics' },
  ];

  const resources = [
    { label: 'DGCA Guidelines', href: 'https://digitalsky.dgca.gov.in/' },
    { label: 'India Drone Rules 2021', href: 'https://egazette.gov.in/' },
    { label: 'PLI Scheme for Drones', href: 'https://www.civilaviation.gov.in/' },
  ];

  return (
    <footer className="app-footer">
      <div className="footer-glow"></div>
      <div className="footer-container">
        
        <div className="footer-brand">
          <div className="footer-logo">
            <svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg" className="footer-drone-icon">
              <rect x="40" y="45" width="20" height="10" rx="2" fill="currentColor" />
              <circle cx="50" cy="58" r="4" fill="currentColor" opacity="0.8" />
              <line x1="40" y1="50" x2="20" y2="30" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
              <line x1="60" y1="50" x2="80" y2="30" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
              <line x1="40" y1="50" x2="20" y2="70" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
              <line x1="60" y1="50" x2="80" y2="70" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
              <g opacity="0.6">
                <circle cx="20" cy="30" r="8" fill="none" stroke="currentColor" strokeWidth="1.5" />
                <circle cx="80" cy="30" r="8" fill="none" stroke="currentColor" strokeWidth="1.5" />
                <circle cx="20" cy="70" r="8" fill="none" stroke="currentColor" strokeWidth="1.5" />
                <circle cx="80" cy="70" r="8" fill="none" stroke="currentColor" strokeWidth="1.5" />
              </g>
            </svg>
            <div>
              <h3 className="footer-title">Drone Intelligence</h3>
              <p className="footer-tagline">India Knowledge Hub</p>
            </div>
          </div>
          <p className="footer-description">
            Your comprehensive platform for drone regulations, analytics, ROI calculations, 
            and AI-powered insights for the Indian drone ecosystem.
          </p>
          <div className="footer-social">
            <a href="https://github.com" target="_blank" rel="noopener noreferrer" className="social-link" aria-label="GitHub">
              <Icons.Code size={18} />
            </a>
            <a href="mailto:contact@droneintelligence.in" className="social-link" aria-label="Email">
              <Icons.Mail size={18} />
            </a>
            <a href="https://linkedin.com" target="_blank" rel="noopener noreferrer" className="social-link" aria-label="LinkedIn">
              <Icons.Globe size={18} />
            </a>
          </div>
        </div>

        
        <div className="footer-column">
          <h4 className="footer-column-title">Quick Links</h4>
          <ul className="footer-links">
            {quickLinks.map((link) => (
              <li key={link.path}>
                <button
                  className={`footer-link ${location.pathname === link.path ? 'active' : ''}`}
                  onClick={() => navigate(link.path)}
                >
                  <Icons.ChevronRight size={14} />
                  <span>{link.label}</span>
                </button>
              </li>
            ))}
          </ul>
        </div>

        
        <div className="footer-column">
          <h4 className="footer-column-title">Resources</h4>
          <ul className="footer-links">
            {resources.map((link) => (
              <li key={link.label}>
                <a
                  href={link.href}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="footer-link"
                >
                  <Icons.ExternalLink size={14} />
                  <span>{link.label}</span>
                </a>
              </li>
            ))}
          </ul>
        </div>

        
        <div className="footer-column">
          <h4 className="footer-column-title">System</h4>
          <div className="footer-status">
            <div className="status-row">
              <span className="status-dot online"></span>
              <span>API Server</span>
            </div>
            <div className="status-row">
              <span className="status-dot online"></span>
              <span>Vector Database</span>
            </div>
            <div className="status-row">
              <span className="status-dot online"></span>
              <span>Gemini AI</span>
            </div>
          </div>
          <div className="footer-tech-stack">
            <span className="tech-badge">React</span>
            <span className="tech-badge">FastAPI</span>
            <span className="tech-badge">ChromaDB</span>
            <span className="tech-badge">Gemini</span>
          </div>
        </div>
      </div>

      
      <div className="footer-bottom">
        <div className="footer-bottom-content">
          <p className="footer-copyright">
            &copy; {new Date().getFullYear()} Drone Intelligence India. Built with 
            <span className="heart"> ❤️ </span> for the Indian Drone Ecosystem.
          </p>
          <div className="footer-bottom-links">
            <span>Privacy Policy</span>
            <span className="footer-divider">•</span>
            <span>Terms of Use</span>
            <span className="footer-divider">•</span>
            <span>v2.0</span>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
