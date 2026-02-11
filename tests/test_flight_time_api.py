"""Tests for flight time calculator API"""
import pytest
from fastapi import status

def test_calculate_flight_time(client, sample_flight_params):
    """Test flight time calculation with valid parameters"""
    response = client.post("/api/flight-time/calculate", json=sample_flight_params)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "estimated_flight_time" in data
    assert "estimated_range" in data
    assert "recommendations" in data
    assert isinstance(data["estimated_flight_time"], (int, float))
    assert data["estimated_flight_time"] > 0

def test_calculate_flight_time_minimal_params(client):
    """Test flight time calculation with minimal parameters"""
    minimal_params = {
        "battery_capacity": 3000,
        "drone_weight": 1.5
    }
    response = client.post("/api/flight-time/calculate", json=minimal_params)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "estimated_flight_time" in data

def test_calculate_flight_time_with_payload(client):
    """Test flight time calculation with heavy payload"""
    params = {
        "battery_capacity": 5000,
        "drone_weight": 2.0,
        "payload_weight": 2.0,
        "weather_condition": "windy"
    }
    response = client.post("/api/flight-time/calculate", json=params)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["estimated_flight_time"] > 0

def test_calculate_flight_time_bad_weather(client):
    """Test flight time calculation in poor weather"""
    params = {
        "battery_capacity": 5000,
        "drone_weight": 2.0,
        "weather_condition": "stormy"
    }
    response = client.post("/api/flight-time/calculate", json=params)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "weather" in data["recommendations"].lower() or "condition" in data["recommendations"].lower()

def test_calculate_flight_time_invalid_battery(client):
    """Test flight time calculation with invalid battery capacity"""
    params = {
        "battery_capacity": -1000,  # Invalid negative value
        "drone_weight": 2.0
    }
    response = client.post("/api/flight-time/calculate", json=params)
    assert response.status_code in [status.HTTP_200_OK, status.HTTP_400_BAD_REQUEST, status.HTTP_422_UNPROCESSABLE_ENTITY]
