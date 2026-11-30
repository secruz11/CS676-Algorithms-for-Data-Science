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

try:
    df = get_data()
except Exception as error:
    st.error(f"Unable to load dataset: {error}")
    st.stop()


page = st.sidebar.radio(
    "Navigation",
    [
        "Sales Dashboard",
        "Sales Forecasting",
        "Product Bundling",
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
        use_container_width=True,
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
        use_container_width=True,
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
        use_container_width=True,
    )


elif page == "Sales Forecasting":

    st.header("Machine Learning Sales Forecasting")

    products = df["item"].value_counts().head(10).index

    product = st.selectbox("Select a product", products)

    if st.button("Generate Forecast"):

        metrics, forecast = get_forecasts(df, product)

        st.subheader("Model Performance")

        st.dataframe(
            metrics.round(3),
            use_container_width=True,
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
            use_container_width=True,
        )

        date, prediction = forecast_next_day(df, product)

        st.metric(
            f"Random Forest forecast: {date.date()}",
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
                use_container_width=True,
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


else:

    st.header("About BakeWise")

    st.write(
        "BakeWise was developed for CS676: "
        "Algorithms for Data Science at Pace University."
    )

    st.write(
        "The project combines historical sales analysis, "
        "machine learning forecasting, and association "
        "rule mining in an interactive application."
    )

    st.subheader("Algorithms")

    st.markdown(
        "- Historical average baseline\n"
        "- Linear Regression\n"
        "- Random Forest\n"
        "- Apriori"
    )

    st.subheader("Limitations")

    st.write(
        "Historical transaction records do not measure "
        "unmet demand, inventory, revenue, or profit. "
        "Association rules do not establish causation."
    )

    st.markdown(
        "[Dataset source](https://www.kaggle.com/"
        "datasets/mittalvasu95/the-bread-basket)"
    )
