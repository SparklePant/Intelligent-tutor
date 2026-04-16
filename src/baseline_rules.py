RULES = {
    "hint_request": [
        "hint",
        "clue",
        "guide me",
        "get started",
        "nudge me",
        "without giving the full answer",
    ],
    "debugging_help": [
        "error",
        "bug",
        "wrong",
        "not working",
        "doesn't work",
        "crash",
        "exception",
        "syntax",
        "indentation",
        "nameerror",
        "indexerror",
        "typeerror",
    ],
    "answer_check": [
        "is this correct",
        "check my",
        "did i solve this right",
        "verify",
        "is my",
        "right way",
    ],
    "practice_request": [
        "practice",
        "quiz",
        "another problem",
        "another question",
        "exercise",
        "ask me a question",
        "one more",
    ],
    "concept_explanation": [
        "what is",
        "explain",
        "how does",
        "what does",
        "difference between",
    ],
}


def predict_rule_based(text):
    normalized = text.lower().strip()

    for label, patterns in RULES.items():
        if any(pattern in normalized for pattern in patterns):
            return label

    return "concept_explanation"


def batch_predict_rule_based(texts):
    return [predict_rule_based(text) for text in texts]