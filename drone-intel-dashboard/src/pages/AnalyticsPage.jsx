import React from 'react';
import GlassCard from '../components/common/GlassCard';
import StatCard from '../components/common/StatCard';
import Icons from '../components/common/Icons';
import { useActivity } from '../context/ActivityContext';
import './AnalyticsPage.css';

const AnalyticsPage = () => {
  const { activities, activityCount, clearActivities } = useActivity();
  return (
    <div className="analytics-page">
      <div className="container">
        <div className="page-header fade-in">
          <h1 className="page-title">Analytics Dashboard</h1>
          <p className="page-subtitle">Real-time insights and usage statistics</p>
        </div>

        
        <div className="grid grid-3">
          <StatCard
            icon={<Icons.Users size={24} color="var(--primary-blue)" />}
            value="5,247"
            label="Total Users"
            sublabel="Active this month"
            trend={{ direction: 'up', value: '+24%' }}
          />
          <StatCard
            icon={<Icons.Chat size={24} color="var(--primary-purple)" />}
            value="12.4K"
            label="AI Queries"
            sublabel="Last 30 days"
            trend={{ direction: 'up', value: '+18%' }}
          />
          <StatCard
            icon={<Icons.Calculator size={24} color="var(--secondary-cyan)" />}
            value="3,891"
            label="Calculations"
            sublabel="Total performed"
            trend={{ direction: 'up', value: '+12%' }}
          />
        </div>

        
        <div className="grid grid-2" style={{ marginTop: '40px' }}>
          <GlassCard className="chart-card">
            <h3 className="card-title">Popular Features</h3>
            <div className="feature-bars">
              {[
                { name: 'AI Chat', usage: 85 },
                { name: 'Flight Calculator', usage: 72 },
                { name: 'Drone Database', usage: 68 },
                { name: 'ROI Calculator', usage: 54 },
                { name: 'Regulations', usage: 47 }
              ].map((feature, index) => (
                <div key={index} className="feature-bar-item">
                  <div className="bar-label">{feature.name}</div>
                  <div className="bar-container">
                    <div className="bar-fill" style={{ width: `${feature.usage}%` }}>
                      <span className="bar-value">{feature.usage}%</span>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </GlassCard>

          <GlassCard className="chart-card">
            <h3 className="card-title">User Engagement</h3>
            <div className="engagement-stats">
              <div className="engagement-item">
                <div className="engagement-icon">
                  <Icons.Clock size={28} color="var(--primary-blue)" />
                </div>
                <div>
                  <div className="engagement-value">8.5 min</div>
                  <div className="engagement-label">Avg Session Duration</div>
                </div>
              </div>
              <div className="engagement-item">
                <div className="engagement-icon">
                  <Icons.Repeat size={28} color="var(--primary-purple)" />
                </div>
                <div>
                  <div className="engagement-value">4.2</div>
                  <div className="engagement-label">Pages per Session</div>
                </div>
              </div>
              <div className="engagement-item">
                <div className="engagement-icon">
                  <Icons.Smartphone size={28} color="var(--secondary-cyan)" />
                </div>
                <div>
                  <div className="engagement-value">62%</div>
                  <div className="engagement-label">Mobile Users</div>
                </div>
              </div>
              <div className="engagement-item">
                <div className="engagement-icon">
                  <Icons.Globe size={28} color="var(--accent-green)" />
                </div>
                <div>
                  <div className="engagement-value">127</div>
                  <div className="engagement-label">Countries</div>
                </div>
              </div>
            </div>
          </GlassCard>
        </div>

        
        <div style={{ marginTop: '40px' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
            <h2 className="section-title">Recent Activity ({activityCount})</h2>
            {activityCount > 0 && (
              <button 
                onClick={clearActivities}
                style={{
                  padding: '8px 16px',
                  background: 'rgba(255, 59, 59, 0.1)',
                  border: '1px solid rgba(255, 59, 59, 0.3)',
                  borderRadius: '8px',
                  color: '#ff3b3b',
                  cursor: 'pointer',
                  fontSize: '14px'
                }}
              >
                Clear All
              </button>
            )}
          </div>
          <GlassCard>
            {activityCount === 0 ? (
              <div style={{ 
                textAlign: 'center', 
                padding: '60px 20px',
                color: 'rgba(255, 255, 255, 0.5)'
              }}>
                <Icons.Activity size={48} style={{ marginBottom: '16px', opacity: 0.3 }} />
                <p style={{ fontSize: '18px', marginBottom: '8px' }}>No activities yet</p>
                <p style={{ fontSize: '14px' }}>
                  Start using calculators, searching the database, or asking AI questions to see your activity here!
                </p>
              </div>
            ) : (
              <div className="activity-list">
                {activities.map((activity) => {
                  const IconComponent = Icons[activity.icon] || Icons.Activity;
                  return (
                    <div key={activity.id} className="activity-item">
                      <div className="activity-icon">
                        <IconComponent size={20} />
                      </div>
                      <div className="activity-content">
                        <div className="activity-text">
                          {activity.action}
                        </div>
                        <div className="activity-time">{activity.timeAgo}</div>
                      </div>
                    </div>
                  );
                })}
              </div>
            )}
          </GlassCard>
        </div>
      </div>
    </div>
  );
};

export default AnalyticsPage;
