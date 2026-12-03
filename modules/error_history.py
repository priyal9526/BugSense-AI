
from pathlib import Path
import sys


# =====================================
# STEP 1: PROJECT PATH
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(BASE_DIR))

from database.database import get_connection


# =====================================
# STEP 2: SAVE ERROR HISTORY
# =====================================

def save_error_history(
    user_id,
    error_message,
    error_type,
    predicted_error,
    confidence,
    line_number,
    file_name,
    recommended_solution
):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO error_history (
            user_id,
            error_message,
            error_type,
            predicted_error,
            confidence,
            line_number,
            file_name,
            recommended_solution
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            user_id,
            error_message,
            error_type,
            predicted_error,
            confidence,
            str(line_number),
            file_name,
            recommended_solution
        )
    )

    connection.commit()

    error_id = cursor.lastrowid

    connection.close()

    return error_id


# =====================================
# STEP 3: VIEW USER ERROR HISTORY
# =====================================

def get_user_error_history(user_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM error_history
        WHERE user_id = ?
        ORDER BY created_at DESC
        """,
        (user_id,)
    )

    records = cursor.fetchall()

    connection.close()

    return records


# =====================================
# STEP 4: SEARCH ERROR BY ID
# =====================================

def search_error_by_id(error_id, user_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM error_history
        WHERE error_id = ? AND user_id = ?
        """,
        (error_id, user_id)
    )

    record = cursor.fetchone()

    connection.close()

    return record


# =====================================
# STEP 5: DELETE ERROR HISTORY
# =====================================

def delete_error_history(error_id, user_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        DELETE FROM error_history
        WHERE error_id = ? AND user_id = ?
        """,
        (error_id, user_id)
    )

    connection.commit()

    deleted = cursor.rowcount > 0

    connection.close()

    return deleted


# =====================================
# STEP 6: TEST PROGRAM
# =====================================

if __name__ == "__main__":

    print("=" * 55)

    print("BUGSENSE AI - ERROR HISTORY MANAGEMENT")

    print("=" * 55)

    user_id = 1

    # Save test error
    error_id = save_error_history(
        user_id=user_id,
        error_message="name 'username' is not defined",
        error_type="NameError",
        predicted_error="NameError",
        confidence=70.63,
        line_number=5,
        file_name="test.py",
        recommended_solution=(
            "Check whether the variable is defined "
            "before using it."
        )
    )

    print("\nError Saved Successfully!")

    print("Error ID:", error_id)

    # View history
    print("\n----- USER ERROR HISTORY -----")

    records = get_user_error_history(user_id)

    for record in records:

        print("\nError ID:", record["error_id"])

        print("Error Type:", record["error_type"])

        print("Error Message:", record["error_message"])

        print("Predicted Error:", record["predicted_error"])

        print("Confidence:", record["confidence"], "%")

    # Search history
    print("\n----- SEARCH ERROR -----")

    searched_error = search_error_by_id(
        error_id,
        user_id
    )

    if searched_error:

        print("Error Found Successfully!")

        print("Error ID:", searched_error["error_id"])

    # Delete test record
    print("\n----- DELETE ERROR -----")

    deleted = delete_error_history(
        error_id,
        user_id
    )

    if deleted:

        print("Test Error Deleted Successfully!")

    print("\n" + "=" * 55)

    print("STEP 14 TEST COMPLETED")

    print("=" * 55)
