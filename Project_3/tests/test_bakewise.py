import numpy as np
import pandas as pd

from src.forecasting import (
    create_daily_data,
    evaluate_forecasts,
)
from src.association_rules import generate_rules


def sample_data():
    dates = pd.date_range("2025-01-01", periods=60)

    rows = []

    for i, date in enumerate(dates):
        for j in range(1 + i % 5):
            rows.append({
                "date": date,
                "item": "Coffee",
                "transaction": f"{i}-{j}",
            })

    return pd.DataFrame(rows)


def test_lag_features():
    daily = create_daily_data(sample_data(), "Coffee")

    assert daily["lag_1"].iloc[1] == daily["sales"].iloc[0]

    assert daily["rolling_mean_7"].iloc[7] == (
        daily["sales"].iloc[:7].mean()
    )


def test_forecasting():
    metrics, forecast = evaluate_forecasts(
        sample_data(), "Coffee"
    )

    assert len(metrics) == 3
    assert len(forecast) > 0
    assert np.isfinite(metrics["MAE"]).all()
    assert (metrics["MAE"] >= 0).all()


def test_association_rules():
    df = pd.DataFrame({
        "transaction": [1, 1, 2, 2, 3, 4],
        "item": [
            "Coffee", "Cake",
            "Coffee", "Cake",
            "Tea", "Bread",
        ],
    })

    rules = generate_rules(df, min_support=0.25)

    assert not rules.empty
    assert (rules["lift"] >= 1).all()
