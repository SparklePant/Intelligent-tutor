from pathlib import Path
import matplotlib.pyplot as plt
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
)

from baseline_rules import batch_predict_rule_based
from data_utils import load_dataset, split_dataset
from train_nb import build_pipeline

ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = ROOT / "results"
METRICS_PATH = RESULTS_DIR / "metrics.txt"
CM_PATH = RESULTS_DIR / "confusion_matrix.png"


def evaluate_model():
    df = load_dataset()
    x_train, x_test, y_train, y_test = split_dataset(df)

    pipeline = build_pipeline()
    pipeline.fit(x_train, y_train)
    nb_predictions = pipeline.predict(x_test)

    rule_predictions = batch_predict_rule_based(x_test.tolist())

    nb_accuracy = accuracy_score(y_test, nb_predictions)
    rule_accuracy = accuracy_score(y_test, rule_predictions)

    nb_report = classification_report(y_test, nb_predictions)
    rule_report = classification_report(y_test, rule_predictions)

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    with open(METRICS_PATH, "w", encoding="utf-8") as f:
        f.write("=== Rule-Based Baseline ===\n")
        f.write(f"Accuracy: {rule_accuracy:.4f}\n\n")
        f.write(rule_report)
        f.write("\n\n=== Naive Bayes ===\n")
        f.write(f"Accuracy: {nb_accuracy:.4f}\n\n")
        f.write(nb_report)

    labels = sorted(df["label"].unique())
    cm = confusion_matrix(y_test, nb_predictions, labels=labels)
    disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=labels)
    fig, ax = plt.subplots(figsize=(8, 6))
    disp.plot(ax=ax, xticks_rotation=45)
    fig.tight_layout()
    fig.savefig(CM_PATH)
    plt.close(fig)

    print(f"Saved metrics to: {METRICS_PATH}")
    print(f"Saved confusion matrix to: {CM_PATH}")
    print(f"Rule-based accuracy: {rule_accuracy:.4f}")
    print(f"Naive Bayes accuracy: {nb_accuracy:.4f}")


if __name__ == "__main__":
    evaluate_model()