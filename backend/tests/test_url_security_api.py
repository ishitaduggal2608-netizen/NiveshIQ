
import uuid

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


@pytest.fixture
def auth_headers():
    email = f"url_test_{uuid.uuid4().hex[:10]}@example.com"
    password = "TestPassword@123"

    register_response = client.post(
        "/api/v1/auth/register",
        json={
            "full_name": "URL Security Test User",
            "email": email,
            "password": password
        }
    )

    assert register_response.status_code == 201, register_response.text

    login_response = client.post(
        "/api/v1/auth/login",
        json={
            "email": email,
            "password": password
        }
    )

    assert login_response.status_code == 200, login_response.text

    token = login_response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}


def test_url_analysis_endpoint_success(auth_headers):
    response = client.post(
        "/api/v1/security/analyse-url",
        headers=auth_headers,
        json={"url": "https://example.com/login"}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["risk_level"] in ["HIGH", "MEDIUM", "LOW"]
    assert "malicious_probability" in data
    assert "recommendation" in data


def test_url_analysis_endpoint_rejects_invalid_url(auth_headers):
    response = client.post(
        "/api/v1/security/analyse-url",
        headers=auth_headers,
        json={"url": "not-a-valid-url"}
    )

    assert response.status_code == 422


def test_url_analysis_endpoint_rejects_missing_url(auth_headers):
    response = client.post(
        "/api/v1/security/analyse-url",
        headers=auth_headers,
        json={}
    )

    assert response.status_code == 422


def test_url_analysis_rejects_unauthenticated_request():
    response = client.post(
        "/api/v1/security/analyse-url",
        json={"url": "https://example.com/login"}
    )

    assert response.status_code == 401
