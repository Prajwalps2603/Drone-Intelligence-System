import React, { useEffect, useState } from 'react';
import Icons from './Icons';
import './LiveNotification.css';

const LiveNotification = ({ message, type = 'info', duration = 5000, onClose }) => {
  const [isVisible, setIsVisible] = useState(true);
  const [isLeaving, setIsLeaving] = useState(false);

  useEffect(() => {
    const timer = setTimeout(() => {
      handleClose();
    }, duration);

    return () => clearTimeout(timer);
  }, [duration]);

  const handleClose = () => {
    setIsLeaving(true);
    setTimeout(() => {
      setIsVisible(false);
      if (onClose) onClose();
    }, 300);
  };

  if (!isVisible) return null;

  const getIcon = () => {
    switch (type) {
      case 'mission_start':
        return <Icons.Zap size={20} />;
      case 'drone_status':
        return <Icons.Activity size={20} />;
      case 'system_alert':
        return <Icons.Bell size={20} />;
      case 'success':
        return <Icons.CheckCircle size={20} />;
      case 'warning':
        return <Icons.AlertCircle size={20} />;
      default:
        return <Icons.Info size={20} />;
    }
  };

  const getTypeClass = () => {
    switch (type) {
      case 'mission_start':
      case 'success':
        return 'success';
      case 'warning':
      case 'drone_status':
        return 'warning';
      case 'system_alert':
        return 'info';
      default:
        return 'info';
    }
  };

  return (
    <div className={`live-notification ${getTypeClass()} ${isLeaving ? 'leaving' : ''}`}>
      <div className="notification-icon">
        {getIcon()}
      </div>
      <div className="notification-content">
        <div className="notification-message">{message}</div>
        <div className="notification-badge">LIVE</div>
      </div>
      <button className="notification-close" onClick={handleClose}>
        <Icons.X size={16} />
      </button>
    </div>
  );
};

export default LiveNotification;
