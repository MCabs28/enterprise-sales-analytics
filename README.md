# Enterprise Sales Analytics

End-to-end analytics engineering project that transforms raw retail sales data into a business-ready analytics platform using Python ETL, PostgreSQL, SQL modeling, and Tableau Public visualization.

This project demonstrates the complete data lifecycle:

**Raw Excel Data → Python ETL → PostgreSQL Data Warehouse → Analytics Views → Tableau Dashboard**

The goal is to simulate how a real enterprise analytics team builds a reporting solution that enables executives and business stakeholders to make data-driven decisions.


# Project Overview

Organizations generate large amounts of sales data but require structured analytics solutions to answer important business questions:

- Which regions generate the most revenue?
- Which products drive profitability?
- Which customer segments create the highest value?
- How does sales performance change over time?
- How do discounts impact profitability?

This project builds an analytics pipeline that converts raw transactional data into meaningful business insights through automated data processing, analytical modeling, and visualization.


# Data Source

The raw dataset used in this project is the **Superstore retail sales dataset** obtained from Kaggle:

**Dataset:** Superstore Dataset  
**Source:** Kaggle  

https://www.kaggle.com/datasets/divyjn28/superstore-dataset?resource=download

The dataset contains retail transaction records including:

- Orders
- Customers
- Products
- Sales
- Discounts
- Profits
- Shipping information
- Regional data

The original Excel file:

```
Superstore.xls
```

is used as the raw source file for the ETL pipeline.


# Business Problem

The company has raw sales transaction data stored in an Excel workbook.

The business needs a reliable analytics solution that can:

- Clean and standardize raw data
- Store structured business data
- Create reusable analytical models
- Provide executive-level reporting
- Support decision-making through dashboards


# Solution Architecture

```
flowchart LR

A[Superstore.xls]
-->B[Python ETL Pipeline]

B --> C[Data Validation]

C --> D[Data Transformation]

D --> E[(PostgreSQL Database)]

E --> F[Analytics SQL Views]

F --> G[CSV Analytics Exports]

G --> H[Tableau Public Dashboard]
```

# Tech Stack

## Data Engineering

- Python
- Pandas
- SQLAlchemy
- PostgreSQL

## Data Modeling

- SQL
- Analytical Views
- Data Warehouse Concepts

## Data Visualization

- Tableau Public

## Development Tools

- Git
- VSCode
- DBeaver


# Project Workflow

## 1. Data Extraction

The pipeline extracts raw sales data from the Excel source file.

Process:

- Load `Superstore.xls`
- Read transaction records
- Validate file structure
- Prepare data for transformation


## 2. Data Cleaning & Transformation

Raw data is processed using Python.

Transformations include:

- Removing duplicate records
- Handling missing values
- Standardizing column names
- Converting data types
- Formatting dates
- Preparing analytical fields

## 3. Data Loading

Cleaned data is loaded into PostgreSQL.

The database provides:

- Structured storage
- Query performance
- Reliable analytics foundation


## 4. Analytics Modeling

SQL models and analytical views are created to support business reporting.

Examples:

- Sales performance analysis
- Regional revenue analysis
- Product profitability analysis
- Customer segment analysis
- Discount impact analysis


## 5. Dashboard Development

Analytics-ready datasets are exported and visualized using Tableau Public.

The dashboard provides executive-level insights through:

- KPI metrics
- Sales trends
- Regional performance
- Product analysis
- Customer segmentation


# Key Business Questions Answered

The analytics platform helps answer:

### Revenue Performance

- What are the total sales trends?
- Which regions generate the highest revenue?
- How does performance change over time?

### Product Analysis

- Which products generate the most revenue?
- Which products are most profitable?
- Which categories underperform?

### Customer Analysis

- Which customer segments provide the highest value?
- Which customers contribute the most revenue?

### Discount Analysis

- How do discounts affect profitability?
- Are high-discount transactions reducing margins?


# Skills Demonstrated

This project demonstrates practical experience with:

- Data Engineering workflows
- ETL pipeline development
- Python data processing
- PostgreSQL analytics databases
- SQL modeling
- Business intelligence reporting
- Dashboard development
- Analytics engineering concepts


# Author
**Mark Cabael**
