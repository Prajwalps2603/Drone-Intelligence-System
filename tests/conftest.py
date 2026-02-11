"""Pytest configuration and fixtures"""
import pytest
from fastapi.testclient import TestClient
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api.main import app

@pytest.fixture
def client():
    """Create a test client for the FastAPI app"""
    return TestClient(app)

@pytest.fixture
def sample_drone_specs():
    """Sample drone specifications for testing"""
    return {
        "weight": 2.5,
        "max_takeoff_weight": 5.0,
        "category": "Medium",
        "has_camera": True,
        "purpose": "aerial_photography"
    }

@pytest.fixture
def sample_flight_params():
    """Sample flight time calculation parameters"""
    return {
        "battery_capacity": 5000,
        "drone_weight": 2.5,
        "payload_weight": 0.5,
        "weather_condition": "clear"
    }

@pytest.fixture
def sample_roi_params():
    """Sample ROI calculation parameters"""
    return {
        "use_case": "agriculture",
        "initial_investment": 500000,
        "monthly_revenue": 50000,
        "monthly_cost": 15000
    }

@pytest.fixture
def sample_chat_message():
    """Sample chat message for testing"""
    return {
        "message": "What are DGCA regulations?",
        "conversation_history": []
    }
