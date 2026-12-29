
import re

from app.ml.message_detection.predict import predict_message


SENSITIVE_INFO_PATTERNS = [
    r"\botp\b",
    r"\bone.time.password\b",
    r"\bmpin\b",
    r"\bpin\b",
    r"\bcvv\b",
    r"\bpassword\b",
    r"\bcard details\b",
    r"\bshare.*(?:otp|pin|password|cvv)\b",
]

URGENCY_PATTERNS = [
    r"\bimmediately\b",
    r"\burgent\b",
    r"\bblocked\b",
    r"\bsuspended\b",
    r"\bexpire\b",
    r"\blast warning\b",
    r"\bact now\b",
]

SUSPICIOUS_LINK_PATTERNS = [
    r"https?://",
    r"\bclick here\b",
    r"\bverify.*account\b",
]

FINANCIAL_SCAM_PATTERNS = [
    r"\bguaranteed returns\b",
    r"\bdouble your money\b",
    r"\bfree money\b",
    r"\bclaim your prize\b",
    r"\binvest now\b",
]


def contains_any_pattern(message: str, patterns: list[str]) -> bool:
    return any(
        re.search(pattern, message, re.IGNORECASE)
        for pattern in patterns
    )


def analyse_message(message: str):
    result = predict_message(message)

    spam_probability = result["spam_probability"]
    ham_probability = result["ham_probability"]

    sensitive_request = contains_any_pattern(
        message, SENSITIVE_INFO_PATTERNS
    )

    urgency = contains_any_pattern(
        message, URGENCY_PATTERNS
    )

    suspicious_link = contains_any_pattern(
        message, SUSPICIOUS_LINK_PATTERNS
    )

    financial_scam = contains_any_pattern(
        message, FINANCIAL_SCAM_PATTERNS
    )

    reasons = []

    if sensitive_request:
        reasons.append(
            "The message contains a request or reference to sensitive credentials."
        )

    if urgency:
        reasons.append(
            "The message uses urgent or threatening language."
        )

    if suspicious_link:
        reasons.append(
            "The message contains a link or suspicious link-related language."
        )

    if financial_scam:
        reasons.append(
            "The message contains potentially misleading financial offer language."
        )

    if spam_probability >= 0.80:
        reasons.append("The ML model detected strong spam-like patterns.")

    # Combine ML and security indicators.
    if sensitive_request:
        risk_level = "HIGH"
    elif spam_probability >= 0.80:
        risk_level = "HIGH"
    elif spam_probability >= 0.50 or (
        urgency and (suspicious_link or financial_scam)
    ):
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    prediction = (
        "spam"
        if risk_level in ["HIGH", "MEDIUM"]
        else result["prediction"]
    )

    if risk_level == "HIGH":
        recommendation = (
            "Do not share OTPs, PINs, passwords or card details. "
            "Do not follow instructions in the message. "
            "Verify through your bank's official app or phone number."
        )
    elif risk_level == "MEDIUM":
        recommendation = (
            "Treat this message cautiously. Do not click links or "
            "make payments until you independently verify the sender."
        )
    else:
        recommendation = (
            "No strong risk indicators were detected. "
            "This does not guarantee that the message is genuine or safe."
        )

    return {
        "prediction": prediction,
        "risk_level": risk_level,
        "spam_probability": round(spam_probability, 4),
        "ham_probability": round(ham_probability, 4),
        "reasons": reasons,
        "recommendation": recommendation
    }
