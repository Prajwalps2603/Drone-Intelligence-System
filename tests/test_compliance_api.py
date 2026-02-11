"""Tests for compliance checker API"""
import pytest
from fastapi import status

def test_check_compliance(client, sample_drone_specs):
    """Test compliance check with valid drone specifications"""
    params = {
        **sample_drone_specs,
        "location": "Mumbai"
    }
    response = client.post("/api/compliance/check", json=params)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "compliant" in data
    assert "requirements" in data
    assert "warnings" in data
    assert isinstance(data["compliant"], bool)
    assert isinstance(data["requirements"], list)

def test_check_compliance_heavy_drone(client):
    """Test compliance check for heavy commercial drone"""
    params = {
        "weight": 25.0,
        "max_takeoff_weight": 30.0,
        "category": "Large",
        "has_camera": True,
        "purpose": "commercial",
        "location": "Delhi"
    }
    response = client.post("/api/compliance/check", json=params)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "compliant" in data
    assert len(data["requirements"]) > 0

def test_check_compliance_nano_drone(client):
    """Test compliance check for nano drone (under 250g)"""
    params = {
        "weight": 0.2,  # 200g
        "max_takeoff_weight": 0.25,
        "category": "Nano",
        "has_camera": False,
        "purpose": "hobby",
        "location": "Bangalore"
    }
    response = client.post("/api/compliance/check", json=params)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "compliant" in data
    
def test_check_compliance_restricted_zone(client):
    """Test compliance check in restricted zone"""
    params = {
        "weight": 2.5,
        "max_takeoff_weight": 5.0,
        "category": "Medium",
        "has_camera": True,
        "purpose": "commercial",
        "location": "Airport"  # Restricted area
    }
    response = client.post("/api/compliance/check", json=params)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert len(data["warnings"]) > 0 or "airport" in str(data).lower()

def test_check_compliance_minimal_data(client):
    """Test compliance check with minimal required data"""
    params = {
        "weight": 1.0,
        "category": "Nano"
    }
    response = client.post("/api/compliance/check", json=params)
    assert response.status_code in [status.HTTP_200_OK, status.HTTP_400_BAD_REQUEST, status.HTTP_422_UNPROCESSABLE_ENTITY]
