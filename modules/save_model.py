
import joblib

from pathlib import Path


# =====================================
# STEP 1: PROJECT PATH
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

model_path = BASE_DIR / "models" / "error_classifier.pkl"

vectorizer_path = BASE_DIR / "models" / "tfidf_vectorizer.pkl"

info_path = BASE_DIR / "models" / "model_info.txt"


# =====================================
# STEP 2: CHECK MODEL FILES
# =====================================

print("=" * 50)
print("BUGSENSE AI - MODEL SAVING")
print("=" * 50)

if not model_path.exists():
    raise FileNotFoundError("Classifier model not found!")

if not vectorizer_path.exists():
    raise FileNotFoundError("TF-IDF vectorizer not found!")

print("\nModel files found successfully!")


# =====================================
# STEP 3: LOAD SAVED FILES
# =====================================

model = joblib.load(model_path)

vectorizer = joblib.load(vectorizer_path)

print("\nClassifier Loaded Successfully!")

print("Vectorizer Loaded Successfully!")


# =====================================
# STEP 4: MODEL INFORMATION
# =====================================

model_info = f"""
BUGSENSE AI - TRAINED MODEL INFORMATION

Model Name: Logistic Regression

Vectorization: TF-IDF

Total Classes: {len(model.classes_)}

Error Classes:
{list(model.classes_)}

Classifier File:
{model_path}

Vectorizer File:
{vectorizer_path}

Model Status: Successfully Saved
"""


# =====================================
# STEP 5: SAVE MODEL INFORMATION
# =====================================

with open(info_path, "w", encoding="utf-8") as file:
    file.write(model_info)


# =====================================
# FINAL SUMMARY
# =====================================

print("\nModel Information Saved Successfully!")

print("Location:", info_path)

print("\n" + "=" * 50)
print("STEP 7 COMPLETED SUCCESSFULLY")
print("=" * 50)
