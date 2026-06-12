# Bluestock Mutual Fund Analytics Capstone Project

## Project Overview

This project focuses on end-to-end Mutual Fund Analytics using Python, SQLite, Jupyter Notebook, and Power BI.

The objective is to build a complete analytics pipeline that covers:

* Data ingestion
* Data cleaning and validation
* Exploratory Data Analysis (EDA)
* Performance analytics
* Risk analytics
* Investor analytics
* Interactive dashboard development

The project simulates a real-world asset management analytics workflow and provides actionable insights into mutual fund performance and investor behavior.

---

## Project Objectives

1. Build an automated ETL pipeline.
2. Store processed data in SQLite.
3. Perform exploratory data analysis.
4. Calculate mutual fund performance metrics.
5. Perform advanced risk analytics.
6. Develop an interactive Power BI dashboard.
7. Generate business insights and recommendations.

---

## Tech Stack

* Python
* Pandas
* NumPy
* SQLite
* Jupyter Notebook
* Power BI
* Git & GitHub

---

## Project Structure

```text
bluestock_mf_capstone/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── db/
│
├── notebooks/
│   ├── 01_data_ingestion.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_eda_analysis.ipynb
│   ├── 04_performance_analytics.ipynb
│   └── 05_advanced_analytics.ipynb
│
├── scripts/
│   ├── etl_pipeline.py
│   ├── run_pipeline.py
│   ├── live_nav_fetch.py
│   └── recommender.py
│
├── dashboard/
│   └── bluestock_mf_dashboard.pbix
│
├── reports/
│   ├── Final_Report.pdf
│   └── Bluestock_MF_Presentation.pptx
│
└── README.md
```

---

## Dataset Description

The project uses multiple mutual fund datasets:

* Fund Master
* NAV History
* AUM by Fund House
* Monthly SIP Inflows
* Category Inflows
* Industry Folio Count
* Scheme Performance
* Investor Transactions
* Portfolio Holdings
* Benchmark Indices

---

## ETL Pipeline

The ETL pipeline performs:

* Data extraction
* Missing value handling
* Duplicate removal
* Data validation
* Data transformation
* SQLite database loading

Run ETL Pipeline:

```bash
python scripts/etl_pipeline.py
```

Run Master Pipeline:

```bash
python scripts/run_pipeline.py
```

---

## Exploratory Data Analysis

EDA includes:

* Fund category distribution
* AUM growth analysis
* SIP trend analysis
* Correlation analysis
* Industry folio growth analysis

---

## Performance Analytics

Metrics calculated:

* CAGR
* Alpha
* Beta
* Sharpe Ratio
* Sortino Ratio
* Maximum Drawdown
* Tracking Error

---

## Advanced Analytics

Advanced analytics includes:

* Historical VaR (95%)
* Conditional VaR (CVaR)
* Rolling 90-Day Sharpe Ratio
* Investor Cohort Analysis
* SIP Continuity Analysis
* Fund Recommendation Engine
* Sector Concentration (HHI)

---

## Dashboard

Power BI dashboard contains:

1. Industry Overview
2. Fund Performance
3. Investor Analytics
4. SIP & Market Trends

Interactive slicers and filters are available on all dashboard pages.

---

## Key Findings

* Equity funds generated higher long-term returns than debt funds.
* SIP inflows showed consistent growth over the study period.
* Investor cohorts entering in recent years contributed significant investment volume.
* Certain funds exhibited higher downside risk based on VaR and CVaR.
* Portfolio concentration varied significantly across equity funds.

---

## Future Enhancements

* Streamlit Web Application
* Monte Carlo Simulation
* Portfolio Optimisation
* Automated Reporting
* Cloud Deployment

---

## Author

Raj Vijay Pawar

Bluestock Fintech Capstone Project
