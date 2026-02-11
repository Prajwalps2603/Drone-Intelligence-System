
const { useState } = React;

const Icon = {
  Chat: () => (
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
      <path d="M21 15a4 4 0 0 1-4 4H7l-4 4V7a4 4 0 0 1 4-4h10a4 4 0 0 1 4 4v8z"></path>
    </svg>
  ),
  Battery: () => (
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
      <rect x="3" y="7" width="14" height="10" rx="2" ry="2"></rect>
      <line x1="22" y1="11" x2="22" y2="13"></line>
    </svg>
  ),
  Chart: () => (
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
      <line x1="18" y1="20" x2="18" y2="10"></line>
      <line x1="12" y1="20" x2="12" y2="4"></line>
      <line x1="6" y1="20" x2="6" y2="14"></line>
    </svg>
  ),
  Shield: () => (
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
      <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
    </svg>
  ),
  Drone: () => (
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
      <circle cx="12" cy="12" r="3"></circle>
      <line x1="2" y1="12" x2="9" y2="12"></line>
      <line x1="15" y1="12" x2="22" y2="12"></line>
      <line x1="12" y1="2" x2="12" y2="9"></line>
      <line x1="12" y1="15" x2="12" y2="22"></line>
    </svg>
  ),
  Activity: () => (
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
      <polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline>
    </svg>
  ),
};

const navItems = [
  { id: 'chat', label: 'AI Chat', icon: Icon.Chat },
  { id: 'flight', label: 'Flight Time', icon: Icon.Battery },
  { id: 'roi', label: 'ROI', icon: Icon.Chart },
  { id: 'compliance', label: 'Compliance', icon: Icon.Shield },
  { id: 'selector', label: 'Drone Selector', icon: Icon.Drone },
  { id: 'analytics', label: 'Analytics', icon: Icon.Activity },
];

function Section({ title, subtitle, children }) {
  return (
    <div className="glass-card section">
      <h2>{title}</h2>
      {subtitle && <div className="muted" style={{ marginBottom: 8 }}>{subtitle}</div>}
      {children}
    </div>
  );
}

function ChatAssistant() {
  const [input, setInput] = useState('');
  const [messages, setMessages] = useState([
    { from: 'ai', text: 'Welcome! Ask me about DGCA rules, drone types, or business use-cases.' },
  ]);
  const send = () => {
    const text = input.trim();
    if (!text) return;
    const next = [...messages, { from: 'user', text }];
    const reply = {
      from: 'ai',
      text: `Insight: For "${text}", check DGCA Drone Rules 2021. Compliance depends on category and zone.`
    };
    setMessages([...next, reply]);
    setInput('');
  };
  return (
    <Section title="AI Chat Assistant" subtitle="Query drone regulations, use cases, and opportunities">
      <div className="messages">
        {messages.map((m, idx) => (
          <div key={idx} className={`bubble ${m.from}`}>{m.text}</div>
        ))}
      </div>
      <div className="row" style={{ marginTop: 12 }}>
        <input className="input" placeholder="Type a message…" value={input} onChange={(e) => setInput(e.target.value)} />
        <button className="button" onClick={send}>Send</button>
      </div>
    </Section>
  );
}

function FlightTimeCalculator() {
  const [batteryCapacity, setBatteryCapacity] = useState(6000); // mAh or Wh
  const [droneWeight, setDroneWeight] = useState(2.5); // kg
  const [payload, setPayload] = useState(0.5); // kg
  const [weather, setWeather] = useState('calm');

  const weatherMultiplier = weather === 'calm' ? 1 : weather === 'windy' ? 0.85 : 0.7;
  const totalWeight = droneWeight + payload;
  const estimatedTime = ((batteryCapacity / (totalWeight * 0.15)) * weatherMultiplier).toFixed(1);
  const rangeKm = (estimatedTime * 45).toFixed(1);

  return (
    <Section title="Flight Time Calculator" subtitle="Estimate duration based on weight, battery, and weather">
      <div className="row">
        <div>
          <label className="muted">Battery Capacity</label>
          <input className="input" type="number" value={batteryCapacity} onChange={(e)=>setBatteryCapacity(+e.target.value)} />
        </div>
        <div>
          <label className="muted">Drone Weight (kg)</label>
          <input className="input" type="number" step="0.1" value={droneWeight} onChange={(e)=>setDroneWeight(+e.target.value)} />
        </div>
      </div>
      <div className="row" style={{ marginTop: 10 }}>
        <div>
          <label className="muted">Payload (kg)</label>
          <input className="input" type="number" step="0.1" value={payload} onChange={(e)=>setPayload(+e.target.value)} />
        </div>
        <div>
          <label className="muted">Weather</label>
          <select className="select" value={weather} onChange={(e)=>setWeather(e.target.value)}>
            <option value="calm">Calm</option>
            <option value="windy">Windy</option>
            <option value="rainy">Rainy</option>
          </select>
        </div>
      </div>
      <div style={{ marginTop: 12 }} className="stat">
        <span>Estimated Flight Time</span>
        <strong>{estimatedTime} min</strong>
      </div>
      <div className="stat" style={{ marginTop: 8 }}>
        <span>Estimated Range</span>
        <strong>{rangeKm} km</strong>
      </div>
      <div style={{ marginTop: 8 }} className="chip">Recommendation: Keep payload low for better endurance.</div>
    </Section>
  );
}

function ROICalculator() {
  const [revenue, setRevenue] = useState(120000); // ₹/month
  const [operationalCost, setOperationalCost] = useState(80000); // ₹/month
  const [initialInvestment, setInitialInvestment] = useState(600000); // ₹

  const monthlyProfit = revenue - operationalCost;
  const breakEvenMonths = monthlyProfit > 0 ? (initialInvestment / monthlyProfit).toFixed(1) : '∞';
  const yearlyROI = (((monthlyProfit * 12 - initialInvestment) / initialInvestment) * 100).toFixed(1);

  return (
    <Section title="ROI Calculator" subtitle="Estimate profitability and break-even timeline">
      <div className="row">
        <div>
          <label className="muted">Monthly Revenue (₹)</label>
          <input className="input" type="number" value={revenue} onChange={(e)=>setRevenue(+e.target.value)} />
        </div>
        <div>
          <label className="muted">Operational Cost (₹)</label>
          <input className="input" type="number" value={operationalCost} onChange={(e)=>setOperationalCost(+e.target.value)} />
        </div>
      </div>
      <div className="row" style={{ marginTop: 10 }}>
        <div>
          <label className="muted">Initial Investment (₹)</label>
          <input className="input" type="number" value={initialInvestment} onChange={(e)=>setInitialInvestment(+e.target.value)} />
        </div>
      </div>
      <div style={{ marginTop: 12 }} className="stat">
        <span>Monthly Profit</span>
        <strong>₹ {monthlyProfit.toLocaleString()}</strong>
      </div>
      <div className="stat" style={{ marginTop: 8 }}>
        <span>Break-even</span>
        <strong>{breakEvenMonths} months</strong>
      </div>
      <div className="stat" style={{ marginTop: 8 }}>
        <span>Yearly ROI</span>
        <strong>{isFinite(+yearlyROI) ? `${yearlyROI}%` : 'N/A'}</strong>
      </div>
    </Section>
  );
}

function ComplianceChecker() {
  const rules = [
    'DGCA Drone Rules 2021 apply to all categories',
    'Mandatory registration for most categories',
    'Respect No-Fly Zones and altitude limits',
    'Category-specific permissions for commercial use',
  ];
  return (
    <Section title="Compliance Checker" subtitle="Key DGCA guidelines and quick tips">
      <ul style={{ paddingLeft: 18, margin: 0 }}>
        {rules.map((r, i) => (
          <li key={i} className="muted" style={{ marginBottom: 6 }}>{r}</li>
        ))}
      </ul>
      <div className="chip" style={{ marginTop: 10 }}>
        Tip: Check latest advisories before missions.
      </div>
    </Section>
  );
}

function DroneSelector() {
  const models = [
    { name: 'AgriX A1', range: '12km', flight: '35 min', price: '₹1,20,000' },
    { name: 'LogiFly L5', range: '20km', flight: '40 min', price: '₹2,80,000' },
    { name: 'SurveyPro S3', range: '18km', flight: '45 min', price: '₹3,20,000' },
    { name: 'CamX C7', range: '15km', flight: '38 min', price: '₹2,10,000' },
    { name: 'Ranger R2', range: '25km', flight: '50 min', price: '₹4,60,000' },
    { name: 'LiteAir L2', range: '10km', flight: '30 min', price: '₹95,000' },
  ];
  return (
    <Section title="Drone Selector" subtitle="Compare models, specs, and prices">
      <div className="grid">
        {models.map((m) => (
          <div key={m.name} className="glass-card" style={{ padding: 12 }}>
            <div style={{ fontWeight: 600 }}>{m.name}</div>
            <div className="muted" style={{ marginTop: 6 }}>Range: {m.range}</div>
            <div className="muted">Flight: {m.flight}</div>
            <div className="chip" style={{ marginTop: 8 }}>Price: {m.price}</div>
          </div>
        ))}
      </div>
    </Section>
  );
}

function AnalyticsDashboard() {
  return (
    <Section title="Analytics Dashboard" subtitle="Usage metrics and engagement stats">
      <div className="grid">
        <div className="glass-card" style={{ padding: 12 }}>
          <div className="stat"><span>Total Sessions</span><strong>3,241</strong></div>
          <div className="stat" style={{ marginTop: 8 }}><span>Popular Query</span><strong>"DGCA Rules"</strong></div>
        </div>
        <div className="glass-card" style={{ padding: 12 }}>
          <div className="stat"><span>Avg. Chat Length</span><strong>7.4 msgs</strong></div>
          <div className="stat" style={{ marginTop: 8 }}><span>Calc. Usage</span><strong>1,128</strong></div>
        </div>
        <div className="glass-card" style={{ padding: 12 }}>
          <div className="stat"><span>Engagement</span><strong>62%</strong></div>
          <div className="stat" style={{ marginTop: 8 }}><span>Returning Users</span><strong>41%</strong></div>
        </div>
      </div>
    </Section>
  );
}

function DroneIntelligenceDashboard() {
  const [active, setActive] = useState('chat');
  const [open, setOpen] = useState(false);

  return (
    <div>
      
      <div className="navbar glass-nav">
        <div className="brand">
          <div className="brand-logo" />
          <div>
            <div className="brand-name">Drone Intelligence</div>
            <div className="muted" style={{ fontSize: 12 }}>India Knowledge Hub</div>
          </div>
        </div>
        <div className="nav-items">
          {navItems.map(({ id, label, icon: IconComp }) => (
            <button
              key={id}
              className={`nav-btn ${active === id ? 'active' : ''}`}
              onClick={() => setActive(id)}
              aria-label={label}
            >
              <IconComp /> {label}
            </button>
          ))}
        </div>
        <div className="profile">
          <div className="avatar" onClick={() => setOpen(v => !v)} title="Profile" />
          <div className={`dropdown glass-card ${open ? 'open' : ''}`}>
            <div style={{ display: 'flex', gap: 10, alignItems: 'center' }}>
              <div className="avatar" style={{ width: 32, height: 32 }} />
              <div>
                <h3 style={{ margin: 0, fontSize: 14 }}>Your Name</h3>
                <p className="muted" style={{ margin: 0, fontSize: 12 }}>your.email@example.com</p>
              </div>
            </div>
            <hr style={{ borderColor: 'rgba(255,255,255,0.08)', margin: '10px 0' }} />
            <div className="dropdown-item">Profile</div>
            <div className="dropdown-item">Settings</div>
            <div className="dropdown-item">Sign out</div>
          </div>
        </div>
      </div>

      
      <div className="main container">
        {active === 'chat' && (
          <div className="grid">
            <ChatAssistant />
          </div>
        )}
        {active === 'flight' && (
          <div className="grid">
            <FlightTimeCalculator />
          </div>
        )}
        {active === 'roi' && (
          <div className="grid">
            <ROICalculator />
          </div>
        )}
        {active === 'compliance' && (
          <div className="grid">
            <ComplianceChecker />
          </div>
        )}
        {active === 'selector' && (
          <div className="grid">
            <DroneSelector />
          </div>
        )}
        {active === 'analytics' && (
          <div className="grid">
            <AnalyticsDashboard />
          </div>
        )}
      </div>
    </div>
  );
}
