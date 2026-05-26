import os
from datetime import datetime


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def print_banner():
    print("=" * 60)
    print(" PHISHING AWARENESS ANALYSIS TOOL")
    print("=" * 60)


def print_section(title):
    print("\n" + "=" * 40)
    print(title)
    print("=" * 40)


def loading_message(msg):
    print(f"\n[+] {msg}...")


def load_file_lines(path):

    try:
        if not os.path.isabs(path):
            base_dir = os.path.dirname(__file__)
            path = os.path.join(base_dir, "..", path)

        path = os.path.abspath(path)

        if not os.path.exists(path):
            return []

        with open(path, "r", encoding="utf-8") as f:
            return [line.strip() for line in f if line.strip()]

    except:
        return []