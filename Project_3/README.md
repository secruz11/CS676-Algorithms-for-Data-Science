# BakeWise

## Project Proposal

### Project Description

BakeWise is a machine learning-powered bakery business
intelligence platform designed to analyze historical sales,
forecast product sales, and identify consumer purchasing patterns.

I chose this project because of my personal interest in baking
and entrepreneurship, as well as my interest in applying data
science to real-world business problems.

### Objectives and Goals

- Analyze historical bakery transaction data.
- Identify popular products and purchasing trends.
- Develop machine learning models to forecast daily product sales.
- Compare Linear Regression and Random Forest against a baseline.
- Apply association rule mining to identify purchasing patterns.
- Develop an interactive dashboard to communicate the results.

### Planned Approach and Technologies

The project will use the publicly available Bread Basket dataset.
Python and Pandas will be used for data preprocessing and analysis.

Scikit-learn will be used to implement Linear Regression and
Random Forest models. The models will be evaluated using Mean
Absolute Error (MAE) and Root Mean Squared Error (RMSE).

A chronological train-test split will be used to evaluate
predictions on later observations.

The Apriori algorithm will identify products frequently purchased
together using support, confidence, and lift.

Streamlit and Plotly will be used to create an interactive
application for exploring the analytical results.

### Expected Outcomes

The expected outcome is a functional application that allows
users to explore bakery sales, evaluate machine learning
forecasts, and identify product bundling opportunities.

The project will demonstrate how machine learning and data
visualization can support business decision-making.

## Dataset

The Bread Basket dataset:

https://www.kaggle.com/datasets/mittalvasu95/the-bread-basket

Download and extract the CSV. Rename it bakery_transactions.csv
and place it inside the data directory.

## Installation

Install uv, then run:

    uv sync

## Running the Application

    uv run streamlit run app.py

## Running Tests

    uv run pytest

## Limitations

The dataset represents historical transactions from an existing
bakery. Recorded sales are not necessarily equivalent to true
customer demand.

The dataset does not contain product prices, inventory levels,
production costs, or customer identifiers.

Association rules describe purchasing relationships and do not
establish causation.

Forecast evaluation uses one-day-ahead predictions with previously
observed sales available at each prediction date.

## Results and Reflection

To be completed after model evaluation and application testing.
