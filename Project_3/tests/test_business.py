import pandas as pd
import pytest

from src.business import (
    calculate_finances,
    calculate_recipe_costs,
    plan_production,
    calculate_ingredients,
    analyze_demand,
)
from src.forecasting import forecast_future
from src import database


def test_financial_calculations():
    df = pd.DataFrame({
        "item": ["Cookie", "Cookie", "Croissant"]
    })

    details = pd.DataFrame({
        "item": ["Cookie", "Croissant"],
        "selling_price": [3.0, 4.5],
        "unit_cost": [1.0, 1.5],
    })

    results, totals = calculate_finances(
        df, details, overhead=2
    )

    assert results["revenue"].sum() == pytest.approx(10.5)
    assert results["production_cost"].sum() == pytest.approx(3.5)
    assert results["gross_profit"].sum() == pytest.approx(7)


def test_recipe_costing():
    recipes = pd.DataFrame({
        "item": ["Cookie", "Cookie"],
        "ingredient": ["Flour", "Sugar"],
        "quantity_per_batch": [200, 100],
        "cost_per_unit": [0.01, 0.02],
        "batch_yield": [10, 10],
    })

    result = calculate_recipe_costs(recipes)

    assert result["unit_cost"].iloc[0] == pytest.approx(0.4)


def test_production_buffer():
    forecast = pd.DataFrame({
        "predicted_sales": [10.0, 20.0]
    })

    result = plan_production(forecast, 10)

    assert result["production_quantity"].tolist() == [11, 22]


def test_inventory_requirements():
    production = pd.DataFrame({
        "item": ["Cookie"],
        "production_quantity": [20],
    })

    recipes = pd.DataFrame({
        "item": ["Cookie"],
        "ingredient": ["Flour"],
        "unit": ["g"],
        "quantity_per_batch": [200],
        "batch_yield": [10],
    })

    inventory = pd.DataFrame({
        "ingredient": ["Flour"],
        "unit": ["g"],
        "in_stock": [150],
    })

    result = calculate_ingredients(
        production, recipes, inventory
    )

    assert result["required_quantity"].iloc[0] == 400
    assert result["purchase_quantity"].iloc[0] == 250


def test_demand_analysis():
    records = pd.DataFrame({
        "units_produced": [50],
        "units_sold": [45],
        "unfulfilled_orders": [3],
    })

    result = analyze_demand(records)

    assert result["unsold_units"].iloc[0] == 5
    assert result["observed_demand"].iloc[0] == 48
    assert result["sell_through_pct"].iloc[0] == 90


@pytest.mark.parametrize("days", [1, 7, 14, 30])
@pytest.mark.parametrize(
    "model_name",
    ["Linear Regression", "Random Forest", "Historical Average"]
)
def test_future_forecasting(days, model_name):
    dates = pd.date_range("2025-01-01", periods=60)

    rows = []

    for i, date in enumerate(dates):
        for j in range(1 + i % 5):
            rows.append({
                "date": date,
                "item": "Coffee",
                "transaction": f"{i}-{j}",
            })

    df = pd.DataFrame(rows)

    result = forecast_future(df, "Coffee", days, model_name)

    assert (result["model"] == model_name).all()

    assert len(result) == days
    assert (result["predicted_sales"] >= 0).all()
    assert result["date"].iloc[0] == dates[-1] + pd.Timedelta(days=1)
    assert result["date"].iloc[-1] == dates[-1] + pd.Timedelta(days=days)


def test_database_persistence(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database,
        "DB_PATH",
        tmp_path / "test.db"
    )

    database.save_record(
        "test", "cookie", {"price": 3.0}
    )

    assert database.load_record(
        "test", "cookie"
    ) == {"price": 3.0}

    database.save_record(
        "test", "cookie", {"price": 4.0}
    )

    assert database.load_record(
        "test", "cookie"
    ) == {"price": 4.0}

    assert len(database.load_records("test")) == 1

    database.delete_record("test", "cookie")

    assert database.load_record("test", "cookie") is None
