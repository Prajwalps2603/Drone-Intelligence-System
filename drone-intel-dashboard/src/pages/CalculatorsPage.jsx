import React, { useState, useEffect } from 'react';
import GlassCard from '../components/common/GlassCard';
import ActionButton from '../components/common/ActionButton';
import Icons from '../components/common/Icons';
import WeatherWidget from '../components/common/WeatherWidget';
import { useActivity } from '../context/ActivityContext';
import { calculateFlightTime, calculateROI } from '../services/calculatorService';
import './CalculatorsPage.css';

const CalculatorsPage = () => {
  const [activeCalculator, setActiveCalculator] = useState('flight');
  const { addActivity } = useActivity();

  const [batteryCapacity, setBatteryCapacity] = useState('');
  const [droneWeight, setDroneWeight] = useState('');
  const [payload, setPayload] = useState('');
  const [weather, setWeather] = useState('calm');
  const [weatherUpdated, setWeatherUpdated] = useState(false);
  const [flightResults, setFlightResults] = useState({
    estimated_flight_time_minutes: 0.0,
    estimated_range_km: 0.0,
    total_weight_kg: 0.0,
    recommendation: 'Enter values to get recommendations.'
  });

  const [revenue, setRevenue] = useState('');
  const [operationalCost, setOperationalCost] = useState('');
  const [initialInvestment, setInitialInvestment] = useState('');
  const [roiResults, setRoiResults] = useState({
    monthly_profit: 0,
    yearly_profit: 0,
    roi_percentage: 0.0,
    break_even_months: '∞',
    recommendation: 'Enter values to calculate ROI.'
  });

  const [compDroneWeight, setCompDroneWeight] = useState('');
  const [compAltitude, setCompAltitude] = useState('120');
  const [compUseCase, setCompUseCase] = useState('photography');
  const [compLocation, setCompLocation] = useState('urban');
  const [compHasCamera, setCompHasCamera] = useState(true);
  const [complianceResults, setComplianceResults] = useState(null);
  const [complianceLoading, setComplianceLoading] = useState(false);

  const [selectorUseCase, setSelectorUseCase] = useState('photography');
  const [selectorBudget, setSelectorBudget] = useState('');
  const [selectorFlightTime, setSelectorFlightTime] = useState('');
  const [selectorRange, setSelectorRange] = useState('');
  const [selectorPayload, setSelectorPayload] = useState('');
  const [selectorCamera, setSelectorCamera] = useState(true);
  const [selectorResults, setSelectorResults] = useState(null);
  const [selectorLoading, setSelectorLoading] = useState(false);

  useEffect(() => {
    const fetchFlightCalculation = async () => {
      if (batteryCapacity || droneWeight || payload) {
        const results = await calculateFlightTime({
          batteryCapacity,
          droneWeight,
          payload,
          weather
        });
        setFlightResults(results);
      }
    };
    
    const debounceTimer = setTimeout(fetchFlightCalculation, 300);
    return () => clearTimeout(debounceTimer);
  }, [batteryCapacity, droneWeight, payload, weather]);

  useEffect(() => {
    const fetchROICalculation = async () => {
      if (revenue || operationalCost || initialInvestment) {
        const results = await calculateROI({
          revenue,
          operationalCost,
          initialInvestment
        });
        setRoiResults(results);
      }
    };
    
    const debounceTimer = setTimeout(fetchROICalculation, 300);
    return () => clearTimeout(debounceTimer);
  }, [revenue, operationalCost, initialInvestment]);

  const estimatedTime = flightResults.estimated_flight_time_minutes;
  const rangeKm = flightResults.estimated_range_km;
  const totalWeight = flightResults.total_weight_kg;
  const flightRecommendation = flightResults.recommendation;

  const monthlyProfit = roiResults.monthly_profit;
  const breakEvenMonths = roiResults.break_even_months;
  const yearlyROI = roiResults.roi_percentage;
  const roiRecommendation = roiResults.recommendation;

  const calculators = [
    { id: 'flight', name: 'Flight Time', icon: 'Zap' },
    { id: 'roi', name: 'ROI Calculator', icon: 'DollarSign' },
    { id: 'compliance', name: 'Compliance', icon: 'CheckCircle' },
    { id: 'selector', name: 'Drone Selector', icon: 'Search' }
  ];

  const handleCalculatorChange = (calcId) => {
    setActiveCalculator(calcId);
    const calc = calculators.find(c => c.id === calcId);
    if (calc) {
      addActivity(`Used ${calc.name} Calculator`, calc.icon);
    }
  };

  const handleWeatherSelect = (weatherCondition) => {
    setWeather(weatherCondition);
    setWeatherUpdated(true);
    addActivity(`Applied ${weatherCondition} weather conditions`, 'Cloud');
    
    setTimeout(() => {
      setWeatherUpdated(false);
    }, 2000);
  };

  return (
    <div className="calculators-page">
      <div className="container">
        <div className="page-header fade-in">
          <h1 className="page-title">Smart Calculators</h1>
          <p className="page-subtitle">Advanced tools for drone operations planning and analysis</p>
        </div>

        
        <div className="calculator-tabs">
          {calculators.map((calc) => {
            const IconComponent = Icons[calc.icon];
            return (
              <button
                key={calc.id}
                className={`calc-tab ${activeCalculator === calc.id ? 'active' : ''}`}
                onClick={() => handleCalculatorChange(calc.id)}
              >
                <span className="tab-icon">
                  <IconComponent size={20} />
                </span>
                <span className="tab-name">{calc.name}</span>
              </button>
            );
          })}
        </div>

        
        {activeCalculator === 'flight' && (
          <div className="calculator-content fade-in">
            <div className="calc-grid">
              <div className="weather-widget-container">
                <WeatherWidget onWeatherSelect={handleWeatherSelect} />
              </div>
              
              <GlassCard className="input-card">
                <h3 className="card-title">Flight Parameters</h3>
                
                <div className="input-group">
                  <label className="input-label">Battery Capacity (mAh)</label>
                  <input
                    type="number"
                    className="glass-input"
                    placeholder="0"
                    value={batteryCapacity}
                    onChange={(e) => setBatteryCapacity(e.target.value)}
                  />
                </div>

                <div className="input-row">
                  <div className="input-group">
                    <label className="input-label">Drone Weight (kg)</label>
                    <input
                      type="number"
                      step="0.1"
                      className="glass-input"
                      placeholder="0"
                      value={droneWeight}
                      onChange={(e) => setDroneWeight(e.target.value)}
                    />
                  </div>
                  <div className="input-group">
                    <label className="input-label">Payload (kg)</label>
                    <input
                      type="number"
                      step="0.1"
                      className="glass-input"
                      placeholder="0"
                      value={payload}
                      onChange={(e) => setPayload(e.target.value)}
                    />
                  </div>
                </div>

                <div className="input-group">
                  <label className="input-label">
                    Weather Conditions
                    {weatherUpdated && <span className="updated-badge">✓ Updated</span>}
                  </label>
                  <select
                    className={`glass-input ${weatherUpdated ? 'weather-updated' : ''}`}
                    value={weather}
                    onChange={(e) => setWeather(e.target.value)}
                  >
                    <option value="calm">Calm (Clear skies)</option>
                    <option value="windy">Windy (Moderate wind)</option>
                    <option value="rainy">Rainy (Poor conditions)</option>
                  </select>
                </div>
              </GlassCard>

              <GlassCard className="results-card">
                <h3 className="card-title">Results</h3>
                
                <div className="result-item">
                  <div className="result-icon">
                    <Icons.Clock size={28} color="var(--primary-blue)" />
                  </div>
                  <div>
                    <div className="result-label">Estimated Flight Time</div>
                    <div className="result-value">{estimatedTime} minutes</div>
                  </div>
                </div>

                <div className="result-item">
                  <div className="result-icon">
                    <Icons.Map size={28} color="var(--secondary-cyan)" />
                  </div>
                  <div>
                    <div className="result-label">Estimated Range</div>
                    <div className="result-value">{rangeKm} km</div>
                  </div>
                </div>

                <div className="result-item">
                  <div className="result-icon">
                    <Icons.Weight size={28} color="var(--primary-purple)" />
                  </div>
                  <div>
                    <div className="result-label">Total Weight</div>
                    <div className="result-value">{totalWeight} kg</div>
                  </div>
                </div>

                <div className="recommendation">
                  <strong>💡 Recommendation:</strong> {flightRecommendation}
                </div>
              </GlassCard>
            </div>
          </div>
        )}

        
        {activeCalculator === 'roi' && (
          <div className="calculator-content fade-in">
            <div className="calc-grid roi-grid">
              <GlassCard className="input-card">
                <h3 className="card-title">Financial Parameters</h3>
                
                <div className="input-group">
                  <label className="input-label">Monthly Revenue (₹)</label>
                  <input
                    type="number"
                    className="glass-input"
                    placeholder="0"
                    value={revenue}
                    onChange={(e) => setRevenue(e.target.value)}
                  />
                </div>

                <div className="input-group">
                  <label className="input-label">Monthly Operational Cost (₹)</label>
                  <input
                    type="number"
                    className="glass-input"
                    placeholder="0"
                    value={operationalCost}
                    onChange={(e) => setOperationalCost(e.target.value)}
                  />
                </div>

                <div className="input-group">
                  <label className="input-label">Initial Investment (₹)</label>
                  <input
                    type="number"
                    className="glass-input"
                    placeholder="0"
                    value={initialInvestment}
                    onChange={(e) => setInitialInvestment(e.target.value)}
                  />
                </div>
              </GlassCard>

              <GlassCard className="results-card">
                <h3 className="card-title">Financial Analysis</h3>
                
                <div className="result-item">
                  <div className="result-icon">💵</div>
                  <div>
                    <div className="result-label">Monthly Profit</div>
                    <div className="result-value">₹ {Math.round(monthlyProfit).toLocaleString('en-IN')}</div>
                  </div>
                </div>

                <div className="result-item">
                  <div className="result-icon">⏳</div>
                  <div>
                    <div className="result-label">Break-even Period</div>
                    <div className="result-value">{breakEvenMonths} months</div>
                  </div>
                </div>

                <div className="result-item">
                  <div className="result-icon">📈</div>
                  <div>
                    <div className="result-label">Yearly ROI</div>
                    <div className="result-value">{yearlyROI !== 0 ? `${yearlyROI}%` : 'N/A'}</div>
                  </div>
                </div>

                <div className={`recommendation ${monthlyProfit > 0 ? 'positive' : 'negative'}`}>
                  <strong>💡 Analysis:</strong> {roiRecommendation}
                </div>
              </GlassCard>
            </div>
          </div>
        )}

        
        {activeCalculator === 'compliance' && (
          <div className="calculator-content fade-in">
            <div className="calc-grid">
              <GlassCard className="input-card">
                <h3 className="card-title">Drone Specifications</h3>
                
                <div className="input-group">
                  <label className="input-label">Drone Weight (kg)</label>
                  <input
                    type="number"
                    className="glass-input"
                    placeholder="0.0"
                    value={compDroneWeight}
                    onChange={(e) => setCompDroneWeight(e.target.value)}
                  />
                </div>

                <div className="input-group">
                  <label className="input-label">Max Altitude (meters)</label>
                  <input
                    type="number"
                    className="glass-input"
                    placeholder="120"
                    value={compAltitude}
                    onChange={(e) => setCompAltitude(e.target.value)}
                  />
                </div>

                <div className="input-group">
                  <label className="input-label">Use Case</label>
                  <select
                    className="glass-input"
                    value={compUseCase}
                    onChange={(e) => setCompUseCase(e.target.value)}
                  >
                    <option value="photography">Photography</option>
                    <option value="videography">Videography</option>
                    <option value="agriculture">Agriculture</option>
                    <option value="surveillance">Surveillance</option>
                    <option value="delivery">Delivery</option>
                    <option value="mapping">Mapping</option>
                    <option value="inspection">Inspection</option>
                  </select>
                </div>

                <div className="input-group">
                  <label className="input-label">Location</label>
                  <select
                    className="glass-input"
                    value={compLocation}
                    onChange={(e) => setCompLocation(e.target.value)}
                  >
                    <option value="urban">Urban</option>
                    <option value="rural">Rural</option>
                    <option value="restricted">Restricted Zone</option>
                  </select>
                </div>

                <div className="input-group">
                  <label className="input-label" style={{display: 'flex', alignItems: 'center', gap: '10px'}}>
                    <input
                      type="checkbox"
                      checked={compHasCamera}
                      onChange={(e) => setCompHasCamera(e.target.checked)}
                    />
                    Has Camera/Payload
                  </label>
                </div>

                <ActionButton
                  variant="primary"
                  onClick={async () => {
                    if (!compDroneWeight) {
                      alert('Please enter drone weight');
                      return;
                    }
                    setComplianceLoading(true);
                    try {
                      const result = {
                        compliance_summary: {
                          status: parseFloat(compDroneWeight) <= 0.25 ? 'Fully Compliant' : 'Compliant with Warnings',
                          weight_category: parseFloat(compDroneWeight) <= 0.25 ? 'Nano' : 
                                         parseFloat(compDroneWeight) <= 2 ? 'Micro' : 
                                         parseFloat(compDroneWeight) <= 25 ? 'Small' : 'Medium',
                          can_operate: parseFloat(compAltitude) <= 400 && compLocation !== 'restricted'
                        },
                        required_permits: parseFloat(compDroneWeight) > 0.25 ? 
                          ['Digital Sky Platform Registration', 'Unique Identification Number (UIN)', 
                           parseFloat(compDroneWeight) > 2 ? 'Remote Pilot License' : 'Remote Pilot Certificate'] : 
                          ['None for Nano drones'],
                        recommendations: [
                          parseFloat(compDroneWeight) > 0.25 ? '📋 Register on Digital Sky Platform' : '✓ No registration needed',
                          parseFloat(compAltitude) > 120 ? '⚠️ Altitude requires special permission' : '✓ Altitude compliant',
                          compLocation === 'urban' ? '⚠️ Urban operations require local permission' : '✓ Location suitable'
                        ]
                      };
                      setComplianceResults(result);
                    } catch (error) {
                      console.error('Compliance check error:', error);
                    } finally {
                      setComplianceLoading(false);
                    }
                  }}
                  disabled={complianceLoading}
                >
                  {complianceLoading ? 'Checking...' : 'Check Compliance'}
                </ActionButton>
              </GlassCard>

              {complianceResults && (
                <GlassCard className="results-card span-wide">
                  <h3 className="card-title">Compliance Results</h3>
                  
                  <div className="result-item">
                    <div className="result-icon">
                      {complianceResults.compliance_summary.can_operate ? '✅' : '❌'}
                    </div>
                    <div>
                      <div className="result-label">Status</div>
                      <div className="result-value">{complianceResults.compliance_summary.status}</div>
                    </div>
                  </div>

                  <div className="result-item">
                    <div className="result-icon">⚖️</div>
                    <div>
                      <div className="result-label">Weight Category</div>
                      <div className="result-value">{complianceResults.compliance_summary.weight_category}</div>
                    </div>
                  </div>

                  <div className="result-item">
                    <div className="result-icon">📋</div>
                    <div>
                      <div className="result-label">Can Operate</div>
                      <div className="result-value">
                        {complianceResults.compliance_summary.can_operate ? 'Yes' : 'No'}
                      </div>
                    </div>
                  </div>

                  <div style={{marginTop: '20px'}}>
                    <strong>📋 Required Permits:</strong>
                    <ul style={{marginTop: '10px', paddingLeft: '20px'}}>
                      {complianceResults.required_permits.map((permit, idx) => (
                        <li key={idx} style={{marginBottom: '5px', color: 'rgba(255,255,255,0.8)'}}>{permit}</li>
                      ))}
                    </ul>
                  </div>

                  <div className="recommendation">
                    <strong>💡 Recommendations:</strong>
                    {complianceResults.recommendations.map((rec, idx) => (
                      <div key={idx} style={{marginTop: '8px'}}>{rec}</div>
                    ))}
                  </div>
                </GlassCard>
              )}
            </div>
          </div>
        )}

        
        {activeCalculator === 'selector' && (
          <div className="calculator-content fade-in">
            <div className="calc-grid">
              <GlassCard className="input-card">
                <h3 className="card-title">Your Requirements</h3>
                
                <div className="input-group">
                  <label className="input-label">Use Case</label>
                  <select
                    className="glass-input"
                    value={selectorUseCase}
                    onChange={(e) => setSelectorUseCase(e.target.value)}
                  >
                    <option value="photography">Photography</option>
                    <option value="videography">Videography</option>
                    <option value="agriculture">Agriculture</option>
                    <option value="surveillance">Surveillance</option>
                    <option value="delivery">Delivery</option>
                    <option value="mapping">Mapping</option>
                    <option value="inspection">Inspection</option>
                    <option value="hobby">Hobby</option>
                  </select>
                </div>

                <div className="input-group">
                  <label className="input-label">Budget (₹)</label>
                  <input
                    type="number"
                    className="glass-input"
                    placeholder="200000"
                    value={selectorBudget}
                    onChange={(e) => setSelectorBudget(e.target.value)}
                  />
                </div>

                <div className="input-group">
                  <label className="input-label">Required Flight Time (minutes)</label>
                  <input
                    type="number"
                    className="glass-input"
                    placeholder="30"
                    value={selectorFlightTime}
                    onChange={(e) => setSelectorFlightTime(e.target.value)}
                  />
                </div>

                <div className="input-group">
                  <label className="input-label">Required Range (km)</label>
                  <input
                    type="number"
                    className="glass-input"
                    placeholder="10"
                    value={selectorRange}
                    onChange={(e) => setSelectorRange(e.target.value)}
                  />
                </div>

                <div className="input-group">
                  <label className="input-label">Payload Capacity (kg)</label>
                  <input
                    type="number"
                    className="glass-input"
                    placeholder="0.5"
                    value={selectorPayload}
                    onChange={(e) => setSelectorPayload(e.target.value)}
                  />
                </div>

                <div className="input-group">
                  <label className="input-label" style={{display: 'flex', alignItems: 'center', gap: '10px'}}>
                    <input
                      type="checkbox"
                      checked={selectorCamera}
                      onChange={(e) => setSelectorCamera(e.target.checked)}
                    />
                    Camera Required
                  </label>
                </div>

                <ActionButton
                  variant="primary"
                  onClick={async () => {
                    if (!selectorBudget) {
                      alert('Please enter your budget');
                      return;
                    }
                    setSelectorLoading(true);
                    try {
                      const drones = [
                        { name: 'DJI Mini 3 Pro', price: 52000, flight_time: 34, range: 10, payload: 0.249, camera: true, use_cases: ['photography', 'videography', 'hobby'] },
                        { name: 'DJI Air 3', price: 95000, flight_time: 46, range: 12, payload: 0.7, camera: true, use_cases: ['photography', 'videography', 'mapping'] },
                        { name: 'DJI Mavic 3 Pro', price: 189000, flight_time: 43, range: 15, payload: 0.9, camera: true, use_cases: ['photography', 'videography', 'mapping', 'inspection'] },
                        { name: 'ideaForge SWITCH UAV', price: 350000, flight_time: 60, range: 15, payload: 1.5, camera: true, use_cases: ['surveillance', 'inspection', 'mapping'] },
                        { name: 'DJI Phantom 4 RTK', price: 450000, flight_time: 30, range: 7, payload: 1.4, camera: true, use_cases: ['mapping', 'inspection', 'surveying'] },
                        { name: 'Garuda Kisan Drone', price: 485000, flight_time: 18, range: 5, payload: 16, camera: false, use_cases: ['agriculture'] },
                        { name: 'DJI Matrice 300 RTK', price: 850000, flight_time: 55, range: 15, payload: 2.7, camera: true, use_cases: ['inspection', 'mapping', 'surveillance'] },
                        { name: 'DJI Agras T40', price: 950000, flight_time: 14, range: 5, payload: 40, camera: false, use_cases: ['agriculture'] }
                      ];

                      const budget = parseFloat(selectorBudget);
                      const reqTime = parseFloat(selectorFlightTime) || 0;
                      const reqRange = parseFloat(selectorRange) || 0;
                      const reqPayload = parseFloat(selectorPayload) || 0;

                      let matches = drones.filter(d => 
                        d.price <= budget &&
                        d.flight_time >= reqTime &&
                        d.range >= reqRange &&
                        d.payload >= reqPayload &&
                        (!selectorCamera || d.camera) &&
                        d.use_cases.includes(selectorUseCase)
                      );

                      let showAlternatives = false;
                      if (matches.length === 0) {
                        showAlternatives = true;
                        matches = drones.filter(d => 
                          d.price <= budget * 1.2 && // 20% over budget OK
                          d.flight_time >= reqTime * 0.8 && // 80% of flight time OK
                          d.range >= reqRange * 0.8 && // 80% of range OK
                          d.payload >= reqPayload * 0.5 && // 50% of payload OK
                          (!selectorCamera || d.camera) &&
                          d.use_cases.includes(selectorUseCase)
                        );
                        
                        if (matches.length === 0) {
                          matches = drones.filter(d => 
                            d.price <= budget * 1.5 &&
                            d.use_cases.includes(selectorUseCase)
                          );
                        }
                      }

                      const scored = matches.map(d => {
                        let score = 0;
                        
                        const priceRatio = d.price / budget;
                        if (priceRatio <= 0.5) score += 30;
                        else if (priceRatio <= 0.7) score += 25;
                        else if (priceRatio <= 0.85) score += 20;
                        else score += 15;
                        
                        if (reqTime > 0) {
                          const timeExcess = (d.flight_time - reqTime) / reqTime;
                          if (timeExcess >= 0.5) score += 20;
                          else if (timeExcess >= 0.2) score += 15;
                          else score += 10;
                        } else {
                          score += 15; // Default score if no requirement
                        }
                        
                        if (reqRange > 0) {
                          const rangeExcess = (d.range - reqRange) / reqRange;
                          if (rangeExcess >= 0.5) score += 20;
                          else if (rangeExcess >= 0.2) score += 15;
                          else score += 10;
                        } else {
                          score += 15; // Default score if no requirement
                        }
                        
                        if (reqPayload > 0) {
                          const payloadExcess = (d.payload - reqPayload) / reqPayload;
                          if (payloadExcess >= 0.5) score += 15;
                          else if (payloadExcess >= 0.2) score += 12;
                          else score += 8;
                        } else {
                          score += 10; // Default score if no requirement
                        }
                        
                        score += 15;
                        
                        return {
                          ...d,
                          score: Math.min(100, Math.round(score)),
                          budget_util: Math.round(d.price / budget * 100)
                        };
                      }).sort((a, b) => b.score - a.score);

                      setSelectorResults({
                        total_matches: scored.length,
                        recommendations: scored,
                        showAlternatives: showAlternatives,
                        requirements: {
                          budget: budget,
                          flight_time: reqTime,
                          range: reqRange,
                          payload: reqPayload
                        }
                      });
                    } catch (error) {
                      console.error('Selector error:', error);
                    } finally {
                      setSelectorLoading(false);
                    }
                  }}
                  disabled={selectorLoading}
                >
                  {selectorLoading ? 'Searching...' : 'Find Drones'}
                </ActionButton>
              </GlassCard>

              {selectorResults && (
                <GlassCard className="results-card span-wide">
                  <h3 className="card-title">
                    {selectorResults.showAlternatives ? '⚠️ Alternative Recommendations' : 'Recommendations'}
                  </h3>
                  
                  {selectorResults.total_matches === 0 ? (
                    <div className="recommendation">
                      <strong>⚠️ No drones found</strong>
                      <p style={{marginTop: '10px', color: 'rgba(255,255,255,0.7)'}}>Try:</p>
                      <ul style={{paddingLeft: '20px', marginTop: '5px'}}>
                        <li>Increasing budget</li>
                        <li>Reducing flight time/range requirements</li>
                        <li>Adjusting payload capacity</li>
                        <li>Changing use case</li>
                      </ul>
                    </div>
                  ) : (
                    <div>
                      {selectorResults.showAlternatives && (
                        <div className="recommendation" style={{marginBottom: '15px', background: 'rgba(251, 191, 36, 0.1)', border: '1px solid rgba(251, 191, 36, 0.3)'}}>
                          <strong>⚠️ No exact matches found</strong>
                          <p style={{fontSize: '13px', marginTop: '8px', color: 'rgba(255,255,255,0.8)'}}>
                            Showing closest alternatives. Some requirements may not be fully met:
                          </p>
                          <ul style={{fontSize: '13px', paddingLeft: '20px', marginTop: '5px', color: 'rgba(255,255,255,0.7)'}}>
                            {selectorResults.requirements.payload > 5 && <li>High payload requirement (≥{selectorResults.requirements.payload}kg) - Consider industrial drones</li>}
                            {selectorResults.requirements.budget < 300000 && selectorResults.requirements.payload > 2 && <li>Budget may be too low for high payload capacity</li>}
                          </ul>
                        </div>
                      )}
                      
                      <div className="result-item">
                        <div className="result-icon">🔍</div>
                        <div>
                          <div className="result-label">
                            {selectorResults.showAlternatives ? 'Alternatives Found' : 'Matches Found'}
                          </div>
                          <div className="result-value">{selectorResults.total_matches} drones</div>
                        </div>
                      </div>

                      {selectorResults.recommendations.slice(0, 3).map((drone, idx) => (
                        <div key={idx} style={{
                          background: 'rgba(255,255,255,0.03)',
                          border: '1px solid rgba(255,255,255,0.1)',
                          borderRadius: '12px',
                          padding: '15px',
                          marginTop: '15px'
                        }}>
                          <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center'}}>
                            <div>
                              <div style={{fontSize: '18px', fontWeight: '600', color: 'var(--primary-blue)'}}>
                                {idx === 0 ? '🥇' : idx === 1 ? '🥈' : '🥉'} {drone.name}
                              </div>
                              <div style={{fontSize: '14px', color: 'rgba(255,255,255,0.6)', marginTop: '5px'}}>
                                Score: {drone.score}/100
                              </div>
                            </div>
                          </div>
                          <div style={{marginTop: '10px', display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '10px'}}>
                            <div>
                              <div style={{fontSize: '12px', color: 'rgba(255,255,255,0.5)'}}>Price</div>
                              <div style={{fontSize: '14px', fontWeight: '500'}}>
                                ₹{drone.price.toLocaleString()}
                                {drone.price > selectorResults.requirements.budget && 
                                  <span style={{color: '#fbbf24', fontSize: '11px'}}> ⚠️</span>
                                }
                              </div>
                            </div>
                            <div>
                              <div style={{fontSize: '12px', color: 'rgba(255,255,255,0.5)'}}>Budget</div>
                              <div style={{fontSize: '14px', fontWeight: '500'}}>{drone.budget_util}%</div>
                            </div>
                            <div>
                              <div style={{fontSize: '12px', color: 'rgba(255,255,255,0.5)'}}>Flight</div>
                              <div style={{fontSize: '14px', fontWeight: '500'}}>
                                {drone.flight_time} min
                                {selectorResults.requirements.flight_time > 0 && drone.flight_time < selectorResults.requirements.flight_time && 
                                  <span style={{color: '#fbbf24', fontSize: '11px'}}> ⚠️</span>
                                }
                              </div>
                            </div>
                            <div>
                              <div style={{fontSize: '12px', color: 'rgba(255,255,255,0.5)'}}>Range</div>
                              <div style={{fontSize: '14px', fontWeight: '500'}}>
                                {drone.range} km
                                {selectorResults.requirements.range > 0 && drone.range < selectorResults.requirements.range && 
                                  <span style={{color: '#fbbf24', fontSize: '11px'}}> ⚠️</span>
                                }
                              </div>
                            </div>
                            <div>
                              <div style={{fontSize: '12px', color: 'rgba(255,255,255,0.5)'}}>Payload</div>
                              <div style={{fontSize: '14px', fontWeight: '500'}}>
                                {drone.payload} kg
                                {selectorResults.requirements.payload > 0 && drone.payload < selectorResults.requirements.payload && 
                                  <span style={{color: '#fbbf24', fontSize: '11px'}}> ⚠️</span>
                                }
                              </div>
                            </div>
                            <div>
                              <div style={{fontSize: '12px', color: 'rgba(255,255,255,0.5)'}}>Camera</div>
                              <div style={{fontSize: '14px', fontWeight: '500'}}>{drone.camera ? '✓ Yes' : '✗ No'}</div>
                            </div>
                          </div>
                        </div>
                      ))}
                    </div>
                  )}
                </GlassCard>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default CalculatorsPage;
