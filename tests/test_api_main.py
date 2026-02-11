"""Tests for main API endpoints"""
import pytest
from fastapi import status

def test_root_endpoint(client):
    """Test the root endpoint returns welcome message"""
    response = client.get("/")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "message" in data
    assert "Drone Intelligence System" in data["message"]

def test_health_endpoint(client):
    """Test the health check endpoint"""
    response = client.get("/health")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["status"] == "healthy"
    assert "timestamp" in data

def test_api_docs_available(client):
    """Test that API documentation is accessible"""
    response = client.get("/docs")
    assert response.status_code == status.HTTP_200_OK

def test_openapi_json_available(client):
    """Test that OpenAPI schema is accessible"""
    response = client.get("/openapi.json")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "openapi" in data
    assert "info" in data
