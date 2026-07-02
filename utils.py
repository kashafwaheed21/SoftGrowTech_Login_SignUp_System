"""
utils.py
Helper functions for validation and security.
"""

import hashlib
import re


# ===========================
# PASSWORD HASHING
# ===========================

def hash_password(password):
    """
    Convert a password into a secure SHA-256 hash.
    """
    return hashlib.sha256(password.encode()).hexdigest()


def verify_password(password, stored_hash):
    """
    Verify that the entered password matches the stored hash.
    """
    return hash_password(password) == stored_hash


# ===========================
# EMAIL VALIDATION
# ===========================

def is_valid_email(email):
    """
    Check if the email format is valid.
    """

    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

    return re.match(pattern, email) is not None


# ===========================
# USERNAME VALIDATION
# ===========================

def is_valid_username(username):
    """
    Username must be at least 4 characters.
    """

    return len(username) >= 4


# ===========================
# PASSWORD STRENGTH
# ===========================

def is_strong_password(password):
    """
    Password Rules:
    ✔ At least 8 characters
    ✔ One uppercase letter
    ✔ One lowercase letter
    ✔ One number
    ✔ One special character
    """

    if len(password) < 8:
        return False

    if not re.search(r"[A-Z]", password):
        return False

    if not re.search(r"[a-z]", password):
        return False

    if not re.search(r"[0-9]", password):
        return False

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False

    return True