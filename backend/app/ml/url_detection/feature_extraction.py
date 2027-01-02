import ipaddress
import re
from urllib.parse import urlparse

import tldextract


def extract_url_features(url: str) -> dict:
    if not isinstance(url, str):
        raise ValueError("URL must be a string.")

    url = url.strip()

    if not url or len(url) > 2048:
        raise ValueError("URL must contain 1–2048 characters.")

    if any(ord(char) < 32 for char in url):
        raise ValueError("URL contains invalid control characters.")

    if not url.startswith(("http://", "https://")):
        raise ValueError("URL must start with http:// or https://")

    parsed = urlparse(url)

    hostname = parsed.hostname or ""
    path = parsed.path or ""

    if not hostname or "." not in hostname:
        raise ValueError("URL must contain a valid hostname.")

    if " " in hostname:
        raise ValueError("URL hostname contains invalid spaces.")


    hostname = parsed.hostname or ""
    path = parsed.path or ""

    if not hostname:
        raise ValueError("URL must contain a valid hostname.")

    try:
        ipaddress.ip_address(hostname)
        has_ip = 1
    except ValueError:
        has_ip = 0

    extracted = tldextract.extract(hostname)

    suspicious_words = [
        "login", "verify", "secure", "account",
        "update", "banking", "password", "confirm"
    ]

    return {
        "url_length": len(url),
        "hostname_length": len(hostname),
        "path_length": len(path),
        "has_ip": has_ip,
        "uses_https": int(parsed.scheme.lower() == "https"),
        "subdomain_count": (
            len(extracted.subdomain.split("."))
            if extracted.subdomain else 0
        ),
        "dot_count": hostname.count("."),
        "hyphen_count": hostname.count("-"),
        "at_symbol": int("@" in url),
        "question_mark_count": url.count("?"),
        "equals_count": url.count("="),
        "digit_count": sum(char.isdigit() for char in url),
        "special_character_count": len(
            re.findall(r"[^a-zA-Z0-9]", url)
        ),
        "suspicious_word_count": sum(
            word in url.lower()
            for word in suspicious_words
        )
    }