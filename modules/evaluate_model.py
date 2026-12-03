
import pandas as pd
import joblib

from pathlib import Path

from sklearn.model_selection import train_test_split

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

import matplotlib.pyplot as plt


# =====================================
# STEP 1: PROJECT PATH
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

dataset_path = BASE_DIR / "dataset" / "python_errors_cleaned.csv"

model_path = BASE_DIR / "models" / "error_classifier.pkl"

vectorizer_path = BASE_DIR / "models" / "tfidf_vectorizer.pkl"

chart_path = BASE_DIR / "models" / "confusion_matrix.png"


# =====================================
# STEP 2: LOAD DATASET
# =====================================

print("=" * 55)
print("BUGSENSE AI - MODEL EVALUATION")
print("=" * 55)

df = pd.read_csv(dataset_path)

print("\nDataset Loaded Successfully!")

print("Total Records:", len(df))


# =====================================
# STEP 3: SELECT INPUT AND OUTPUT
# =====================================

X = df["cleaned_error_message"].astype(str)

y = df["error_type"]


# =====================================
# STEP 4: TRAIN TEST SPLIT
# =====================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nDataset Split Completed!")

print("Training Records:", len(X_train))

print("Testing Records:", len(X_test))


# =====================================
# STEP 5: LOAD TRAINED MODEL
# =====================================

model = joblib.load(model_path)

vectorizer = joblib.load(vectorizer_path)

print("\nTrained Model Loaded Successfully!")


# =====================================
# STEP 6: TRANSFORM TEST DATA
# =====================================

X_test_tfidf = vectorizer.transform(X_test)


# =====================================
# STEP 7: PREDICTION
# =====================================

y_pred = model.predict(X_test_tfidf)

print("\nPrediction Completed!")


# =====================================
# STEP 8: ACCURACY
# =====================================

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:")

print(f"{accuracy * 100:.2f}%")


# =====================================
# STEP 9: CLASSIFICATION REPORT
# =====================================

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        y_pred,
        zero_division=0
    )
)


# =====================================
# STEP 10: CONFUSION MATRIX
# =====================================

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=model.classes_
)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=model.classes_
)

display.plot(
    xticks_rotation=45,
    cmap="Blues"
)

plt.title("BugSense AI - Confusion Matrix")

plt.tight_layout()

plt.savefig(chart_path)

print("\nConfusion Matrix Saved Successfully!")

print("Location:", chart_path)

plt.show()


# =====================================
# FINAL SUMMARY
# =====================================

print("\n" + "=" * 55)

print("STEP 6 COMPLETED SUCCESSFULLY")

print("=" * 55)
