"""Week 6 - Accuracy, precision, and recall.

Theory: TP means predicted 1 and actually 1; TN means predicted 0 and actually
0; FP means predicted 1 but actually 0; FN means predicted 0 but actually 1.

    accuracy  = (TP + TN) / all examples
    precision = TP / (TP + FP)  # when the model says 1, how often right?
    recall    = TP / (TP + FN)  # of all real 1s, how many found?

This file calculates the metrics manually and with scikit-learn.
"""

from pathlib import Path

import numpy as np
from sklearn.metrics import classification_report


# We compare correct answers with model predictions. Each position is one
# example. Here, 1 is the positive class and 0 is the negative class.
y_actual = np.array([1, 1, 1, 1, 0, 0, 0, 0, 0, 0])
y_predicted = np.array([1, 1, 0, 1, 1, 0, 0, 0, 1, 0])

# TP/TN are correct predictions. FP is a false alarm; FN is a missed positive.
true_positive = np.sum((y_actual == 1) & (y_predicted == 1))
true_negative = np.sum((y_actual == 0) & (y_predicted == 0))
false_positive = np.sum((y_actual == 0) & (y_predicted == 1))
false_negative = np.sum((y_actual == 1) & (y_predicted == 0))

manual_accuracy = (true_positive + true_negative) / len(y_actual)
manual_precision = true_positive / (true_positive + false_positive)
manual_recall = true_positive / (true_positive + false_negative)

print("Confusion matrix counts:")
print(f"TP={true_positive}, TN={true_negative}, FP={false_positive}, FN={false_negative}")
print("\nManual calculations:")
print(f"Accuracy:  {manual_accuracy:.3f}")
print(f"Precision: {manual_precision:.3f}")
print(f"Recall:    {manual_recall:.3f}")

# scikit-learn calculates the same metrics automatically. output_dict=True lets
# us read individual values from the report as a Python dictionary.
report = classification_report(y_actual, y_predicted, output_dict=True, zero_division=0)
sklearn_accuracy = report["accuracy"]
sklearn_precision = report["1"]["precision"]
sklearn_recall = report["1"]["recall"]

print("\nscikit-learn classification_report:")
print(classification_report(y_actual, y_predicted, zero_division=0))

# Validation: manual math must match scikit-learn's report.
assert np.isclose(manual_accuracy, sklearn_accuracy)
assert np.isclose(manual_precision, sklearn_precision)
assert np.isclose(manual_recall, sklearn_recall)
print("Validation passed: manual math matches classification_report.")

evidence = (
    "Classification metrics evidence\n"
    "===============================\n"
    f"TP={true_positive}, TN={true_negative}, FP={false_positive}, FN={false_negative}\n"
    f"Manual accuracy: {manual_accuracy}\n"
    f"Manual precision: {manual_precision}\n"
    f"Manual recall: {manual_recall}\n"
    f"scikit-learn accuracy: {sklearn_accuracy}\n"
    f"scikit-learn precision: {sklearn_precision}\n"
    f"scikit-learn recall: {sklearn_recall}\n"
    "Validation: manual math matches classification_report.\n"
)
evidence_path = Path(__file__).with_name("classification_metrics_evidence.txt")
evidence_path.write_text(evidence, encoding="utf-8")
print(f"Evidence saved to: {evidence_path}")
