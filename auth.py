"""
auth.py
Handles user signup and login.
"""

from database import load_users, save_users

from utils import (
    hash_password,
    verify_password,
    is_valid_email,
    is_valid_username,
    is_strong_password
)


def signup():
    print("\n========== SIGN UP ==========")

    full_name = input("Full Name: ").strip()
    username = input("Username: ").strip()
    email = input("Email: ").strip()
    password = input("Password: ")
    confirm_password = input("Confirm Password: ")

    # Validate username
    if not is_valid_username(username):
        print("\n❌ Username must be at least 4 characters.")
        return

    # Validate email
    if not is_valid_email(email):
        print("\n❌ Invalid email address.")
        return

    # Validate password
    if not is_strong_password(password):
        print("\n❌ Weak password!")
        print("Password must contain:")
        print("- At least 8 characters")
        print("- One uppercase letter")
        print("- One lowercase letter")
        print("- One number")
        print("- One special character")
        return

    # Check password confirmation
    if password != confirm_password:
        print("\n❌ Passwords do not match.")
        return

    users = load_users()

    # Duplicate username check
    for user in users:
        if user["username"].lower() == username.lower():
            print("\n❌ Username already exists.")
            return

    # Save new user
    new_user = {
        "full_name": full_name,
        "username": username,
        "email": email,
        "password": hash_password(password)
    }

    users.append(new_user)
    save_users(users)

    print("\n✅ Account created successfully!")


def login():
    print("\n========== LOGIN ==========")

    username = input("Username: ").strip()
    password = input("Password: ")

    users = load_users()

    for user in users:

        if user["username"].lower() == username.lower():

            if verify_password(password, user["password"]):
                print(f"\n🎉 Welcome, {user['full_name']}!")
                return

            else:
                print("\n❌ Incorrect password.")
                return

    print("\n❌ Username not found.")