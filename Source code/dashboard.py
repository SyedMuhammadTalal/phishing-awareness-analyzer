import importlib.util
import os

from logger_system import read_logs
from utils import clear_screen, print_banner, print_section


def show_dashboard():

    while True:
        clear_screen()
        print_banner()
        print_section("DASHBOARD")
        print("[1] Logs Viewer")
        print("[2] Report Viewer")
        print("[3] System Status")
        print("[4] Back to Main Menu")

        choice = input("\nEnter choice: ")

        if choice == "1":
            clear_screen()
            print_banner()
            _show_logs_viewer()
            input("\nPress Enter to return to Dashboard...")

        elif choice == "2":
            clear_screen()
            print_banner()
            _show_report_viewer()
            input("\nPress Enter to return to Dashboard...")

        elif choice == "3":
            clear_screen()
            print_banner()
            _show_system_status()
            input("\nPress Enter to return to Dashboard...")

        elif choice == "4":
            break

        else:
            print("Invalid choice")
            input("\nPress Enter...")


def _show_logs_viewer():
    print_section("ANALYSIS HISTORY")

    logs = read_logs()

    if not logs.strip():
        print("No log history found.")
        return

    print(logs)


def _show_report_viewer():
    print_section("LATEST PHISHING REPORT")

    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    report_dir = os.path.join(root_dir, "reports")

    if not os.path.isdir(report_dir):
        print("No reports folder found.")
        return

    report_files = [
        os.path.join(report_dir, file_name)
        for file_name in os.listdir(report_dir)
        if file_name.lower().endswith(".txt")
    ]

    if not report_files:
        print("No report files found.")
        return

    latest_report = max(report_files, key=os.path.getmtime)

    try:
        with open(latest_report, "r", encoding="utf-8") as f:
            content = f.read()

        print(f"Showing latest report: {os.path.basename(latest_report)}\n")
        print(content)
    except Exception as exc:
        print("Unable to read report:", exc)


def _show_system_status():
    print_section("SYSTEM STATUS")

    modules = {
        "Keyword Detector": "keyword_detector",
        "URL Detector": "url_detector",
        "Sender Detector": "sender_detector",
        "Scoring Engine": "scoring_engine",
        "Report Generator": "report_generator",
        "Logger System": "logger_system",
        "Dashboard Module": "dashboard",
    }

    for name, module_name in modules.items():
        status = "ACTIVE" if _module_available(module_name) else "MISSING"
        print(f"{name}: {status}")


def _module_available(module_name):
    return importlib.util.find_spec(module_name) is not None
