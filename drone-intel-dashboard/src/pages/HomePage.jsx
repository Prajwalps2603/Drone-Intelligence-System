import React from 'react';
import GlassCard from '../components/common/GlassCard';
import StatCard from '../components/common/StatCard';
import ActionButton from '../components/common/ActionButton';
import Icons from '../components/common/Icons';
import { useNavigate } from 'react-router-dom';
import Footer from '../components/Footer/Footer';
import './HomePage.css';

const HomePage = () => {
  const navigate = useNavigate();

  const features = [
    {
      icon: 'Chat',
      title: 'AI Chat Assistant',
      description: 'Get instant answers about DGCA regulations, drone types, and use cases',
      path: '/chat',
      color: 'from-blue-500 to-cyan-500'
    },
    {
      icon: 'Calculator',
      title: 'Smart Calculators',
      description: 'Flight time, ROI, and advanced drone calculation tools',
      path: '/calculators',
      color: 'from-purple-500 to-pink-500'
    },
    {
      icon: 'Shield',
      title: 'Regulations Hub',
      description: 'Complete DGCA Drone Rules 2021 and compliance guidelines',
      path: '/regulations',
      color: 'from-orange-500 to-red-500'
    },
    {
      icon: 'Database',
      title: 'Drone Database',
      description: 'Comprehensive database of drone models and specifications',
      path: '/database',
      color: 'from-green-500 to-teal-500'
    },
    {
      icon: 'BarChart',
      title: 'Analytics',
      description: 'Real-time insights and usage statistics dashboard',
      path: '/analytics',
      color: 'from-indigo-500 to-purple-500'
    },
    {
      icon: 'BookOpen',
      title: 'Learning Center',
      description: 'Educational resources and training materials',
      path: '/learning',
      color: 'from-yellow-500 to-orange-500'
    }
  ];

  return (
    <div className="home-page">
      <div className="container">
        
        <div className="hero-section fade-in">
          <div className="hero-content">
            <h1 className="hero-title">
              Welcome to <span className="text-gradient">Drone Intelligence</span>
            </h1>
            <p className="hero-subtitle">
              India's most comprehensive drone knowledge hub. Access AI-powered insights,
              regulatory information, advanced calculators, and a complete drone database.
            </p>
            <div className="hero-actions">
              <ActionButton size="large" onClick={() => navigate('/chat')}>
                <Icons.Rocket size={20} />
                Start AI Chat
              </ActionButton>
              <ActionButton size="large" variant="secondary" onClick={() => navigate('/regulations')}>
                <Icons.BookOpen size={20} />
                View Regulations
              </ActionButton>
            </div>
          </div>
        </div>

        
        <div className="stats-grid grid grid-3">
          <StatCard
            icon={<Icons.Bot size={24} color="var(--primary-blue)" />}
            value="10K+"
            label="AI Responses"
            trend={{ direction: 'up', value: '+12%' }}
          />
          <StatCard
            icon={<Icons.Drone size={24} color="var(--primary-purple)" />}
            value="250+"
            label="Drone Models"
            trend={{ direction: 'up', value: '+8%' }}
          />
          <StatCard
            icon={<Icons.Users size={24} color="var(--secondary-cyan)" />}
            value="5.2K"
            label="Active Users"
            trend={{ direction: 'up', value: '+24%' }}
          />
        </div>

        
        <div className="features-section">
          <h2 className="section-title">Explore Features</h2>
          <div className="features-grid grid grid-3">
            {features.map((feature, index) => {
              const IconComponent = Icons[feature.icon];
              return (
                <GlassCard 
                  key={index} 
                  className="feature-card scale-hover"
                  onClick={() => navigate(feature.path)}
                  style={{ cursor: 'pointer', animationDelay: `${index * 0.1}s` }}
                >
                  <div className="feature-icon">
                    <IconComponent size={32} />
                  </div>
                  <h3 className="feature-title">{feature.title}</h3>
                  <p className="feature-description">{feature.description}</p>
                  <div className="feature-arrow">→</div>
                </GlassCard>
              );
            })}
          </div>
        </div>

        
        <div className="quick-access-section">
          <GlassCard>
            <h3 className="quick-title">Quick Access Tools</h3>
            <div className="quick-tools grid grid-2">
              <div className="tool-item" onClick={() => navigate('/calculators')}>
                <span className="tool-icon">
                  <Icons.Zap size={28} color="var(--primary-blue)" />
                </span>
                <div>
                  <div className="tool-name">Flight Time Calculator</div>
                  <div className="tool-desc">Estimate flight duration</div>
                </div>
              </div>
              <div className="tool-item" onClick={() => navigate('/calculators')}>
                <span className="tool-icon">
                  <Icons.DollarSign size={28} color="var(--primary-purple)" />
                </span>
                <div>
                  <div className="tool-name">ROI Calculator</div>
                  <div className="tool-desc">Calculate profitability</div>
                </div>
              </div>
              <div className="tool-item" onClick={() => navigate('/database')}>
                <span className="tool-icon">
                  <Icons.Search size={28} color="var(--secondary-cyan)" />
                </span>
                <div>
                  <div className="tool-name">Drone Search</div>
                  <div className="tool-desc">Find perfect drone</div>
                </div>
              </div>
              <div className="tool-item" onClick={() => navigate('/regulations')}>
                <span className="tool-icon">
                  <Icons.CheckCircle size={28} color="var(--accent-green)" />
                </span>
                <div>
                  <div className="tool-name">Compliance Check</div>
                  <div className="tool-desc">Verify regulations</div>
                </div>
              </div>
            </div>
          </GlassCard>
        </div>
      </div>
      <Footer />
    </div>
  );
};

export default HomePage;
