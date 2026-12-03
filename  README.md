# 🐞 BugSense AI – Smart Python Error Detection & Solution Assistant

## 📌 About the Project

BugSense AI is an AI-powered Python debugging assistant designed to help developers identify Python errors, classify error types, find similar errors, recommend solutions, and understand errors through Generative AI.

The project combines Machine Learning, Natural Language Processing (NLP), and Generative AI to make Python debugging easier.

## 🚀 Features

- Python Error Detection
- Machine Learning Error Classification
- TF-IDF Text Vectorization
- Similar Error Search
- Solution Recommendation Engine
- Gemini AI Error Explanation
- User Registration and Login
- Error History Management
- Admin Dashboard
- Error Analytics and Visualization
- Interactive Streamlit Interface

## 🧠 Supported Python Errors

1. NameError
2. TypeError
3. IndexError
4. KeyError
5. ValueError
6. ZeroDivisionError
7. FileNotFoundError
8. ModuleNotFoundError
9. AttributeError
10. SyntaxError

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core Programming |
| Machine Learning | Error Classification |
| NLP | Text Processing |
| TF-IDF | Text Vectorization |
| Scikit-learn | ML Model |
| Logistic Regression | Error Prediction |
| Cosine Similarity | Similar Error Search |
| Gemini API | AI Error Explanation |
| SQLite | Database Management |
| Streamlit | User Interface |
| Pandas | Data Processing |
| NumPy | Numerical Operations |
| Plotly | Data Visualization |
| Matplotlib | Charts and Evaluation |

## 📁 Project Structure

```text
BugSense_AI/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── database/
│   └── database.py
│
├── dataset/
│   ├── create_dataset.py
│   ├── python_errors.csv
│   ├── python_errors_cleaned.csv
│   └── error_distribution.png
│
├── models/
│   ├── tfidf_vectorizer.pkl
│   ├── error_classifier.pkl
│   ├── confusion_matrix.png
│   └── model_info.txt
│
├── modules/
│   ├── auth.py
│   ├── error_analyzer.py
│   ├── error_classifier.py
│   ├── similarity_search.py
│   ├── solution_recommender.py
│   ├── genai_explainer.py
│   ├── error_history.py
│   ├── train_model.py
│   ├── evaluate_model.py
│   └── save_model.py
│
├── admin/
│   └── admin_dashboard.py
│
└── utils/
    ├── preprocessing.py
    ├── helpers.py
    └── tfidf_vectorizer.py
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to Project Directory

```bash
   cd BugSense_AI
```

### 3. Create Virtual Environment

```bash
   python -m venv .venv
```

### 4. Activate Virtual Environment

For Windows:

```bash
   .venv\Scripts\activate
```

### 5. Install Dependencies

```bash
    pip install -r requirements.txt
```

### 6. Configure Gemini API

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

**Important:** Never upload your actual API key or `.env` file to GitHub.

### 7. Run the Project

```bash
   python -m streamlit run main.py
```

## 🤖 Machine Learning Workflow

1. Collect Python error messages.
2. Preprocess and clean the dataset.
3. Convert text into numerical features using TF-IDF.
4. Train the Logistic Regression model.
5. Evaluate the trained model.
6. Save the trained model using Joblib.
7. Predict error types from input messages.
8. Search for similar errors using cosine similarity.
9. Recommend possible solutions.

## ✨ Generative AI Integration

BugSense AI integrates the Gemini API to provide:

- Simple error explanations.
- Reasons behind errors.
- Suggested fixes.
- Corrected code examples.

## 📊 Model Evaluation

The Machine Learning model is evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

**Note:** The initial dataset contains synthetic starter examples. The reported evaluation results should not be considered guaranteed real-world performance.

## 🎯 Project Objective

The objective of BugSense AI is to simplify Python debugging by combining Machine Learning, NLP, and Generative AI into one interactive system.

