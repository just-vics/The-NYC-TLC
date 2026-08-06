# The-NYC-TLC
This repository focuses on the analysis of taxi rides in New York City. I was tasked with uncovering insights to improve trip efficiency, maximize revenue, predict revenue and overall enhance customer experience.

As part of a structured data analytics master plan, I built a complete data pipeline from data extraction and transformation to dashboard visualization and predictive modeling. This project shows my ability to work with real-world datasets, write optimized SQL queries, automate workflows with Python, and deliver business-driven insights.

##  Table of Contents

- [Project Structure](#project-structure)
- [Tools](#tools)
- [Key Insights and Deliverables](#key-insights--deliverables)
- [Pipeline Overview](#pipeline-overview)
- [File Descriptions](#file-descriptions)


## Project Structure
![Project Structure](Images/Structure.jpg)

## Tools
| Tool / Language | Purpose |
| :--- | :--- |
| **DuckDB** | Lightweight, in-process analytics database for fast SQL queries |
| **SQL** | Data extraction, filtering, aggregation, and business logic |
| **Python** | ETL pipeline automation and predictive modeling |
| **scikit-learn** | Linear regression model for revenue forecasting |
| **Pandas / NumPy** | Data manipulation and numerical computations |
| **Power BI** | Dashboard creation and data visualization |
| **ODBC Driver** | Power BI connection to DuckDB |

## Key Insights and Deliverables

![Project Structure](Images/Dashboard.png)

### 1.Top-Pickup Zones by Average Speed
- Identified the **Top 5 pickup zones** with the highest average MPH.
- Excluded short trips (<1 mile), low fares (<$10), and midnight highway outliers to ensure realistic traffic speeds.

### 2. Total Revenue per Hour per Borough
- Aggregated revenue by **Pickup Borough** and **Hour of Day** (0–23).
- Reveals peak revenue hours and underperforming time slots for each borough.

### 3.Daily Revenue and February Predictions
- Aggregated daily revenue for each borough across **January 2023**.
- Built a **Linear Regression** model per borough to predict daily revenue for **February 2023**.

## Pipeline Overview
Extract Data(TAXI_BASE) -> Transform(filters) -> Build Model(Train Linear Regression per borough) -> Load(CSV files)

## File Descriptions

### SQL Scripts

| File | Description |
| :--- | :--- |
| `Avg_speed.sql` | Finds the Top 5 pickup zones with highest average MPH. Filters out short trips, low fares, and midnight outliers. |
| `Revenue_perZoneHour_.sql` | Aggregates total revenue by borough and hour of day (0–23). Includes all valid trips. |
| `Rev_perZone_Day.sql` | Aggregates daily revenue by borough for January 2023. Used as the training dataset for predictions. |

### Python Scripts

| File | Description |
| :--- | :--- |
| `pipe.py` | Full ETL pipeline: extracts data via DuckDB, trains a Linear Regression model per borough, and exports predictions. |
| `regression.py` | Script demonstrating the prediction workflow for the Bronx borough. |

### Output CSVs

| File | Description |
| :--- | :--- |
| `jan_actual.csv` | Actual daily revenue per borough for January 2023. |
| `feb_forecast.csv` | Predicted daily revenue per borough for February 2023. |
