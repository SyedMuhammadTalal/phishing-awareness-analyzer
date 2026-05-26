# ==========================================================
# LOGGER SYSTEM MODULE
# Phishing Awareness Analysis Tool
# ==========================================================

import os
from datetime import datetime


# ==========================================================
# LOG FILE PATH
# ==========================================================
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LOG_DIR = os.path.join(BASE_DIR, "logs")
LOG_FILE = os.path.join(LOG_DIR, "analysis_logs.txt")


# ==========================================================
# ENSURE LOG DIRECTORY EXISTS
# ==========================================================
def ensure_log_file():

    os.makedirs("logs", exist_ok=True)

    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", encoding="utf-8") as f:
            f.write("=== PHISHING ANALYSIS LOGS ===\n\n")


# ==========================================================
# WRITE LOG ENTRY
# ==========================================================
def write_log(message, keywords, urls, sender, score, risk):

    """
    Saves each analysis result into log file.
    """

    ensure_log_file()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_entry = []
    log_entry.append("========================================")
    log_entry.append(f"TIME   : {timestamp}")
    log_entry.append(f"MESSAGE: {message}\n")

    log_entry.append(f"KEYWORDS: {keywords}")
    log_entry.append(f"URLS    : {urls}")
    log_entry.append(f"SENDER  : {sender}\n")

    log_entry.append(f"SCORE   : {score}/100")
    log_entry.append(f"RISK    : {risk}")
    log_entry.append("========================================\n")

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write("\n".join(log_entry) + "\n")


# ==========================================================
# READ LOG HISTORY
# ==========================================================
def read_logs():

    """
    Returns full log history.
    """

    ensure_log_file()

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        return f.read()


# ==========================================================
# CLEAR LOGS (OPTIONAL)
# ==========================================================
def clear_logs():

    """
    Clears all logs (use carefully).
    """

    with open(LOG_FILE, "w", encoding="utf-8") as f:
        f.write("=== LOGS CLEARED ===\n")


# ==========================================================
# END OF FILE
# ==========================================================