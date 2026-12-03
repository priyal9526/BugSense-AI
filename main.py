
import streamlit as st

from modules.error_classifier import classify_error
from modules.solution_recommender import recommend_solutions
from modules.genai_explainer import explain_error

from modules.error_history import (
    save_error_history,
    get_user_error_history
)


# =====================================
# STEP 1: PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="BugSense AI",
    page_icon="🐞",
    layout="wide"
)

USER_ID = 1


# =====================================
# STEP 2: SIDEBAR
# =====================================

st.sidebar.title("🐞 BugSense AI")
st.sidebar.write("Smart Code Error Assistant")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Error Analysis",
        "Error History",
        "About Project"
    ]
)


# =====================================
# STEP 3: DASHBOARD
# =====================================

if menu == "Dashboard":

    st.title("🐞 BugSense AI")
    st.subheader("Welcome to BugSense AI!")

    st.write(
        "An intelligent Python error detection "
        "and explanation system."
    )

    st.write(
        "Uses Machine Learning, NLP and Generative AI "
        "to identify errors and suggest solutions."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric("Supported Error Types", "10")
    col2.metric("AI Technology", "Gemini AI")
    col3.metric("ML Algorithm", "Logistic Regression")

    st.divider()

    st.subheader("Project Features")

    st.info("🔍 Python Error Detection")
    st.info("🤖 Machine Learning Classification")
    st.info("📚 Similar Error Search")
    st.info("💡 Solution Recommendations")
    st.info("🧠 Gemini AI Explanation")
    st.info("📁 Automatic Error History")


# =====================================
# STEP 4: ERROR ANALYSIS
# =====================================

elif menu == "Error Analysis":

    st.title("🔍 Python Error Analysis")

    st.write(
        "Paste your Python error below to analyze it."
    )

    error_text = st.text_area(
        "Enter Python Error",
        placeholder="Paste your Python traceback here...",
        height=200
    )

    if st.button("Analyze Error", use_container_width=True):

        if not error_text.strip():

            st.warning("Please enter a Python error first.")

        else:

            try:

                with st.spinner("Analyzing Python Error..."):

                    # MACHINE LEARNING CLASSIFICATION
                    result = classify_error(error_text)

                    # SIMILAR ERROR RECOMMENDATIONS
                    recommendations = recommend_solutions(
                        error_text,
                        top_n=3
                    )

                    # GEMINI AI EXPLANATION
                    explanation = explain_error(error_text)

                # =====================================
                # SAVE ERROR IN DATABASE
                # =====================================

                recommended_solution = (
                    recommendations[0]["solution"]
                    if recommendations
                    else "No recommendation available."
                )

                error_id = save_error_history(
                    user_id=USER_ID,
                    error_message=result["error_message"],
                    error_type=result["detected_error"],
                    predicted_error=result["predicted_error"],
                    confidence=result["confidence"],
                    line_number=result["line_number"],
                    file_name=result["file_name"],
                    recommended_solution=recommended_solution
                )

                st.success("Error Analysis Completed!")

                st.success(
                    f"Error History Saved Successfully! "
                    f"Error ID: {error_id}"
                )

                # =====================================
                # MACHINE LEARNING RESULTS
                # =====================================

                st.divider()

                st.subheader(
                    "1. Machine Learning Results"
                )

                col1, col2 = st.columns(2)

                col1.metric(
                    "Detected Error",
                    result["detected_error"]
                )

                col2.metric(
                    "Final Predicted Error",
                    result["predicted_error"]
                )

                st.write(
                    f"**Final Detection Confidence:** "
                    f"{result['confidence']}%"
                )

                st.write(
                    f"**Original ML Prediction:** "
                    f"{result['model_prediction']}"
                )

                st.write(
                    f"**Original ML Confidence:** "
                    f"{result['model_confidence']}%"
                )

                st.write(
                    f"**Prediction Source:** "
                    f"{result['prediction_source']}"
                )

                st.write(
                    f"**Line Number:** "
                    f"{result['line_number']}"
                )

                st.write(
                    f"**File Name:** "
                    f"{result['file_name']}"
                )

                # =====================================
                # SIMILAR ERRORS
                # =====================================

                st.divider()

                st.subheader(
                    "2. Similar Errors & Solutions"
                )

                if recommendations:

                    for index, recommendation in enumerate(
                        recommendations,
                        start=1
                    ):

                        with st.expander(
                            f"Recommendation {index}"
                        ):

                            st.write(
                                "**Error Type:**",
                                recommendation["error_type"]
                            )

                            st.write(
                                "**Similar Error:**",
                                recommendation["error_message"]
                            )

                            st.write(
                                "**Solution:**",
                                recommendation["solution"]
                            )

                            similarity = recommendation.get(
                                "similarity_score",
                                recommendation.get("similarity", 0)
                            )

                            st.write(
                                "**Similarity:**",
                                f"{float(similarity) * 100:.2f}%"
                            )

                else:

                    st.info("No similar errors found.")

                # =====================================
                # GEMINI AI EXPLANATION
                # =====================================

                st.divider()

                st.subheader(
                    "3. Gemini AI Explanation"
                )

                if explanation:

                    st.markdown(explanation)

                else:

                    st.warning(
                        "Gemini AI could not generate an explanation."
                    )

            except Exception as e:

                st.error("Error Analysis Failed!")
                st.exception(e)


# =====================================
# STEP 5: ERROR HISTORY
# =====================================

elif menu == "Error History":

    st.title("📚 Error History")

    try:

        records = get_user_error_history(USER_ID)

        if records:

            st.success(
                f"Total Saved Errors: {len(records)}"
            )

            for record in records:

                with st.expander(
                    f"Error ID: {record['error_id']} - "
                    f"{record['error_type']}"
                ):

                    st.write(
                        "**Error Message:**",
                        record["error_message"]
                    )

                    st.write(
                        "**Detected Error:**",
                        record["error_type"]
                    )

                    st.write(
                        "**Final Predicted Error:**",
                        record["predicted_error"]
                    )

                    st.write(
                        "**Final Detection Confidence:**",
                        f"{record['confidence']}%"
                    )

                    st.write(
                        "**Line Number:**",
                        record["line_number"]
                    )

                    st.write(
                        "**File Name:**",
                        record["file_name"]
                    )

                    st.write(
                        "**Recommended Solution:**",
                        record["recommended_solution"]
                    )

                    st.caption(
                        f"Created At: {record['created_at']}"
                    )

        else:

            st.info(
                "No error history found. "
                "Analyze a Python error to save its history."
            )

    except Exception as e:

        st.error("Unable to load error history.")
        st.exception(e)


# =====================================
# STEP 6: ABOUT PROJECT
# =====================================

elif menu == "About Project":

    st.title("ℹ️ About BugSense AI")

    st.write("""
    BugSense AI is a Smart Code Error Assistant.

    Technologies Used:

    - Python
    - Machine Learning
    - Natural Language Processing
    - TF-IDF
    - Logistic Regression
    - SQLite Database
    - Google Gemini API
    - Streamlit
    - Plotly
    """)

    st.success(
        "Developed using Python and Artificial Intelligence."
    )
