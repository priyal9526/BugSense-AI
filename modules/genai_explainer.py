
from pathlib import Path
import sys

# =====================================
# STEP 1: PROJECT PATH
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(BASE_DIR))


# =====================================
# STEP 2: GEMINI CONFIG IMPORT
# =====================================

from modules.gimini_config import client, GEMINI_MODEL


# =====================================
# STEP 3: ERROR EXPLANATION
# =====================================

def explain_error(error_text):

    prompt = f"""
    You are a Python programming expert.

    Explain the following Python error in simple English.

    Error:
    {error_text}

    Provide the following details:

    1. Error Type
    2. What does this error mean?
    3. Why does this error occur?
    4. How can we fix this error?
    5. Provide a simple corrected code example.

    Keep the explanation beginner-friendly.
    """

    try:

        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )

        return response.text

    except Exception as e:

        return f"Gemini API Error: {str(e)}"


# =====================================
# STEP 4: TEST PROGRAM
# =====================================

if __name__ == "__main__":

    print("=" * 55)
    print("BUGSENSE AI - GENAI ERROR EXPLAINER")
    print("=" * 55)

    test_error = "NameError: name 'username' is not defined"

    print("\nOriginal Error:")
    print(test_error)

    print("\nGenerating AI Explanation...\n")

    explanation = explain_error(test_error)

    print("----- GEMINI AI EXPLANATION -----")
    print(explanation)

    print("\n" + "=" * 55)
    print("STEP 16 TEST COMPLETED")
    print("=" * 55)
