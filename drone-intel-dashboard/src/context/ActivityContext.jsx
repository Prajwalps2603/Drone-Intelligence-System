import React, { createContext, useContext, useState, useEffect } from 'react';

const ActivityContext = createContext();

export const useActivity = () => {
  const context = useContext(ActivityContext);
  if (!context) {
    throw new Error('useActivity must be used within ActivityProvider');
  }
  return context;
};

export const ActivityProvider = ({ children }) => {
  const [activities, setActivities] = useState([]);

  useEffect(() => {
    const savedActivities = localStorage.getItem('userActivities');
    if (savedActivities) {
      setActivities(JSON.parse(savedActivities));
    }
  }, []);

  useEffect(() => {
    if (activities.length > 0) {
      localStorage.setItem('userActivities', JSON.stringify(activities));
    }
  }, [activities]);

  const addActivity = (action, icon = 'Activity') => {
    const newActivity = {
      id: Date.now(),
      action,
      icon,
      timestamp: new Date().toISOString(),
      timeAgo: 'Just now'
    };

    setActivities((prev) => {
      const updated = [newActivity, ...prev].slice(0, 20);
      return updated;
    });
  };

  const clearActivities = () => {
    setActivities([]);
    localStorage.removeItem('userActivities');
  };

  const getTimeAgo = (timestamp) => {
    const now = new Date();
    const activityTime = new Date(timestamp);
    const diffMs = now - activityTime;
    const diffMins = Math.floor(diffMs / 60000);
    const diffHours = Math.floor(diffMs / 3600000);
    const diffDays = Math.floor(diffMs / 86400000);

    if (diffMins < 1) return 'Just now';
    if (diffMins < 60) return `${diffMins} min${diffMins > 1 ? 's' : ''} ago`;
    if (diffHours < 24) return `${diffHours} hour${diffHours > 1 ? 's' : ''} ago`;
    return `${diffDays} day${diffDays > 1 ? 's' : ''} ago`;
  };

  const getActivitiesWithTimeAgo = () => {
    return activities.map((activity) => ({
      ...activity,
      timeAgo: getTimeAgo(activity.timestamp)
    }));
  };

  const value = {
    activities: getActivitiesWithTimeAgo(),
    addActivity,
    clearActivities,
    activityCount: activities.length
  };

  return (
    <ActivityContext.Provider value={value}>
      {children}
    </ActivityContext.Provider>
  );
};
