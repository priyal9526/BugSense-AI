
import pandas as pd

from pathlib import Path
from sklearn.metrics.pairwise import cosine_similarity

import joblib


# =====================================
# STEP 1: PROJECT PATH
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

dataset_path = BASE_DIR / "dataset" / "python_errors_cleaned.csv"

vectorizer_path = BASE_DIR / "models" / "tfidf_vectorizer.pkl"


# =====================================
# STEP 2: LOAD DATASET
# =====================================

df = pd.read_csv(dataset_path)

vectorizer = joblib.load(vectorizer_path)

print("Dataset Loaded Successfully!")


# =====================================
# STEP 3: VECTORIZE DATASET
# =====================================

dataset_text = df["cleaned_error_message"].astype(str)

dataset_vectors = vectorizer.transform(dataset_text)


# =====================================
# STEP 4: SIMILARITY SEARCH
# =====================================

def find_similar_errors(error_text, top_n=5):

    query_vector = vectorizer.transform([error_text])

    similarities = cosine_similarity(
        query_vector,
        dataset_vectors
    ).flatten()

    results = df.copy()

    results["similarity_score"] = similarities

    results = results.sort_values(
        by="similarity_score",
        ascending=False
    )

    results = results.drop_duplicates(
        subset=["cleaned_error_message"]
    )

    return results.head(top_n)[
        [
            "error_message",
            "error_type",
            "solution",
            "similarity_score"
        ]
    ]


# =====================================
# STEP 5: TEST SIMILARITY SEARCH
# =====================================

if __name__ == "__main__":

    sample_error = "name username is not defined"

    similar_errors = find_similar_errors(sample_error)

    print("\n" + "=" * 55)
    print("BUGSENSE AI - SIMILAR ERROR SEARCH")
    print("=" * 55)

    print(similar_errors.to_string(index=False))

    print("\n" + "=" * 55)
    print("STEP 10 TEST COMPLETED")
    print("=" * 55)
