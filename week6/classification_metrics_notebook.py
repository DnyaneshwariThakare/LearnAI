"""Notebook-style lesson: accuracy, precision, and recall.

Accuracy is all correct predictions divided by all predictions. Precision asks
"when the model predicts positive, how often is it right?" Recall asks "of all
real positives, how many did the model find?"
"""

# %%
from pathlib import Path

import numpy as np
from sklearn.metrics import classification_report

# %%
# 1 is positive and 0 is negative.
y_actual = np.array([1, 1, 1, 1, 0, 0, 0, 0, 0, 0])
y_predicted = np.array([1, 1, 0, 1, 1, 0, 0, 0, 1, 0])

# %%
# Count true positives, true negatives, false positives, and false negatives.
tp = np.sum((y_actual == 1) & (y_predicted == 1))
tn = np.sum((y_actual == 0) & (y_predicted == 0))
fp = np.sum((y_actual == 0) & (y_predicted == 1))
fn = np.sum((y_actual == 1) & (y_predicted == 0))

manual_accuracy = (tp + tn) / len(y_actual)
manual_precision = tp / (tp + fp)
manual_recall = tp / (tp + fn)
print(f"TP={tp}, TN={tn}, FP={fp}, FN={fn}")
print(f"Manual accuracy:  {manual_accuracy:.3f}")
print(f"Manual precision: {manual_precision:.3f}")
print(f"Manual recall:    {manual_recall:.3f}")

# %%
report = classification_report(y_actual, y_predicted, output_dict=True, zero_division=0)
print("\nscikit-learn classification_report:")
print(classification_report(y_actual, y_predicted, zero_division=0))
sklearn_accuracy = report["accuracy"]
sklearn_precision = report["1"]["precision"]
sklearn_recall = report["1"]["recall"]

# Validation: manual math must match scikit-learn's report.
assert np.isclose(manual_accuracy, sklearn_accuracy)
assert np.isclose(manual_precision, sklearn_precision)
assert np.isclose(manual_recall, sklearn_recall)
print("Validation passed: manual math matches classification_report.")

# %%
evidence_path = Path(__file__).with_name("classification_metrics_notebook_evidence.txt")
evidence_path.write_text(
    "Classification metrics notebook evidence\n"
    f"TP={tp}, TN={tn}, FP={fp}, FN={fn}\n"
    f"Manual: accuracy={manual_accuracy}, precision={manual_precision}, recall={manual_recall}\n"
    f"scikit-learn: accuracy={sklearn_accuracy}, precision={sklearn_precision}, recall={sklearn_recall}\n"
    "Validation: manual math matches classification_report.\n",
    encoding="utf-8",
)
print(f"Evidence saved to: {evidence_path}")
