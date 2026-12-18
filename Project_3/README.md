
# BakeWise

### A Machine Learning-Powered Bakery Business Intelligence Platform

**Author:** Sarah Cruz  
**Course:** CS676 - Algorithms for Data Science  
**University:** Pace University  
**Semester:** Fall 2026  

---

## Live Application

**[Launch BakeWise](https://bakewise-sarah.streamlit.app/)**

BakeWise is deployed on Streamlit Community Cloud and can be accessed directly through a web browser without requiring local installation.

The live application includes the public Bread Basket dataset, machine learning forecasts, product association analysis, financial analytics, production planning, recipe costing, inventory management, and a Gemini-powered AI assistant.

No additional dataset download or individual API key configuration is required to access the hosted demonstration.

The hosted application is intended for demonstration purposes. Business records may be shared within the hosted environment. Do not enter confidential business information.

## Recorded Application Demonstration

**[Watch the BakeWise Final Project Demo](https://drive.google.com/file/d/1AZp6alee1QQwd5eTUjKGN80DBb7SX7u6/view?usp=sharing)**

The recorded demonstration provides a walkthrough of BakeWise's functionality, machine learning models, business analytics, production planning, inventory management, and AI-powered business assistant.

---

## Project Overview

BakeWise is an interactive bakery business intelligence platform that integrates machine learning, association rule mining, financial analytics, production planning, inventory management, and generative artificial intelligence.

I chose this project because of my personal interest in baking and entrepreneurship, as well as my interest in applying data science to real-world business problems.

Small bakery owners must make frequent decisions regarding production quantities, product selection, pricing, ingredient purchasing, and inventory. These decisions can be challenging when historical sales information is not systematically analyzed.

The objective of BakeWise is to demonstrate how historical transaction data and user-provided business information can be transformed into actionable insights that support operational decision-making.

## Project Objectives

- Analyze historical bakery transaction data.
- Identify popular products and purchasing patterns.
- Develop and compare machine learning forecasting models.
- Evaluate forecasting performance across multiple time horizons.
- Identify product bundling opportunities using association rule mining.
- Calculate estimated revenue, production costs, and profitability.
- Support production planning and ingredient purchasing.
- Track recorded demand and unsold products.
- Integrate a large language model to interpret analytical results.
- Develop an accessible, interactive business intelligence application.

## Application Features

| Feature | Description |
|---|---|
| Sales Dashboard | Explore product popularity, historical sales trends, and purchasing patterns. |
| Custom Dataset Upload | Analyze transaction data from an individual business. |
| Sales Forecasting | Compare forecasting models and estimate future daily sales. |
| Product Bundling | Identify purchasing associations using Apriori. |
| Financial Analytics | Estimate revenue, production costs, gross profit, margins, and net profit. |
| Production Planner | Generate 1-, 7-, 14-, and 30-day production plans. |
| Recipe and Inventory | Calculate recipe costs, ingredient requirements, and purchasing quantities. |
| Demand and Waste | Track production, sales, unsold units, and recorded unfulfilled orders. |
| AI Bakery Assistant | Generate contextual business insights using Google Gemini. |
| Database Persistence | Store financial settings, recipes, inventory, and demand records using SQLite. |
| CSV Reports | Export analytical reports and production planning results. |

---

## Dataset

The original evaluation uses the publicly available Bread Basket dataset:

[Original Dataset on Kaggle](https://www.kaggle.com/datasets/mittalvasu95/the-bread-basket)

[View Included Dataset](data/bakery_transactions.csv)

The dataset is included directly in this GitHub repository and is available automatically when launching the hosted application.

### Dataset Characteristics

| Characteristic | Value |
|---|---:|
| Item-level transaction records | 20,507 |
| Unique transactions | 9,465 |
| Unique products | 94 |
| Calendar days | 162 |
| Start date | October 30, 2016 |
| End date | April 9, 2017 |

The original dataset contains transaction identifiers, product names, timestamps, and time-related purchasing information.

It does not contain product prices, ingredient costs, inventory levels, or production quantities. These additional business variables can be supplied by the application user.

The dataset is listed on Kaggle under a CC0 public domain license.

### Custom Dataset Upload

Users may also upload their own bakery transaction history using the application's downloadable CSV template.

The required columns are:

| Column | Description |
|---|---|
| Transaction | Unique transaction identifier |
| Item | Product name |
| date_time | Transaction timestamp in DD-MM-YYYY HH:MM format |

Each row represents one purchased item. Items purchased together should share the same transaction identifier.

Forecasting requires sufficient historical coverage. The application requires at least 37 calendar days of historical data for its forecasting models.

---

## System Architecture

BakeWise consists of four primary components:

1. **Presentation Layer:** Streamlit and Plotly provide the interactive user interface and data visualizations.

2. **Analytical Backend:** Python, pandas, NumPy, scikit-learn, and mlxtend perform data processing, machine learning, association rule mining, and business calculations.

3. **Persistence Layer:** SQLite stores business configurations, recipes, inventory information, and recorded demand.

4. **Artificial Intelligence Integration:** Google Gemini interprets summarized analytical results and provides contextual recommendations.

### Application Workflow

    Historical Sales Data or Custom CSV
                    |
                    v
           Data Preprocessing
                    |
                    v
           Analytical Backend
                    |
       ---------------------------
       |           |             |
    Forecasts   Apriori    Business Analytics
       |           |             |
       ---------------------------
                    |
                    v
           Streamlit Dashboard
                    |
                    v
         Gemini AI Assistant

The analytical backend performs forecasting, association rule mining, financial calculations, recipe costing, inventory calculations, and production planning.

The AI assistant receives summarized analytical results after user consent and generates contextual business recommendations.

---

## Methodology

### Data Preprocessing

Transaction timestamps are parsed and transformed into date-related features.

Daily product sales are aggregated by counting item-level transaction records. Dates without recorded sales for a product are represented as zero-sales days.

The preprocessing pipeline standardizes column names, removes invalid records, parses timestamps, and creates features for analysis and modeling.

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

Lagged and rolling features use previous observations rather than the target day's sales.

Random Forest uses 100 estimators and a random seed of 42.

Negative predictions are constrained to zero.

### One-Day-Ahead Evaluation

The ten most frequently purchased products are evaluated using a chronological 80/20 train-test split after lag construction.

Models are trained on earlier observations and evaluated on later observations using Mean Absolute Error (MAE) and Root Mean Squared Error (RMSE).

Previously observed sales are available when constructing features for each one-day-ahead prediction.

### Multi-Horizon Forecasting

Recursive forecasting is implemented for:

- 1 day
- 7 days
- 14 days
- 30 days

Predicted sales are incorporated into subsequent lagged features when actual future sales are unavailable.

An expanding-window backtesting procedure evaluates all three forecasting models across the four horizons.

Forecast origins occur at seven-day intervals following the initial chronological training period.

Models are trained using information available at each forecast origin. Actual sales inside the forecast window are not used to generate recursive predictions.

### Association Rule Mining

The Apriori algorithm identifies frequently purchased product combinations using transaction-level basket data.

Association rules are evaluated using:

- **Support:** Proportion of transactions containing both itemsets.
- **Confidence:** Conditional probability of the consequent given the antecedent.
- **Lift:** Association strength relative to independent purchasing.

The default minimum support is 0.02, and the minimum lift is 1.0.

Association rules provide evidence of purchasing patterns rather than causal relationships.

### Financial Analytics

Financial calculations use user-provided selling prices, unit production costs, and overhead expenses.

The application calculates:

- Estimated revenue
- Production costs
- Gross profit
- Gross profit margins
- Estimated net profit

These estimates depend on the accuracy and completeness of the financial information entered by the user.

### Production and Inventory Planning

Forecasted sales are combined with a user-selected production buffer to estimate recommended production quantities.

Recipe ingredients, batch yields, ingredient costs, and available inventory are used to calculate:

- Estimated ingredient cost per batch
- Estimated ingredient cost per product
- Required ingredient quantities
- Available ingredient stock
- Additional ingredient purchasing requirements

Users can transfer production planning results into the recipe and inventory management section.

### Demand and Waste Tracking

Users can record daily production quantities, sales, and known unfulfilled orders.

The application calculates:

- Recorded demand
- Unsold units
- Sell-through rates
- Known missed sales opportunities

Unsold units are treated as a potential waste indicator rather than confirmed waste.

Recorded demand represents sales and known unfulfilled orders. Unobserved customer demand cannot be measured directly.

### Artificial Intelligence Integration

The AI Bakery Assistant uses Google Gemini to interpret summarized business information, including:

- Historical sales
- Product associations
- Financial performance
- Sales forecasts
- Production recommendations
- Saved recipes and inventory
- Recorded demand

The assistant is instructed to ground numerical claims in available business data and acknowledge missing information.

Its default forecasts use Linear Regression, a seven-day forecast horizon, and a 10% production buffer.

Additional safeguards distinguish historical forecasts from current production recommendations. Forecasts that have already expired should not be used to generate current production or ingredient purchasing recommendations.

The language model serves as an interpretive layer rather than a replacement for the application's analytical algorithms.

---

## Results

### One-Day-Ahead Forecasting

The following results represent averages of product-level evaluation metrics across the ten evaluated products.

| Model | MAE | RMSE |
|---|---:|---:|
| Linear Regression | **2.828** | **3.550** |
| Random Forest | 2.924 | 3.708 |
| Historical Average | 3.296 | 4.060 |

Linear Regression achieved the lowest average MAE and RMSE.

Compared with the Historical Average baseline, Linear Regression reduced average MAE by approximately 14.2% and average RMSE by approximately 12.6%.

Linear Regression and Random Forest each achieved the lowest MAE for four products, while the Historical Average baseline performed best for two products.

These findings demonstrate that model performance varies by product and that greater model complexity does not necessarily result in better predictive performance.

### Multi-Horizon MAE

| Horizon | Linear Regression | Random Forest | Historical Average |
|---|---:|---:|---:|
| 1 day | 2.729 | **2.695** | 2.907 |
| 7 days | **2.659** | 2.796 | 3.214 |
| 14 days | **2.703** | 2.860 | 3.236 |
| 30 days | **2.764** | 2.850 | 3.250 |

### Multi-Horizon RMSE

| Horizon | Linear Regression | Random Forest | Historical Average |
|---|---:|---:|---:|
| 1 day | **3.079** | 3.167 | 3.169 |
| 7 days | **3.323** | 3.516 | 3.998 |
| 14 days | **3.386** | 3.538 | 4.065 |
| 30 days | **3.403** | 3.543 | 4.015 |

Linear Regression achieved the lowest MAE across all three multi-day forecasting horizons and the lowest RMSE across all four horizons.

Random Forest achieved the lowest one-day MAE in the expanding-window evaluation.

Linear Regression reduced seven-day MAE by approximately 17.3% and 30-day MAE by approximately 15.0% relative to the Historical Average baseline.

Based on these findings, Linear Regression was selected as the default forecasting model. Alternative models remain available in the Production Planner.

### Association Rule Results

| Association | Support | Confidence | Lift |
|---|---:|---:|---:|
| Tea to Cake | 0.024 | 0.167 | 1.605 |
| Toast to Coffee | 0.024 | 0.704 | 1.472 |
| Medialuna to Coffee | 0.035 | 0.569 | 1.190 |
| Pastry to Coffee | 0.048 | 0.552 | 1.154 |
| Juice to Coffee | 0.021 | 0.534 | 1.117 |

Tea and Cake demonstrated the strongest association by lift among the generated rules.

Approximately 70.4% of transactions containing Toast also contained Coffee.

These associations provide potential product bundling ideas, but do not establish causal relationships or guarantee increased revenue.

### Evaluation Outputs

The complete evaluation results are available in the following files:

- [One-Day Forecast Metrics](results/forecast_metrics.csv)
- [Association Rule Results](results/association_rules.csv)
- [Multi-Horizon Forecast Metrics](results/multihorizon_metrics.csv)
- [Multi-Horizon Evaluation Summary](results/multihorizon_summary.csv)

---

## Technologies

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| pandas | Data preprocessing and analysis |
| NumPy | Numerical calculations |
| scikit-learn | Machine learning and evaluation |
| mlxtend | Apriori association rule mining |
| Streamlit | Interactive frontend |
| Plotly | Data visualization |
| SQLite | Database persistence |
| Google Gemini API | Large language model integration |
| OpenAI ChatGPT | AI-assisted project development, coding, debugging, and documentation |
| pytest | Automated testing |
| uv | Dependency and environment management |
| Git and GitHub | Version control |
| GitHub Codespaces | Cloud development environment |
| Streamlit Community Cloud | Application deployment |

---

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
    |   |-- bakery_transactions.csv
    |-- src/
    |   |-- __init__.py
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

The public Bread Basket dataset is included in the repository.

Private business databases and API credentials are excluded from version control.

---

## Accessing BakeWise

### Option 1: Live Application (Recommended)

**[Open BakeWise](https://bakewise-sarah.streamlit.app/)**

The application is deployed on Streamlit Community Cloud.

No local installation, additional dataset download, or individual API key configuration is required to access the hosted demonstration.

The hosted AI assistant is subject to external API availability and usage limits.

### Option 2: Local Installation

Install uv:

https://docs.astral.sh/uv/getting-started/installation/

Clone the repository:

    git clone https://github.com/secruz11/CS676-Algorithms-for-Data-Science.git

Navigate to the project:

    cd CS676-Algorithms-for-Data-Science/Project_3

Install dependencies:

    uv sync --python 3.12

The public Bread Basket dataset is already included at:

    data/bakery_transactions.csv

No additional dataset download is required.

### AI Assistant Configuration

The hosted demonstration is configured to use the Google Gemini API through secure Streamlit secrets.

For local installations, obtain your own Gemini API key from:

https://aistudio.google.com/apikey

Set the environment variable in your terminal:

    export GEMINI_API_KEY="YOUR_API_KEY"

Replace the placeholder with your own API key.

Never commit API keys to GitHub.

The AI assistant uses the gemini-3.1-flash-lite model. API availability and usage limits depend on the provider.

The other analytical features do not require a Gemini API key.

### Running the Application Locally

    uv run streamlit run app.py

Open the local application URL displayed in the terminal.

### Running Through GitHub Codespaces

Alternatively, the application can be launched using GitHub Codespaces.

1. Open the main GitHub repository.
2. Select Code, followed by Codespaces.
3. Create a Codespace on the main branch.
4. Navigate to the Project_3 directory.
5. Install uv if it is not already available.
6. Install the project dependencies.

    uv sync --python 3.12

7. Start the application.

    uv run streamlit run app.py --server.address 0.0.0.0

8. Open the forwarded application port in the browser.

A Gemini API key is required to access the AI assistant when running the application independently.

---

## Running Model Evaluations

Original one-day-ahead evaluation:

    uv run python evaluate.py

Multi-horizon evaluation:

    uv run python evaluate_horizons.py

Evaluation outputs are saved in the results directory.

---

## Automated Testing

Run:

    uv run pytest -v

During development, the project passed 22 automated tests covering:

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

---

## Limitations

- Historical sales do not necessarily represent true demand.
- The original dataset represents one bakery over a limited historical period.
- The ten evaluated products were selected using full-dataset popularity rankings.
- Dates without recorded transactions are treated as zero-sales days, although store closures or missing records may exist.
- Longer forecasting horizons have fewer evaluation windows.
- Overlapping forecast windows may produce dependent errors.
- Recursive forecasting can accumulate prediction errors.
- Financial estimates depend on accurate user-provided inputs.
- Inventory calculations depend on accurate recipe quantities.
- Inventory records are maintained separately by product.
- Unsold products do not necessarily represent confirmed waste.
- Association rules do not establish causation or profitability.
- Forecasts begin after the final recorded sales date rather than automatically beginning on the current date.
- AI-generated recommendations may contain inaccuracies.
- AI functionality depends on external API availability and usage limits.
- SQLite storage is local to the application environment and is not designed for isolated multi-user cloud deployments.
- Hosted database records may be shared between visitors and may not persist indefinitely across application restarts.
- Saved business settings are associated with individual datasets.
- The application is an academic prototype rather than a production-ready commercial system.

---

## Reflection

This project allowed me to combine my personal interest in baking and entrepreneurship with the technical skills developed throughout the Algorithms for Data Science course.

The initial objective was to develop a platform for sales forecasting and purchasing pattern analysis. During development, the project expanded to incorporate financial analytics, production planning, recipe costing, inventory management, database persistence, and generative artificial intelligence.

One of the most valuable findings was that Linear Regression performed better overall than Random Forest, demonstrating the importance of empirical model comparison rather than assuming that a more complex algorithm will perform better.

The project also highlighted the importance of chronological evaluation, preventing future information leakage, distinguishing sales from demand, and recognizing the limitations of historical transaction data.

Integrating analytical algorithms into an interactive application demonstrated how data science can support practical business decisions beyond standalone model development.

Developing the AI assistant demonstrated the importance of grounding language model responses in actual analytical results. During development, I encountered challenges related to API configuration, forecast interpretation, and the generation of recommendations based on outdated historical data.

These challenges emphasized the importance of incorporating safeguards and communicating uncertainty when integrating generative AI into business intelligence systems.

ChatGPT supported the development and debugging process and helped guide the implementation of the application's features. Reviewing its suggestions, executing the code, evaluating the results, and troubleshooting errors demonstrated the importance of human oversight when using generative AI for software development.

Deploying BakeWise to Streamlit Community Cloud also provided experience with application hosting, dependency management, secure API configuration, and making a machine learning application accessible to external users.

## Future Improvements

Potential future enhancements include:

- Incorporating longer historical datasets from multiple bakeries.
- Evaluating additional forecasting algorithms.
- Introducing prediction intervals and uncertainty estimates.
- Integrating real-time sales and point-of-sale systems.
- Developing shared ingredient inventory management.
- Implementing individual user accounts and secure cloud database storage.
- Expanding evaluation of AI-generated recommendations.
- Conducting usability testing with actual bakery owners.

---

## Conclusion

BakeWise demonstrates how machine learning, association rule mining, business analytics, database systems, and generative artificial intelligence can be integrated into a single decision-support platform.

The forecasting results demonstrate the value of comparing machine learning approaches against a baseline and evaluating models across multiple prediction horizons.

Although the application has limitations, it provides a functional example of how data science can be applied to operational challenges faced by small businesses.

The completed application transforms historical sales and user-provided business information into interactive visualizations, predictive estimates, operational calculations, and contextual recommendations.

---

## Acknowledgment of AI-Assisted Development

OpenAI's ChatGPT was used as an AI-assisted development tool throughout this project.

Its use included:

- Project brainstorming and scope development
- Application architecture and feature planning
- Source code generation and implementation guidance
- Debugging and troubleshooting
- Machine learning implementation and evaluation guidance
- Automated test development
- User interface development
- Technical documentation
- GitHub and Streamlit deployment assistance

I selected the project topic, guided the application's features and development, executed the code, reviewed the analytical outputs, tested the application's functionality, and prepared the recorded demonstration.

Google Gemini was integrated separately into BakeWise as the application's large language model to interpret business data and generate contextual recommendations.

ChatGPT was used to support the development process, while Gemini serves as the integrated AI assistant within the deployed application.

AI-generated code, explanations, and recommendations are subject to review and verification. Their use does not replace the need for testing, empirical evaluation, or human judgment.

---

## Project Resources

- [Live BakeWise Application](https://bakewise-sarah.streamlit.app/)
- [Recorded Project Demonstration](https://drive.google.com/file/d/1AZp6alee1QQwd5eTUjKGN80DBb7SX7u6/view?usp=sharing)
- [Project Proposal](PROPOSAL.md)
- [Included Bakery Dataset](data/bakery_transactions.csv)
- [Original Kaggle Dataset](https://www.kaggle.com/datasets/mittalvasu95/the-bread-basket)
- [Evaluation Results](results/)
- [Source Code](src/)
- [Automated Tests](tests/)

---

## Academic Purpose

BakeWise was developed by Sarah Cruz as the final project for CS676: Algorithms for Data Science at Pace University, Fall 2026.

It is intended for educational and business decision-support purposes.

