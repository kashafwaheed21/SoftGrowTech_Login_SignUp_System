# ==========================================
# Login & Signup System
# Main File
# ==========================================
from auth import signup, login

def show_menu():
    """Display the main menu."""

    print("\n" + "=" * 45)
    print("      LOGIN & SIGNUP SYSTEM")
    print("=" * 45)
    print("1. Sign Up")
    print("2. Login")
    print("3. Exit")
    print("=" * 45)

def main():
    """Main program loop."""

    while True:

        show_menu()

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            signup()

        elif choice == "2":
            login()

        elif choice == "3":
            print("\nThank you for using the system.")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice! Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()