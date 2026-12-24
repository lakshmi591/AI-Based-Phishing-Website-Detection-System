import ipaddress
from difflib import SequenceMatcher
from urllib.parse import urlparse

SUSPICIOUS_KEYWORDS = [
    "login", "verify", "account", "secure",
    "update", "password", "banking", "signin"
]

KNOWN_BRANDS = [
    "sbi", "google", "paypal", "amazon",
    "microsoft", "apple", "facebook",
    "instagram", "netflix", "youtube",
    "whatsapp", "yahoo", "hdfc", "icici"
]


def get_brand_typo_score(hostname):
    labels = hostname.lower().split(".")
    highest_score = 0.0

    for label in labels:
        for brand in KNOWN_BRANDS:
            if label == brand:
                continue

            score = SequenceMatcher(
                None, label, brand
            ).ratio()

            highest_score = max(highest_score, score)

    return highest_score


def extract_features(url):
    url = str(url).strip()
    parsed = urlparse(
        url if "://" in url else "http://" + url
    )

    hostname = parsed.hostname or ""
    path = parsed.path or ""

    try:
        ipaddress.ip_address(hostname)
        has_ip = 1
    except ValueError:
        has_ip = 0

    typo_score = get_brand_typo_score(hostname)

    return {
        "url_length": len(url),
        "hostname_length": len(hostname),
        "path_length": len(path),
        "dot_count": url.count("."),
        "hyphen_count": url.count("-"),
        "at_count": url.count("@"),
        "question_count": url.count("?"),
        "equal_count": url.count("="),
        "ampersand_count": url.count("&"),
        "digit_count": sum(c.isdigit() for c in url),
        "slash_count": url.count("/"),
        "percent_count": url.count("%"),
        "subdomain_count": max(0, len(hostname.split(".")) - 2),
        "has_ip_address": has_ip,
        "has_https": int(parsed.scheme.lower() == "https"),
        "has_suspicious_keyword": int(
            any(word in url.lower() for word in SUSPICIOUS_KEYWORDS)
        ),
        "brand_typo_score": typo_score,
        "brand_typo_detected": int(typo_score >= 0.70)
    }

