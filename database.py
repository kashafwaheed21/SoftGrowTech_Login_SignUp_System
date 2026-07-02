"""
database.py
Handles reading and writing user data.
"""

import json
import os

DATABASE_FILE = "users.json"


def load_users():
    """
    Load all users from users.json.
    Returns an empty list if the file doesn't exist.
    """

    if not os.path.exists(DATABASE_FILE):
        return []

    try:
        with open(DATABASE_FILE, "r") as file:
            users = json.load(file)
            return users

    except json.JSONDecodeError:
        return []


def save_users(users):
    """
    Save all users to users.json.
    """

    with open(DATABASE_FILE, "w") as file:
        json.dump(users, file, indent=4)