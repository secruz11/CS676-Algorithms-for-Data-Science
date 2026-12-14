import pandas as pd

from src.assistant import build_business_context
from src import database


def test_ai_business_context(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database,
        "DB_PATH",
        tmp_path / "test.db"
    )

    df = pd.DataFrame({
        "transaction": [1, 1, 2, 2, 3, 4],
        "item": [
            "Coffee", "Cake",
            "Coffee", "Cake",
            "Tea", "Bread",
        ],
        "date": pd.to_datetime([
            "2026-01-01",
            "2026-01-01",
            "2026-01-02",
            "2026-01-02",
            "2026-01-03",
            "2026-01-04",
        ]),
        "hour": [8, 8, 9, 9, 10, 11],
    })

    context = build_business_context(df)

    assert context["transactions"] == 4
    assert context["item_records"] == 6
    assert context["unique_products"] == 4
    assert context["historical_days"] == 4
    assert context["product_sales"]["Coffee"] == 2
    assert context["sales_by_hour"][8] == 2
    assert "product_association_rules" in context
    assert "seven_day_forecasts" in context
    assert "recorded_demand" in context
    assert "saved_recipes" in context
    assert "estimated_shopping_lists" in context
    assert "forecast_note" in context
