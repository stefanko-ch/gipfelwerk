# Databricks notebook source
# MAGIC %md
# MAGIC # Gipfelwerk: load the five CSV files into tables
# MAGIC Fallback for step 1 of the exercise. Click **Run all**.

# COMMAND ----------

import pandas as pd

BASE_URL = "https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/daten/"
CATALOG = "gipfelwerk"

# Schema (department) and table -> columns to store as DATE
TABLES = {
    "verkauf.verkaeufe": ["datum"],
    "verkauf.kunden": ["registriert_am"],
    "kundendienst.retouren_tickets": ["datum"],
    "kundendienst.bewertungen": ["datum"],
    "marketing.kampagnen": ["start", "ende"],
}

# SQL on purpose: Free Edition cannot create a catalog through the API
spark.sql(f"CREATE CATALOG IF NOT EXISTS {CATALOG}")
for schema in sorted({name.split(".")[0] for name in TABLES}):
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.{schema}")

# COMMAND ----------

counts = []
for name, date_columns in TABLES.items():
    df = pd.read_csv(f"{BASE_URL}{name.split('.')[1]}.csv")
    for column in date_columns:
        df[column] = pd.to_datetime(df[column]).dt.date
    # Store empty cells as NULL: NaN would sort above every number
    df = df.astype(object).where(df.notna(), None)
    # No cleaning and no comments on purpose: the exercise needs the raw state
    spark.createDataFrame(df).write.mode("overwrite").saveAsTable(f"{CATALOG}.{name}")
    counts.append((name, spark.table(f"{CATALOG}.{name}").count()))

display(spark.createDataFrame(counts, "tabelle string, zeilen long"))
