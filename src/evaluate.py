from sklearn.metrics import accuracy_score, classification_report
from data_utils import load_dataset, split_dataset
from train_nb import train
import joblib
from baseline_rules import predict_rule_based

def evaluate():
    df = load_dataset()
    X_train, X_test, y_train, y_test = split_dataset(df)

    model = joblib.load("model.joblib")

    nb_preds = model.predict(X_test)
    rule_preds = [predict_rule_based(x) for x in X_test]

    print("Naive Bayes Accuracy:", accuracy_score(y_test, nb_preds))
    print("Rule-Based Accuracy:", accuracy_score(y_test, rule_preds))

    print("\nNaive Bayes Report:\n", classification_report(y_test, nb_preds))
    print("\nRule-Based Report:\n", classification_report(y_test, rule_preds))

if __name__ == "__main__":
    evaluate()