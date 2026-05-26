from utils import *
from analyzer import analyze_message
from dashboard import show_dashboard


def main():

    while True:

        clear_screen()
        print_banner()

        print("\n[1] Analyze Message")
        print("[2] Dashboard")
        print("[3] Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":
            clear_screen()
            print_banner()
            analyze_message()
            input("\nPress Enter...")

        elif choice == "2":
            clear_screen()
            print_banner()
            show_dashboard()

        elif choice == "3":
            print("Exiting...")
            break

        else:
            print("Invalid choice")
            input()
            

if __name__ == "__main__":
    main()