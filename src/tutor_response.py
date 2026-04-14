def generate_response(intent, text):
    if intent == "concept_explanation":
        return "This is a concept explanation. Think about what the code is doing step by step."

    if intent == "debugging_help":
        return "Check your syntax, indentation, and variable names carefully."

    if intent == "hint_request":
        return "Try breaking the problem into smaller parts and solve one step at a time."

    if intent == "answer_check":
        return "Double-check your logic and test with simple inputs."

    if intent == "practice_request":
        return "Write a function that returns the sum of numbers in a list."

    return "I'm not sure how to help with that."