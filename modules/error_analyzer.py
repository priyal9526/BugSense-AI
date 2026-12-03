
import re


# =====================================
# STEP 1: ERROR ANALYZER FUNCTION
# =====================================

def analyze_error(error_text):

    error_text = error_text.strip()

    if not error_text:
        return {
            "error_type": "Unknown",
            "error_message": "No error provided",
            "line_number": "Not Found",
            "file_name": "Not Found"
        }

    # =====================================
    # STEP 2: SUPPORTED ERROR TYPES
    # =====================================

    error_types = [
        "NameError",
        "TypeError",
        "IndexError",
        "KeyError",
        "ValueError",
        "ZeroDivisionError",
        "FileNotFoundError",
        "ModuleNotFoundError",
        "AttributeError",
        "SyntaxError"
    ]

    # =====================================
    # STEP 3: IDENTIFY ACTUAL ERROR
    # =====================================

    detected_error = "Unknown"
    error_message = "Message not found"

    lines = error_text.splitlines()

    # Read traceback from bottom to top.
    # The final exception line is normally at the bottom.

    for line in reversed(lines):

        line = line.strip()

        for error_type in error_types:

            pattern = (
                r"^" + re.escape(error_type) + r"\s*:"
            )

            if re.match(pattern, line):

                detected_error = error_type
                error_message = line
                break

        if detected_error != "Unknown":
            break

    # =====================================
    # STEP 4: EXTRACT LINE NUMBER
    # =====================================

    line_number = "Not Found"

    line_match = re.search(
        r'line\s+(\d+)',
        error_text
    )

    if line_match:
        line_number = line_match.group(1)

    # =====================================
    # STEP 5: EXTRACT FILE NAME
    # =====================================

    file_name = "Not Found"

    file_match = re.search(
        r'File "([^"]+)"',
        error_text
    )

    if file_match:
        file_name = file_match.group(1)

    # =====================================
    # STEP 6: RETURN RESULT
    # =====================================

    return {
        "error_type": detected_error,
        "error_message": error_message,
        "line_number": line_number,
        "file_name": file_name
    }


# =====================================
# STEP 7: TEST PROGRAM
# =====================================

if __name__ == "__main__":

    sample_error = """
    Traceback (most recent call last):
      File "test.py", line 25, in <module>
        print(data[0])
    TypeError: 'NoneType' object is not subscriptable
    """

    result = analyze_error(sample_error)

    print("=" * 50)
    print("BUGSENSE AI - PYTHON ERROR ANALYZER")
    print("=" * 50)

    for key, value in result.items():
        print(f"{key}: {value}")

    print("\n" + "=" * 50)
    print("ERROR ANALYZER TEST COMPLETED")
    print("=" * 50)
