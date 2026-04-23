# Intelligent Tutor for Introductory Python

This project implements an intelligent tutoring system for beginner Python students.

## Features
- Rule-based baseline classifier
- Naive Bayes machine learning classifier
- LLM-based tutoring responses (with fallback)
- Evaluation metrics and confusion matrix
- CLI-based interactive tutor

---

## Supported Intents
- concept_explanation
- debugging_help
- hint_request
- answer_check
- practice_request

---

## Project Structure
intro_python_tutor/
├── data/
│ └── dataset.csv
├── results/
│ ├── metrics.txt
│ └── confusion_matrix.png
├── src/
│ ├── app.py
│ ├── baseline_rules.py
│ ├── data_utils.py
│ ├── evaluate.py
│ ├── predict.py
│ ├── train_nb.py
│ └── tutor_response.py
├── requirements.txt
└── README.md


---

# Setup Instructions

## 1. Install Python
Make sure Python 3.10+ is installed.

Check:
python --version



## 2. Install dependencies
python -m pip install -r requirements.txt

## 3. Set OpenAI API Key

This enables real AI-generated tutoring responses.

### Windows:
setx OPENAI_API_KEY "your_api_key_here"


Restart terminal after setting.


# How to Run the Program

## Step 1 — Train the model
python src/train_nb.py


This will:
- train the Naive Bayes model
- save it to `results/`


## Step 2 — Run the tutor app
python src/app.py


You will see:
Choose a classifier:

Rule-based baseline

Naive Bayes
Q. Quit



## Step 3 — Try example inputs

Examples:
- What does a variable do?
- Explain what a function does
- Why does my loop never stop?
- Give me a hint
- Check my answer
- Give me a practice problem


# Evaluation

To compare classifiers:
python src/evaluate.py


This generates:
- `results/metrics.txt`
- `results/confusion_matrix.png`


# LLM vs Fallback

If an API key is set:
- The system uses an LLM for dynamic tutoring responses

If no API key is set:
- The system uses built-in template responses

This ensures the program always works.


# Future Improvements
- Expand dataset for better accuracy
- Improve classification performance
- Add web interface (Flask or Streamlit)
- Add student progress tracking
- Enhance prompt engineering for better tutoring responses


# Project Summary

This project demonstrates a hybrid AI system combining:
- Rule-based reasoning
- Machine learning (Naive Bayes)
- Generative AI (LLM)

It also evaluates trade-offs between simplicity, accuracy, and generalization.
