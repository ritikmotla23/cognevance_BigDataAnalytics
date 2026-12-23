# 🛒 E-Commerce Big Data Analytics & Customer Intelligence

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Apache Spark](https://img.shields.io/badge/Apache_Spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Scikit Learn](https://img.shields.io/badge/Scikit_Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Excel](https://img.shields.io/badge/Microsoft_Excel-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)

---

## 📌 Project Overview

An end-to-end E-Commerce Big Data Analytics and Customer
Intelligence project designed to analyze retail transactions,
business performance, customer purchasing behavior,
customer segmentation, and churn prediction.

The project integrates Python, MySQL, Apache Spark,
Exploratory Data Analysis, Machine Learning, RFM Analysis,
K-Means Clustering, and an interactive Microsoft Excel
dashboard.

The analysis covers 100,000 transactions and 10,000
unique customers across six product categories and
eight Indian cities from 2023 to 2025.

---

## 📊 Interactive Excel Dashboard

![E-Commerce Dashboard](images/ecommerce_dashboard.png)

The dashboard provides a consolidated view of business
performance, customer behavior, profitability, customer
segments, and machine learning evaluation results.

### Dashboard Features

- 8 Key Performance Indicators
- 8 Analytical Visualizations
- 4 Interactive Slicers
- Revenue and Profit Analysis
- Customer Purchase Behavior Analysis
- RFM Customer Segmentation
- K-Means Customer Clustering
- Customer Churn Model Evaluation

### Dashboard Visualizations

| Visualization | Chart Type |
|---|---|
| Monthly Revenue Trend | Line Chart |
| Category-wise Revenue | Treemap |
| City-wise Profit | Horizontal Bar Chart |
| Payment Method Distribution | Doughnut Chart |
| RFM Customer Segmentation | Column Chart |
| Cluster-wise Revenue and Profit | Clustered Column Chart |
| K-Means Customer Clustering | Scatter Plot |
| Customer Churn Model Comparison | Clustered Bar Chart |

### Interactive Filters

- Category
- City
- Payment Method
- Year

**Note:** Slicers filter connected transaction-level
PivotTables and PivotCharts. Overall KPI cards and
imported machine learning visualizations remain static.

📥 [Download Excel Dashboard](dashboard/Ecommerce%20Big%20Data%20Analytics%20Dashboard.xlsx)

---

## 🎯 Project Objectives

- Analyze e-commerce business performance.
- Evaluate revenue, profit, and profit margins.
- Understand customer purchasing behavior.
- Identify high-performing product categories.
- Compare city-wise business profitability.
- Analyze customer payment preferences.
- Evaluate product return and delivery patterns.
- Process transaction data using Apache Spark.
- Perform RFM-based customer segmentation.
- Apply K-Means customer clustering.
- Develop and evaluate customer churn prediction models.
- Build an interactive business intelligence dashboard.
- Generate actionable business recommendations.

---

## 📁 Dataset Information

| Attribute | Details |
|---|---|
| Total Transactions | 100,000 |
| Unique Customers | 10,000 |
| Product Categories | 6 |
| Cities | 8 |
| Payment Methods | 4 |
| Analysis Period | 2023–2025 |
| Customer Clusters | 2 |
| Currency | INR |
| Domain | E-Commerce and Retail Analytics |

### Product Categories

- Beauty
- Books
- Electronics
- Fashion
- Home & Kitchen
- Sports

### Cities

- Bangalore
- Chennai
- Delhi
- Hyderabad
- Jaipur
- Kolkata
- Mumbai
- Pune

### Payment Methods

- Credit Card
- Debit Card
- UPI
- Cash on Delivery (COD)

---

## 📈 Key Performance Indicators

| Metric | Value |
|---|---:|
| Total Transactions | 100,000 |
| Total Customers | 10,000 |
| Total Net Revenue | ₹305.27 Crore |
| Total Profit | ₹86.11 Crore |
| Average Order Value | ₹30,527.26 |
| Profit Margin | 28.21% |
| Return Rate | 7.61% |
| Average Customer Rating | 3.74 / 5 |
| Total Categories | 6 |
| Total Cities | 8 |
| Total Customer Clusters | 2 |

### KPI Calculation Methodology

- Total Transactions: Count of transaction records.
- Total Customers: Distinct count of Customer ID.
- Total Revenue: Sum of net revenue.
- Total Profit: Sum of recorded profit.
- Average Order Value: Total Revenue / Total Transactions.
- Profit Margin: Total Profit / Total Revenue × 100.
- Return Rate: Returned Transactions / Total Transactions × 100.
- Average Rating: Mean customer rating.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and analytics |
| Pandas | Data manipulation |
| NumPy | Numerical computations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Apache Spark | Distributed data processing |
| PySpark | Spark-based data analytics |
| MySQL | Relational database integration |
| Scikit-learn | Machine learning and clustering |
| Jupyter Notebook | Interactive development |
| Parquet | Columnar data storage |
| Microsoft Excel | Dashboard development |
| Pivot Tables | Business data aggregation |
| Slicers | Interactive filtering |
| VS Code | Code and documentation |
| Git and GitHub | Version control |

---

## 🔄 Project Workflow

1. Data Cleaning and Preprocessing
2. Feature Engineering
3. MySQL Database Integration
4. Apache Spark Data Processing
5. Exploratory Data Analysis
6. Customer Behavior Analysis
7. RFM Customer Segmentation
8. Customer Churn Prediction
9. Machine Learning Model Evaluation
10. K-Means Customer Clustering
11. Business KPI Calculation
12. Excel Dashboard Development
13. Business Insights and Documentation

### Workflow Architecture

```mermaid
flowchart TD
    A[E-Commerce Transactions] --> B[Data Cleaning]
    B --> C[Feature Engineering]
    C --> D[MySQL Database]
    C --> E[Apache Spark]
    C --> F[Exploratory Data Analysis]
    E --> G[Parquet Storage]
    F --> H[RFM Analysis]
    F --> I[Churn Prediction]
    H --> J[K-Means Clustering]
    I --> K[Model Evaluation]
    D --> L[Business KPIs]
    J --> M[Excel Dashboard]
    K --> M
    L --> M
    M --> N[Business Insights]
```

---

## 🧹 Data Cleaning and Preprocessing

The preprocessing stage prepares transaction data for
business analytics, database integration, and machine
learning.

### Key Activities

- Dataset structure inspection
- Missing value analysis
- Duplicate record identification
- Data type validation
- Date conversion
- Numerical feature preparation
- Categorical feature preparation
- Transaction-level data processing
- Revenue and profitability analysis
- Customer-level aggregation

The cleaned dataset is stored in:

`data/cleaned_ecommerce_data.csv`

---

## ⚙️ Feature Engineering

Feature engineering transforms transaction data into
meaningful variables for business analysis and machine
learning.

### Analysis Features

- Revenue
- Net Revenue
- Cost
- Profit
- Discount information
- Purchase frequency
- Customer spending
- Customer recency
- Product return behavior
- Delivery performance
- Customer ratings
- Date-based features

The feature-engineered dataset is available in:

`data/featured_ecommerce_data.csv`

---

## 🗄️ MySQL Database Integration

MySQL is used to organize and analyze e-commerce
transaction data through a relational database system.

### Business Analysis Areas

- Total revenue and profit
- Customer purchase behavior
- Product category analysis
- City-wise profitability
- Payment method distribution
- Monthly revenue trends
- Product return analysis

### SQL Concepts Demonstrated

- SELECT
- WHERE
- GROUP BY
- ORDER BY
- Aggregate Functions
- Conditional Expressions
- Date-Based Analysis

Database integration is performed through the
MySQL integration notebook.

---

## ⚡ Apache Spark & Big Data Processing

Apache Spark is used to demonstrate distributed
data processing techniques on 100,000 e-commerce
transactions.

### PySpark Operations

- Loading transaction datasets
- DataFrame-based processing
- Data filtering
- Data aggregation
- Monthly sales analysis
- Category-wise revenue analysis
- Customer-level analysis
- Processed data storage in Parquet format

### Spark Output Files

| File | Purpose |
|---|---|
| spark_monthly_sales.csv | Monthly sales aggregation |
| spark_category_analysis.csv | Category-level analytics |
| spark_customer_analysis.csv | Customer-level analytics |
| ecommerce_processed.parquet | Processed columnar dataset |

The dataset demonstrates Spark-based analytical workflows,
rather than production-scale distributed benchmarking.

---

## 📊 Exploratory Data Analysis

### 1. Monthly Revenue Analysis

![Monthly Revenue](images/01_monthly_revenue.png)

Analysis of monthly business revenue and changes
in sales performance over time.

### 2. Category-wise Revenue

![Category Revenue](images/02_category_revenue.png)

Comparison of revenue contributions across six
product categories.

### 3. Payment Method Distribution

![Payment Distribution](images/03_payment_distribution.png)

Analysis of customer payment preferences.

### 4. City-wise Profit Analysis

![City Profit](images/04_city_profit.png)

Comparison of profitability across eight Indian cities.

### 5. Customer Spending Distribution

![Customer Spending](images/05_customer_spending.png)

Exploration of differences in total customer spending.

### 6. Customer Segmentation

![Customer Segments](images/06_customer_segments.png)

Classification of customers into behavioral segments.

### 7. Correlation Analysis

![Correlation Heatmap](images/07_correlation_heatmap.png)

Visualization of relationships between numerical
business variables.

### 8. Delivery and Return Analysis

![Delivery Return Analysis](images/08_delivery_return_analysis.png)

Exploration of delivery performance and product returns.

---

## 👥 RFM Customer Segmentation

RFM analysis evaluates customer purchasing behavior
using three important dimensions.

### RFM Components

| Component | Meaning |
|---|---|
| Recency | Time since the customer's latest purchase |
| Frequency | Number of customer purchases |
| Monetary | Total customer spending |

### Customer Segmentation Results

| Customer Segment | Customers | Percentage |
|---|---:|---:|
| Regular Customers | 4,633 | 46.33% |
| Loyal Customers | 2,113 | 21.13% |
| Inactive Customers | 1,916 | 19.16% |
| High Value Customers | 951 | 9.51% |
| Occasional Customers | 387 | 3.87% |
| Total | 10,000 | 100% |

### Business Applications

- Identify high-value customers.
- Understand customer loyalty.
- Target relevant customer groups.
- Develop customer retention strategies.
- Support personalized marketing campaigns.

---

## 🤖 Customer Churn Prediction

Customer churn prediction explores whether customer-level
features can identify customers likely to become inactive
under the project's churn definition.

### Machine Learning Algorithms

#### Logistic Regression

A classification algorithm used to estimate the
probability of customer churn.

#### Random Forest Classifier

An ensemble learning algorithm that combines multiple
decision trees for classification.

### Churn Distribution

![Churn Distribution](images/09_churn_distribution.png)

---

## 📋 Machine Learning Model Evaluation

### Actual Model Comparison

| Model | Accuracy | Precision | Recall | F1 Score | ROC AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 53.55% | 18.22% | 43.13% | 25.62% | 0.5023 |
| Random Forest | 64.15% | 17.72% | 25.61% | 20.95% | 0.4976 |

![Model Comparison](images/10_model_comparison.png)

### Model Performance Interpretation

- Random Forest achieves higher classification accuracy.
- Logistic Regression achieves higher recall and F1 score.
- Both models have ROC AUC values close to 0.50.
- Predictive discrimination is weak on the evaluated data.
- Accuracy alone is insufficient for selecting a churn model.
- Additional validation and feature improvements are required.

The current models are experimental and are not
recommended for production churn decisions without
further development and validation.

### Confusion Matrix

![Confusion Matrix](images/11_confusion_matrix.png)

### ROC Curve

![ROC Curve](images/12_roc_curve.png)

### Feature Importance

![Feature Importance](images/13_feature_importance.png)

### Churn Score Distribution

![Churn Score Distribution](images/14_churn_score_distribution.png)

---

## 🧠 K-Means Customer Clustering

K-Means is an unsupervised machine learning algorithm
used to group customers according to similarities
in their behavioral characteristics.

### Clustering Workflow

1. Prepare customer-level behavioral features.
2. Scale numerical features.
3. Evaluate different cluster counts.
4. Analyze the elbow curve.
5. Evaluate silhouette scores.
6. Generate customer clusters.
7. Analyze cluster-level business performance.

### Elbow Method

![Elbow Method](images/15_elbow_method.png)

### Clustering Results

| Metric | Value |
|---|---:|
| Selected Clusters | 2 |
| Best Silhouette Score | 0.2436 |
| Total Clustered Customers | 10,000 |

The silhouette score indicates relatively weak cluster
separation. The clusters are useful for exploratory
analysis but require further validation.

### Customer Cluster Visualization

![Customer Clusters](images/16_customer_clusters.png)

### Cluster Distribution

![Cluster Distribution](images/17_cluster_distribution.png)

### Cluster Heatmap

![Cluster Heatmap](images/18_cluster_heatmap.png)

---

## 📊 Customer Cluster Profiles

| Metric | Cluster 0 | Cluster 1 |
|---|---:|---:|
| Total Customers | 5,068 | 4,932 |
| Average Recency | 137.10 | 80.50 |
| Average Frequency | 8.18 | 11.87 |
| Average Spending | ₹207,649.44 | ₹405,587.73 |
| Average Return Rate | 9.92% | 5.26% |
| Total Revenue | ₹105.24 Cr | ₹200.04 Cr |
| Total Profit | ₹29.26 Cr | ₹56.85 Cr |

### Cluster Interpretation

#### Cluster 0 — Lower Engagement Customers

- Lower average purchase frequency.
- Lower average spending.
- Higher average recency.
- Higher average return rate.

#### Cluster 1 — Higher Engagement Customers

- Higher purchase frequency.
- Higher average customer spending.
- More recent purchasing activity.
- Lower average return rate.
- Higher overall revenue and profit contribution.

These labels are descriptive interpretations of
the observed cluster profiles.

Minor differences in displayed totals may occur
because monetary values are rounded to crores.

---

## 💾 Saved Machine Learning Models

| File | Purpose |
|---|---|
| churn_prediction_model.pkl | Saved churn prediction model |
| customer_segmentation_model.pkl | Saved customer clustering model |

Both model artifacts are available in the `models/`
directory.

Only load pickle files from trusted sources using
compatible Python and library versions.

---

## 📂 Dataset and Output Files

| File | Purpose |
|---|---|
| ecommerce_data.csv | Original transaction dataset |
| cleaned_ecommerce_data.csv | Cleaned transaction dataset |
| featured_ecommerce_data.csv | Feature-engineered dataset |
| ecommerce_processed.parquet | Spark-processed dataset |
| customer_features.csv | Customer-level features |
| customer_segmentation.csv | RFM and clustering results |
| cluster_profile.csv | Cluster-level business profiles |
| clustering_performance.csv | Clustering evaluation results |
| customer_churn_predictions.csv | Customer churn predictions |
| model_performance.csv | Classification evaluation metrics |
| spark_category_analysis.csv | Category-level Spark output |
| spark_customer_analysis.csv | Customer-level Spark output |
| spark_monthly_sales.csv | Monthly Spark aggregation |

---

## 💡 Key Business Insights

- The dataset contains 100,000 transactions from
  10,000 unique customers.

- Total net revenue reached approximately ₹305.27 crore.

- Total profit reached approximately ₹86.11 crore.

- Overall profit margin was 28.21%.

- Sports was the highest revenue-generating category.

- Mumbai was the most profitable city.

- Credit Card was the most frequently used payment method.

- Regular Customers formed the largest customer segment,
  representing 46.33% of all customers.

- High Value Customers represented 9.51% of customers.

- Cluster 1 generated approximately 65.5% of total revenue
  despite containing fewer customers than Cluster 0.

- Cluster 1 exhibited higher spending, higher purchase
  frequency, and lower average return rates.

- The current churn models show weak predictive
  discrimination and require further improvement.

---

## 📋 Business Recommendations

1. Develop loyalty programs for high-value and loyal customers.

2. Investigate re-engagement opportunities for inactive customers.

3. Monitor product returns and delivery performance.

4. Prioritize analysis of high-revenue product categories.

5. Evaluate profitability differences across cities.

6. Use RFM segments to support targeted marketing campaigns.

7. Study the purchasing behavior of higher-engagement customers.

8. Improve churn prediction through stronger behavioral features,
   validated churn definitions, and appropriate model evaluation.

9. Validate customer clusters before using them for operational
   marketing decisions.

10. Develop automated reporting and business monitoring systems.

---

## 📁 Project Structure

```text
cognevance_BigDataAnalytics/
│
├── dashboard/
│   └── Ecommerce Big Data Analytics Dashboard.xlsx
│
├── data/
│   ├── ecommerce_data.csv
│   ├── cleaned_ecommerce_data.csv
│   ├── featured_ecommerce_data.csv
│   ├── ecommerce_processed.parquet/
│   ├── customer_features.csv
│   ├── customer_segmentation.csv
│   ├── cluster_profile.csv
│   ├── clustering_performance.csv
│   ├── customer_churn_predictions.csv
│   ├── model_performance.csv
│   ├── spark_category_analysis.csv
│   ├── spark_customer_analysis.csv
│   └── spark_monthly_sales.csv
│
├── images/
│   ├── 01_monthly_revenue.png
│   ├── 02_category_revenue.png
│   ├── 03_payment_distribution.png
│   ├── 04_city_profit.png
│   ├── 05_customer_spending.png
│   ├── 06_customer_segments.png
│   ├── 07_correlation_heatmap.png
│   ├── 08_delivery_return_analysis.png
│   ├── 09_churn_distribution.png
│   ├── 10_model_comparison.png
│   ├── 11_confusion_matrix.png
│   ├── 12_roc_curve.png
│   ├── 13_feature_importance.png
│   ├── 14_churn_score_distribution.png
│   ├── 15_elbow_method.png
│   ├── 16_customer_clusters.png
│   ├── 17_cluster_distribution.png
│   ├── 18_cluster_heatmap.png
│   └── ecommerce_dashboard.png
│
├── models/
│   ├── churn_prediction_model.pkl
│   └── customer_segmentation_model.pkl
│
├── notebooks/
├── reports/
├── .gitignore
├── README.md
└── requirements.txt
```

---

## 📓 Jupyter Notebook Workflow

| Notebook | Purpose |
|---|---|
| 01 | Data Cleaning |
| 02 | Feature Engineering |
| 03 | MySQL Integration |
| 04 | PySpark Analysis |
| 05 | Exploratory Data Analysis |
| 06 | Customer Churn Prediction |
| 07 | Customer Segmentation |
| 08 | Project Summary |

Execute notebooks sequentially according to their numerical
prefixes after configuring the required environment.

---

## 🚀 Getting Started

### Step 1: Download the Repository

Clone or download the GitHub repository and navigate
to the project directory.

### Step 2: Create a Virtual Environment

```bash
python3 -m venv .venv
```

For macOS or Linux:

```bash
source .venv/bin/activate
```

For Windows:

```bash
.venv\Scripts\activate
```

### Step 3: Install Required Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Configure Apache Spark

- Install a Java version compatible with the project's
  PySpark version.
- Configure JAVA_HOME if required.
- Verify that PySpark is installed correctly.

```bash
java -version
```

```bash
python -c "import pyspark; print(pyspark.__version__)"
```

### Step 5: Configure MySQL

- Install and start MySQL Server.
- Configure the local database connection.
- Set the required database credentials locally.
- Do not publish database passwords or credentials.

### Step 6: Launch Jupyter Notebook

```bash
jupyter notebook
```

Open the notebooks directory and execute the eight
notebooks in numerical order.

### Step 7: Open the Excel Dashboard

1. Navigate to the dashboard directory.
2. Open the Excel workbook.
3. Explore the KPI cards and visualizations.
4. Use the connected slicers to filter transaction charts.
5. Review RFM customer segments and cluster profiles.
6. Analyze machine learning evaluation results.

---

## ⚠️ Project Limitations

- The analysis is based on the available project dataset.
- Dataset provenance and suitability must be verified before
  applying findings to real business populations.
- The dataset demonstrates big data processing concepts
  but does not benchmark production-scale Spark performance.
- Both churn models have ROC AUC scores close to 0.50.
- The silhouette score indicates limited cluster separation.
- RFM segments depend on the selected scoring criteria.
- Correlation does not establish causation.
- Excel slicers do not filter all analytical outputs.
- Additional real-world validation is required before
  deploying machine learning models.

---

## 🔮 Future Enhancements

- Advanced Machine Learning Feature Engineering
- XGBoost and LightGBM Classification
- Hyperparameter Tuning
- Class Imbalance Analysis
- Customer Lifetime Value Prediction
- Recommendation Systems
- Advanced Customer Segmentation
- Improved Churn Prediction
- Automated Data Pipelines
- Apache Kafka Streaming
- Cloud-Based Big Data Processing
- Power BI and Tableau Integration
- Dynamic KPI Filtering
- Automated Model Monitoring

---

## 🏅 Skills Demonstrated

- Python Programming
- Data Analytics
- Big Data Analytics
- Apache Spark and PySpark
- SQL and MySQL
- Data Cleaning
- Feature Engineering
- Exploratory Data Analysis
- Statistical Analysis
- Machine Learning
- Classification Modeling
- Model Evaluation
- RFM Analysis
- Customer Segmentation
- K-Means Clustering
- Parquet Data Storage
- Microsoft Excel
- Interactive Dashboard Development
- Business Intelligence
- Git and GitHub

---

## 🏁 Conclusion

This project demonstrates an integrated e-commerce
analytics workflow combining Python, MySQL, Apache Spark,
Machine Learning, and Microsoft Excel.

The analysis of 100,000 transactions provides insights
into revenue, profitability, customer purchasing behavior,
product categories, and regional business performance.

RFM analysis and K-Means clustering demonstrate customer
segmentation techniques, while churn prediction highlights
the importance of evaluating machine learning models
beyond accuracy alone.

The interactive Excel dashboard consolidates business
metrics and analytical outputs into a single interface.

---

## 👨‍💻 Author

**Ritik Gurjar**

B.Tech – Computer Science and Engineering (AI & ML)

Meerut Institute of Technology, Meerut

- [GitHub](https://github.com/ritikmotla23)
- [LinkedIn](https://www.linkedin.com/in/ritik-gurjar-700567302)

---

⭐ If you find this project useful, consider starring
the repository.