# BakeWise
### A Machine Learning–Powered Bakery Business Intelligence Platform

**Student:** Sarah Cruz  
**Course:** CS676 – Algorithms for Data Science  
**Institution:** Pace University  
**Assignment:** Project 3 – Your Own AI/ML Project

---

## 1. Project Description

BakeWise is a machine learning application designed to assist bakery businesses with understanding customer purchasing behavior and predicting future product sales.

Small businesses may have access to historical transaction data but lack the resources or technical knowledge to use that information effectively. This project aims to demonstrate how machine learning and data analytics can support business decision-making in the food industry.

I chose this project because of my personal interest in baking and my curiosity about how data science can be applied to small businesses. The application will provide an interactive platform where users can explore historical sales, forecast product sales, and identify products that are frequently purchased together.

## 2. Objectives and Goals

- Analyze historical bakery transaction data to identify sales trends and customer purchasing patterns.
- Develop machine learning models to predict daily product sales.
- Compare the performance of different forecasting algorithms.
- Identify potential product bundling opportunities using association rule mining.
- Develop an interactive and user-friendly application that presents analytical results.
- Demonstrate how machine learning can support inventory planning, production planning, and marketing decisions.

## 3. Dataset

The dataset selected for this project is **The Bread Basket**, which is publicly available through Kaggle.

| Dataset Characteristic | Description |
| --- | --- |
| Industry | Bakery and Food Retail |
| Item-Level Records | 20,507 |
| Unique Transactions | 9,465 |
| Unique Products | 94 |
| Collection Period | October 2016 – April 2017 |

### Dataset Variables

| Variable | Description |
| --- | --- |
| Transaction | Unique transaction identifier |
| Item | Product purchased |
| date_time | Date and time of purchase |
| period_day | Period of the day |
| weekday_weekend | Weekday or weekend classification |

These variables will be used to analyze customer purchasing behavior, identify sales patterns, and develop predictive models.

**Dataset Source:** [The Bread Basket – Kaggle](https://www.kaggle.com/datasets/mittalvasu95/the-bread-basket)

## 4. Planned Approach and Methodology

### 4.1 Data Preprocessing and Exploratory Analysis

The initial phase will involve preparing and organizing the transaction data. Exploratory data analysis will be conducted to examine:

- Product popularity
- Daily sales trends
- Hourly purchasing patterns
- Transaction frequency
- Customer purchasing behavior

### 4.2 Machine Learning and Sales Forecasting

Two machine learning algorithms will be implemented to forecast daily product sales:

| Algorithm | Purpose |
| --- | --- |
| Linear Regression | Establish an interpretable predictive model |
| Random Forest Regression | Capture more complex relationships in sales patterns |
| Historical Average | Provide a baseline for model comparison |

Feature engineering will incorporate historical sales, lag variables, rolling averages, and calendar-based variables.

A chronological training and testing split will be used to evaluate the models while reducing the risk of data leakage.

Model performance will be evaluated using:

- **Mean Absolute Error (MAE)**
- **Root Mean Squared Error (RMSE)**

### 4.3 Association Rule Mining

The Apriori algorithm will be implemented to identify products that customers frequently purchase together.

Association rules will be evaluated using:

- **Support:** How frequently a product combination occurs.
- **Confidence:** How frequently one product is purchased when another product is purchased.
- **Lift:** The strength of an association relative to independent purchasing behavior.

These findings may provide insight into potential product bundles, cross-selling opportunities, and promotional strategies.

### 4.4 Application Development

Streamlit will be used to develop an interactive application consisting of four main sections:

| Application Section | Functionality |
| --- | --- |
| Sales Dashboard | Explore historical sales and purchasing trends |
| Sales Forecasting | Generate predictions and compare model performance |
| Product Bundling | Identify frequently purchased product combinations |
| About | Provide information about the project and methodology |

The application will allow users to interact with the analytical results without requiring programming knowledge.

## 5. Technologies

| Technology | Purpose |
| --- | --- |
| Python | Primary programming language |
| Pandas | Data preprocessing and analysis |
| NumPy | Numerical computation |
| Scikit-learn | Machine learning and model evaluation |
| MLxtend | Apriori and association rule mining |
| Streamlit | Interactive application development |
| Pytest | Automated testing |
| Git and GitHub | Version control and documentation |

## 6. Expected Outcomes

The expected outcome is a functional machine learning application that demonstrates how historical bakery transaction data can be transformed into useful business insights.

BakeWise will allow users to:

- Identify popular bakery products.
- Visualize historical sales patterns.
- Generate next-day product sales predictions.
- Compare forecasting algorithm performance.
- Explore potential product bundles.
- Support data-driven production and inventory planning.

Although the dataset represents historical transactions from a single bakery, the project will demonstrate how similar analytical approaches could potentially be applied to other small food businesses.

## 7. Initial Progress

The following tasks have been completed during the initial development phase:

- [x] Project topic selection
- [x] Dataset identification and preparation
- [x] GitHub project initialization
- [x] Data preprocessing implementation
- [x] Initial forecasting model development
- [x] Association rule mining implementation
- [x] Working Streamlit prototype
- [x] Initial automated testing

The remaining work will focus on reviewing model performance, refining the application, documenting the final results, and completing the project reflection.

## 8. Project Resources

- [GitHub Project Repository](https://github.com/secruz11/CS676-Algorithms-for-Data-Science/tree/main/Project_3)
- [The Bread Basket Dataset](https://www.kaggle.com/datasets/mittalvasu95/the-bread-basket)

---

**Sarah Cruz | MS in Data Science | Pace University**
