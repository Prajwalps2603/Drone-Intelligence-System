import React, { useEffect } from 'react';
import GlassCard from '../components/common/GlassCard';
import Icons from '../components/common/Icons';
import { useActivity } from '../context/ActivityContext';
import './RegulationsPage.css';

const RegulationsPage = () => {
  const { addActivity } = useActivity();

  useEffect(() => {
    addActivity('Viewed DGCA Regulations', 'Shield');
  }, []);
  const regulations = [
    {
      category: 'Nano',
      weight: '≤ 250g',
      rules: ['No registration required', 'No pilot license needed', 'Max altitude 50 feet', 'Visual line of sight only'],
      color: 'green'
    },
    {
      category: 'Micro',
      weight: '250g - 2kg',
      rules: ['Registration required', 'No pilot license for non-commercial', 'Max altitude 200 feet', 'Digital Sky Platform clearance'],
      color: 'blue'
    },
    {
      category: 'Small',
      weight: '2kg - 25kg',
      rules: ['Mandatory registration', 'Remote Pilot License required', 'Insurance mandatory', 'Flight plan approval needed'],
      color: 'yellow'
    },
    {
      category: 'Medium',
      weight: '25kg - 150kg',
      rules: ['Strict regulations', 'Commercial license required', 'Full insurance coverage', 'DGCA approval for operations'],
      color: 'orange'
    }
  ];

  const noFlyZones = [
    { zone: 'Red Zone', description: 'Completely restricted - No drone flights allowed', examples: 'Airports, military bases, government buildings' },
    { zone: 'Yellow Zone', description: 'Controlled airspace - Permission required', examples: 'Near airports (5-12 km radius), state capitals' },
    { zone: 'Green Zone', description: 'Unrestricted - Drone flights allowed', examples: 'Open areas away from airports and strategic locations' }
  ];

  return (
    <div className="regulations-page">
      <div className="container">
        <div className="page-header fade-in">
          <h1 className="page-title">DGCA Drone Regulations</h1>
          <p className="page-subtitle">Complete guide to Drone Rules 2021 and compliance requirements</p>
        </div>

        
        <div className="section">
          <h2 className="section-title">Drone Categories & Rules</h2>
          <div className="grid grid-2">
            {regulations.map((reg, index) => (
              <GlassCard key={index} className={`regulation-card cat-${reg.color}`}>
                <div className="reg-header">
                  <div className="reg-icon">
                    <Icons.Drone size={32} color="var(--primary-blue)" />
                  </div>
                  <div>
                    <h3 className="reg-category">{reg.category}</h3>
                    <div className="reg-weight">{reg.weight}</div>
                  </div>
                </div>
                <ul className="reg-rules">
                  {reg.rules.map((rule, idx) => (
                    <li key={idx}><span className="check-icon">✓</span>{rule}</li>
                  ))}
                </ul>
              </GlassCard>
            ))}
          </div>
        </div>

        
        <div className="section">
          <h2 className="section-title">No-Fly Zones</h2>
          <div className="grid grid-3">
            {noFlyZones.map((zone, index) => (
              <GlassCard key={index} className="zone-card">
                <div className="zone-header">
                  <div className={`zone-indicator ${zone.zone.toLowerCase().split(' ')[0]}`}></div>
                  <h3 className="zone-title">{zone.zone}</h3>
                </div>
                <p className="zone-description">{zone.description}</p>
                <div className="zone-examples">
                  <strong>Examples:</strong> {zone.examples}
                </div>
              </GlassCard>
            ))}
          </div>
        </div>

        
        <div className="section">
          <h2 className="section-title">Quick Reference</h2>
          <div className="grid grid-3">
            <GlassCard className="ref-card">
              <div className="ref-icon">
                <Icons.FileText size={32} color="var(--primary-blue)" />
              </div>
              <h3 className="ref-title">Registration</h3>
              <p>Register your drone on Digital Sky Platform within 7 days of purchase</p>
            </GlassCard>
            <GlassCard className="ref-card">
              <div className="ref-icon">
                <Icons.User size={32} color="var(--primary-purple)" />
              </div>
              <h3 className="ref-title">Pilot License</h3>
              <p>Required for Small, Medium, and Large category commercial operations</p>
            </GlassCard>
            <GlassCard className="ref-card">
              <div className="ref-icon">
                <Icons.Shield size={32} color="var(--secondary-cyan)" />
              </div>
              <h3 className="ref-title">Insurance</h3>
              <p>Mandatory third-party insurance for commercial drone operations</p>
            </GlassCard>
          </div>
        </div>
      </div>
    </div>
  );
};

export default RegulationsPage;
