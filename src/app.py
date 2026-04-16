from baseline_rules import predict_rule_based
from predict import predict_intent
from tutor_response import generate_response


MENU = """
Choose a classifier:
1. Rule-based baseline
2. Naive Bayes
Q. Quit
"""


def main():
    print("Intro Python Tutor")
    print("------------------")

    while True:
        print(MENU)
        choice = input("Selection: ").strip().lower()

        if choice == "q":
            print("Goodbye.")
            break

        if choice not in {"1", "2"}:
            print("Invalid choice. Please try again.\n")
            continue

        student_input = input("\nEnter a student question: ").strip()
        if not student_input:
            print("Please enter some text.\n")
            continue

        try:
            if choice == "1":
                intent = predict_rule_based(student_input)
                classifier_name = "Rule-based baseline"
            else:
                intent = predict_intent(student_input)
                classifier_name = "Naive Bayes"

            response = generate_response(intent, student_input)

            print("\n--- Result ---")
            print(f"Classifier: {classifier_name}")
            print(f"Predicted intent: {intent}")
            print("\nTutor response:")
            print(response)
            print()
        except Exception as exc:
            print(f"Error: {exc}\n")


if __name__ == "__main__":
    main()