from app import predict_url


def test_google_is_legitimate():
    result = predict_url("https://www.google.com")
    assert result["result"] == "Legitimate"


def test_amazon_is_legitimate():
    result = predict_url("https://www.amazon.com")
    assert result["result"] == "Legitimate"


def test_google_typo_is_suspicious():
    result = predict_url("https://www.g00gle.com")
    assert result["result"] == "Suspicious"


def test_ip_login_is_phishing():
    result = predict_url("http://192.168.1.1/login")
    assert result["result"] == "Phishing"


def test_fake_paypal_is_not_legitimate():
    result = predict_url("http://paypal-security-check.example.com")
    assert result["result"] != "Legitimate"