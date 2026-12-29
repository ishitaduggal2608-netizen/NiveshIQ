
from app.services import scam_detection_service

def mock_ham_prediction(message):
    return {
        "prediction": "ham",
        "spam_probability": 0.10,
        "ham_probability": 0.90
    }

def mock_spam_prediction(message):
    return {
        "prediction": "spam",
        "spam_probability": 0.95,
        "ham_probability": 0.05
    }

def test_otp_request_flagged_as_high_risk(monkeypatch):
    monkeypatch.setattr(
        scam_detection_service,
        "predict_message",
        mock_ham_prediction
    )

    result = scam_detection_service.analyse_message(
        "Your bank account is blocked. Share your OTP immediately."
    )

    assert result["risk_level"] == "HIGH"
    assert result["prediction"] == "spam"
    assert any("sensitive credentials" in reason.lower()
               for reason in result["reasons"])

def test_urgent_link_message_flagged(monkeypatch):
    monkeypatch.setattr(
        scam_detection_service,
        "predict_message",
        mock_ham_prediction
    )

    result = scam_detection_service.analyse_message(
        "Urgent! Click here to verify your account immediately: "
        "https://example.com"
    )

    assert result["risk_level"] == "MEDIUM"
    assert result["prediction"] == "spam"

def test_high_ml_spam_probability_flagged(monkeypatch):
    monkeypatch.setattr(
        scam_detection_service,
        "predict_message",
        mock_spam_prediction
    )

    result = scam_detection_service.analyse_message(
        "Congratulations! You have won a prize."
    )

    assert result["risk_level"] == "HIGH"
    assert result["prediction"] == "spam"

def test_normal_message_not_automatically_flagged(monkeypatch):
    monkeypatch.setattr(
        scam_detection_service,
        "predict_message",
        mock_ham_prediction
    )

    result = scam_detection_service.analyse_message(
        "Hi, are we meeting for lunch tomorrow?"
    )

    assert result["risk_level"] == "LOW"
    assert result["spam_probability"] == 0.10

def test_sensitive_information_request_flagged(monkeypatch):
    monkeypatch.setattr(
        scam_detection_service,
        "predict_message",
        mock_ham_prediction
    )

    result = scam_detection_service.analyse_message(
        "Please send your card CVV and password."
    )

    assert result["risk_level"] == "HIGH"