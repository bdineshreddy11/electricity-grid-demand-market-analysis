
<div align="center">

<img src="https://img.shields.io/badge/⚡_ELECTRICITY_GRID_DEMAND-AND_MARKET_ANALYSIS-173B5E?style=for-the-badge" />

# ELECTRICITY GRID DEMAND
# & MARKET ANALYSIS

### 🇮🇳 INDIA | DATA ANALYTICS & BUSINESS INTELLIGENCE

**Turning Raw Electricity Data into Meaningful Business Insights**

<br/>

<img src="https://img.shields.io/badge/Python-Automation-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/MongoDB-Storage-47A248?style=for-the-badge&logo=mongodb&logoColor=white"/>
<img src="https://img.shields.io/badge/MySQL-Database-4479A1?style=for-the-badge&logo=mysql&logoColor=white"/>
<img src="https://img.shields.io/badge/SQL-Analysis-003B57?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Power_BI-Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black"/>

<br/>

<img src="https://img.shields.io/badge/PROJECT-END_TO_END_ANALYTICS-173B5E?style=flat-square"/>
<img src="https://img.shields.io/badge/DOMAIN-ENERGY_&_POWER-20A6A6?style=flat-square"/>
<img src="https://img.shields.io/badge/STATUS-COMPLETED-238636?style=flat-square"/>

<br/><br/>

**[ PROJECT REPOSITORY ](https://github.com/bdineshreddy11/electricity-grid-demand-market-analysis)**

</div>

---

## 🔷 01 | PROJECT OVERVIEW

The **Electricity Grid Demand & Market Analysis (India)** project is an end-to-end Data Analytics and Business Intelligence solution developed to analyse electricity demand patterns across Indian states and different time periods.

The project integrates API-based data collection, Python automation, MongoDB, MySQL, SQL business analysis and Power BI dashboard development.

The objective is to transform raw electricity demand records into structured analytical information and present meaningful insights through an interactive dashboard.

### 🎯 Business Problem

Electricity demand varies across different Indian states and changes over time. Data collected from multiple sources can make it difficult to understand overall demand patterns, compare state-wise performance, analyse peak demand behaviour and monitor data availability.

Manual analysis of these records can be time-consuming and makes it harder to obtain a consolidated view.

**The business challenge is to build a structured analytics solution that converts raw electricity demand data into meaningful information for demand monitoring, state-wise comparison and electricity planning discussions.**

### 💡 Project Objectives

- Collect electricity demand data through an API.
- Automate data cleaning and transformation using Python.
- Store raw records in MongoDB.
- Load processed records into MySQL.
- Design a relational Star Schema.
- Perform business analysis using SQL.
- Develop analytical measures using DAX.
- Build an interactive Power BI dashboard.
- Analyse demand trends, state performance, peak demand and source-level data.

---

## 🔷 02 | TECHNOLOGY STACK

<div align="left">

| Technology | Application |
|:---:|---|
| **Python** | API integration, data cleaning and automation |
| **India Energy Atlas API** | Electricity demand data collection |
| **MongoDB** | Raw data storage |
| **MySQL** | Staging and analytical database |
| **SQL** | Business analysis and data validation |
| **Star Schema** | Analytical data modelling |
| **Power BI** | Interactive dashboard development |
| **DAX** | KPI and analytical calculations |

</div>

---

## 🔷 03 | END-TO-END DATA ARCHITECTURE

The project follows a structured data pipeline from API collection to business intelligence reporting.

```mermaid
flowchart TD
    A[" India Energy Atlas API"]
    B[" Python Data Collection"]
    C[(" MongoDB Raw Data")]
    D["Python Cleaning & Transformation"]
    E[(" MySQL Staging")]
    F[" Stored Procedure"]
    G[(" MySQL Star Schema")]
    H[" SQL Business Analysis"]
    I[" Power BI Data Model"]
    J[" DAX Measures & KPIs"]
    K[" Interactive Dashboard"]

    A --> B --> C --> D --> E --> F --> G --> H --> I --> J --> K

    style A fill:#173B5E,color:#fff
    style B fill:#2878B5,color:#fff
    style C fill:#287A55,color:#fff
    style D fill:#20A6A6,color:#fff
    style E fill:#4479A1,color:#fff
    style F fill:#52677C,color:#fff
    style G fill:#173B5E,color:#fff
    style H fill:#2878B5,color:#fff
    style I fill:#E5B95C,color:#172B3A
    style J fill:#20A6A6,color:#fff
    style K fill:#173B5E,color:#fff
```

### 🔄 Pipeline Explanation

| Stage | Process | Technology |
|:---:|---|---|
| 01 | Data Collection | India Energy Atlas API |
| 02 | Raw Data Storage | MongoDB |
| 03 | Data Cleaning | Python |
| 04 | Data Loading | MySQL |
| 05 | Data Modelling | Star Schema |
| 06 | Business Analysis | SQL |
| 07 | Analytical Calculations | DAX |
| 08 | Reporting | Power BI |

---

## 🔷 04 | POWER BI INTERACTIVE DASHBOARD

The Power BI dashboard is designed with four button-based analysis sections. Each button provides access to a different group of analytical charts.

### 📊 Dashboard Overview

The dashboard helps users explore electricity demand trends, compare state performance, understand peak demand behaviour and monitor data source coverage.

### 01. 📈 DEMAND TREND ANALYSIS

<details>
<summary><strong>Explore Demand Trend Analysis</strong></summary>

**Business Question:** How does electricity demand change over time?

**Charts and Analysis:**

- Electricity Demand Trend
- Monthly Average Demand Trend
- Actual Demand vs Peak Demand Trend
- Daily Average Demand Comparison
- Day-wise Demand Pattern

**Business Value:** Helps users understand demand variations across days and months.

</details>

### 02. 🗺️ STATE PERFORMANCE ANALYSIS

<details>
<summary><strong>Explore State Performance Analysis</strong></summary>

**Business Question:** How does electricity demand differ across Indian states?

**Charts and Analysis:**

- State-wise Average Demand
- State Performance Ranking
- State-wise Demand vs Peak Demand
- State-wise Maximum Demand
- State-wise Demand Distribution

**Business Value:** Helps identify differences in electricity demand levels across states.

</details>

### 03. ⚡ PEAK DEMAND ANALYSIS

<details>
<summary><strong>Explore Peak Demand Analysis</strong></summary>

**Business Question:** How does peak electricity demand vary across states and time periods?

**Charts and Analysis:**

- State-wise Highest Peak Demand
- Peak Demand Trend
- State-wise Average Demand vs Peak Demand
- Monthly Peak Demand Analysis
- Grid Frequency Trend

**Business Value:** Helps examine peak demand behaviour and higher demand levels.

</details>

### 04. 🔍 SOURCE ANALYSIS

<details>
<summary><strong>Explore Source Analysis</strong></summary>

**Business Question:** How is electricity demand data represented across different sources?

**Charts and Analysis:**

- Records by Data Source
- Average Demand by Data Source
- Maximum Demand by Data Source
- Average Records per State by Data Source
- Daily Data Collection Trend by Source

**Business Value:** Helps monitor data availability and compare source-level contributions.

</details>

---

## 🔷 05 | DASHBOARD SCREENSHOTS

The following screenshots showcase the four interactive dashboard sections.

**Important:** Save your actual Power BI screenshots in the `assets/dashboard/` folder using the filenames below. The images will then appear automatically in this README.


## 🔷 05 | DASHBOARD 

### 📈 01. Demand Trend Analysis

<table border="4" cellpadding="8" cellspacing="0">
<tr>
<td align="center" bordercolor="#2878B5">
<img src="Outputs/Demand_Analysis.png" alt="Demand Trend Analysis Dashboard" width="100%">
</td>
</tr>
</table>

### 🗺️ 02. State Performance Analysis

<table border="2" cellpadding="8" cellspacing="0">
<tr>
<td align="center" bordercolor="#16A085">
<img src="Outputs/State_wise_Analysis.png" alt="State Performance Analysis Dashboard" width="100%">
</td>
</tr>
</table>

### ⚡ 03. Peak Demand Analysis

<table border="2" cellpadding="8" cellspacing="0">
<tr>
<td align="center" bordercolor="#E0A020">
<img src="Outputs/Peak_Demand.png" alt="Peak Demand Analysis Dashboard" width="100%">
</td>
</tr>
</table>

### 🔍 04. Source Analysis

<table border="2" cellpadding="8" cellspacing="0">
<tr>
<td align="center" bordercolor="#34495E">
<img src="Outputs/Source_Analysis.png" alt="Source Analysis Dashboard" width="100%">
</td>
</tr>
</table>


---

## 🔷 06 | DATABASE DESIGN – STAR SCHEMA

A Star Schema is used to organise electricity demand observations for analytical reporting.

### ⭐ Fact Table

**`factelectricitydemand`**

Stores electricity demand observations and the keys connecting the dimension tables.

Important columns:

- `source_row_id`
- `state_key`
- `date_key`
- `source_key`
- `collected_at`
- `observation_timestamp`
- `demand_mw`
- `peak_mw`
- `frequency_hz`

### 📚 Dimension Tables

| Dimension Table | Description |
|---|---|
| `dimstate` | State name and geography type |
| `dimdate` | Date, year, quarter, month and day details |
| `dimsource` | Data source information |

### 🔗 Relationships

```text
                  dimstate
                     |
                     |
dimdate ------ factelectricitydemand ------ dimsource
```

**Relationship design:**

- `dimstate[state_key]` → `factelectricitydemand[state_key]`
- `dimdate[date_key]` → `factelectricitydemand[date_key]`
- `dimsource[source_key]` → `factelectricitydemand[source_key]`

Each dimension table has a one-to-many relationship with the fact table.

---

## 🔷 07 | DATA QUALITY & VALIDATION

Data quality is an important part of the analytics pipeline. Before performing business analysis, records should be checked for completeness, consistency, accuracy and reliability.

### 🛡️ Data Quality Checks

| No. | Validation Check | Purpose |
|:---:|---|---|
| 01 | Missing Value Check | Identify NULL or blank values in important columns |
| 02 | Duplicate Record Check | Identify repeated source records |
| 03 | Data Type Validation | Verify correct date, numeric and text data types |
| 04 | Demand Value Validation | Identify invalid or unexpected demand values |
| 05 | Date Validation | Check valid observation dates and date-key mapping |
| 06 | State Validation | Check valid state names and geography classifications |
| 07 | Source Validation | Verify source identifiers and source names |
| 08 | Referential Integrity | Check fact-table keys against dimension tables |
| 09 | Aggregate Record Validation | Separate All India aggregate records from state-level records |
| 10 | Data Completeness | Check the availability of important demand fields |
| 11 | Data Coverage | Examine state, date and source coverage |

### 🔍 Data Quality Dimensions

<div align="center">

| Quality Dimension | What It Measures |
|:---:|---|
| **Completeness** | Are required data values available? |
| **Uniqueness** | Are duplicate records controlled? |
| **Validity** | Are values within acceptable formats and rules? |
| **Consistency** | Do related tables and records agree? |
| **Accuracy** | Do records represent the intended observations? |
| **Integrity** | Are fact and dimension relationships valid? |

</div>

### 📋 Data Quality Results

Use this table to record the actual results from your Python validation scripts and SQL checks.

| Validation Metric | Actual Result |
|---|---|
| Total Records Checked | Add verified count |
| Missing Demand Values | Add verified count |
| Duplicate Records | Add verified count |
| Invalid Date Records | Add verified count |
| Invalid State Records | Add verified count |
| Missing Dimension Keys | Add verified count |
| Demand Data Completeness | Add verified percentage |

> **Note:** Validation metrics should be populated from actual project outputs. Do not treat a validation check as passed until its result has been verified.

---

## 🔷 08 | SQL BUSINESS ANALYSIS

SQL was used to analyse electricity demand data and answer business-related questions.

Key analysis areas:

- Overall electricity demand analysis.
- State-wise average demand comparison.
- State performance ranking.
- Maximum and peak demand analysis.
- Daily and monthly demand trends.
- Demand variation analysis.
- Data source comparison.

**Analytical objective:** Convert structured database records into useful information that supports electricity demand monitoring and comparison.

---

## 🔷 09 | POWER BI & DAX

Power BI is used to build an interactive reporting layer on top of the MySQL analytical data.

### Dashboard Features

- KPI cards for important demand indicators.
- Interactive slicers and filters.
- State-wise comparisons.
- Time-based demand analysis.
- Four-button navigation using bookmarks.
- Source-level analysis.
- DAX-based analytical measures.

### DAX Analysis

Measures were developed for:

- Average Demand MW
- Maximum Demand MW
- Maximum Peak MW
- Previous Year Demand
- Year-over-Year Demand Change
- Year-to-Date Average Demand
- State Average Demand Rank
- State Peak Rank
- Records by Source
- Demand Data Completeness

---

## 🔷 10 | BUSINESS VALUE

The project provides an analytical view of electricity demand data through a structured pipeline and interactive dashboard.

| Business Area | Analytical Value |
|---|---|
| Demand Monitoring | Explore demand patterns over time |
| State Comparison | Understand differences in state-wise demand |
| Peak Demand | Examine higher demand levels and variations |
| Source Monitoring | Review data availability across sources |
| Decision Support | Provide information for planning discussions |

**The project focuses on analytical monitoring and reporting. It is not an electricity demand forecasting or real-time grid-control system.**

---

## 🔷 11 | DATA REFRESH WORKFLOW

The data pipeline can be refreshed through the following sequence:

1. Collect updated records from the API.
2. Store raw records in MongoDB.
3. Execute Python cleaning and transformation.
4. Load processed data into MySQL staging.
5. Execute the stored procedure to refresh the Star Schema.
6. Perform SQL validation and analysis.
7. Refresh the Power BI dataset to display updated information.

---

## 🔷 12 | FUTURE ENHANCEMENTS

Potential improvements for future development:

- Extend historical data coverage for year-over-year analysis.
- Develop and validate electricity demand forecasting models.
- Introduce additional data-quality monitoring.
- Integrate more verified electricity-sector datasets.
- Improve automated refresh monitoring.
- Add further analytical comparisons for electricity planning.

---

## 🔷 13 | SKILLS DEMONSTRATED

<p align="center">

<img src="https://img.shields.io/badge/API_Integration-173B5E?style=flat-square"/>
<img src="https://img.shields.io/badge/Python_Automation-3776AB?style=flat-square"/>
<img src="https://img.shields.io/badge/Data_Cleaning-20A6A6?style=flat-square"/>
<img src="https://img.shields.io/badge/MongoDB-47A248?style=flat-square"/>
<img src="https://img.shields.io/badge/MySQL-4479A1?style=flat-square"/>
<img src="https://img.shields.io/badge/SQL_Analysis-003B57?style=flat-square"/>
<img src="https://img.shields.io/badge/Star_Schema-2878B5?style=flat-square"/>
<img src="https://img.shields.io/badge/Power_BI-F2C811?style=flat-square"/>
<img src="https://img.shields.io/badge/DAX-20A6A6?style=flat-square"/>
<img src="https://img.shields.io/badge/Business_Analysis-173B5E?style=flat-square"/>

</p>

---

## 🔷 14 | PROJECT INFORMATION

| Details | Information |
|---|---|
| Project Title | Electricity Grid Demand & Market Analysis (India) |
| Domain | Data Analytics & Business Intelligence – Energy Sector |
| Data Source | India Energy Atlas API |
| Data Storage | MongoDB and MySQL |
| Programming | Python |
| Analysis | SQL |
| Dashboard | Microsoft Power BI |
| Calculations | DAX |
| Project Status | Completed |

---

## 👨‍💻 ABOUT THE AUTHOR

<div align="center">

### B. DINESH REDDY

**Aspiring Data Analyst | Data Analytics & Business Intelligence**

Building practical data analytics solutions using Python, SQL, MySQL and Power BI.

<br/>

<a href="https://github.com/bdineshreddy11">
<img src="https://img.shields.io/badge/GitHub-bdineshreddy11-181717?style=for-the-badge&logo=github"/>
</a>

<br/><br/>

**Project Repository**

[Electricity Grid Demand & Market Analysis](https://github.com/bdineshreddy11/electricity-grid-demand-market-analysis)

<br/>

---

### ⚡ FROM RAW DATA TO BUSINESS INSIGHTS

**COLLECT → CLEAN → STORE → ANALYSE → VISUALISE → INTERPRET**

</div>
