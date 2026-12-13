
import math
import pandas as pd


def calculate_finances(df, product_details, overhead=0):
    sales = (
        df.groupby("item")
        .size()
        .reset_index(name="units_sold")
    )

    result = sales.merge(
        product_details, on="item", how="left",
        validate="one_to_one"
    )

    if result[["selling_price", "unit_cost"]].isna().any().any():
        raise ValueError("Enter prices and costs for all products.")

    if (result[["selling_price", "unit_cost"]] < 0).any().any():
        raise ValueError("Prices and costs cannot be negative.")

    result["revenue"] = (
        result["units_sold"] * result["selling_price"]
    )

    result["production_cost"] = (
        result["units_sold"] * result["unit_cost"]
    )

    result["gross_profit"] = (
        result["revenue"] - result["production_cost"]
    )

    result["gross_margin_pct"] = (
        result["gross_profit"]
        / result["revenue"].replace(0, float("nan"))
        * 100
    )

    totals = {
        "revenue": result["revenue"].sum(),
        "production_cost": result["production_cost"].sum(),
        "gross_profit": result["gross_profit"].sum(),
    }

    totals["estimated_net_profit"] = (
        totals["gross_profit"] - overhead
    )

    return result, totals


def calculate_recipe_costs(recipes):
    result = recipes.copy()

    if (result["batch_yield"] <= 0).any():
        raise ValueError("Batch yield must be positive.")

    result["ingredient_cost"] = (
        result["quantity_per_batch"] * result["cost_per_unit"]
    )

    result["cost_per_product"] = (
        result["ingredient_cost"] / result["batch_yield"]
    )

    return (
        result.groupby("item")["cost_per_product"]
        .sum()
        .reset_index(name="unit_cost")
    )


def plan_production(forecast, buffer_pct=0):
    result = forecast.copy()

    result["production_quantity"] = (
        result["predicted_sales"]
        * (1 + buffer_pct / 100)
    ).apply(math.ceil)

    return result


def calculate_ingredients(production, recipes, inventory):
    missing = set(production["item"]) - set(recipes["item"])

    if missing:
        raise ValueError(f"Missing recipes: {sorted(missing)}")

    if (recipes["batch_yield"] <= 0).any():
        raise ValueError("Batch yield must be positive.")

    result = production.merge(
        recipes, on="item", how="inner"
    )

    result["required_quantity"] = (
        result["production_quantity"]
        * result["quantity_per_batch"]
        / result["batch_yield"]
    )

    required = (
        result.groupby(["ingredient", "unit"])
        ["required_quantity"]
        .sum()
        .reset_index()
    )

    required = required.merge(
        inventory,
        on=["ingredient", "unit"],
        how="left",
        validate="one_to_one"
    )

    required["in_stock"] = required["in_stock"].fillna(0)

    required["purchase_quantity"] = (
        required["required_quantity"]
        - required["in_stock"]
    ).clip(lower=0)

    return required


def analyze_demand(records):
    result = records.copy()

    columns = [
        "units_produced",
        "units_sold",
        "unfulfilled_orders"
    ]

    if result[columns].isna().any().any():
        raise ValueError("Complete all demand fields.")

    if (result[columns] < 0).any().any():
        raise ValueError("Quantities cannot be negative.")

    if (result["units_sold"] > result["units_produced"]).any():
        raise ValueError("Units sold cannot exceed units produced.")

    result["unsold_units"] = (
        result["units_produced"] - result["units_sold"]
    )

    result["observed_demand"] = (
        result["units_sold"] + result["unfulfilled_orders"]
    )

    result["sell_through_pct"] = (
        result["units_sold"]
        / result["units_produced"].replace(0, float("nan"))
        * 100
    )

    return result
