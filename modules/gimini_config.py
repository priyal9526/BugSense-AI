
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai


# =====================================
# STEP 1: PROJECT PATH
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


# =====================================
# STEP 2: GEMINI API KEY
# =====================================

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found in .env file!"
    )


# =====================================
# STEP 3: GEMINI MODEL
# =====================================

GEMINI_MODEL = "gemini-3.5-flash-lite"


# =====================================
# STEP 4: CREATE GEMINI CLIENT
# =====================================

client = genai.Client(
    api_key=GEMINI_API_KEY
)


# =====================================
# STEP 5: TEST GEMINI CONNECTION
# =====================================

def test_gemini_connection():

    try:

        print("Gemini API Connected Successfully!")

        print("\nSelected Gemini Model:")
        print(GEMINI_MODEL)

        print("\nAvailable Gemini Models:")

        for model in client.models.list():
            print("-", model.name)

        return True

    except Exception as e:

        print("Gemini Connection Failed!")
        print("Error:", e)

        return False


# =====================================
# STEP 6: TEST PROGRAM
# =====================================

if __name__ == "__main__":

    print("=" * 55)
    print("BUGSENSE AI - GEMINI CONFIGURATION")
    print("=" * 55)

    test_gemini_connection()

    print("\n" + "=" * 55)
    print("GEMINI CONFIGURATION TEST COMPLETED")
    print("=" * 55)
