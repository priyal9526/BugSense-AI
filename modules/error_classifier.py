
import joblib
from pathlib import Path

# =====================================
# STEP 1: IMPORT ERROR ANALYZER
# =====================================

try:
    from modules.error_analyzer import analyze_error
except ModuleNotFoundError:
    from error_analyzer import analyze_error


# =====================================
# STEP 2: PROJECT PATH
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

model_path = BASE_DIR / "models" / "error_classifier.pkl"
vectorizer_path = BASE_DIR / "models" / "tfidf_vectorizer.pkl"


# =====================================
# STEP 3: LOAD TRAINED MODEL
# =====================================

model = joblib.load(model_path)
vectorizer = joblib.load(vectorizer_path)


# =====================================
# STEP 4: CLASSIFICATION FUNCTION
# =====================================

def classify_error(error_text):

    # Analyze original traceback
    analysis = analyze_error(error_text)

    error_message = analysis["error_message"]

    if error_message == "Message not found":
        error_message = error_text.strip()

    # Convert text into TF-IDF format
    error_vector = vectorizer.transform([error_message])

    # Original ML prediction
    model_prediction = model.predict(error_vector)[0]

    probabilities = model.predict_proba(error_vector)[0]
    model_confidence = round(max(probabilities) * 100, 2)

    # =====================================
    # STEP 5: FINAL ERROR PREDICTION
    # =====================================

    detected_error = analysis["error_type"]

    if detected_error != "Unknown":
        predicted_error = detected_error
        confidence = 100.0
        prediction_source = "Traceback Error Detection"
    else:
        predicted_error = model_prediction
        confidence = model_confidence
        prediction_source = "Machine Learning Model"

    # =====================================
    # STEP 6: RETURN COMPLETE RESULT
    # =====================================

    return {
        "detected_error": detected_error,
        "predicted_error": predicted_error,
        "confidence": confidence,
        "model_prediction": model_prediction,
        "model_confidence": model_confidence,
        "prediction_source": prediction_source,
        "error_message": analysis["error_message"],
        "line_number": analysis["line_number"],
        "file_name": analysis["file_name"]
    }


# =====================================
# STEP 7: TEST CLASSIFIER
# =====================================

if __name__ == "__main__":

    sample_error = """
    Traceback (most recent call last):
      File "test.py", line 25, in <module>
        print(data[0])
    TypeError: 'NoneType' object is not subscriptable
    """

    result = classify_error(sample_error)

    print("=" * 55)
    print("BUGSENSE AI - ERROR CLASSIFICATION")
    print("=" * 55)

    for key, value in result.items():
        print(f"{key}: {value}")

    print("\n" + "=" * 55)
    print("CLASSIFIER TEST COMPLETED")
    print("=" * 55)
