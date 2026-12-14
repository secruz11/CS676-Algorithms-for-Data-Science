import streamlit as st
import pandas as pd
import plotly.express as px
from src.business import calculate_finances



def financial_page(df):
    from src.database import (
        save_record, load_record, get_dataset_id
    )

    dataset_id = get_dataset_id(df)
    category = f"finance_{dataset_id}"

    saved = load_record(category, "settings") or {}
    saved_prices = saved.get("prices", {})

    st.header("Financial Analytics")

    st.write(
        "Enter selling prices and production costs "
        "to estimate your bakery's profitability."
    )

    products = sorted(df["item"].unique())

    selected = st.multiselect(
        "Products to analyze",
        products,
        default=products[:3],
    )

    if not selected:
        st.info("Select at least one product.")
        return

    details = pd.DataFrame({
        "item": selected,
        "selling_price": [saved_prices.get(p, {}).get("selling_price", 0.0) for p in selected],
        "unit_cost": [saved_prices.get(p, {}).get("unit_cost", 0.0) for p in selected],
    })

    details = st.data_editor(
        details,
        disabled=["item"],
        hide_index=True,
        column_config={
            "selling_price": st.column_config.NumberColumn(
                "Selling Price ($)", min_value=0.0
            ),
            "unit_cost": st.column_config.NumberColumn(
                "Cost Per Unit ($)", min_value=0.0
            ),
        },
    )

    overhead = st.number_input(
        "Operating expenses allocated to selected products ($)",
        min_value=0.0,
        value=float(saved.get("overhead", 0.0)),
        key=f"overhead_{dataset_id}",
    )

    if st.button("Save Financial Settings"):
        if details.isna().any().any():
            st.error("Complete all financial fields.")
            return

        if (details["selling_price"] <= 0).any():
            st.error("Enter positive selling prices.")
            return

        if (details["unit_cost"] < 0).any():
            st.error("Costs cannot be negative.")
            return

        prices = saved_prices.copy()

        for row in details.to_dict("records"):
            prices[row["item"]] = {
                "selling_price": row["selling_price"],
                "unit_cost": row["unit_cost"],
            }

        save_record(category, "settings", {
            "prices": prices,
            "overhead": overhead,
        })

        st.success("Financial settings saved!")

    if st.button("Calculate Financial Performance"):
        if details.isna().any().any():
            st.error("Complete all prices and costs.")
            return

        if (details["selling_price"] <= 0).any():
            st.error("Enter positive selling prices.")
            return

        filtered = df[df["item"].isin(selected)]

        result, totals = calculate_finances(
            filtered, details, overhead
        )

        cols = st.columns(4)

        for col, label, key in zip(
            cols,
            ["Revenue", "Production Costs",
             "Gross Profit", "Estimated Net Profit"],
            ["revenue", "production_cost",
             "gross_profit", "estimated_net_profit"],
        ):
            col.metric(
                label,
                "$" + format(totals[key], ",.2f")
            )

        st.dataframe(result.round(2), hide_index=True)

        st.plotly_chart(
            px.bar(
                result,
                x="item",
                y=["revenue", "production_cost",
                   "gross_profit"],
                barmode="group",
                title="Financial Performance by Product",
            )
        )

        st.download_button(
            "Download Financial Report",
            result.to_csv(index=False),
            file_name="financial_report.csv",
            mime="text/csv",
        )

    st.caption(
        "Estimates cover the selected products across "
        "the uploaded sales period and assume constant "
        "selling prices and unit costs."
    )


def production_page(df):
    from src.forecasting import forecast_future
    from src.business import plan_production

    st.header("Production Planner")

    st.write(
        "Use machine learning to estimate future sales "
        "and plan daily bakery production."
    )

    product = st.selectbox(
        "Select a product",
        sorted(df["item"].unique()),
    )

    model_name = st.selectbox(
        "Forecasting model",
        [
            "Linear Regression",
            "Random Forest",
            "Historical Average",
        ],
        help=(
            "Linear Regression achieved the lowest "
            "average one-day-ahead error on the "
            "original Bread Basket dataset. "
            "Performance may vary by product and horizon."
        ),
    )

    days = st.selectbox(
        "Forecast horizon (days)",
        [1, 7, 14, 30],
        index=1,
    )

    buffer_pct = st.slider(
        "Extra production buffer (%)",
        0, 50, 10,
    )

    if st.button("Generate Production Plan"):
        try:
            forecast = forecast_future(
                df, product, days, model_name
            )

            plan = plan_production(
                forecast, buffer_pct
            )

            plan["item"] = product

            st.session_state["production_plan"] = plan
            st.session_state["production_product"] = product
            st.session_state["production_data"] = df.copy()


            cols = st.columns(3)

            cols[0].metric(
                "Predicted Sales",
                round(plan["predicted_sales"].sum(), 1),
            )

            cols[1].metric(
                "Recommended Production",
                int(plan["production_quantity"].sum()),
            )

            cols[2].metric(
                "Planning Period",
                f"{days} days",
            )

            st.plotly_chart(
                px.line(
                    plan,
                    x="date",
                    y=["predicted_sales",
                       "production_quantity"],
                    markers=True,
                    title=f"Daily Production Plan — {model_name}",
                )
            )

            st.dataframe(
                plan.round(2),
                hide_index=True,
            )

            st.download_button(
                "Download Production Plan",
                plan.to_csv(index=False),
                file_name="production_plan.csv",
                mime="text/csv",
            )

        except ValueError as error:
            st.warning(str(error))

    st.caption(
        "Forecasts begin after the last recorded sales "
        "date. Longer forecasts may be less reliable. "
        "Production buffers are user-selected estimates."
    )


def recipe_inventory_page(df):
    from src.business import (
        calculate_recipe_costs,
        calculate_ingredients,
    )

    from src.database import (
        save_record, load_record, get_dataset_id
    )

    dataset_id = get_dataset_id(df)

    st.header("Recipe Costing & Inventory")

    product = st.selectbox(
        "Select a bakery product",
        sorted(df["item"].unique()),
    )

    category = f"recipe_{dataset_id}"
    saved = load_record(category, product) or {}

    st.subheader("Recipe Ingredients")

    batch_yield = st.number_input(
        "Products made per batch",
        min_value=1,
        value=int(saved.get("batch_yield", 12)),
        key=f"batch_{dataset_id}_{product}",
    )

    recipes = pd.DataFrame({
        "ingredient": ["Flour", "Sugar", "Butter"],
        "unit": ["g", "g", "g"],
        "quantity_per_batch": [300.0, 100.0, 150.0],
        "cost_per_unit": [0.003, 0.004, 0.012],
    })

    if saved.get("recipes"):
        recipes = pd.DataFrame(saved["recipes"])

    st.caption(
        "Example recipe: replace these values with "
        "your actual ingredients and costs per unit."
    )

    recipes = st.data_editor(
        recipes,
        num_rows="dynamic",
        hide_index=True,
        key=f"recipe_{dataset_id}_{product}",
    )

    if recipes.empty or recipes.isna().any().any():
        st.warning("Complete all ingredient information.")
        return

    if (
        (recipes["quantity_per_batch"] <= 0).any()
        or (recipes["cost_per_unit"] < 0).any()
    ):
        st.warning("Enter valid quantities and costs.")
        return

    recipes["item"] = product
    recipes["batch_yield"] = batch_yield

    costs = calculate_recipe_costs(recipes)
    unit_cost = costs["unit_cost"].iloc[0]

    cols = st.columns(2)

    cols[0].metric(
        "Ingredient Cost per Batch",
        f"${unit_cost * batch_yield:.2f}",
    )

    cols[1].metric(
        "Ingredient Cost per Product",
        f"${unit_cost:.2f}",
    )

    st.subheader("Current Ingredient Inventory")

    inventory = recipes[
        ["ingredient", "unit"]
    ].drop_duplicates().copy()

    inventory["in_stock"] = 0.0

    if saved.get("inventory"):
        previous = pd.DataFrame(saved["inventory"])

        inventory = inventory.drop(
            columns=["in_stock"]
        ).merge(
            previous,
            on=["ingredient", "unit"],
            how="left",
        )

        inventory["in_stock"] = (
            inventory["in_stock"].fillna(0.0)
        )

    inventory = st.data_editor(
        inventory,
        disabled=["ingredient", "unit"],
        hide_index=True,
        key=f"inventory_{dataset_id}_{product}",
    )

    if (
        inventory["in_stock"].isna().any()
        or (inventory["in_stock"] < 0).any()
    ):
        st.warning("Enter valid inventory quantities.")
        return

    if st.button("Save Recipe & Inventory"):
        save_record(category, product, {
            "batch_yield": batch_yield,
            "recipes": recipes.drop(
                columns=["item", "batch_yield"]
            ).to_dict("records"),
            "inventory": inventory.to_dict("records"),
        })

        st.success("Recipe and inventory saved!")

    st.subheader("Production Requirements")

    planned_quantity = 100

    if (
        "production_plan" in st.session_state
        and st.session_state.get("production_product") == product
        and st.session_state["production_data"].equals(df)
    ):
        planned_quantity = max(1, int(
            st.session_state["production_plan"][
                "production_quantity"
            ].sum()
        ))

        st.success(
            f"Production plan imported: "
            f"{planned_quantity} units of {product}."
        )

    quantity = st.number_input(
        "Number of products to make",
        min_value=1,
        value=planned_quantity,
        key=f"quantity_{product}_{planned_quantity}",
    )

    if st.button("Generate Shopping List"):
        production = pd.DataFrame({
            "item": [product],
            "production_quantity": [quantity],
        })

        shopping = calculate_ingredients(
            production, recipes, inventory
        )

        st.dataframe(
            shopping.round(3),
            hide_index=True,
        )

        st.download_button(
            "Download Shopping List",
            shopping.to_csv(index=False),
            file_name="shopping_list.csv",
            mime="text/csv",
        )

    st.caption(
        "Ingredient estimates assume recipes can be "
        "scaled proportionally. Inventory is entered "
        "manually and can be saved to the local database."
    )


def demand_page(df):
    from src.business import analyze_demand
    from src.database import save_record, load_records
    import hashlib

    dataset_id = hashlib.sha256(
        df.to_csv(index=False).encode()
    ).hexdigest()

    category = f"demand_{dataset_id}"

    st.header("Demand & Waste Analysis")

    st.write(
        "Track daily production, customer demand, "
        "unsold products and missed sales opportunities."
    )

    with st.form("demand_form"):
        product = st.selectbox(
            "Product",
            sorted(df["item"].unique()),
        )

        date = st.date_input("Production date")

        produced = st.number_input(
            "Units produced",
            min_value=0,
            step=1,
        )

        sold = st.number_input(
            "Units sold",
            min_value=0,
            step=1,
        )

        unfulfilled = st.number_input(
            "Unfulfilled customer orders (units)",
            min_value=0,
            step=1,
        )

        submitted = st.form_submit_button(
            "Record Daily Performance"
        )

    if submitted:
        record = pd.DataFrame([{
            "date": date,
            "item": product,
            "units_produced": produced,
            "units_sold": sold,
            "unfulfilled_orders": unfulfilled,
        }])

        try:
            result = analyze_demand(record)

            if sold > produced:
                st.error(
                    "Units sold cannot exceed units produced "
                    "for this daily production record."
                )
                return

            record_key = f"{date}_{product}"

            save_record(
                category,
                record_key,
                result.iloc[0].to_dict(),
            )

            st.success("Daily performance recorded.")

        except ValueError as error:
            st.error(str(error))

    records = pd.DataFrame(load_records(category))

    if records is not None and not records.empty:
        cols = st.columns(4)

        cols[0].metric(
            "Units Produced",
            int(records["units_produced"].sum()),
        )

        cols[1].metric(
            "Recorded Demand",
            int(records["observed_demand"].sum()),
        )

        cols[2].metric(
            "Unsold Products",
            int(records["unsold_units"].sum()),
        )

        cols[3].metric(
            "Unfulfilled Orders",
            int(records["unfulfilled_orders"].sum()),
        )

        st.dataframe(
            records.round(2),
            hide_index=True,
        )

        st.plotly_chart(
            px.bar(
                records,
                x="item",
                y=[
                    "units_produced",
                    "units_sold",
                    "observed_demand",
                ],
                barmode="group",
                title="Production vs. Recorded Demand",
            )
        )

        st.download_button(
            "Download Demand Report",
            records.to_csv(index=False),
            file_name="demand_report.csv",
            mime="text/csv",
        )

    st.caption(
        "Recorded demand includes sales and known "
        "unfulfilled orders. Unsold products are not "
        "necessarily discarded. Records are saved "
        "permanently in the local SQLite database."
    )


def assistant_page(df):
    from src.assistant import (
        build_business_context,
        ask_assistant,
    )

    st.header("AI Bakery Assistant")

    st.write(
        "Ask questions about your bakery's performance "
        "and receive AI-powered business recommendations."
    )

    st.subheader("Example Questions")

    st.markdown("""
    - What are my best-selling products?
    - Which products should I prioritize?
    - How can I improve my bakery's performance?
    - What patterns appear in my sales data?
    """)

    question = st.text_area(
        "Ask BakeWise a question",
        placeholder="How can I improve my bakery?",
    )

    consent = st.checkbox(
        "Allow summarized sales, financial, forecast, recipe, inventory and demand data to be sent to Google Gemini."
    )

    if st.button("Ask BakeWise"):
        if not question.strip():
            st.warning("Enter a question first.")
            return

        if not consent:
            st.warning("Please authorize data sharing first.")
            return

        try:
            context = build_business_context(df)

            with st.spinner("Analyzing your bakery..."):
                answer = ask_assistant(question, context)

            st.subheader("BakeWise Recommendations")
            st.markdown(answer)

        except Exception as error:
            st.error(
                "The AI assistant could not generate a response. "
                "Check your API configuration and usage limits."
            )
            st.caption(type(error).__name__)

    st.caption(
        "AI-generated recommendations may contain errors. "
        "Verify important business decisions independently."
    )
