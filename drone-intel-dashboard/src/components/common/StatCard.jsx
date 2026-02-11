import React, { useState, useEffect } from 'react';
import './StatCard.css';

const StatCard = ({ icon, label, value, sublabel, trend }) => {
  const [displayValue, setDisplayValue] = useState(0);

  useEffect(() => {
    const numericValue = typeof value === 'string' 
      ? parseFloat(value.replace(/[^0-9.]/g, ''))
      : value;
    
    const suffix = typeof value === 'string' 
      ? value.match(/[KMB+]/g)?.join('') || ''
      : '';
    
    let targetValue = numericValue;
    if (value.includes('K')) targetValue *= 1000;
    if (value.includes('M')) targetValue *= 1000000;
    if (value.includes('B')) targetValue *= 1000000000;
    
    const duration = 2000; // 2 seconds
    const steps = 60;
    const increment = targetValue / steps;
    const stepDuration = duration / steps;
    
    let currentStep = 0;
    const timer = setInterval(() => {
      currentStep++;
      const currentValue = increment * currentStep;
      
      if (currentStep >= steps) {
        clearInterval(timer);
        setDisplayValue(value); // Set final value with formatting
      } else {
        let formattedValue;
        if (value.includes('K')) {
          formattedValue = (currentValue / 1000).toFixed(1) + 'K' + (value.includes('+') ? '+' : '');
        } else if (value.includes('M')) {
          formattedValue = (currentValue / 1000000).toFixed(1) + 'M' + (value.includes('+') ? '+' : '');
        } else {
          formattedValue = Math.floor(currentValue) + (value.includes('+') ? '+' : '');
        }
        setDisplayValue(formattedValue);
      }
    }, stepDuration);
    
    return () => clearInterval(timer);
  }, [value]);

  return (
    <div className="stat-card glass-card scale-hover">
      <div className="stat-icon">{icon}</div>
      <div className="stat-content">
        <div className="stat-value">{displayValue}</div>
        <div className="stat-label">{label}</div>
        {sublabel && <div className="stat-sublabel">{sublabel}</div>}
        {trend && (
          <div className={`stat-trend ${trend.direction}`}>
            <span className="trend-icon">{trend.direction === 'up' ? '↑' : '↓'}</span>
            <span className="trend-value">{trend.value}</span>
          </div>
        )}
      </div>
    </div>
  );
};

export default StatCard;
