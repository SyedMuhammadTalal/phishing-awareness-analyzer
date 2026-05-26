def calculate_score(keywords, urls, sender_flags, message):

    score = 0

    # ==================================================
    # 1. KEYWORD RISK
    # ==================================================
    keyword_risk_words = [
        "bank", "urgent", "verify", "password",
        "login", "account", "suspend", "click"
    ]

    keyword_hits = 0
    for kw in keywords:
        if kw.lower() in keyword_risk_words:
            keyword_hits += 1

    score += min(keyword_hits * 10, 25)

    # ==================================================
    # 2. URL RISK
    # ==================================================
    if len(urls) == 0:
        score += 0
    elif len(urls) == 1:
        score += 15
    else:
        score += 25

    for url in urls:
        if any(domain in url for domain in ["bit.ly", "tinyurl", ".ru", ".tk"]):
            score += 10

    # ==================================================
    # 3. SENDER RISK
    # ==================================================
    if sender_flags:
        score += min(len(sender_flags) * 8, 25)

    # ==================================================
    # 4. MESSAGE BEHAVIOR RISK
    # ==================================================
    message_lower = message.lower()
    urgency_signals = ["urgent", "immediately", "within 24 hours", "suspended"]
    for signal in urgency_signals:
        if signal in message_lower:
            score += 5

    # ==================================================
    # FINAL CAP
    # ==================================================
    if score > 100:
        score = 100

    return score


# ==========================================================
# RISK LEVEL CLASSIFIER
# ==========================================================

def get_risk_level(score):

    if score <= 30:
        return "LOW"
    elif score <= 60:
        return "SUSPICIOUS"
    else:
        return "HIGH"