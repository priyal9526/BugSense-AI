
import sqlite3
import hashlib
import secrets
import hmac
import re

from pathlib import Path
import sys


# =====================================
# STEP 1: PROJECT PATH
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(BASE_DIR))

from database.database import get_connection


# =====================================
# STEP 2: PASSWORD HASHING
# =====================================

def hash_password(password):

    salt = secrets.token_hex(16)

    iterations = 200000

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        iterations
    ).hex()

    return f"pbkdf2_sha256${iterations}${salt}${password_hash}"


# =====================================
# STEP 3: VERIFY PASSWORD
# =====================================

def verify_password(password, stored_password):

    try:

        algorithm, iterations, salt, saved_hash = (
            stored_password.split("$")
        )

        if algorithm != "pbkdf2_sha256":
            return False

        calculated_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt.encode("utf-8"),
            int(iterations)
        ).hex()

        return hmac.compare_digest(
            calculated_hash,
            saved_hash
        )

    except (ValueError, TypeError):

        return False


# =====================================
# STEP 4: USER REGISTRATION
# =====================================

def register_user(username, email, password):

    username = username.strip()

    email = email.strip().lower()

    if not username or not email or not password:

        return False, "All fields are required!"

    if len(password) < 8:

        return False, "Password must contain at least 8 characters!"

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):

        return False, "Please enter a valid email address!"

    connection = get_connection()

    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO users (username, email, password)
            VALUES (?, ?, ?)
            """,
            (
                username,
                email,
                hash_password(password)
            )
        )

        connection.commit()

        return True, "Registration Successful!"

    except sqlite3.IntegrityError:

        return False, "Username or email already exists!"

    finally:

        connection.close()


# =====================================
# STEP 5: USER LOGIN
# =====================================

def login_user(username, password):

    username = username.strip()

    if not username or not password:

        return False, "Username and password are required!"

    connection = get_connection()

    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            SELECT user_id, username, email, password
            FROM users
            WHERE username = ?
            """,
            (username,)
        )

        user = cursor.fetchone()

        if user is None:

            return False, "Invalid username or password!"

        if verify_password(password, user["password"]):

            return True, {
                "user_id": user["user_id"],
                "username": user["username"],
                "email": user["email"]
            }

        return False, "Invalid username or password!"

    finally:

        connection.close()


# =====================================
# STEP 6: TEST PROGRAM
# =====================================

if __name__ == "__main__":

    print("=" * 50)

    print("BUGSENSE AI - USER AUTHENTICATION")

    print("=" * 50)

    print("\n1. Register User")
    print("2. Login User")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":

        print("\n----- USER REGISTRATION -----")

        username = input("Enter Username: ")

        email = input("Enter Email: ")

        password = input("Enter Password: ")

        success, result = register_user(
            username,
            email,
            password
        )

        print("\nResult:", result)

    elif choice == "2":

        print("\n----- USER LOGIN -----")

        username = input("Enter Username: ")

        password = input("Enter Password: ")

        success, result = login_user(
            username,
            password
        )

        if success:

            print("\nLogin Successful!")

            print("User ID:", result["user_id"])

            print("Username:", result["username"])

            print("Email:", result["email"])

        else:

            print("\nLogin Failed:", result)

    else:

        print("\nInvalid Choice!")

    print("\n" + "=" * 50)

    print("STEP 13 TEST COMPLETED")

    print("=" * 50)
