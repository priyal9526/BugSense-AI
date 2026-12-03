
import pandas as pd
import joblib

from pathlib import Path

from sklearn.model_selection import train_test_split

from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import accuracy_score


# =====================================
# STEP 1: PROJECT PATH
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

dataset_path = BASE_DIR / "dataset" / "python_errors_cleaned.csv"

model_path = BASE_DIR / "models" / "error_classifier.pkl"

vectorizer_path = BASE_DIR / "models" / "tfidf_vectorizer.pkl"


# =====================================
# STEP 2: LOAD DATASET
# =====================================

df = pd.read_csv(dataset_path)

print("=" * 50)
print("BUGSENSE AI - MODEL TRAINING")
print("=" * 50)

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
# STEP 5: TF-IDF VECTORIZATION
# =====================================

vectorizer = TfidfVectorizer(
    lowercase=True,
    max_features=1000,
    ngram_range=(1, 2)
)

X_train_tfidf = vectorizer.fit_transform(X_train)

X_test_tfidf = vectorizer.transform(X_test)


# =====================================
# STEP 6: CREATE ML MODEL
# =====================================

model = LogisticRegression(
    max_iter=1000,
    random_state=42
)


# =====================================
# STEP 7: TRAIN MODEL
# =====================================

print("\nTraining Machine Learning Model...")

model.fit(X_train_tfidf, y_train)

print("Model Training Completed!")


# =====================================
# STEP 8: PREDICTION
# =====================================

y_pred = model.predict(X_test_tfidf)


# =====================================
# STEP 9: ACCURACY
# =====================================

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:")

print(f"{accuracy * 100:.2f}%")


# =====================================
# STEP 10: SAVE MODEL
# =====================================

joblib.dump(model, model_path)

joblib.dump(vectorizer, vectorizer_path)

print("\nModel Saved Successfully!")

print("Classifier:", model_path)

print("Vectorizer:", vectorizer_path)


# =====================================
# FINAL SUMMARY
# =====================================

print("\n" + "=" * 50)

print("STEP 5 COMPLETED SUCCESSFULLY")

print("=" * 50)
