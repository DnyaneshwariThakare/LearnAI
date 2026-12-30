"""Week 5 - Gradient descent in practice.

Run with:
    python week5/gradient_descent_practice.py

This is a one-feature linear regression example written from scratch.
It does not use scikit-learn.  The ``# %%`` markers make the file easy to
run cell-by-cell in VS Code or copy into a notebook.

Study link:
    https://developers.google.com/machine-learning/crash-course
"""

# %%
from pathlib import Path

import numpy as np


def predict(x, weight, bias):
    """Return predictions from the line y = weight*x + bias."""
    return weight * x + bias


def mean_squared_error(actual, predicted):
    """Return the average squared difference between actual and predicted."""
    return np.mean((predicted - actual) ** 2)


# %%
# 1. Training examples.
# X is one feature: house area in thousands of square feet.
# y is the label: house price in thousands of currency units.
# The data roughly follows y = 20*x + 50.
x = np.array([1, 2, 3, 4, 5, 6], dtype=float)
y = np.array([70, 90, 110, 130, 150, 170], dtype=float)


# %%
# 2. Start with a poor line: prediction = weight*x + bias.
# Gradient descent will improve these two parameters.
weight = 0.0
bias = 0.0
# A small learning rate keeps each update stable for these feature values.
learning_rate = 0.01
steps = 1000
n = len(x)

training_log = []


# %%
# 3. Training loop.
# The gradient tells us which direction increases the loss.
# Subtracting the gradient moves us toward a lower loss.
for step in range(1, steps + 1):
    predictions = predict(x, weight, bias)
    errors = predictions - y

    # Derivatives of MSE with respect to weight and bias.
    weight_gradient = (2 / n) * np.sum(x * errors)
    bias_gradient = (2 / n) * np.sum(errors)

    weight -= learning_rate * weight_gradient
    bias -= learning_rate * bias_gradient

    loss = mean_squared_error(y, predict(x, weight, bias))

    # Required validation output: parameters and loss every 100 steps.
    if step % 100 == 0:
        line = (
            f"step {step:4d}: weight={weight:8.3f}, "
            f"bias={bias:8.3f}, loss={loss:10.4f}"
        )
        print(line)
        training_log.append(line)


# %%
# 4. Use the learned line to predict a new house price.
new_area = 10.0  # 1,000 square feet
new_prediction = predict(new_area, weight, bias)
print(f"\nLearned model: price = {weight:.3f} * area + {bias:.3f}")
print(f"Predicted price for area {new_area:.0f}: {new_prediction:.2f}")


# %%
# Validation: the loss should decrease and the predictions should follow the
# increasing synthetic trend.  These checks make the exercise reproducible.
final_predictions = predict(x, weight, bias)
assert len(training_log) == 10, "Expected output every 100 steps."
assert training_log[0].startswith("step  100")
assert mean_squared_error(y, final_predictions) < 1.0
assert np.all(np.diff(final_predictions) > 0)
print("Validation passed: parameters and loss were printed every 100 steps.")


# %%
# Save evidence of the scratch implementation's training output.
evidence_path = Path(__file__).with_name("scratch_linear_regression_evidence.txt")
evidence_path.write_text(
    "Scratch linear regression evidence\n"
    "==================================\n"
    + "\n".join(training_log)
    + f"\nFinal weight: {weight}\nFinal bias: {bias}\n"
    + f"Final MSE: {mean_squared_error(y, final_predictions)}\n",
    encoding="utf-8",
)
print(f"Evidence saved to: {evidence_path}")
