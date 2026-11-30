from pathlib import Path
import pandas as pd

from src.preprocessing import load_data
from src.forecasting import evaluate_forecasts
from src.association_rules import generate_rules


df = load_data()

Path("results").mkdir(exist_ok=True)

products = df["item"].value_counts().head(10).index

all_metrics = []

for product in products:
    metrics, forecast = evaluate_forecasts(df, product)
    metrics.insert(0, "Product", product)
    all_metrics.append(metrics)

results = pd.concat(all_metrics, ignore_index=True)

results.to_csv(
    "results/forecast_metrics.csv",
    index=False,
)

rules = generate_rules(df)

rules.to_csv(
    "results/association_rules.csv",
    index=False,
)

print("\nFORECASTING RESULTS")
print(results.round(3).to_string(index=False))

print("\nAVERAGE MODEL PERFORMANCE")
print(
    results.groupby("Model")[["MAE", "RMSE"]]
    .mean()
    .sort_values("MAE")
    .round(3)
)

print("\nTOP ASSOCIATION RULES")
print(rules.head(10).round(3).to_string(index=False))

print("\nResults saved in the results directory.")
