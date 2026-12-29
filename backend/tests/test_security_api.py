
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_message_analysis_endpoint():
    response = client.post(
        "/api/v1/security/analyse-message",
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

def test_message_analysis_rejects_empty_message():
    response = client.post(
        "/api/v1/security/analyse-message",
        json={"message": ""}
    )

    assert response.status_code == 422

def test_message_analysis_rejects_missing_message():
    response = client.post(
        "/api/v1/security/analyse-message",
        json={}
    )

    assert response.status_code == 422