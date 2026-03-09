# Sales ETL Pipeline (Python / pandas)

Small ETL example written in Python using pandas. The script loads a raw sales csv dataset, performs some basic cleaning and aggregation, and exports a summarized dataset that could be used for reporting.

# What it does 

**Extract:**
- Reads raw sales data from a CSV file

**Transform:**
- Converts the date column to datetime
- Removes rows with missing values
- Aggregates total revenue by country

**Load:**
- Writes the aggregated dataset to a new CSV file

# Summary
This project is a simple example of an ETL workflow using pandas, similar to small data preparation tasks often used in analytics or BI pipelines.

