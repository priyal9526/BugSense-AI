
import pandas as pd
from pathlib import Path
import sys


# =====================================
# STEP 1: PROJECT PATH
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

MODULES_DIR = BASE_DIR / "modules"

sys.path.insert(0, str(MODULES_DIR))


# =====================================
# STEP 2: IMPORT SIMILARITY SEARCH
# =====================================

from similarity_search import find_similar_errors


# =====================================
# STEP 3: SOLUTION RECOMMENDER
# =====================================

def recommend_solutions(error_text, top_n=3):

    if not error_text or not error_text.strip():
        return []

    # Find similar errors
    similar_errors = find_similar_errors(
        error_text,
        top_n=top_n
    )

    # Check results
    if similar_errors.empty:
        return []

    recommendations = []

    # Extract solutions
    for _, row in similar_errors.iterrows():

        recommendation = {
            "error_type": row["error_type"],
            "error_message": row["error_message"],
            "solution": row["solution"],
            "similarity": round(
                float(row["similarity_score"]) * 100, 2
            )
        }

        recommendations.append(recommendation)

    return recommendations


# =====================================
# STEP 4: DISPLAY RECOMMENDATIONS
# =====================================

def display_recommendations(results):

    if not results:

        print("\nNo similar solutions found.")

        return

    for index, result in enumerate(results, start=1):

        print(f"\nRecommendation {index}")

        print("-" * 45)

        print("Error Type:", result["error_type"])

        print("Similar Error:", result["error_message"])

        print("Solution:", result["solution"])

        print("Similarity:", result["similarity"], "%")


# =====================================
# STEP 5: TEST PROGRAM
# =====================================

if __name__ == "__main__":

    sample_error = "name username is not defined"

    print("=" * 55)

    print("BUGSENSE AI - SOLUTION RECOMMENDATION")

    print("=" * 55)

    print("\nInput Error:")

    print(sample_error)

    # Generate recommendations
    results = recommend_solutions(
        sample_error,
        top_n=3
    )

    # Display results
    display_recommendations(results)

    print("\n" + "=" * 55)

    print("STEP 11 TEST COMPLETED")

    print("=" * 55)
