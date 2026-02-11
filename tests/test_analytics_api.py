"""Tests for analytics API"""
import pytest
from fastapi import status

def test_get_analytics_stats(client):
    """Test getting analytics statistics"""
    response = client.get("/api/analytics/stats")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "total_queries" in data
    assert "total_calculations" in data
    assert "popular_queries" in data

def test_get_analytics_stats_with_days(client):
    """Test getting analytics for specific time period"""
    response = client.get("/api/analytics/stats?days=7")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "total_queries" in data

def test_log_query(client):
    """Test logging a query"""
    log_data = {
        "query": "test query",
        "response_time": 1.5,
        "success": True
    }
    response = client.post("/api/analytics/log/query", json=log_data)
    assert response.status_code in [status.HTTP_200_OK, status.HTTP_201_CREATED]

def test_log_calculation(client):
    """Test logging a calculation"""
    log_data = {
        "tool_name": "flight_time",
        "parameters": {"battery": 5000},
        "result": {"time": 25}
    }
    response = client.post("/api/analytics/log/calculation", json=log_data)
    assert response.status_code in [status.HTTP_200_OK, status.HTTP_201_CREATED]

def test_get_popular_topics(client):
    """Test getting popular topics"""
    response = client.get("/api/analytics/popular-topics")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)

def test_get_performance_summary(client):
    """Test getting performance summary"""
    response = client.get("/api/analytics/performance-summary")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "average_response_time" in data or "total_requests" in data
