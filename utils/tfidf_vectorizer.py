
import pandas as pd
import joblib

from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer


# =====================================
# STEP 1: PROJECT PATH
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

dataset_path = BASE_DIR / "dataset" / "python_errors_cleaned.csv"

model_path = BASE_DIR / "models" / "tfidf_vectorizer.pkl"


# =====================================
# STEP 2: LOAD CLEANED DATASET
# =====================================

df = pd.read_csv(dataset_path)

print("=" * 50)
print("BUGSENSE AI - TF-IDF VECTORIZATION")
print("=" * 50)

print("\nDataset Loaded Successfully!")

print("Total Records:", len(df))


# =====================================
# STEP 3: SELECT TEXT COLUMN
# =====================================

X = df["cleaned_error_message"].astype(str)


# =====================================
# STEP 4: CREATE TF-IDF VECTORIZER
# =====================================

vectorizer = TfidfVectorizer(
    lowercase=True,
    max_features=1000,
    ngram_range=(1, 2)
)


# =====================================
# STEP 5: TRANSFORM TEXT
# =====================================

X_tfidf = vectorizer.fit_transform(X)


# =====================================
# STEP 6: DISPLAY INFORMATION
# =====================================

print("\nTF-IDF Transformation Completed!")

print("Total Documents:", X_tfidf.shape[0])

print("Total Features:", X_tfidf.shape[1])

print("Matrix Shape:", X_tfidf.shape)


# =====================================
# STEP 7: DISPLAY VOCABULARY
# =====================================

feature_names = vectorizer.get_feature_names_out()

print("\nFirst 20 Vocabulary Words:")

print(feature_names[:20])


# =====================================
# STEP 8: DISPLAY SAMPLE VECTOR
# =====================================

print("\nSample Error:")

print(X.iloc[0])

print("\nSample TF-IDF Vector:")

print(X_tfidf[0].toarray())


# =====================================
# STEP 9: SAVE VECTORIZER
# =====================================

joblib.dump(vectorizer, model_path)

print("\nTF-IDF Vectorizer Saved Successfully!")

print("Saved Location:", model_path)


# =====================================
# FINAL SUMMARY
# =====================================

print("\n" + "=" * 50)

print("STEP 4 COMPLETED SUCCESSFULLY")

print("=" * 50)
