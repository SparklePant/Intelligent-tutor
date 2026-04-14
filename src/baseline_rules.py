def predict_rule_based(text):
    text = text.lower()

    if "hint" in text or "clue" in text:
        return "hint_request"
    if "error" in text or "bug" in text or "wrong" in text:
        return "debugging_help"
    if "correct" in text or "check" in text:
        return "answer_check"
    if "practice" in text or "quiz" in text:
        return "practice_request"
    if "what" in text or "explain" in text or "how" in text:
        return "concept_explanation"

    return "concept_explanation"