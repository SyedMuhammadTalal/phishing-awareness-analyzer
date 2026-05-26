# ==========================================================
# REPORT GENERATOR MODULE
# Phishing Awareness Analysis Tool
# ==========================================================

from datetime import datetime
import os


# ==========================================================
# CREATE REPORT CONTENT
# ==========================================================
def generate_report(message, keywords, urls, sender, score, risk):

    """
    Builds a structured phishing analysis report.
    """

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    report = []
    report.append("========================================")
    report.append("     PHISHING ANALYSIS REPORT")
    report.append("========================================\n")

    report.append(f"Time      : {timestamp}")
    report.append(f"Message   : {message}\n")

    report.append("---- DETECTION SUMMARY ----\n")

    report.append(f"Keywords  : {keywords}")
    report.append(f"URLs      : {urls}")
    report.append(f"Sender    : {sender}\n")

    report.append(f"FINAL SCORE : {score}/100")
    report.append(f"RISK LEVEL  : {risk}")

    report.append("\n========================================")

    return "\n".join(report)


# ==========================================================
# SAVE REPORT TO FILE
# ==========================================================
def save_report(report_text, filename="phishing_report.txt"):

    """
    Saves report into reports folder.
    """

    base_dir = os.path.dirname(__file__)
    folder = os.path.abspath(os.path.join(base_dir, "..", "reports"))
    os.makedirs(folder, exist_ok=True)

    file_path = os.path.join(folder, filename)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(report_text)

    return file_path


# ==========================================================
# END OF FILE
# ==========================================================