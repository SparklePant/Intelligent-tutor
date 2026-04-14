from predict import predict_intent
from baseline_rules import predict_rule_based
from tutor_response import generate_response

def main():
    print("Python Tutor")

    while True:
        print("\n1: Rule-based\n2: Naive Bayes\nq: quit")
        choice = input("Choose: ")

        if choice == "q":
            break

        text = input("Ask a question: ")

        if choice == "1":
            intent = predict_rule_based(text)
        else:
            intent = predict_intent(text)

        response = generate_response(intent, text)

        print("\nIntent:", intent)
        print("Response:", response)

if __name__ == "__main__":
    main()