from app.schemas.security import (
    MessageAnalysisRequest,
    URLAnalysisRequest
)


def test_message_schema_accepts_valid_message():
    data = MessageAnalysisRequest(
        message="Your bank account needs verification."
    )

    assert data.message == "Your bank account needs verification."


def test_url_schema_accepts_valid_url():
    data = URLAnalysisRequest(
        url="https://example.com/login"
    )

    assert data.url == "https://example.com/login"