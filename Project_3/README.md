# BakeWise

### A Machine Learning-Powered Bakery Business Intelligence Platform

**Author:** Sarah Cruz  
**Course:** CS676 - Algorithms for Data Science  
**University:** Pace University  
**Semester:** Fall 2026

## Project Overview

BakeWise is an interactive bakery business intelligence platform
that integrates machine learning, association rule mining,
financial analytics, production planning, inventory management,
and generative artificial intelligence.

I chose this project because of my personal interest in baking
and entrepreneurship, as well as my interest in applying data
science to real-world business problems.

The objective is to demonstrate how historical transaction data
can be transformed into actionable business insights that support
small bakery owners in operational decision-making.

## Live Application

[Launch BakeWise](https://bakewise-sarah.streamlit.app/)

BakeWise is deployed on Streamlit Community Cloud and can be accessed directly through a web browser without requiring local installation.

The live application includes the sample Bread Basket dataset, machine learning forecasts, product association analysis, business management tools, and the Gemini-powered AI assistant.

The hosted version is intended for demonstration purposes. Do not upload confidential business data.

## Recorded Application Demonstration

The recorded demonstration provides a walkthrough of
BakeWise's functionality, machine learning models,
business analytics, production planning, inventory
management, and AI-powered business assistant.

[Watch the BakeWise Final Project Demo](https://drive.google.com/file/d/1AZp6alee1QQwd5eTUjKGN80DBb7SX7u6/view?usp=sharing)

## Application Features

| Feature | Description |
|---|---|
| Sales Dashboard | Explore product popularity, sales trends, and purchasing patterns. |
| Custom Dataset Upload | Analyze transaction data from an individual business. |
| Sales Forecasting | Compare forecasting models and estimate future daily sales. |
| Product Bundling | Identify purchasing associations using Apriori. |
| Financial Analytics | Estimate revenue, production costs, gross profit, margins, and net profit. |
| Production Planner | Generate 1-, 7-, 14-, and 30-day production plans. |
| Recipe and Inventory | Calculate recipe costs, ingredient requirements, and purchasing quantities. |
| Demand and Waste | Track production, sales, unsold units, and recorded unfulfilled orders. |
| AI Bakery Assistant | Generate contextual business insights using Google Gemini. |
| Database Persistence | Store financial settings, recipes, inventory, and demand records using SQLite. |

## Dataset

The original evaluation uses the publicly available Bread Basket
dataset:

https://www.kaggle.com/datasets/mittalvasu95/the-bread-basket

The dataset contains:

- 20,507 item-level transaction records
- 9,465 unique transactions
- 94 unique products
- 162 calendar days
- October 30, 2016 through April 9, 2017

The original dataset contains transaction identifiers, product
names, timestamps, and time-related purchasing information.

It does not contain product prices, ingredient costs, inventory
levels, or production quantities. These additional business
variables can be supplied by the application user.

Users may also upload their own transaction dataset using the
application's downloadable CSV template.

## System Architecture

BakeWise consists of four primary components:

1. Presentation layer: Streamlit and Plotly.
2. Analytical backend: Python, pandas, NumPy, scikit-learn,
   and mlxtend.
3. Persistence layer: SQLite.
4. AI integration: Google Gemini API.

The analytical backend performs forecasting, association rule
mining, financial calculations, recipe costing, inventory
calculations, and production planning.

The AI assistant receives summarized analytical results after
user consent and generates contextual business recommendations.

## Methodology

### Data Preprocessing

Transaction timestamps are parsed and transformed into
date-related features.

Daily product sales are aggregated by counting item-level
transaction records. Dates without recorded sales for a product
are represented as zero-sales days.

### Sales Forecasting

Three forecasting approaches are implemented:

- Historical Average baseline
- Linear Regression
- Random Forest Regression

The machine learning models use the following features:

- Day of the week
- Month
- Previous day's sales
- Sales seven days earlier
- Rolling seven-day average sales

Lagged and rolling features use previous observations rather
than the target day's sales.

Random Forest uses 100 estimators and a random seed of 42.

Negative predictions are constrained to zero.

### One-Day-Ahead Evaluation

The ten most frequently purchased products are evaluated using
a chronological 80/20 train-test split after lag construction.

Models are trained on earlier observations and evaluated on
later observations using Mean Absolute Error (MAE) and Root
Mean Squared Error (RMSE).

Previously observed sales are available when constructing
features for each one-day-ahead prediction.

### Multi-Horizon Forecasting

Recursive forecasting is implemented for:

- 1 day
- 7 days
- 14 days
- 30 days

Predicted sales are incorporated into subsequent lagged
features when actual future sales are unavailable.

An expanding-window backtesting procedure evaluates all three
forecasting models across the four horizons.

Forecast origins occur at seven-day intervals following the
initial chronological training period.

Models are trained using information available at each forecast
origin. Actual sales inside the forecast window are not used
to generate recursive predictions.

### Association Rule Mining

The Apriori algorithm identifies frequently purchased product
combinations using transaction-level basket data.

Association rules are evaluated using:

- Support: proportion of transactions containing both itemsets.
- Confidence: conditional probability of the consequent given
  the antecedent.
- Lift: association strength relative to independent purchasing.

The default minimum support is 0.02, and the minimum lift is 1.0.

### Financial Analytics

Financial calculations use user-provided selling prices,
unit production costs, and overhead expenses.

The application calculates estimated revenue, production costs,
gross profit, gross profit margins, and estimated net profit.

### Production and Inventory Planning

Forecasted sales are combined with a user-selected production
buffer to estimate recommended production quantities.

Recipe ingredients, batch yields, ingredient costs, and
available inventory are used to calculate estimated production
costs and ingredient purchasing requirements.

### Demand and Waste Tracking

Users can record daily production quantities, sales, and
known unfulfilled orders.

The application calculates unsold units, sell-through rates,
and observed demand.

Unsold units are treated as a potential waste indicator rather
than confirmed waste.

### Artificial Intelligence Integration

The AI Bakery Assistant uses Google Gemini to interpret
summarized business information, including:

- Historical sales
- Product associations
- Financial performance
- Sales forecasts
- Production recommendations
- Saved recipes and inventory
- Recorded demand

The assistant is instructed to ground numerical claims in
available business data and acknowledge missing information.

Its default forecasts use Linear Regression, a seven-day
forecast horizon, and a 10% production buffer.

## Results

### One-Day-Ahead Forecasting

The following results represent averages of product-level
evaluation metrics across the ten evaluated products.

| Model | MAE | RMSE |
|---|---:|---:|
| Linear Regression | 2.828 | 3.550 |
| Random Forest | 2.924 | 3.708 |
| Historical Average | 3.296 | 4.060 |

Linear Regression achieved the lowest average MAE and RMSE.

Compared with the Historical Average baseline, Linear
Regression reduced average MAE by approximately 14.2%
and average RMSE by approximately 12.6%.

Linear Regression and Random Forest each achieved the lowest
MAE for four products, while the Historical Average baseline
performed best for two products.

These findings demonstrate that model performance varies by
product and that greater model complexity does not necessarily
result in better predictive performance.

### Multi-Horizon MAE

| Horizon | Linear Regression | Random Forest | Historical Average |
|---|---:|---:|---:|
| 1 day | 2.729 | 2.695 | 2.907 |
| 7 days | 2.659 | 2.796 | 3.214 |
| 14 days | 2.703 | 2.860 | 3.236 |
| 30 days | 2.764 | 2.850 | 3.250 |

### Multi-Horizon RMSE

| Horizon | Linear Regression | Random Forest | Historical Average |
|---|---:|---:|---:|
| 1 day | 3.079 | 3.167 | 3.169 |
| 7 days | 3.323 | 3.516 | 3.998 |
| 14 days | 3.386 | 3.538 | 4.065 |
| 30 days | 3.403 | 3.543 | 4.015 |

Linear Regression achieved the lowest MAE across all three
multi-day forecasting horizons and the lowest RMSE across
all four horizons.

Random Forest achieved the lowest one-day MAE in the
expanding-window evaluation.

Linear Regression reduced seven-day MAE by approximately
17.3% and 30-day MAE by approximately 15.0% relative to
the Historical Average baseline.

Based on these findings, Linear Regression was selected as
the default forecasting model. Alternative models remain
available in the Production Planner.

### Association Rule Results

| Association | Support | Confidence | Lift |
|---|---:|---:|---:|
| Tea to Cake | 0.024 | 0.167 | 1.605 |
| Toast to Coffee | 0.024 | 0.704 | 1.472 |
| Medialuna to Coffee | 0.035 | 0.569 | 1.190 |
| Pastry to Coffee | 0.048 | 0.552 | 1.154 |
| Juice to Coffee | 0.021 | 0.534 | 1.117 |

Tea and Cake demonstrated the strongest association by lift
among the generated rules.

Approximately 70.4% of transactions containing Toast also
contained Coffee.

These associations provide potential product bundling ideas,
but do not establish causal relationships or guarantee
increased revenue.

## Technologies

- Python 3.12
- pandas
- NumPy
- scikit-learn
- mlxtend
- Streamlit
- Plotly
- SQLite
- Google Gemini API
- pytest
- uv
- Git and GitHub

## Repository Structure

    Project_3/
    |-- app.py
    |-- evaluate.py
    |-- evaluate_horizons.py
    |-- PROPOSAL.md
    |-- README.md
    |-- pyproject.toml
    |-- uv.lock
    |-- .gitignore
    |-- data/
    |-- src/
    |   |-- preprocessing.py
    |   |-- forecasting.py
    |   |-- association_rules.py
    |   |-- business.py
    |   |-- business_ui.py
    |   |-- database.py
    |   |-- assistant.py
    |-- tests/
    |   |-- test_bakewise.py
    |   |-- test_business.py
    |   |-- test_assistant.py
    |-- results/
        |-- forecast_metrics.csv
        |-- association_rules.csv
        |-- multihorizon_metrics.csv
        |-- multihorizon_summary.csv

The data directory contains local datasets and the SQLite
database when the application is configured and used.
Private data and credentials are excluded from version control.

## Installation

Install uv:

https://docs.astral.sh/uv/getting-started/installation/

Clone the repository:

    git clone https://github.com/secruz11/CS676-Algorithms-for-Data-Science.git

Navigate to the project:

    cd CS676-Algorithms-for-Data-Science/Project_3

Install dependencies:

    uv sync --python 3.12

Create the data directory if needed:

    mkdir -p data

Download the Bread Basket dataset from Kaggle, rename the CSV
to bakery_transactions.csv, and place it in the data directory.

## AI Assistant Configuration

The AI assistant requires a Google Gemini API key.

Obtain an API key from:

https://aistudio.google.com/apikey

Set the environment variable in your terminal:

    export GEMINI_API_KEY="YOUR_API_KEY"

Replace the placeholder with your own API key. Do not commit
API keys to GitHub.

The AI assistant uses the gemini-3.1-flash-lite model.
API availability and usage limits depend on the provider.

The other analytical features do not require a Gemini API key.

## Running the Application

    uv run streamlit run app.py

Open the local application URL displayed in the terminal.

## Running Model Evaluations

Original one-day-ahead evaluation:

    uv run python evaluate.py

Multi-horizon evaluation:

    uv run python evaluate_horizons.py

Evaluation outputs are saved in the results directory.

## Automated Testing

Run:

    uv run pytest -v

The project passed 22 automated tests covering:

- Lag feature construction
- Forecasting model evaluation
- Association rule mining
- Financial calculations
- Recipe costing
- Production buffers
- Ingredient purchasing requirements
- Demand analysis
- All three forecasting models across four forecast horizons
- SQLite database persistence
- AI business context construction

The automated AI context test does not require a live API call.

## Limitations

- Historical sales do not necessarily represent true demand.
- The original dataset represents one bakery over a limited
  historical period.
- The ten evaluated products were selected using full-dataset
  popularity rankings.
- Dates without recorded transactions are treated as zero-sales
  days, although store closures or missing records may exist.
- Longer forecasting horizons have fewer evaluation windows.
- Overlapping forecast windows may produce dependent errors.
- Recursive forecasting can accumulate prediction errors.
- Financial estimates depend on accurate user-provided inputs.
- Inventory calculations depend on accurate recipe quantities.
- Inventory records are maintained separately by product.
- Unsold products do not necessarily represent confirmed waste.
- Association rules do not establish causation or profitability.
- Forecasts begin after the final recorded sales date.
- AI-generated recommendations may contain inaccuracies.
- AI functionality depends on external API availability.
- SQLite storage is local to the application environment.
- Saved business settings are associated with individual datasets.
- The application is an academic prototype rather than a
  production-ready commercial system.

## Reflection

This project allowed me to combine my personal interest in
baking and entrepreneurship with the technical skills developed
throughout the Algorithms for Data Science course.

The initial objective was to develop a platform for sales
forecasting and purchasing pattern analysis. During development,
the project expanded to incorporate financial analytics,
production planning, recipe costing, inventory management,
database persistence, and generative artificial intelligence.

One of the most valuable findings was that Linear Regression
performed better overall than Random Forest, demonstrating
the importance of empirical model comparison rather than
assuming that a more complex algorithm will perform better.

The project also highlighted the importance of chronological
evaluation, preventing future information leakage, distinguishing
sales from demand, and recognizing the limitations of historical
transaction data.

Integrating analytical algorithms into an interactive application
demonstrated how data science can support practical business
decisions beyond standalone model development.

Future improvements could include longer historical datasets,
additional forecasting algorithms, shared inventory management,
automated transaction integrations, forecast uncertainty
estimates, and more extensive real-world business validation.

## Academic Purpose

BakeWise was developed as an academic project for CS676:
Algorithms for Data Science at Pace University.

It is intended for educational and business decision-support
purposes.
