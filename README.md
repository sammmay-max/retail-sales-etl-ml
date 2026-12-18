# Retail Sales ETL + ML Pipeline

An end-to-end data project by **Samay Wasekar** — B.Tech CSE (AI/ML), DY Patil International University, Pune.
It simulates what a data team does every day: take messy raw sales data, clean it with an ETL pipeline,
load it into a warehouse, answer business questions with SQL, and train an ML model to predict revenue.

## What this project does

1. **Generate** — creates 5,050 rows of realistic retail sales data with deliberate data-quality
   problems (duplicates, missing cities, invalid prices), like real source systems produce.
2. **ETL** — cleans the data with Pandas (dedupe, null handling, validation, revenue calculation)
   and loads 4,960 clean rows into a SQLite warehouse table `fact_sales`.
3. **SQL Analysis** — KPI queries: revenue by city, revenue by category, monthly trend,
   discount impact. Results are saved as CSVs in `outputs/`.
4. **ML Model** — linear regression (implemented with NumPy least squares, no black box)
   to predict order revenue from quantity, price, discount, customer age and category.

## Results

| Metric | Value |
|---|---|
| Raw rows | 5,050 |
| Clean rows loaded | 4,960 |
| Top city by revenue | Pune (Rs 1.65 crore) |
| Top category | Electronics (Rs 4.01 crore) |
| ML test R2 | 0.83 |
| ML test MAE | Rs 5,904 |

## Tech stack

Python, Pandas, NumPy, SQL, SQLite, Git

## How to run

```bash
pip install -r requirements.txt
python src/generate_data.py   # create raw data
python -m src.etl             # clean + load into warehouse
python src/analysis.py        # SQL KPI report
python src/forecast.py        # train + evaluate ML model
```

## Project structure

```
retail-sales-etl-ml/
├── src/
│   ├── generate_data.py   # synthetic raw data with quality issues
│   ├── etl.py             # cleaning + warehouse load
│   ├── analysis.py        # SQL KPI queries
│   └── forecast.py        # linear regression revenue prediction
├── sql/queries.sql        # standalone SQL queries
├── tests/test_etl.py      # unit test for the cleaning logic
├── data/                  # raw/clean CSVs + SQLite warehouse (generated)
└── outputs/               # KPI result CSVs (generated)
```

## About me

Final-year B.Tech CSE (AI/ML) student, Data Science & Data Engineering intern at AlmaBetter
(May-Aug 2025), AWS Certified Developer - Associate, Google Data Analytics certified.
Skills: Python, SQL, PySpark, Pandas, Power BI, AWS Glue/Lambda/Redshift, Machine Learning.
