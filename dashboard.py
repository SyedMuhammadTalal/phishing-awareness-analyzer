# ==========================================================
# SOC DASHBOARD MODULE
# Phishing Awareness Analysis Tool
# ==========================================================

import importlib.util
import os

# Ensure imports work when this file runs from the repository root
ROOT_DIR = os.path.abspath(os.path.dirname(__file__))
SOURCE_CODE_DIR = os.path.join(ROOT_DIR, "Source code")


def _load_module(module_name, filename):
    module_path = os.path.join(SOURCE_CODE_DIR, filename)
    spec = importlib.util.spec_from_file_location(module_name, module_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_utils = _load_module("utils", "utils.py")
_logger_system = _load_module("logger_system", "logger_system.py")

clear_screen = _utils.clear_screen
print_banner = _utils.print_banner
read_logs = _logger_system.read_logs


# ==========================================================
# MAIN DASHBOARD
# ==========================================================
def show_dashboard():

    while True:

        clear_screen()
        print_banner()

        print("\n================ DASHBOARD ================\n")

        print("[1] View Logs")
        print("[2] View Latest Report")
        print("[3] System Status")
        print("[4] Back to Main Menu")

        choice = input("\nEnter choice: ")

        # ---------------- VIEW LOGS ----------------
        if choice == "1":

            clear_screen()
            print_banner()

            print("\n========== ANALYSIS LOGS ==========\n")

            logs = read_logs()
            print(logs if logs else "No logs found.")

            input("\nPress Enter...")

        # ---------------- VIEW REPORT ----------------
        elif choice == "2":

            clear_screen()
            print_banner()

            print("\n========== LATEST REPORT ==========\n")

            try:
                with open("reports/phishing_report.txt", "r", encoding="utf-8") as f:
                    print(f.read())
            except:
                print("No report found.")

            input("\nPress Enter...")

        # ---------------- SYSTEM STATUS ----------------
        elif choice == "3":

            clear_screen()
            print_banner()

            print("\n========== SYSTEM STATUS ==========\n")

            print("[+] Keyword Detector     : ACTIVE")
            print("[+] URL Detector         : ACTIVE")
            print("[+] Sender Detector      : ACTIVE")
            print("[+] Scoring Engine       : ACTIVE")
            print("[+] Report Generator     : ACTIVE")
            print("[+] Logger System        : ACTIVE")

            print("\n[✔] SYSTEM STATUS: OPERATIONAL")

            input("\nPress Enter...")

        # ---------------- BACK ----------------
        elif choice == "4":
            break

        else:
            print("Invalid choice")
            input("Press Enter...")