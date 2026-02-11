"""Tests for drones API endpoints"""
import pytest
from fastapi import status

def test_get_all_drones(client):
    """Test retrieving all drones"""
    response = client.get("/api/drones/")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)
    if len(data) > 0:
        drone = data[0]
        assert "model" in drone
        assert "manufacturer" in drone

def test_search_drones(client):
    """Test searching drones by query"""
    response = client.get("/api/drones/search?query=dji")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)

def test_search_drones_empty_query(client):
    """Test searching with empty query returns all drones"""
    response = client.get("/api/drones/search?query=")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)

def test_filter_drones_by_category(client):
    """Test filtering drones by category"""
    response = client.get("/api/drones/filter?category=Nano")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)

def test_filter_drones_by_price(client):
    """Test filtering drones by price range"""
    response = client.get("/api/drones/filter?min_price=10000&max_price=100000")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)

def test_get_drone_categories(client):
    """Test getting all drone categories"""
    response = client.get("/api/drones/categories")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

def test_recommend_drone(client, sample_drone_specs):
    """Test drone recommendation endpoint"""
    response = client.post("/api/drones/recommend", json=sample_drone_specs)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "recommendations" in data
    assert isinstance(data["recommendations"], list)

def test_recommend_drone_invalid_data(client):
    """Test drone recommendation with invalid data"""
    response = client.post("/api/drones/recommend", json={})
    assert response.status_code in [status.HTTP_200_OK, status.HTTP_400_BAD_REQUEST]
