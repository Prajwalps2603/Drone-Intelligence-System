import React, { useState, useRef, useEffect } from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import Icons from '../common/Icons';
import { useTheme } from '../../context/ThemeContext';
import { fetchProfile, fetchDashboardStats } from '../../services/profileService';
import useWebSocket from '../../hooks/useWebSocket';
import './Navbar.css';

const Navbar = () => {
  const [profileOpen, setProfileOpen] = useState(false);
  const [notificationsOpen, setNotificationsOpen] = useState(false);
  const [notifications, setNotifications] = useState(() => {
    const saved = localStorage.getItem('drone-notifications');
    return saved ? JSON.parse(saved) : [
      { id: 1, message: 'Welcome to Drone Intelligence System!', time: new Date().toISOString(), read: false },
      { id: 2, message: 'New regulations updated for India', time: new Date().toISOString(), read: false },
      { id: 3, message: 'Flight time calculator has been updated', time: new Date().toISOString(), read: false }
    ];
  });
  const [profile, setProfile] = useState(null);
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [liveUpdate, setLiveUpdate] = useState(false);
  const navigate = useNavigate();
  const location = useLocation();
  const { isDark, toggleTheme } = useTheme();
  const profileRef = useRef(null);
  const notificationsRef = useRef(null);

  const { data: wsData, isConnected } = useWebSocket('ws://localhost:8000/ws/kpi');

  const navItems = [
    { id: 'home', label: 'Home', path: '/', icon: 'Home' },
    { id: 'chat', label: 'AI Chat', path: '/chat', icon: 'Chat' },
    { id: 'calculators', label: 'Calculators', path: '/calculators', icon: 'Calculator' },
    { id: 'regulations', label: 'Regulations', path: '/regulations', icon: 'Shield' },
    { id: 'database', label: 'Database', path: '/database', icon: 'Database' },
    { id: 'analytics', label: 'Analytics', path: '/analytics', icon: 'BarChart' }
  ];

  const isActive = (path) => location.pathname === path;

  const handleNavClick = (path) => {
    navigate(path);
  };

  useEffect(() => {
    const loadData = async () => {
      try {
        const [profileData, statsData] = await Promise.all([
          fetchProfile(),
          fetchDashboardStats()
        ]);
        setProfile(profileData);
        setStats(statsData);
      } catch (error) {
        console.error('Critical error loading data:', error);
        setProfile({
          name: "Prajwal M P",
          email: "prajwal@example.com",
          initials: "PM",
          role: "Pro Member",
          badge: "Pro Member"
        });
        setStats({
          queries: 127,
          calculations: 43,
          reports: 18
        });
      } finally {
        setLoading(false);
      }
    };
    
    loadData();
  }, []);

  useEffect(() => {
    if (wsData && wsData.type === 'kpi_update' && wsData.data) {
      setStats({
        queries: wsData.data.queries,
        calculations: wsData.data.calculations,
        reports: wsData.data.reports,
        missions: wsData.data.missions,
        drones: wsData.data.drones,
        compliance: wsData.data.compliance,
        active_drones: wsData.data.active_drones,
        missions_today: wsData.data.missions_today
      });

      setLiveUpdate(true);
      setTimeout(() => setLiveUpdate(false), 1000);

      if (wsData.data.alerts && wsData.data.alerts.length > 0) {
        const newAlerts = wsData.data.alerts;
        setNotifications(prev => {
          const existingMessages = new Set(prev.slice(-20).map(n => n.message));
          const freshAlerts = newAlerts
            .filter(alert => !existingMessages.has(alert.message))
            .map(alert => ({
              id: Date.now() + Math.random(),
              message: alert.message,
              time: alert.timestamp || new Date().toISOString(),
              read: false
            }));
          if (freshAlerts.length === 0) return prev;
          return [...prev, ...freshAlerts];
        });
      }
    }
  }, [wsData]);

  useEffect(() => {
    localStorage.setItem('drone-notifications', JSON.stringify(notifications));
  }, [notifications]);

  const handleClearNotifications = () => {
    if (window.confirm('Clear all notifications?')) {
      setNotifications([]);
      localStorage.removeItem('drone-notifications');
    }
  };

  const handleNotificationClick = (id) => {
    setNotifications(notifications.map(notif => 
      notif.id === id ? { ...notif, read: true } : notif
    ));
  };

  const unreadCount = notifications.filter(n => !n.read).length;

  useEffect(() => {
    const handleClickOutside = (event) => {
      if (profileRef.current && !profileRef.current.contains(event.target)) {
        setProfileOpen(false);
      }
      if (notificationsRef.current && !notificationsRef.current.contains(event.target)) {
        setNotificationsOpen(false);
      }
    };

    if (profileOpen || notificationsOpen) {
      document.addEventListener('mousedown', handleClickOutside);
    }

    return () => {
      document.removeEventListener('mousedown', handleClickOutside);
    };
  }, [profileOpen, notificationsOpen]);

  return (
    <nav className="navbar glass-nav">
      <div className="container navbar-content">
        
        <div className="navbar-brand">
          <div className="brand-logo">
            <svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
              
              <rect x="40" y="45" width="20" height="10" rx="2" fill="currentColor" />
              
              
              <circle cx="50" cy="58" r="4" fill="currentColor" opacity="0.8" />
              
              
              <line x1="40" y1="50" x2="20" y2="30" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
              <line x1="60" y1="50" x2="80" y2="30" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
              <line x1="40" y1="50" x2="20" y2="70" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
              <line x1="60" y1="50" x2="80" y2="70" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
              
              
              <g opacity="0.6">
                <circle cx="20" cy="30" r="8" fill="none" stroke="currentColor" strokeWidth="1.5" />
                <line x1="16" y1="30" x2="24" y2="30" stroke="currentColor" strokeWidth="1.5" />
                <line x1="20" y1="26" x2="20" y2="34" stroke="currentColor" strokeWidth="1.5" />
              </g>
              
              <g opacity="0.6">
                <circle cx="80" cy="30" r="8" fill="none" stroke="currentColor" strokeWidth="1.5" />
                <line x1="76" y1="30" x2="84" y2="30" stroke="currentColor" strokeWidth="1.5" />
                <line x1="80" y1="26" x2="80" y2="34" stroke="currentColor" strokeWidth="1.5" />
              </g>
              
              <g opacity="0.6">
                <circle cx="20" cy="70" r="8" fill="none" stroke="currentColor" strokeWidth="1.5" />
                <line x1="16" y1="70" x2="24" y2="70" stroke="currentColor" strokeWidth="1.5" />
                <line x1="20" y1="66" x2="20" y2="74" stroke="currentColor" strokeWidth="1.5" />
              </g>
              
              <g opacity="0.6">
                <circle cx="80" cy="70" r="8" fill="none" stroke="currentColor" strokeWidth="1.5" />
                <line x1="76" y1="70" x2="84" y2="70" stroke="currentColor" strokeWidth="1.5" />
                <line x1="80" y1="66" x2="80" y2="74" stroke="currentColor" strokeWidth="1.5" />
              </g>
            </svg>
          </div>
          <div>
            <div className="brand-title">Drone Intelligence</div>
            <div className="brand-subtitle">India Knowledge Hub</div>
          </div>
        </div>

        
        <div className="nav-items">
          {navItems.map((item) => {
            const IconComponent = Icons[item.icon];
            return (
              <button
                key={item.id}
                className={`nav-item ${isActive(item.path) ? 'active flash-animation' : ''}`}
                onClick={() => handleNavClick(item.path)}
                aria-label={item.label}
              >
                <span className="nav-icon">
                  <IconComponent size={18} />
                </span>
                <span className="nav-label">{item.label}</span>
              </button>
            );
          })}
        </div>

        
        <div className="notifications-section" ref={notificationsRef}>
          <div
            className="notification-bell"
            onClick={() => setNotificationsOpen(!notificationsOpen)}
            role="button"
            aria-label="Notifications"
          >
            <Icons.Bell size={20} />
            {unreadCount > 0 && (
              <span className="notification-badge">{unreadCount}</span>
            )}
          </div>

          {notificationsOpen && (
            <div className="notifications-dropdown glass-dropdown slide-down">
              <div className="dropdown-header">
                <h3 className="notifications-title">
                  <Icons.Bell size={18} />
                  <span>Notifications</span>
                  {unreadCount > 0 && (
                    <span className="unread-badge">{unreadCount} new</span>
                  )}
                </h3>
                {notifications.length > 0 && (
                  <button 
                    className="clear-btn"
                    onClick={handleClearNotifications}
                    title="Clear all notifications"
                  >
                    Clear All
                  </button>
                )}
              </div>

              <div className="dropdown-divider"></div>

              <div className="notifications-list">
                {notifications.length === 0 ? (
                  <div className="empty-notifications">
                    <Icons.Bell size={40} />
                    <p>No notifications</p>
                    <span>You're all caught up!</span>
                  </div>
                ) : (
                  notifications.map((notification) => (
                    <div
                      key={notification.id}
                      className={`notification-item ${!notification.read ? 'unread' : ''}`}
                      onClick={() => handleNotificationClick(notification.id)}
                    >
                      <div className="notification-dot"></div>
                      <div className="notification-content">
                        <p className="notification-message">{notification.message}</p>
                        <span className="notification-time">
                          {new Date(notification.time).toLocaleString()}
                        </span>
                      </div>
                    </div>
                  ))
                )}
              </div>
            </div>
          )}
        </div>

        
        <div className="profile-section" ref={profileRef}>
          <div
            className="profile-avatar"
            onClick={() => setProfileOpen(!profileOpen)}
            role="button"
            aria-label="Profile menu"
          >
            <div className="avatar-circle">
              <span className="avatar-initials">
                {profile ? profile.initials : 'PG'}
              </span>
            </div>
          </div>

          {profileOpen && profile && (
            <div className="profile-dropdown glass-dropdown slide-down">
              <div className="dropdown-header">
                <div className="avatar-circle-lg">
                  <span className="avatar-initials">{profile.initials}</span>
                </div>
                <div className="profile-info">
                  <h3 className="profile-name">{profile.name}</h3>
                  <p className="profile-email">{profile.email}</p>
                  <span className="profile-badge">{profile.badge}</span>
                </div>
              </div>

              <div className="dropdown-divider"></div>

              <div className="dropdown-section">
                <h4 className="section-title">Account</h4>
                <button className="dropdown-item">
                  <span className="item-icon">
                    <Icons.User size={16} />
                  </span>
                  <span>Profile Settings</span>
                </button>
                <button className="dropdown-item">
                  <span className="item-icon">
                    <Icons.Settings size={16} />
                  </span>
                  <span>Preferences</span>
                </button>
              </div>

              <div className="dropdown-divider"></div>

              <div className="dropdown-section">
                <div className="section-header">
                  <h4 className="section-title">Activity</h4>
                  {isConnected ? (
                    <div className={`live-indicator connected ${liveUpdate ? 'pulse' : ''}`}>
                      <span className="live-dot"></span>
                      <span className="live-text">LIVE</span>
                    </div>
                  ) : (
                    <div className="live-indicator disconnected" title="Live updates unavailable - Stats shown are cached">
                      <span className="live-dot"></span>
                      <span className="live-text">Cached</span>
                    </div>
                  )}
                </div>
                <div className="activity-stats">
                  <div className={`stat-item ${liveUpdate ? 'update-flash' : ''}`}>
                    <span className="stat-value">{stats ? stats.queries : '127'}</span>
                    <span className="stat-label">Queries</span>
                  </div>
                  <div className={`stat-item ${liveUpdate ? 'update-flash' : ''}`}>
                    <span className="stat-value">{stats ? stats.calculations : '43'}</span>
                    <span className="stat-label">Calculations</span>
                  </div>
                  <div className={`stat-item ${liveUpdate ? 'update-flash' : ''}`}>
                    <span className="stat-value">{stats ? stats.reports : '18'}</span>
                    <span className="stat-label">Reports</span>
                  </div>
                </div>
                
                {stats && stats.active_drones !== undefined && (
                  <div className="live-stats-extra">
                    <div className="extra-stat">
                      <Icons.Zap size={14} />
                      <span>{stats.active_drones} Active Drones</span>
                    </div>
                    <div className="extra-stat">
                      <Icons.TrendingUp size={14} />
                      <span>{stats.missions_today || 0} Missions Today</span>
                    </div>
                  </div>
                )}
              </div>

              <div className="dropdown-divider"></div>

              <button className="dropdown-item theme-toggle" onClick={toggleTheme}>
                <span className="item-icon">
                  {isDark ? <Icons.Sun size={16} /> : <Icons.Moon size={16} />}
                </span>
                <span>{isDark ? 'Light Mode' : 'Dark Mode'}</span>
              </button>

              <div className="dropdown-divider"></div>

              <button className="dropdown-item logout">
                <span className="item-icon">
                  <Icons.LogOut size={16} />
                </span>
                <span>Sign Out</span>
              </button>
            </div>
          )}
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
