
import uuid

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


@pytest.fixture
def test_user():
    email = f"security_test_{uuid.uuid4().hex[:10]}@example.com"
    password = "TestPassword@123"

    response = client.post(
        "/api/v1/auth/register",
        json={
            "full_name": "Security Test User",
            "email": email,
            "password": password
        }
    )

    assert response.status_code == 201

    return {
        "email": email,
        "password": password
    }


@pytest.fixture
def auth_headers(test_user):
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": test_user["email"],
            "password": test_user["password"]
        }
    )

    assert response.status_code == 200

    token = response.json()["access_token"]

    return {
        "Authorization": f"Bearer {token}"
    }


def test_message_analysis_endpoint(auth_headers):
    response = client.post(
        "/api/v1/security/analyse-message",
        headers=auth_headers,
        json={
            "message": (
                "Your bank account is blocked. "
                "Share your OTP immediately."
            )
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["risk_level"] == "HIGH"
    assert data["prediction"] == "spam"
    assert "reasons" in data
    assert "recommendation" in data


def test_message_analysis_rejects_empty_message(auth_headers):
    response = client.post(
        "/api/v1/security/analyse-message",
        headers=auth_headers,
        json={"message": ""}
    )

    assert response.status_code == 422


def test_message_analysis_rejects_missing_message(auth_headers):
    response = client.post(
        "/api/v1/security/analyse-message",
        headers=auth_headers,
        json={}
    )

    assert response.status_code == 422


def test_message_analysis_rejects_unauthenticated_request():
    response = client.post(
        "/api/v1/security/analyse-message",
        json={
            "message": "Your bank account is blocked. Share your OTP."
        }
    )

    assert response.status_code == 401
