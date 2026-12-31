"""Week 6 - Logistic regression for binary classification.

Binary classification means choosing one of two categories, such as fail (0)
or pass (1). Logistic regression learns from labelled examples and returns a
probability between 0 and 1. A probability >= 0.50 is normally class 1.

Run with: python week6/logistic_regression.py
Study link: https://scikit-learn.org/stable/
"""

from pathlib import Path

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


# Feature: hours studied. Label: 0 = fail, 1 = pass.
hours = np.array([1, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 7, 8, 9]).reshape(-1, 1)
passed = np.array([0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1])

# Keep some examples aside for testing.
X_train, X_test, y_train, y_test = train_test_split(
    hours, passed, test_size=0.25, random_state=42, stratify=passed
)

# fit() learns the relationship between hours and the two outcomes.
model = LogisticRegression()
model.fit(X_train, y_train)

# predict() returns class labels (0 or 1).
predicted_classes = model.predict(X_test)
accuracy = accuracy_score(y_test, predicted_classes)

# predict_proba() returns [probability_of_0, probability_of_1] for each row.
predicted_probabilities = model.predict_proba(X_test)

print("Hours | Actual | Predicted | P(fail) | P(pass)")
evidence_lines = [
    "Logistic regression evidence",
    "============================",
    "Hours | Actual | Predicted | P(fail) | P(pass)",
]
for x_value, actual, predicted, probabilities in zip(
    X_test[:, 0], y_test, predicted_classes, predicted_probabilities
):
    line = (
        f"{x_value:5.1f} | {actual:6d} | {predicted:9d} | "
        f"{probabilities[0]:7.3f} | {probabilities[1]:6.3f}"
    )
    print(line)
    evidence_lines.append(line)

print("\nClass order:", model.classes_, "(0 = fail, 1 = pass)")
print(f"Accuracy: {accuracy:.2%}")
print("The two probabilities in each row always add to 1.0.")

# Validation rule: every test example's probability total must be 1.0.
probability_totals = predicted_probabilities.sum(axis=1)
assert np.allclose(probability_totals, 1.0)
print("Validation passed: every predicted probability pair sums to 1.0.")

evidence_lines.append("Validation: every probability pair sums to 1.0.")
evidence_lines.append(f"Accuracy: {accuracy:.2%}")
evidence_path = Path(__file__).with_name("logistic_regression_evidence.txt")
evidence_path.write_text("\n".join(evidence_lines) + "\n", encoding="utf-8")
print(f"Evidence saved to: {evidence_path}")
