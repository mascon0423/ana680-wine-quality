"""Shared UCI data split, training and evaluation for both notebooks."""
import csv
from pathlib import Path
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, root_mean_squared_error, r2_score
from sklearn.model_selection import train_test_split


def load():
    rows = []
    for color in ("red", "white"):
        with (Path(__file__).parent / "data" / f"winequality-{color}.csv").open() as f:
            reader = csv.reader(f, delimiter=";")
            header = next(reader)
            if rows and names != header:
                raise ValueError("Column order changed")
            names = header
            rows.extend(reader)
    data = np.array(rows, dtype=float)
    assert data.shape == (6497, 12) and names[-1] == "quality" and np.isfinite(data).all()
    # Keep one copy of each chemistry profile to prevent overlap between splits.
    _, first = np.unique(data[:, :-1], axis=0, return_index=True)
    data = data[np.sort(first)]
    return names[:-1], train_test_split(data[:, :-1], data[:, -1], test_size=.2, random_state=42)


def train():
    names, (x, test, y, actual) = load()
    model = LinearRegression().fit(x, y)
    predictions = model.predict(test)
    metrics = dict(train=len(y), test=len(actual), MAE=mean_absolute_error(actual, predictions),
                   RMSE=root_mean_squared_error(actual, predictions), R2=r2_score(actual, predictions))
    return names, model, x, predictions, metrics


if __name__ == "__main__":
    import json
    _, _, _, predictions, metrics = train()
    print(json.dumps(dict(metrics=metrics, predictions=predictions.tolist())))
