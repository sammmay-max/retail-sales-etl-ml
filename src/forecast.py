"""ML: predict order revenue with linear regression (NumPy, no black box).

Features: quantity, unit_price, discount_pct, customer_age, category (one-hot).
Reports R2 and MAE on a held-out test set.
"""
import numpy as np
import pandas as pd

def train_test_split(X, y, test_ratio=0.2, seed=42):
    idx = np.random.default_rng(seed).permutation(len(X))
    cut = int(len(X) * (1 - test_ratio))
    return X[idx[:cut]], X[idx[cut:]], y[idx[:cut]], y[idx[cut:]]

def fit_linear_regression(X, y):
    Xb = np.column_stack([np.ones(len(X)), X])          # bias term
    weights, *_ = np.linalg.lstsq(Xb, y, rcond=None)    # least squares
    return weights

def predict(X, weights):
    return np.column_stack([np.ones(len(X)), X]) @ weights

if __name__ == "__main__":
    df = pd.read_csv("data/clean_sales.csv")
    X = pd.get_dummies(df[["quantity", "unit_price", "discount_pct", "customer_age", "category"]],
                       columns=["category"], drop_first=True).astype(float).values
    y = df["revenue"].values
    Xtr, Xte, ytr, yte = train_test_split(X, y)
    w = fit_linear_regression(Xtr, ytr)
    pred = predict(Xte, w)
    mae = np.mean(np.abs(yte - pred))
    r2 = 1 - np.sum((yte - pred) ** 2) / np.sum((yte - yte.mean()) ** 2)
    print(f"Test rows: {len(yte)}")
    print(f"MAE : Rs {mae:,.2f}")
    print(f"R2  : {r2:.4f}")
