
from app.ml.url_detection.predict import predict_url


def analyse_url(url: str):
    result = predict_url(url)

    malicious_probability = result["malicious_probability"]

    if result["prediction"] == 1:
        risk_level = "HIGH"
        recommendation = (
            "This URL resembles malware-related indicators in the "
            "training dataset. Do not open it. Verify the destination "
            "through an independent trusted source."
        )
        reasons = [
            "The URL was classified as a malicious indicator by the ML model."
        ]

    elif malicious_probability >= 0.30:
        risk_level = "MEDIUM"
        recommendation = (
            "The URL has some suspicious characteristics. Avoid entering "
            "sensitive information until independently verified."
        )
        reasons = [
            "The model detected some similarities to malicious training samples."
        ]

    else:
        risk_level = "LOW"
        recommendation = (
            "The model did not identify strong similarities to its "
            "malicious training samples. This does not guarantee that "
            "the URL is safe."
        )
        reasons = [
            "No strong similarity to the model's malicious training samples was detected."
        ]

    return {
        "url": url,
        "prediction": (
            "malicious_indicator"
            if result["prediction"] == 1
            else "candidate_benign"
        ),
        "risk_level": risk_level,
        "malicious_probability": result["malicious_probability"],
        "benign_probability": result["benign_probability"],
        "reasons": reasons,
        "recommendation": recommendation
    }
