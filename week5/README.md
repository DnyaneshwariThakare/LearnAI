# House price predictor

## Dataset

This project uses a small **synthetic** dataset. Each house has two features:
area in hundreds of square feet and number of bedrooms. The label is house
price in thousands of currency units. The data is split into training and test
sets with `train_test_split`.

## Model and metric

The predictor is a scikit-learn `LinearRegression` model. It is evaluated with
Mean Absolute Error (MAE):

```text
MAE = average(abs(actual price - predicted price))
```

The script also compares the model with a mean baseline, which always predicts
the average price from the training set.

Run it with:

```text
python week5/house_price_predictor.py
```

## Limitations

- The dataset is tiny and synthetic; it does not represent real property data.
- Only area and bedroom count are used. Location, age, and condition are missing.
- A linear model may not capture real-world price relationships.
- The test result should not be treated as a real market-price estimate.
