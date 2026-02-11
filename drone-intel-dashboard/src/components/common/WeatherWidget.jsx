import React, { useState, useEffect } from 'react';
import Icons from './Icons';
import './WeatherWidget.css';

const WeatherWidget = ({ onWeatherSelect }) => {
  const [weather, setWeather] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [location, setLocation] = useState('Bangalore, India');

  useEffect(() => {
    fetchWeather();
  }, []);

  const fetchWeather = async () => {
    try {
      setLoading(true);
      const mockWeatherData = {
        temp: 28,
        feels_like: 30,
        condition: 'Clear',
        description: 'Clear sky',
        humidity: 65,
        wind_speed: 12,
        wind_direction: 'NE',
        visibility: 10,
        pressure: 1013,
        uv_index: 7,
        sunrise: '06:15 AM',
        sunset: '06:30 PM',
        icon: '01d',
        recommendation: 'calm' // calm, windy, rainy
      };

      await new Promise(resolve => setTimeout(resolve, 1000));
      
      let flightCondition = 'calm';
      if (mockWeatherData.wind_speed > 20) {
        flightCondition = 'windy';
      } else if (mockWeatherData.condition.toLowerCase().includes('rain')) {
        flightCondition = 'rainy';
      }
      
      setWeather({ ...mockWeatherData, recommendation: flightCondition });
      setError(null);
    } catch (err) {
      setError('Unable to fetch weather data');
      console.error('Weather fetch error:', err);
    } finally {
      setLoading(false);
    }
  };

  const getWeatherIcon = (condition) => {
    if (condition?.toLowerCase().includes('rain')) return '🌧️';
    if (condition?.toLowerCase().includes('cloud')) return '☁️';
    if (condition?.toLowerCase().includes('clear')) return '☀️';
    if (condition?.toLowerCase().includes('wind')) return '💨';
    return '🌤️';
  };

  const getFlightSuitability = (recommendation) => {
    switch (recommendation) {
      case 'calm':
        return { text: 'Excellent for flying', color: '#4ade80', icon: '✓' };
      case 'windy':
        return { text: 'Moderate conditions', color: '#fbbf24', icon: '⚠' };
      case 'rainy':
        return { text: 'Not recommended', color: '#ef4444', icon: '✗' };
      default:
        return { text: 'Check conditions', color: '#94a3b8', icon: 'i' };
    }
  };

  if (loading) {
    return (
      <div className="weather-widget loading">
        <div className="weather-spinner"></div>
        <span>Loading weather...</span>
      </div>
    );
  }

  if (error) {
    return (
      <div className="weather-widget error">
        <Icons.AlertCircle size={20} />
        <span>{error}</span>
      </div>
    );
  }

  if (!weather) return null;

  const suitability = getFlightSuitability(weather.recommendation);

  return (
    <div className="weather-widget">
      <div className="weather-header">
        <div className="weather-location">
          <Icons.MapPin size={14} />
          <span>{location}</span>
        </div>
        <button className="weather-refresh" onClick={fetchWeather} title="Refresh weather">
          <Icons.RefreshCw size={16} />
        </button>
      </div>

      <div className="weather-main">
        <div className="weather-icon-large">
          {getWeatherIcon(weather.condition)}
        </div>
        <div className="weather-temp">
          <span className="temp-value">{Math.round(weather.temp)}°</span>
          <span className="temp-unit">C</span>
        </div>
        <div className="weather-condition">
          {weather.description}
        </div>
      </div>

      <div className="weather-details">
        <div className="weather-detail-item">
          <Icons.Wind size={16} />
          <span>{Math.round(weather.wind_speed)} km/h {weather.wind_direction}</span>
        </div>
        <div className="weather-detail-item">
          <Icons.Droplet size={16} />
          <span>{weather.humidity}%</span>
        </div>
        <div className="weather-detail-item">
          <Icons.Eye size={16} />
          <span>{weather.visibility} km</span>
        </div>
      </div>

      <div className="drone-flight-info">
        <div className="info-section">
          <div className="info-label">
            <Icons.Activity size={14} />
            <span>Air Pressure</span>
          </div>
          <div className="info-value">{weather.pressure} hPa</div>
        </div>

        <div className="info-section">
          <div className="info-label">
            <Icons.Cloud size={14} />
            <span>UV Index</span>
          </div>
          <div className="info-value">
            {weather.uv_index} {weather.uv_index >= 8 ? '⚠️' : weather.uv_index >= 6 ? '🔆' : '✓'}
          </div>
        </div>

        <div className="info-section">
          <div className="info-label">
            <span style={{fontSize: '14px'}}>🌅</span>
            <span>Sunrise</span>
          </div>
          <div className="info-value">{weather.sunrise}</div>
        </div>

        <div className="info-section">
          <div className="info-label">
            <span style={{fontSize: '14px'}}>🌇</span>
            <span>Sunset</span>
          </div>
          <div className="info-value">{weather.sunset}</div>
        </div>
      </div>

      <div className="battery-performance">
        <div className="performance-label">Battery Performance</div>
        <div className="performance-indicator">
          <div className="performance-bar">
            <div 
              className="performance-fill" 
              style={{
                width: `${weather.temp >= 15 && weather.temp <= 30 ? 100 : weather.temp < 15 ? 70 : 85}%`,
                backgroundColor: weather.temp >= 15 && weather.temp <= 30 ? '#4ade80' : '#fbbf24'
              }}
            />
          </div>
          <span className="performance-text">
            {weather.temp >= 15 && weather.temp <= 30 ? 'Optimal' : weather.temp < 15 ? 'Reduced (-30%)' : 'Good'}
          </span>
        </div>
      </div>

      <div className="flight-recommendations">
        <div className="recommendation-title">📋 Flight Tips</div>
        <ul className="recommendation-list">
          <li>Best time: Early morning or late afternoon</li>
          <li>Max altitude: {weather.wind_speed < 15 ? '120m' : '80m'} (wind dependent)</li>
          <li>Visibility: {weather.visibility >= 5 ? 'Excellent' : 'Limited'} for VLOS</li>
        </ul>
      </div>

      <div className="flight-suitability" style={{ borderColor: suitability.color }}>
        <div className="suitability-badge" style={{ backgroundColor: suitability.color }}>
          {suitability.icon}
        </div>
        <div>
          <div className="suitability-label">Flight Condition</div>
          <div className="suitability-text" style={{ color: suitability.color }}>
            {suitability.text}
          </div>
        </div>
      </div>

      {onWeatherSelect && (
        <button 
          className="apply-weather-btn"
          onClick={() => onWeatherSelect(weather.recommendation)}
        >
          Apply to Calculator
        </button>
      )}
    </div>
  );
};

export default WeatherWidget;
