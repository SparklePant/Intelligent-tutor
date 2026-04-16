# Intelligent Tutor for Introductory Python

This starter project implements:
- A rule-based baseline for intent classification
- A Naive Bayes classifier trained on labeled student requests
- An evaluation script with metrics and confusion matrix
- A simple CLI tutor app

## Supported intents
- `concept_explanation`
- `debugging_help`
- `hint_request`
- `answer_check`
- `practice_request`

## Project structure
```text
intro_python_tutor/
├── data/
│   └── dataset.csv
├── results/
├── src/
│   ├── app.py
│   ├── baseline_rules.py
│   ├── data_utils.py
│   ├── evaluate.py
│   ├── predict.py
│   ├── train_nb.py
│   └── tutor_response.py
├── requirements.txt
└── README.md