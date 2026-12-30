"""Week 5 - Linear regression and the cost function.

Run with:
    python week5/linear_regression_cost_function.py

This file is also notebook-friendly: each ``# %%`` block can be run as a
separate cell in VS Code or copied into a Jupyter notebook.

Study link:
    https://developers.google.com/machine-learning/crash-course
"""

# %%
from pathlib import Path

import numpy as np


def mean_squared_error(actual, predicted):
    """Return the average of the squared prediction errors."""
    errors = predicted - actual
    return np.mean(errors ** 2)


# %%
# 1. The data: X is the input feature and y is the correct answer (label).
# The prices intentionally follow a simple linear trend:
#     price = 0.2 * area + 20
# Prices are measured in thousands of currency units.
area = np.array([500, 700, 900, 1100, 1300, 1500], dtype=float)
price = np.array([120, 160, 200, 240, 280, 320], dtype=float)


# %%
# 2. Linear regression makes predictions with a straight line:
#     prediction = weight * area + bias
# ``weight`` is the slope: how much price changes for one square foot.
# ``bias`` is where the line crosses the price axis.
weight = 0.2
bias = 20.0
predictions = weight * area + bias

print("Area:       ", area.astype(int))
print("Actual:     ", price)
print("Predicted:  ", predictions)


# %%
# 3. The cost function measures how wrong the line is.
# For each house:
#     error = prediction - actual price
#     squared error = error ** 2
# MSE (mean squared error) is the average squared error:
#     MSE = sum((prediction - actual) ** 2) / number_of_examples
errors = predictions - price
squared_errors = errors ** 2
mse = mean_squared_error(price, predictions)

print("\nErrors:         ", errors)
print("Squared errors: ", squared_errors)
print("MSE loss:       ", mse)


# %%
# 4. Try a worse line. Its MSE is larger, so it is a worse model.
bad_predictions = 0.15 * area + 10
bad_mse = mean_squared_error(price, bad_predictions)
print("\nMSE of the good line:", mse)
print("MSE of the bad line: ", bad_mse)


# %%
# Validation rule: predictions must follow the synthetic linear trend.
# This check fails loudly if the example is accidentally changed.
expected = 0.2 * area + 20
assert np.allclose(predictions, expected)
assert np.all(np.diff(predictions) > 0), "Predictions should increase with area."
assert mse == 0.0, "The synthetic line should fit this data exactly."
print("\nValidation passed: predictions follow the synthetic linear trend.")


# %%
# Save evidence that can be attached as the MSE-loss computation result.
evidence_path = Path(__file__).with_name("mse_loss_evidence.txt")
evidence_path.write_text(
    "MSE loss computation\n"
    "====================\n"
    f"Predictions: {predictions.tolist()}\n"
    f"Actual prices: {price.tolist()}\n"
    f"Errors: {errors.tolist()}\n"
    f"Squared errors: {squared_errors.tolist()}\n"
    f"MSE = mean(squared errors) = {mse}\n",
    encoding="utf-8",
)
print(f"Evidence saved to: {evidence_path}")
