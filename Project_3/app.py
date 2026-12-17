import pandas as pd
from src.business_ui import assistant_page
from src.business_ui import demand_page
from src.business_ui import recipe_inventory_page
from src.business_ui import production_page
from src.business_ui import financial_page
import streamlit as st
import plotly.express as px

from src.preprocessing import load_data
from src.forecasting import (
    evaluate_forecasts,
    forecast_next_day,
)
from src.association_rules import generate_rules


st.set_page_config(
    page_title="BakeWise",
    page_icon="🧁",
    layout="wide",
)


@st.cache_data
def get_data():
    return load_data()


@st.cache_data
def get_forecasts(df, product):
    return evaluate_forecasts(df, product)


@st.cache_data
def get_rules(df, support):
    return generate_rules(df, support)


st.title("🧁 BakeWise")
st.caption(
    "Machine Learning–Powered Bakery Business Intelligence"
)

st.sidebar.header("Data Source")

source = st.sidebar.radio(
    "Choose your bakery data",
    ["Sample Bakery Dataset", "Upload My Own Data"],
)

if source == "Sample Bakery Dataset":
    try:
        df = get_data()
    except Exception as error:
        st.error(f"Unable to load dataset: {error}")
        st.stop()

else:
    st.sidebar.caption(
        "Upload your own bakery transaction history."
    )

    template = (
        "Transaction,Item,date_time\n"
        "1,Coffee,01-11-2026 08:00\n"
        "1,Croissant,01-11-2026 08:00\n"
        "2,Bread,01-11-2026 09:30\n"
        "3,Cake,02-11-2026 10:15\n"
        "3,Coffee,02-11-2026 10:15\n"
    )

    st.sidebar.download_button(
        "Download CSV Template",
        data=template,
        file_name="bakewise_template.csv",
        mime="text/csv",
    )

    uploaded = st.sidebar.file_uploader(
        "Upload Sales Data",
        type=["csv"],
    )

    if uploaded is None:
        st.header("Analyze Your Own Bakery")
        st.write(
            "Upload your transaction history to generate "
            "personalized sales insights, forecasts, "
            "and product bundling recommendations."
        )
        st.markdown(
            """
            ### Required CSV columns

            | Column | Description |
            |---|---|
            | Transaction | Unique transaction identifier |
            | Item | Product name |
            | date_time | DD-MM-YYYY HH:MM |

            Each row represents one purchased item.
            Products purchased together should share
            the same transaction identifier.

            Sales forecasting requires at least
            37 calendar days of historical coverage.
            """
        )
        st.stop()

    try:
        df = load_data(uploaded)

        if df.empty:
            st.error("No valid transactions were found.")
            st.stop()

        st.sidebar.success("Dataset loaded successfully!")
        st.sidebar.metric("Item Records", f"{len(df):,}")

    except Exception as error:
        st.error(f"Unable to process your CSV: {error}")
        st.stop()

history_days = (
    df["date"].max() - df["date"].min()
).days + 1

st.sidebar.caption(
    f"Historical coverage: {history_days} calendar days"
)

st.sidebar.divider()


page = st.sidebar.radio(
    "Navigation",
    [
        "Sales Dashboard",
        "Sales Forecasting",
        "Product Bundling",
        "Financial Analytics",
        "Production Planner",
        "Recipe & Inventory",
        "Demand & Waste",
        "AI Bakery Assistant",
        "About",
    ],
)


if page == "Sales Dashboard":

    st.header("Bakery Sales Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Transactions",
        f"{df['transaction'].nunique():,}",
    )

    col2.metric(
        "Item Records",
        f"{len(df):,}",
    )

    col3.metric(
        "Unique Products",
        df["item"].nunique(),
    )

    top = (
        df["item"].value_counts()
        .head(10)
        .rename_axis("Product")
        .reset_index(name="Sales")
    )

    st.plotly_chart(
        px.bar(
            top,
            x="Product",
            y="Sales",
            title="Top 10 Bakery Products",
            color_discrete_sequence=["#A67C52"],
        ),
        width="stretch",
    )

    daily = (
        df.groupby("date")
        .size()
        .reset_index(name="Sales")
    )

    st.plotly_chart(
        px.line(
            daily,
            x="date",
            y="Sales",
            title="Daily Bakery Sales",
        ),
        width="stretch",
    )

    hourly = (
        df.groupby("hour")
        .size()
        .reset_index(name="Sales")
    )

    st.plotly_chart(
        px.bar(
            hourly,
            x="hour",
            y="Sales",
            title="Sales by Hour",
        ),
        width="stretch",
    )


elif page == "Sales Forecasting":

    if history_days < 37:
        st.warning(
            "Sales forecasting requires at least "
            "37 calendar days of historical coverage. "
            "You can still use the Sales Dashboard "
            "and Product Bundling sections."
        )
        st.stop()


    st.header("Machine Learning Sales Forecasting")

    products = df["item"].value_counts().head(10).index

    product = st.selectbox("Select a product", products)

    if st.button("Generate Forecast"):

        metrics, forecast = get_forecasts(df, product)

        st.subheader("Model Performance")

        st.dataframe(
            metrics.round(3),
            width="stretch",
            hide_index=True,
        )

        st.success(
            f"Lowest test MAE: {metrics.iloc[0]['Model']}"
        )

        st.subheader("Actual vs. Predicted Sales")

        st.plotly_chart(
            px.line(
                forecast.reset_index(),
                x="date",
                y=forecast.columns.tolist(),
            ),
            width="stretch",
        )

        date, prediction = forecast_next_day(df, product, "Linear Regression")

        st.metric(
            f"Linear Regression forecast: {date.date()}",
            f"{prediction:.1f} item records",
        )

        st.caption(
            "The chart evaluates one-day-ahead predictions "
            "on a chronological test set. The next-day "
            "forecast refers to the day after the dataset "
            "ends, not today's date."
        )


elif page == "Product Bundling":

    st.header("Product Association Analysis")

    st.write(
        "Apriori identifies products that frequently "
        "appear together in bakery transactions."
    )

    support = st.slider(
        "Minimum support",
        min_value=0.01,
        max_value=0.10,
        value=0.02,
        step=0.01,
    )

    if st.button("Generate Association Rules"):

        rules = get_rules(df, support)

        if rules.empty:
            st.warning(
                "No rules found. Try a lower support value."
            )
        else:
            st.dataframe(
                rules.head(20).round(3),
                width="stretch",
                hide_index=True,
            )

            st.write(
                "**Support:** Proportion of transactions "
                "containing both item sets."
            )

            st.write(
                "**Confidence:** Probability of the "
                "consequent given the antecedent."
            )

            st.write(
                "**Lift:** Association strength relative "
                "to independent purchasing."
            )

            best = rules.iloc[0]

            st.info(
                f"Highest-lift rule: "
                f"{best['antecedents']} → "
                f"{best['consequents']} "
                f"(lift: {best['lift']:.2f})."
            )


elif page == "Financial Analytics":
    financial_page(df)

elif page == "Production Planner":
    production_page(df)

elif page == "Recipe & Inventory":
    recipe_inventory_page(df)

elif page == "Demand & Waste":
    demand_page(df)

elif page == "AI Bakery Assistant":
    assistant_page(df)

else:

    st.header("About BakeWise")

    st.write(
        "BakeWise is a machine learning-powered bakery "
        "business intelligence platform developed by "
        "Sarah Cruz for CS676: Algorithms for Data Science "
        "at Pace University."
    )

    st.subheader("Project Objective")

    st.write(
        "BakeWise helps bakery businesses transform "
        "historical transaction records into actionable "
        "insights for sales forecasting, product bundling, "
        "financial analysis, production planning, and "
        "inventory management."
    )

    st.subheader("Platform Features")

    st.markdown("""
- Interactive sales dashboard
- Custom transaction dataset uploads
- Machine learning sales forecasting
- Apriori product association analysis
- Financial and profitability analytics
- Multi-horizon production planning
- Recipe costing and ingredient inventory
- Demand and unsold production tracking
- SQLite database persistence
- Gemini-powered AI business assistant
    """)

    st.subheader("Algorithms and Technologies")

    st.markdown("""
- Historical Average baseline
- Linear Regression
- Random Forest
- Apriori association rule mining
- Recursive multi-step forecasting
- Python, pandas, NumPy, scikit-learn and mlxtend
- Streamlit and Plotly
- SQLite
- Google Gemini API
    """)

    st.subheader("Model Evaluation")

    st.write(
        "Forecasting models were evaluated using "
        "chronological data splits, Mean Absolute Error "
        "(MAE), and Root Mean Squared Error (RMSE)."
    )

    st.table(pd.DataFrame({
        "Model": [
            "Linear Regression",
            "Random Forest",
            "Historical Average"
        ],
        "MAE": [2.828, 2.924, 3.296],
        "RMSE": [3.550, 3.708, 4.060]
    }))

    st.write(
        "Linear Regression achieved the lowest average "
        "error in the original one-day-ahead evaluation. "
        "Additional expanding-window backtesting "
        "evaluated 1-, 7-, 14-, and 30-day forecasts."
    )

    st.table(pd.DataFrame({
        "Horizon": ["1 day", "7 days", "14 days", "30 days"],
        "Linear Regression MAE": [2.729, 2.659, 2.703, 2.764],
        "Random Forest MAE": [2.695, 2.796, 2.860, 2.850],
        "Historical Average MAE": [2.907, 3.214, 3.236, 3.250]
    }))

    st.write(
        "Linear Regression is the default forecasting "
        "model because of its overall evaluation "
        "performance. Users may select alternative models "
        "in the Production Planner."
    )

    st.subheader("Limitations")

    st.markdown("""
- Historical sales do not necessarily represent true demand.
- Financial estimates depend on user-provided prices and costs.
- Inventory calculations depend on accurate recipe quantities.
- Unsold products do not necessarily represent actual waste.
- Association rules do not establish causation.
- Longer forecast horizons have fewer evaluation windows.
- Forecasts begin after the final recorded sales date.
- AI-generated recommendations may contain errors.
- AI forecasts use a seven-day horizon and a 10% production buffer.
- SQLite storage is local to the application environment.
- Business settings are associated with individual datasets.
    """)

    st.subheader("Data Source")

    st.markdown(
        "[The Bread Basket dataset](https://www.kaggle.com/"
        "datasets/mittalvasu95/the-bread-basket)"
    )

    st.caption(
        "BakeWise is an academic prototype and decision-support "
        "tool, not a guaranteed business optimization system."
    )
