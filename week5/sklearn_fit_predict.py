"""Week 5 - scikit-learn: fit and predict.

Run with:
    python week5/sklearn_fit_predict.py

This example uses a house's area to predict its price.

Study link:
    https://scikit-learn.org/stable/
"""

from pathlib import Path

import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split


# 1. Create a small labelled dataset.
# Feature: area in hundreds of square feet.
# Label: price in thousands of currency units.
area = np.array([5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]).reshape(-1, 1)
price = np.array([120, 140, 160, 180, 200, 220, 240, 260, 280, 300, 320, 340])


# 2. Keep some examples hidden for testing the trained model.
X_train, X_test, y_train, y_test = train_test_split(
    area, price, test_size=0.25, random_state=42
)

print("Training examples:", len(X_train))
print("Test examples:    ", len(X_test))


# 3. Create the model and fit it to the training examples.
model = LinearRegression()
model.fit(X_train, y_train)


# 4. Predict prices for areas the model did not train on.
predictions = model.predict(X_test)
mae = mean_absolute_error(y_test, predictions)

print("\nPredictions compared with actual test values:")
evidence_lines = [
    "Scikit-learn model evidence",
    "===========================",
    "Actual price | Predicted price | Absolute error",
]
for actual, predicted in zip(y_test, predictions):
    absolute_error = abs(actual - predicted)
    line = f"{actual:12.2f} | {predicted:16.2f} | {absolute_error:14.2f}"
    print(line)
    evidence_lines.append(line)

print(f"\nLearned equation: price = {model.coef_[0]:.2f} * area + {model.intercept_:.2f}")
print(f"Mean Absolute Error (MAE): {mae:.2f} thousand currency units")


# Validation rule: every prediction is explicitly compared with its actual test
# value, and the model should be very accurate for this synthetic linear data.
assert len(predictions) == len(y_test)
assert np.allclose(predictions, y_test)
print("Validation passed: predictions were compared with actual test values.")


# Save evidence for the exercise submission.
evidence_lines.extend([
    "",
    f"MAE: {mae}",
    "Validation: predictions compared with actual test values.",
])
evidence_path = Path(__file__).with_name("sklearn_model_evidence.txt")
evidence_path.write_text("\n".join(evidence_lines) + "\n", encoding="utf-8")
print(f"Evidence saved to: {evidence_path}")
