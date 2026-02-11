"""Tests for ROI calculator API"""
import pytest
from fastapi import status

def test_calculate_roi(client, sample_roi_params):
    """Test ROI calculation with valid parameters"""
    response = client.post("/api/roi/calculate", json=sample_roi_params)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "roi_percentage" in data
    assert "break_even_months" in data
    assert "payback_period" in data
    assert isinstance(data["roi_percentage"], (int, float))

def test_calculate_roi_minimal_investment(client):
    """Test ROI calculation with minimal investment"""
    params = {
        "use_case": "photography",
        "initial_investment": 50000,
        "monthly_revenue": 10000,
        "monthly_cost": 3000
    }
    response = client.post("/api/roi/calculate", json=params)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["roi_percentage"] > 0

def test_calculate_roi_high_costs(client):
    """Test ROI calculation where costs exceed revenue"""
    params = {
        "use_case": "delivery",
        "initial_investment": 1000000,
        "monthly_revenue": 20000,
        "monthly_cost": 25000  # Costs exceed revenue
    }
    response = client.post("/api/roi/calculate", json=params)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "viability" in data

def test_calculate_roi_different_use_cases(client):
    """Test ROI calculation for different use cases"""
    use_cases = ["agriculture", "surveillance", "delivery", "media"]
    
    for use_case in use_cases:
        params = {
            "use_case": use_case,
            "initial_investment": 500000,
            "monthly_revenue": 50000,
            "monthly_cost": 20000
        }
        response = client.post("/api/roi/calculate", json=params)
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert "roi_percentage" in data

def test_get_roi_scenarios(client):
    """Test retrieving predefined ROI scenarios"""
    response = client.get("/api/roi/scenarios")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)
    if len(data) > 0:
        scenario = data[0]
        assert "use_case" in scenario
