import React, { useState } from 'react';
import GlassCard from '../components/common/GlassCard';
import Icons from '../components/common/Icons';
import { useActivity } from '../context/ActivityContext';
import './DatabasePage.css';

const DatabasePage = () => {
  const [searchTerm, setSearchTerm] = useState('');
  const [filter, setFilter] = useState('all');
  const { addActivity } = useActivity();

  const drones = [
    { name: 'DJI Mavic 3', category: 'Consumer', range: '30km', flight: '46 min', price: '₹1,65,000', weight: '895g', use: 'Photography' },
    { name: 'Agri Master X1', category: 'Agriculture', range: '15km', flight: '35 min', price: '₹2,80,000', weight: '15kg', use: 'Spraying' },
    { name: 'Survey Pro S3', category: 'Commercial', range: '25km', flight: '50 min', price: '₹4,20,000', weight: '8kg', use: 'Mapping' },
    { name: 'DJI Mini 3 Pro', category: 'Consumer', range: '18km', flight: '34 min', price: '₹62,000', weight: '249g', use: 'Hobby' },
    { name: 'Logi Fly L5', category: 'Logistics', range: '40km', flight: '60 min', price: '₹6,50,000', weight: '25kg', use: 'Delivery' },
    { name: 'Inspect Drone I2', category: 'Commercial', range: '12km', flight: '40 min', price: '₹3,80,000', weight: '5kg', use: 'Inspection' },
    { name: 'Cargo X Heavy', category: 'Logistics', range: '35km', flight: '55 min', price: '₹8,20,000', weight: '35kg', use: 'Heavy Cargo' },
    { name: 'Scan Pro 4K', category: 'Commercial', range: '20km', flight: '45 min', price: '₹5,10,000', weight: '7kg', use: '3D Scanning' }
  ];

  const filteredDrones = drones.filter(drone => 
    (filter === 'all' || drone.category === filter) &&
    drone.name.toLowerCase().includes(searchTerm.toLowerCase())
  );

  const categories = ['all', 'Consumer', 'Agriculture', 'Commercial', 'Logistics'];

  const handleSearch = (value) => {
    setSearchTerm(value);
    if (value.trim()) {
      addActivity(`Searched database: "${value}"`, 'Search');
    }
  };

  const handleFilter = (category) => {
    setFilter(category);
    if (category !== 'all') {
      addActivity(`Filtered by ${category} category`, 'Filter');
    }
  };

  return (
    <div className="database-page">
      <div className="container">
        <div className="page-header fade-in">
          <h1 className="page-title">Drone Database</h1>
          <p className="page-subtitle">Comprehensive catalog of drone models and specifications</p>
        </div>

        
        <GlassCard className="search-section">
          <div className="search-controls">
            <div className="search-box">
              <span className="search-icon">
                <Icons.Search size={20} />
              </span>
              <input
                type="text"
                className="search-input"
                placeholder="Search drone models..."
                value={searchTerm}
                onChange={(e) => handleSearch(e.target.value)}
              />
            </div>
            <div className="filter-buttons">
              {categories.map((cat) => (
                <button
                  key={cat}
                  className={`filter-btn ${filter === cat ? 'active' : ''}`}
                  onClick={() => handleFilter(cat)}
                >
                  {cat === 'all' ? 'All' : cat}
                </button>
              ))}
            </div>
          </div>
        </GlassCard>

        
        <div className="stats-row">
          <div className="stat-box">
            <div className="stat-num">{filteredDrones.length}</div>
            <div className="stat-label">Models Found</div>
          </div>
          <div className="stat-box">
            <div className="stat-num">{categories.length - 1}</div>
            <div className="stat-label">Categories</div>
          </div>
          <div className="stat-box">
            <div className="stat-num">50+</div>
            <div className="stat-label">Brands</div>
          </div>
        </div>

        
        <div className="drones-grid grid grid-3">
          {filteredDrones.map((drone, index) => (
            <GlassCard key={index} className="drone-card scale-hover">
              <div className="drone-badge">{drone.category}</div>
              <div className="drone-icon">
                <Icons.Drone size={40} color="var(--primary-blue)" />
              </div>
              <h3 className="drone-name">{drone.name}</h3>
              
              <div className="drone-specs">
                <div className="spec-item">
                  <span className="spec-icon">
                    <Icons.Map size={18} color="var(--text-muted)" />
                  </span>
                  <span className="spec-label">Range</span>
                  <span className="spec-value">{drone.range}</span>
                </div>
                <div className="spec-item">
                  <span className="spec-icon">
                    <Icons.Clock size={18} color="var(--text-muted)" />
                  </span>
                  <span className="spec-label">Flight</span>
                  <span className="spec-value">{drone.flight}</span>
                </div>
                <div className="spec-item">
                  <span className="spec-icon">
                    <Icons.Weight size={18} color="var(--text-muted)" />
                  </span>
                  <span className="spec-label">Weight</span>
                  <span className="spec-value">{drone.weight}</span>
                </div>
                <div className="spec-item">
                  <span className="spec-icon">
                    <Icons.Target size={18} color="var(--text-muted)" />
                  </span>
                  <span className="spec-label">Use</span>
                  <span className="spec-value">{drone.use}</span>
                </div>
              </div>

              <div className="drone-footer">
                <div className="drone-price">{drone.price}</div>
                <button className="view-btn">View Details →</button>
              </div>
            </GlassCard>
          ))}
        </div>

        {filteredDrones.length === 0 && (
          <GlassCard className="no-results">
            <div className="no-results-icon">
              <Icons.Search size={48} color="var(--text-muted)" />
            </div>
            <h3>No drones found</h3>
            <p>Try adjusting your search or filter criteria</p>
          </GlassCard>
        )}
      </div>
    </div>
  );
};

export default DatabasePage;
