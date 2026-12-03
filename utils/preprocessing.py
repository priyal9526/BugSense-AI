
import pandas as pd
import matplotlib.pyplot as plt
import re
from pathlib import Path


# =====================================
# STEP 1: LOAD DATASET
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

dataset_path = BASE_DIR / "dataset" / "python_errors.csv"

df = pd.read_csv(dataset_path)

print("=" * 50)
print("BUGSENSE AI - DATA PREPROCESSING")
print("=" * 50)


# =====================================
# STEP 2: BASIC DATA INFORMATION
# =====================================

print("\nOriginal Dataset Information")

print("Total Records:", len(df))

print("Columns:", list(df.columns))

print("\nFirst 5 Records:")

print(df.head())


# =====================================
# STEP 3: CHECK MISSING VALUES
# =====================================

print("\nMissing Values:")

print(df.isnull().sum())


# =====================================
# STEP 4: REMOVE MISSING RECORDS
# =====================================

df = df.dropna(
    subset=["error_message", "error_type", "solution"]
).copy()


# =====================================
# STEP 5: TEXT PREPROCESSING
# =====================================

def clean_text(text):

    text = str(text)

    # Convert into lowercase
    text = text.lower()

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    # Remove unnecessary special characters
    text = re.sub(r"[^a-z0-9_.' ]", " ", text)

    # Remove extra spaces again
    text = re.sub(r"\s+", " ", text)

    return text.strip()


df["cleaned_error_message"] = (
    df["error_message"].apply(clean_text)
)


# =====================================
# STEP 6: CHECK DUPLICATES
# =====================================

print("\nDuplicate Records:")

duplicate_count = df.duplicated(
    subset=["cleaned_error_message", "error_type"]
).sum()

print("Total Duplicates:", duplicate_count)

# Remove exact duplicate error examples
df = df.drop_duplicates(
    subset=["cleaned_error_message", "error_type"]
).copy()


# =====================================
# STEP 7: DATASET INFORMATION
# =====================================

print("\nCleaned Dataset Information")

print("Total Records:", len(df))

print("Total Error Categories:",
      df["error_type"].nunique())

print("\nError Categories:")

print(df["error_type"].unique())


# =====================================
# STEP 8: ERROR CATEGORY COUNT
# =====================================

error_counts = df["error_type"].value_counts()

print("\nError Category Distribution:")

print(error_counts)


# =====================================
# STEP 9: SAVE CLEANED DATASET
# =====================================

cleaned_path = (
    BASE_DIR / "dataset" / "python_errors_cleaned.csv"
)

df.to_csv(cleaned_path, index=False)

print("\nCleaned Dataset Saved Successfully!")


# =====================================
# STEP 10: VISUALIZE DATA
# =====================================

plt.figure(figsize=(12, 6))

error_counts.plot(
    kind="bar",
    edgecolor="black"
)

plt.title("BugSense AI - Error Category Distribution")

plt.xlabel("Error Type")

plt.ylabel("Number of Records")

plt.xticks(rotation=45)

plt.tight_layout()


# Save chart
chart_path = (
    BASE_DIR / "dataset" / "error_distribution.png"
)

plt.savefig(chart_path)

print("Chart Saved Successfully!")

plt.show()


# =====================================
# FINAL SUMMARY
# =====================================

print("\n" + "=" * 50)

print("DATA PREPROCESSING COMPLETED")

print("=" * 50)

print("Original Records:", 500)

print("Final Records:", len(df))

print("Total Categories:", df["error_type"].nunique())

print("Cleaned File:", cleaned_path)

print("Chart File:", chart_path)
