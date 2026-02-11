import React from 'react';
import './ActionButton.css';

const ActionButton = ({ children, variant = 'primary', size = 'medium', icon, onClick, ...props }) => {
  return (
    <button
      className={`action-button ${variant} ${size}`}
      onClick={onClick}
      {...props}
    >
      {icon && <span className="button-icon">{icon}</span>}
      <span className="button-text">{children}</span>
    </button>
  );
};

export default ActionButton;
