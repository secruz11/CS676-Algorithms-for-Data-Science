import numpy as np
import pandas as pd

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
)


FEATURES = [
    "day_of_week",
    "month",
    "lag_1",
    "lag_7",
    "rolling_mean_7",
]


def create_daily_data(df, product):
    dates = pd.date_range(
        df["date"].min(),
        df["date"].max(),
        freq="D",
    )

    daily = (
        df[df["item"] == product]
        .groupby("date")
        .size()
        .reindex(dates, fill_value=0)
        .rename("sales")
        .to_frame()
    )

    daily.index.name = "date"

    daily["day_of_week"] = daily.index.day_of_week
    daily["month"] = daily.index.month

    daily["lag_1"] = daily["sales"].shift(1)
    daily["lag_7"] = daily["sales"].shift(7)

    daily["rolling_mean_7"] = (
        daily["sales"].shift(1).rolling(7).mean()
    )

    return daily


def evaluate_forecasts(df, product):
    daily = create_daily_data(df, product).dropna()

    if len(daily) < 30:
        raise ValueError("Not enough historical data.")

    split = int(len(daily) * 0.8)

    train = daily.iloc[:split]
    test = daily.iloc[split:]

    X_train = train[FEATURES]
    y_train = train["sales"]

    X_test = test[FEATURES]
    y_test = test["sales"]

    predictions = {
        "Historical Average": np.full(
            len(test), y_train.mean()
        )
    }

    models = {
        "Linear Regression": LinearRegression(),
        "Random Forest": RandomForestRegressor(
            n_estimators=100,
            random_state=42,
        ),
    }

    for name, model in models.items():
        model.fit(X_train, y_train)
        predictions[name] = np.maximum(
            model.predict(X_test), 0
        )

    results = []

    forecast = pd.DataFrame(
        {"Actual": y_test},
        index=test.index,
    )

    for name, prediction in predictions.items():
        results.append({
            "Model": name,
            "MAE": mean_absolute_error(
                y_test, prediction
            ),
            "RMSE": np.sqrt(
                mean_squared_error(y_test, prediction)
            ),
        })

        forecast[name] = prediction

    metrics = pd.DataFrame(results).sort_values("MAE")

    return metrics, forecast


def forecast_next_day(
    df, product, model_name="Linear Regression"
):
    result = forecast_future(
        df, product, 1, model_name
    )

    return (
        result["date"].iloc[0],
        float(result["predicted_sales"].iloc[0]),
    )


def forecast_future(
    df, product, days=7,
    model_name="Linear Regression"
):
    if days not in [1, 7, 14, 30]:
        raise ValueError("Choose 1, 7, 14, or 30 days.")

    daily = create_daily_data(df, product)
    train = daily.dropna()

    if len(train) < 30:
        raise ValueError("Not enough historical data.")

    if model_name == "Linear Regression":
        model = LinearRegression()

    elif model_name == "Random Forest":
        model = RandomForestRegressor(
            n_estimators=100,
            random_state=42,
        )

    elif model_name == "Historical Average":
        model = None

    else:
        raise ValueError("Unknown forecasting model.")

    historical_mean = float(train["sales"].mean())

    if model is not None:
        model.fit(train[FEATURES], train["sales"])

    history = daily["sales"].tolist()
    last_date = daily.index[-1]
    results = []

    for step in range(1, days + 1):
        next_date = last_date + pd.Timedelta(days=step)

        features = pd.DataFrame([{
            "day_of_week": next_date.day_of_week,
            "month": next_date.month,
            "lag_1": history[-1],
            "lag_7": history[-7],
            "rolling_mean_7": np.mean(history[-7:]),
        }])

        if model is None:
            prediction = historical_mean
        else:
            prediction = max(
                0,
                float(model.predict(features[FEATURES])[0])
            )

        history.append(prediction)

        results.append({
            "date": next_date,
            "predicted_sales": prediction,
            "planned_units": int(np.ceil(prediction)),
            "model": model_name,
        })

    return pd.DataFrame(results)
