import React from 'react';
import './LoadingSpinner.css';

const LoadingSpinner = ({ size = 'medium', text }) => {
  return (
    <div className={`loading-spinner ${size}`}>
      <div className="spinner-ring">
        <div></div>
        <div></div>
        <div></div>
        <div></div>
      </div>
      {text && <div className="spinner-text">{text}</div>}
    </div>
  );
};

export default LoadingSpinner;
