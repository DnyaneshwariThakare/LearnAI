"""Week 5 - Machine learning basics: features and labels.

Example: use the area of a house to predict its price.

Feature (X): the information used by a model to make a prediction.
Label (y): the value the model is learning to predict.
"""

import numpy as np


# Each row is one house. The values are in square feet.
house_area = np.array([650, 800, 950, 1100, 1250, 1400, 1600, 1850])

# House prices are in thousands of currency units.
house_price = np.array([120, 145, 170, 195, 220, 250, 290, 340])


# X contains the feature(s). ML models expect features in a 2D array:
# rows = examples, columns = features.
X = house_area.reshape(-1, 1)

# y contains the label/target that we want the model to predict.
y = house_price


print("Features (X):")
print(X)
print("\nLabels (y):")
print(y)

print("\nX shape:", X.shape)
print("y shape:", y.shape)


# -------------------- A first ML prediction --------------------
# The model assumes a straight-line relationship:
# predicted_price = weight * area + bias
#
# Training means finding the weight and bias that best fit the examples.
# This is supervised machine learning because the examples contain both
# X (the feature) and y (the correct label).
weight, bias = np.polyfit(house_area, house_price, deg=1)


def predict_price(area):
    """Predict a house price for an area in square feet."""
    return weight * area + bias


new_house_area = 1500
predicted_price = predict_price(new_house_area)

print("\nLearned model:")
print(f"price = {weight:.3f} * area + {bias:.3f}")
print(f"Predicted price for a {new_house_area} sq ft house: "
      f"{predicted_price:.2f} thousand currency units")

