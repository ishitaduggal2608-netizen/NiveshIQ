
import pytest

from app.services.url_detection_service import analyse_url


def test_url_analysis_returns_expected_fields():
    result = analyse_url("https://example.com/login")

    assert result["prediction"] in [
        "malicious_indicator",
        "candidate_benign"
    ]
    assert result["risk_level"] in ["HIGH", "MEDIUM", "LOW"]
    assert 0 <= result["malicious_probability"] <= 1
    assert 0 <= result["benign_probability"] <= 1
    assert "recommendation" in result
    assert "reasons" in result


def test_url_analysis_probabilities_sum_to_one():
    result = analyse_url("https://example.org")

    total = (
        result["malicious_probability"]
        + result["benign_probability"]
    )

    assert total == pytest.approx(1.0, abs=0.001)


def test_url_analysis_rejects_invalid_url():
    with pytest.raises(ValueError):
        analyse_url("not-a-valid-url")


def test_url_analysis_rejects_empty_url():
    with pytest.raises(ValueError):
        analyse_url("")


def test_url_analysis_rejects_url_without_hostname():
    with pytest.raises(ValueError):
        analyse_url("https://")
