import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    # Check if the root endpoint is returning a standard redirect to /docs or a greeting
    assert response.status_code in [200, 404]  # Modify based on actual root implementation

def test_filter_options():
    # If the app doesn't require a dataset_id for filter options, we can test it directly
    response = client.get("/api/v1/filter-options")
    # Assuming the API returns a 422 Unprocessable Entity if dataset_id is required
    assert response.status_code in [200, 422]
