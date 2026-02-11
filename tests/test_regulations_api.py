"""Tests for regulations API"""
import pytest
from fastapi import status

def test_get_all_regulations(client):
    """Test retrieving all regulations"""
    response = client.get("/api/regulations/")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)
    if len(data) > 0:
        regulation = data[0]
        assert "rule_id" in regulation or "category" in regulation

def test_search_regulations(client):
    """Test searching regulations by query"""
    response = client.get("/api/regulations/search?query=registration")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)

def test_search_regulations_dgca(client):
    """Test searching for DGCA regulations"""
    response = client.get("/api/regulations/search?query=DGCA")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)

def test_filter_regulations_by_category(client):
    """Test filtering regulations by category"""
    response = client.get("/api/regulations/filter?category=registration")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)

def test_get_regulation_categories(client):
    """Test getting all regulation categories"""
    response = client.get("/api/regulations/categories")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
