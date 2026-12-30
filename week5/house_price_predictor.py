"""Week 5 project - House price predictor."""

from pathlib import Path

import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split


# Synthetic dataset: area (hundreds of square feet), bedrooms, price (thousands).
X = np.array([
    [5, 1], [6, 2], [7, 2], [8, 2], [9, 3], [10, 3],
    [11, 3], [12, 4], [13, 4], [14, 4], [15, 5], [16, 5],
])
y = np.array([120, 145, 160, 185, 205, 225, 245, 270, 290, 315, 335, 360])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train) #learns the relationship between the features and prices
predictions = model.predict(X_test)# makes predictions on the test set

# Mean baseline: always predict the average training-set price.
baseline_predictions = np.full(len(y_test), y_train.mean()) # predicts the same value for all test samples
model_mae = mean_absolute_error(y_test, predictions)
baseline_mae = mean_absolute_error(y_test, baseline_predictions)

print("House price predictor\n=====================")
print("Actual price | Model prediction | Baseline prediction")
for actual, predicted, baseline in zip(y_test, predictions, baseline_predictions):
    print(f"{actual:12.2f} | {predicted:16.2f} | {baseline:19.2f}")
print(f"\nModel MAE:    {model_mae:.2f} thousand currency units")
print(f"Baseline MAE: {baseline_mae:.2f} thousand currency units")

assert len(predictions) == len(y_test)
assert model_mae < baseline_mae
print("Validation passed: the model beats the mean-price baseline.")

evidence_path = Path(__file__).with_name("house_price_predictor_evidence.txt")
evidence_path.write_text(
    "House price predictor evidence\n"
    "==============================\n"
    f"Model MAE: {model_mae}\n"
    f"Mean baseline MAE: {baseline_mae}\n"
    "Validation: model beats the mean-price baseline.\n",
    encoding="utf-8",
)
print(f"Evidence saved to: {evidence_path}")
