# API Tests

This directory contains pytest tests for the Drone Intelligence System API.

## Installation

Install test dependencies:

```bash
pip install pytest pytest-cov httpx
```

## Running Tests

### Run all tests
```bash
pytest
```

### Run tests with verbose output
```bash
pytest -v
```

### Run specific test file
```bash
pytest tests/test_drones_api.py
```

### Run specific test function
```bash
pytest tests/test_drones_api.py::test_get_all_drones
```

### Run tests matching a pattern
```bash
pytest -k "drone"
```

### Run with coverage report
```bash
pytest --cov=api --cov-report=html
```

## Test Structure

- `conftest.py` - Pytest configuration and shared fixtures
- `test_api_main.py` - Tests for main API endpoints
- `test_drones_api.py` - Tests for drone database endpoints
- `test_flight_time_api.py` - Tests for flight time calculator
- `test_roi_api.py` - Tests for ROI calculator
- `test_compliance_api.py` - Tests for compliance checker
- `test_regulations_api.py` - Tests for regulations endpoints
- `test_chat_api.py` - Tests for RAG chat endpoints
- `test_upload_api.py` - Tests for document upload
- `test_analytics_api.py` - Tests for analytics tracking

## Test Coverage

Current test coverage includes:
- ✅ All API endpoint routes
- ✅ Valid request/response validation
- ✅ Error handling scenarios
- ✅ Different input parameter combinations
- ✅ Edge cases and boundary conditions

## Notes

- Some tests (like complex RAG queries) are marked with `@pytest.mark.skipif` to avoid long execution times during development
- Tests use FastAPI's `TestClient` which doesn't require running the actual server
- The backend must be properly configured (environment variables, data files) for all tests to pass
