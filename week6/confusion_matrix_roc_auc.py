"""Week 6 - Confusion matrix, ROC curve, and AUC.

Simple theory
-------------
A confusion matrix counts correct and incorrect classification decisions:

    [[true negatives, false positives],
     [false negatives, true positives]]

An ROC curve shows how a classifier changes as its probability threshold moves.
The x-axis is the false-positive rate and the y-axis is the true-positive rate.
AUC means "area under the ROC curve". It summarizes how well the model ranks
positive examples above negative examples:

    1.0 = excellent separation, 0.5 = random guessing.

Run with:
    python week6/confusion_matrix_roc_auc.py

Study link:
    https://scikit-learn.org/stable/
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    ConfusionMatrixDisplay,
    confusion_matrix,
    roc_auc_score,
    roc_curve,
)
from sklearn.model_selection import train_test_split


# A simple binary dataset: one feature is a student's study hours.
# Label 0 = fail, label 1 = pass.
hours = np.array([1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5,
                  6, 6.5, 7, 7.5, 8, 8.5, 9, 9.5]).reshape(-1, 1)
passed = np.array([0, 0, 0, 0, 0, 0, 0, 1, 1,
                   1, 1, 1, 1, 1, 1, 1, 1, 1])

X_train, X_test, y_train, y_test = train_test_split(
    hours, passed, test_size=0.40, random_state=42, stratify=passed
)

model = LogisticRegression()
model.fit(X_train, y_train)

# Class labels are used for the confusion matrix.
predicted_classes = model.predict(X_test)
matrix = confusion_matrix(y_test, predicted_classes)
print("Confusion matrix (rows = actual, columns = predicted):")
print(matrix)

# Probabilities are needed for the ROC curve and AUC, not just 0/1 labels.
positive_probabilities = model.predict_proba(X_test)[:, 1]
false_positive_rate, true_positive_rate, thresholds = roc_curve(
    y_test, positive_probabilities
)
auc_score = roc_auc_score(y_test, positive_probabilities)
print(f"ROC AUC score: {auc_score:.3f}")

# Required validation rule.
assert auc_score > 0.70, "ROC AUC score must be greater than 0.70."
print("Validation passed: ROC AUC score is greater than 0.70.")


# Save both requested visualizations in one image.
plots_dir = Path(__file__).with_name("plots")
plots_dir.mkdir(exist_ok=True)
figure, axes = plt.subplots(1, 2, figsize=(10, 4))

ConfusionMatrixDisplay(confusion_matrix=matrix, display_labels=["Fail", "Pass"]).plot(
    ax=axes[0], colorbar=False
)
axes[0].set_title("Confusion matrix")

axes[1].plot(false_positive_rate, true_positive_rate,
             label=f"Model (AUC = {auc_score:.3f})")
axes[1].plot([0, 1], [0, 1], "--", label="Random guessing")
axes[1].set_xlabel("False-positive rate")
axes[1].set_ylabel("True-positive rate")
axes[1].set_title("ROC curve")
axes[1].legend()
axes[1].grid(alpha=0.3)

figure.tight_layout()
plot_path = plots_dir / "confusion_matrix_roc_auc.png"
figure.savefig(plot_path, dpi=120)
plt.close(figure)
print(f"Plot saved to: {plot_path}")

# Save a short evidence record alongside the plot.
evidence_path = Path(__file__).with_name("confusion_matrix_roc_auc_evidence.txt")
evidence_path.write_text(
    "Confusion matrix and ROC/AUC evidence\n"
    f"Confusion matrix:\n{matrix}\n"
    f"ROC AUC: {auc_score}\n"
    f"Plot: {plot_path}\n"
    "Validation: ROC AUC score is greater than 0.70.\n",
    encoding="utf-8",
)
print(f"Evidence saved to: {evidence_path}")
