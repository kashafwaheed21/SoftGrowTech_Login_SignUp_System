from tkinter import messagebox
import customtkinter as ctk

from database import load_users, save_users
from utils import (
    hash_password,
    verify_password,
    is_valid_email,
    is_valid_username,
    is_strong_password
)

# -----------------------------
# Window Settings
# -----------------------------
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

# -----------------------------
# Main Window
# -----------------------------
app = ctk.CTk()
app.title("Login & Signup System")
app.geometry("600x450")
app.resizable(False, False)


# ============================================================
# SIGNUP WINDOW
# ============================================================

def open_signup():

    signup_window = ctk.CTkToplevel(app)
    signup_window.title("Create Account")
    signup_window.geometry("500x600")
    signup_window.resizable(False, False)

    title = ctk.CTkLabel(
        signup_window,
        text="Create Account",
        font=("Arial", 24, "bold")
    )
    title.pack(pady=20)

    # -----------------------------
    # Full Name
    # -----------------------------
    ctk.CTkLabel(signup_window, text="Full Name").pack()

    full_name_entry = ctk.CTkEntry(
        signup_window,
        width=300
    )
    full_name_entry.pack(pady=5)

    # -----------------------------
    # Username
    # -----------------------------
    ctk.CTkLabel(signup_window, text="Username").pack()

    username_entry = ctk.CTkEntry(
        signup_window,
        width=300
    )
    username_entry.pack(pady=5)

    # -----------------------------
    # Email
    # -----------------------------
    ctk.CTkLabel(signup_window, text="Email").pack()

    email_entry = ctk.CTkEntry(
        signup_window,
        width=300
    )
    email_entry.pack(pady=5)

    # -----------------------------
    # Password
    # -----------------------------
    ctk.CTkLabel(signup_window, text="Password").pack()

    password_entry = ctk.CTkEntry(
        signup_window,
        width=300,
        show="*"
    )
    password_entry.pack(pady=5)

    # -----------------------------
    # Confirm Password
    # -----------------------------
    ctk.CTkLabel(signup_window, text="Confirm Password").pack()

    confirm_entry = ctk.CTkEntry(
        signup_window,
        width=300,
        show="*"
    )
    confirm_entry.pack(pady=5)

    # =====================================================
    # SHOW PASSWORD
    # =====================================================

    show_password = ctk.BooleanVar(value=False)

    def toggle_password():

        if show_password.get():

            password_entry.configure(show="")
            confirm_entry.configure(show="")

        else:

            password_entry.configure(show="*")
            confirm_entry.configure(show="*")

    checkbox = ctk.CTkCheckBox(
        signup_window,
        text="Show Password",
        variable=show_password,
        command=toggle_password
    )

    checkbox.pack(pady=10)

    # =====================================================
    # CREATE ACCOUNT
    # =====================================================

    def create_account():

        full_name = full_name_entry.get().strip()
        username = username_entry.get().strip()
        email = email_entry.get().strip()
        password = password_entry.get()
        confirm_password = confirm_entry.get()

        if not full_name or not username or not email or not password or not confirm_password:

            messagebox.showerror(
                "Error",
                "Please fill all fields."
            )
            return

        if not is_valid_username(username):

            messagebox.showerror(
                "Error",
                "Username must be at least 4 characters."
            )
            return

        if not is_valid_email(email):

            messagebox.showerror(
                "Error",
                "Invalid Email Address."
            )
            return

        if not is_strong_password(password):

            messagebox.showerror(
                "Weak Password",
                "Password must contain:\n\n"
                "• 8 characters\n"
                "• Uppercase\n"
                "• Lowercase\n"
                "• Number\n"
                "• Special Character"
            )
            return

        if password != confirm_password:

            messagebox.showerror(
                "Error",
                "Passwords do not match."
            )
            return

        users = load_users()

        for user in users:

            if user["username"].lower() == username.lower():

                messagebox.showerror(
                    "Error",
                    "Username already exists."
                )
                return

        new_user = {

            "full_name": full_name,
            "username": username,
            "email": email,
            "password": hash_password(password)

        }

        users.append(new_user)

        save_users(users)

        messagebox.showinfo(
            "Success",
            "Account Created Successfully!"
        )

        signup_window.destroy()

    create_button = ctk.CTkButton(

        signup_window,

        text="Create Account",

        width=250,

        command=create_account

    )

    create_button.pack(pady=15)

    back_button = ctk.CTkButton(

        signup_window,

        text="Back",

        width=250,

        command=signup_window.destroy

    )

    back_button.pack()
    # ============================================================
# LOGIN WINDOW
# ============================================================

def open_login():

    login_window = ctk.CTkToplevel(app)
    login_window.title("Login")
    login_window.geometry("500x450")
    login_window.resizable(False, False)

    # -----------------------------
    # Title
    # -----------------------------
    title = ctk.CTkLabel(
        login_window,
        text="Login",
        font=("Arial", 24, "bold")
    )
    title.pack(pady=20)

    # -----------------------------
    # Username
    # -----------------------------
    ctk.CTkLabel(login_window, text="Username").pack()

    username_entry = ctk.CTkEntry(
        login_window,
        width=300
    )
    username_entry.pack(pady=5)

    # -----------------------------
    # Password
    # -----------------------------
    ctk.CTkLabel(login_window, text="Password").pack()

    password_entry = ctk.CTkEntry(
        login_window,
        width=300,
        show="*"
    )
    password_entry.pack(pady=5)

    # -----------------------------
    # Show Password
    # -----------------------------
    show_password = ctk.BooleanVar(value=False)

    def toggle_password():

        if show_password.get():
            password_entry.configure(show="")
        else:
            password_entry.configure(show="*")

    checkbox = ctk.CTkCheckBox(
        login_window,
        text="Show Password",
        variable=show_password,
        command=toggle_password
    )

    checkbox.pack(pady=10)

    # -----------------------------
    # Login Function
    # -----------------------------
    def login_user():

        username = username_entry.get().strip()
        password = password_entry.get()

        if username == "" or password == "":
            messagebox.showerror(
                "Error",
                "Please enter username and password."
            )
            return

        users = load_users()

        for user in users:

            if user["username"].lower() == username.lower():

                if verify_password(password, user["password"]):

                    messagebox.showinfo(
                        "Login Successful",
                        f"🎉 Welcome, {user['full_name']}!"
                    )

                    login_window.destroy()
                    return

                else:

                    messagebox.showerror(
                        "Error",
                        "Incorrect Password."
                    )
                    return

        messagebox.showerror(
            "Error",
            "Username not found."
        )

    # -----------------------------
    # Login Button
    # -----------------------------
    login_button = ctk.CTkButton(
        login_window,
        text="Login",
        width=250,
        command=login_user
    )

    login_button.pack(pady=20)

    # -----------------------------
    # Back Button
    # -----------------------------
    back_button = ctk.CTkButton(
        login_window,
        text="Back",
        width=250,
        command=login_window.destroy
    )
    back_button.pack()

# ============================================================
# MAIN WINDOW
# ============================================================

# -----------------------------
# Title
# -----------------------------
title = ctk.CTkLabel(
    app,
    text="Login & Signup System",
    font=("Arial", 30, "bold")
)
title.pack(pady=30)

# -----------------------------
# Welcome Text
# -----------------------------
welcome = ctk.CTkLabel(
    app,
    text="Welcome to your Secure Login System",
    font=("Arial", 18)
)
welcome.pack(pady=10)

# -----------------------------
# Login Button
# -----------------------------
login_btn = ctk.CTkButton(
    app,
    text="🔑 Login",
    width=250,
    height=45,
    command=open_login
)

login_btn.pack(pady=10)

# -----------------------------
# Signup Button
# -----------------------------
signup_btn = ctk.CTkButton(
    app,
    text="📝 Create Account",
    width=250,
    height=45,
    command=open_signup
)

signup_btn.pack(pady=10)

# -----------------------------
# Exit Button
# -----------------------------
exit_btn = ctk.CTkButton(
    app,
    text="❌ Exit",
    width=250,
    height=45,
    fg_color="red",
    hover_color="darkred",
    command=app.destroy
)

exit_btn.pack(pady=20)

# -----------------------------
# Footer
# -----------------------------
footer = ctk.CTkLabel(
    app,
    text="Python Login & Signup System\nDeveloped by Kashaf",
    font=("Arial", 12)
)

footer.pack(side="bottom", pady=15)

# ============================================================
# START APPLICATION
# ============================================================

app.mainloop()

