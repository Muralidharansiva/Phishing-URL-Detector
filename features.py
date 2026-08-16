import re
def extract_features(url):
    features = {}
    features["url_length"] = len(url)
    features["dot_count"] = url.count(".")
    features["hyphen_count"] = url.count("-")
    features["at_count"] = url.count("@")
    features["question_count"] = url.count("?")
    features["equal_count"] = url.count("=")
    features["slash_count"] = url.count("/")
    features["digit_count"] = sum(ch.isdigit() for ch in url)
    features["https"] = 1 if url.startswith("https://") else 0
    ip_pattern = r"(\d{1,3}\.){3}\d{1,3}"
    features["has_ip"] = 1 if re.search(ip_pattern, url) else 0
    suspicious_words = [
        "login",
        "verify",
        "verification",
        "account",
        "update",
        "secure",
        "bank",
        "confirm",
        "password",
        "signin",
        "payment"
    ]
    url_lower = url.lower()
    suspicious_count = 0
    for word in suspicious_words:
        if word in url_lower:
            suspicious_count += 1
    features["suspicious_word_count"] = suspicious_count
    if "//" in url_lower:
        domain_part = url_lower.split("/")[2]
    else:
        domain_part = url_lower
    subdomain_count = domain_part.count(".") - 1
    if subdomain_count < 0:
        subdomain_count = 0
    features["subdomain_count"] = subdomain_count
    return features
if __name__ == "__main__":
    url = "http://secure-login-example.com/account/verify?user=123"
    result = extract_features(url)
    print("URL:")
    print(url)
    print("\nExtracted Features:")
    for key, value in result.items():
        print(key, ":", value)