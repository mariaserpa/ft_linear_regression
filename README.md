# ft_linear_regression

A simple linear regression with one feature, written in Python without any machine learning library. The model predicts the price of a car from its mileage:

```
estimatePrice(mileage) = theta0 + (theta1 * mileage)
```

The two parameters are learned with gradient descent.

## Files

| File | Purpose |
|------|---------|
| `train.py` | Reads `data.csv`, trains the model, saves `theta0` and `theta1` to `thetas.json` |
| `predict.py` | Asks for a mileage and prints the estimated price |
| `plot.py` | Bonus: shows the data and the regression line |
| `precision.py` | Bonus: prints MSE, RMSE, MAE and R² |
| `data.csv` | Dataset (`km,price`) |

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt   # only needed for plot.py (matplotlib)
```

## Usage

Predict a price (before training, the result is 0 because both thetas are 0):

```bash
python3 predict.py
```

Train the model (creates `thetas.json`):

```bash
python3 train.py
```

Predict again, now with the trained model:

```bash
python3 predict.py
```

Bonuses:

```bash
python3 plot.py
python3 precision.py
```

## Notes

- No fitting functions such as `numpy.polyfit` are used.
