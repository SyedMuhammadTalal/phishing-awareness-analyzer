from keyword_detector import detect_keywords
from url_detector import extract_urls
from sender_detector import detect_sender

from scoring_engine import calculate_score, get_risk_level
from report_generator import generate_report, save_report
from logger_system import write_log

from utils import print_section, loading_message


def analyze_message():

    print_section("MESSAGE ANALYSIS")

    message = input("Enter message:\n\n> ")

    # ================= KEYWORDS =================
    loading_message("Scanning Keywords")
    keywords = detect_keywords(message)

    # ================= URLS =================
    loading_message("Scanning URLs")
    urls = extract_urls(message)

    # ================= SENDER =================
    loading_message("Checking Sender")
    sender = detect_sender("support@paypal-secure.com")
    sender_flags = sender.get("flags", []) if isinstance(sender, dict) else []

    # ================= SCORING ENGINE =================
    total_score = calculate_score(keywords, urls, sender_flags, message)
    risk = get_risk_level(total_score)

    # ================= OUTPUT =================
    print_section("RESULTS")

    print("Keywords:", keywords)
    print("URLs:", urls)
    print("Sender:", sender)

    print(f"\n🔥 FINAL SCORE: {total_score}/100")
    print(f"🚨 RISK LEVEL: {risk}")

    # ================= REPORT =================
    report = generate_report(
        message,
        keywords,
        urls,
        sender,
        total_score,
        risk
    )

    file_path = save_report(report)

    print(f"\n📄 Report saved: {file_path}")

    # ================= LOGGING =================
    write_log(
        message,
        keywords,
        urls,
        sender,
        total_score,
        risk
    )