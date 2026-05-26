# ==========================================================
# PHISHING AWARENESS ANALYSIS TOOL
# Keyword Detection Module
# ==========================================================

import os

# ==========================================================
# LOAD PHISHING KEYWORDS
# ==========================================================
def load_keywords():
    """
    Loads phishing keywords from text file.
    """

    try:
        BASE_DIR = os.path.dirname(__file__)
        FILE_PATH = os.path.join(BASE_DIR, "..", "data", "phishing_keywords.txt")

        with open(FILE_PATH, "r", encoding="utf-8") as f:
            keywords = [line.strip().lower() for line in f if line.strip()]

        return keywords

    except FileNotFoundError:
        print("[X] phishing_keywords.txt file not found.")
        return []


# ==========================================================
# DETECT PHISHING KEYWORDS
# ==========================================================
def detect_keywords(message):

    detected_keywords = []
    keyword_list = load_keywords()

    message = message.lower()

    for keyword in keyword_list:
        if keyword in message:
            detected_keywords.append(keyword)

    return detected_keywords


# ==========================================================
# KEYWORD THREAT SCORE
# ==========================================================
def keyword_score(detected_keywords):

    return len(detected_keywords) * 2


# ==========================================================
# TESTING
# ==========================================================
if __name__ == "__main__":

    message = input("\nEnter Message:\n\n> ")

    detected = detect_keywords(message)

    print("\nDetected Keywords:", detected)
    print("Threat Score:", keyword_score(detected))