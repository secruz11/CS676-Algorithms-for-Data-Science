from pathlib import Path

import numpy as np
import pandas as pd

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
)

from src.preprocessing import load_data
from src.forecasting import (
    create_daily_data,
    forecast_future,
)


df = load_data()

products = df["item"].value_counts().head(10).index

models = [
    "Historical Average",
    "Linear Regression",
    "Random Forest",
]

horizons = [1, 7, 14, 30]

results = []

for product in products:

    print(f"Evaluating {product}...", flush=True)

    daily = create_daily_data(df, product)

    split = int(len(daily.dropna()) * 0.8) + 7

    for horizon in horizons:

        for model in models:

            actual_values = []
            predicted_values = []
            origins = 0

            for origin in range(
                split,
                len(daily) - horizon + 1,
                7,
            ):

                cutoff = daily.index[origin - 1]

                training_data = df[
                    df["date"] <= cutoff
                ].copy()

                if training_data["date"].max() != cutoff:
                    continue

                forecast = forecast_future(
                    training_data,
                    product,
                    horizon,
                    model,
                )

                actual = daily["sales"].reindex(
                    forecast["date"]
                ).to_numpy()

                predicted = forecast[
                    "predicted_sales"
                ].to_numpy()

                actual_values.extend(actual)
                predicted_values.extend(predicted)
                origins += 1

            if not actual_values:
                continue

            results.append({
                "Product": product,
                "Model": model,
                "Horizon": horizon,
                "Forecast_Origins": origins,
                "Predictions": len(actual_values),
                "MAE": mean_absolute_error(
                    actual_values,
                    predicted_values,
                ),
                "RMSE": np.sqrt(
                    mean_squared_error(
                        actual_values,
                        predicted_values,
                    )
                ),
            })

results = pd.DataFrame(results)

Path("results").mkdir(exist_ok=True)

results.to_csv(
    "results/multihorizon_metrics.csv",
    index=False,
)

summary = (
    results.groupby(["Horizon", "Model"])[["MAE", "RMSE"]]
    .mean()
    .reset_index()
    .sort_values(["Horizon", "MAE"])
)

summary.to_csv(
    "results/multihorizon_summary.csv",
    index=False,
)

print("\nMULTI-HORIZON FORECASTING RESULTS")
print(summary.round(3).to_string(index=False))

print("\nResults saved successfully.")
