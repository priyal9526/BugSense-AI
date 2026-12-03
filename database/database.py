
import sqlite3

from pathlib import Path


# =====================================
# STEP 1: DATABASE PATH
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_PATH = BASE_DIR / "database" / "bugsense.db"


# =====================================
# STEP 2: DATABASE CONNECTION
# =====================================

def get_connection():

    connection = sqlite3.connect(DATABASE_PATH)

    connection.row_factory = sqlite3.Row

    return connection


# =====================================
# STEP 3: CREATE DATABASE TABLES
# =====================================

def create_tables():

    connection = get_connection()

    cursor = connection.cursor()

    # Users Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (

            user_id INTEGER PRIMARY KEY AUTOINCREMENT,

            username TEXT NOT NULL UNIQUE,

            email TEXT NOT NULL UNIQUE,

            password TEXT NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
    """)

    # Error History Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS error_history (

            error_id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER,

            error_message TEXT NOT NULL,

            error_type TEXT,

            predicted_error TEXT,

            confidence REAL,

            line_number TEXT,

            file_name TEXT,

            recommended_solution TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (user_id)
            REFERENCES users(user_id)

        )
    """)

    connection.commit()

    connection.close()

    print("Database Tables Created Successfully!")


# =====================================
# STEP 4: DATABASE VERIFICATION
# =====================================

def verify_database():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type='table'
    """)

    tables = cursor.fetchall()

    print("\nDatabase Tables:")

    for table in tables:

        print("-", table["name"])

    connection.close()


# =====================================
# STEP 5: MAIN PROGRAM
# =====================================

if __name__ == "__main__":

    print("=" * 50)

    print("BUGSENSE AI - DATABASE SETUP")

    print("=" * 50)

    create_tables()

    verify_database()

    print("\nDatabase Location:")

    print(DATABASE_PATH)

    print("\n" + "=" * 50)

    print("STEP 12 COMPLETED SUCCESSFULLY")

    print("=" * 50)
