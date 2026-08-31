# Data Quality Decision Framework

## Overview

A practical data analytics framework for identifying, assessing, and
prioritizing data quality issues based on their potential business
impact.

In real-world data environments, teams may face several data quality
problems at the same time. Detecting these problems is important, but
detection alone does not answer a key operational question:

> Which data quality issue should be addressed first?

This project addresses that problem by combining data quality detection,
business impact assessment, Analytic Hierarchy Process (AHP)
prioritization, and an interactive Streamlit dashboard.

## Key Capabilities

-   Explore and profile structured datasets
-   Simulate common data quality problems
-   Detect data quality defects using validation rules
-   Quantify the business impact of identified issues
-   Prioritize issues using AHP
-   Visualize results through an interactive dashboard
-   Generate reusable CSV outputs for downstream analysis

## Problem Statement

Data engineering and analytics teams often encounter multiple data
quality issues across their pipelines. These issues can differ
significantly in frequency, severity, and effort required for
resolution.

A team may know that an issue exists, but without a structured
prioritization mechanism, remediation decisions can become dependent on
manual judgement.

This project provides a framework to move from:

"What is wrong with the data?"

to:

"What should we address first?"

## Framework

Raw Dataset
     ↓
Exploratory Data Analysis
     ↓
Controlled Defect Injection
     ↓
Data Quality Detection
     ↓
Business Impact Assessment
     ↓
AHP Prioritization
     ↓
Final Priority Ranking
     ↓
Streamlit Dashboard
```

## Data Quality Issues Covered

  -----------------------------------------------------------------------
  Issue                               Description
  ----------------------------------- -----------------------------------
  Missing Values                      Identifies records or fields where
                                      expected information is absent

  Duplicate Records                   Identifies repeated records that
                                      may create redundancy or inaccurate
                                      counts

  Schema Drift                        Detects unexpected structural or
                                      datatype changes

  Broken Relationships                Identifies invalid relationships
                                      between related datasets

  Volume Anomaly                      Detects abnormal changes in
                                      expected record volume

  Late Arriving Data                  Identifies data that arrives later
                                      than the expected processing window
  -----------------------------------------------------------------------

The defects are introduced in a controlled manner so that the detection
framework can be tested against known scenarios.

## Dataset

The project uses the **Olist Brazilian E-Commerce Dataset**, a publicly
available multi-table dataset.

The dataset contains information related to:

-   Customers
-   Orders
-   Order Items
-   Payments
-   Products
-   Sellers
-   Reviews

The primary Orders dataset used in the analysis contains 99,441
records and 8 columns.

## Business Impact Assessment

Each detected issue is evaluated using:

- Severity --- potential business consequence
- Frequency --- how frequently the issue occurs
- Resolution Effort --- relative effort required to resolve it

The weighted impact score used in the implementation is:


Impact Score =
0.4 × Severity
+ 0.4 × Frequency
+ 0.2 × Resolution Effort


The weights are configurable and can be changed according to
organizational priorities.

## AHP-Based Prioritization

The Analytic Hierarchy Process (AHP) is used for multi-criteria
prioritization.


Goal
  │
  └── Prioritize Data Quality Issues
             │
       ┌─────┼─────┐
       ↓     ↓     ↓
   Severity Frequency Resolution Effort
             │
             ↓
      Data Quality Issues
```

AHP provides a structured way to compare criteria and generate a final
ranking.

## Final Priority Ranking

The current implementation produced:

    Rank Data Quality Issue
  ------ ----------------------
       1 Volume Anomaly
       2 Schema Drift
       3 Broken Relationships
       4 Missing Values
       5 Late Arriving Data
       6 Duplicate Records

The ranking is specific to the criteria and weights used in this
implementation.

## Dashboard

An interactive dashboard was developed using **Streamlit**.

It brings together:

-   Data quality summary
-   Issue counts
-   Business impact scores
-   AHP priority ranking
-   Charts and visualizations
-   Decision-oriented summary information

Add your actual dashboard screenshot to `reports/dashboard.png` and use:

``` markdown
![Dashboard](reports/dashboard.png)
```

## Technology Stack

  Technology           Purpose
  -------------------- ---------------------------------------------
  Python               Data processing and application development
  Pandas               Data manipulation and quality analysis
  NumPy                Numerical calculations
  Matplotlib           Data visualization
  Streamlit            Interactive dashboard
  Jupyter Notebook     Analysis and experimentation
  Visual Studio Code   Development environment
  CSV                  Data and output storage

## Project Structure

``` text
data_quality_decision_framework/
│
├── data/
│   ├── raw/
│   ├── corrupted/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_defect_injection.ipynb
│   ├── 03_quality_detection.ipynb
│   ├── 04_business_impact_model.ipynb
│   └── 05_ahp_prioritization.ipynb
│
├── dashboard/
│   └── app.py
│
├── reports/
│   └── ahp_priority_chart.png
│
├── requirements.txt
└── README.md
```

## Notebook Workflow

### 01 --- Data Exploration

Profiles the dataset, including dimensions, columns, data types, missing
values, and basic exploratory analysis.

### 02 --- Defect Injection

Creates controlled scenarios for missing values, duplicates, schema
drift, broken relationships, volume anomalies, and late-arriving data.

### 03 --- Quality Detection

Applies validation rules to detect the introduced defects and generates:

``` text
quality_summary.csv
```

### 04 --- Business Impact Model

Calculates impact scores using severity, frequency, and resolution
effort.

Output:

``` text
impact_scores.csv
```

### 05 --- AHP Prioritization
 
Applies AHP and generates:

``` text
final_priority_scores.csv
```

## Installation

### 1. Clone the repository

``` bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd data_quality_decision_framework
```

### 2. Create a virtual environment

``` bash
python -m venv venv
```

On Windows:

``` bash
venv\Scripts\activate
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

## Running the Analysis

Run the notebooks in this order:

``` text
01_data_exploration.ipynb
        ↓
02_defect_injection.ipynb
        ↓
03_quality_detection.ipynb
        ↓
04_business_impact_model.ipynb
        ↓
05_ahp_prioritization.ipynb
```

## Running the Dashboard

``` bash
cd dashboard
python -m streamlit run app.py
```

The dashboard will normally be available at:

``` text
http://localhost:8501
```

## Generated Outputs

-   `quality_summary.csv` --- detected issue counts
-   `impact_scores.csv` --- business impact assessment
-   `final_priority_scores.csv` --- AHP-based priority ranking
-   `ahp_priority_chart.png` --- priority visualization

## Key Findings

-   Multiple data quality defects can be detected systematically using
    validation rules.
-   Different defects can have different levels of business importance.
-   Business impact scoring provides a common basis for comparing
    issues.
-   AHP provides a structured multi-criteria prioritization mechanism.
-   A dashboard makes the results easier to communicate to technical and
    business stakeholders.

## Business Use Cases

The framework can support:

-   Data Engineering teams
-   Data Quality teams
-   Data Governance teams
-   Analytics teams
-   Data Consulting teams
-   Business Intelligence teams

Potential applications include prioritizing pipeline defects, deciding
remediation order, supporting data governance reviews, and communicating
data quality risks.

## Limitations

-   The project uses a publicly available dataset rather than live
    enterprise data.
-   Quality defects are controlled scenarios rather than naturally
    occurring production incidents.
-   Scoring weights are configurable project assumptions.
-   The framework focuses on prioritization rather than automated
    remediation.
-   The current implementation is not a real-time streaming data quality
    system.

## Future Enhancements

-   Real-time data quality monitoring
-   Automated alerts
-   Machine-learning-based anomaly detection
-   Automated remediation workflows
-   Cloud deployment
-   Enterprise data platform integration
-   AHP sensitivity analysis
-   Domain-expert validation of scoring criteria
-   Support for multiple datasets
-   Integration with BI tools such as Power BI

## Skills Demonstrated

**Data Analytics** - Exploratory Data Analysis - Data profiling - Data
transformation - Data visualization

**Data Engineering** - Data validation - Data quality checks - Schema
validation - Referential integrity - Anomaly detection

**Decision Analytics** - Business impact assessment - Multi-Criteria
Decision Making - Analytic Hierarchy Process - Priority scoring

**Application Development** - Python - Streamlit - Dashboard
development - Analytical workflow design

## Dataset Source

Olist Brazilian E-Commerce Dataset:

https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Please refer to the original dataset source for applicable usage and
attribution requirements.

## Author

**Aastha Gupta**


## Project Takeaway

> Good data quality management is not only about finding what is
> wrong. It is also about understanding what matters most and deciding
> what should be addressed first.
