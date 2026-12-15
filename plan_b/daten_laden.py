# Databricks notebook source
# MAGIC %md
# MAGIC # Gipfelwerk: load the five CSV files into tables
# MAGIC Fallback for step 1 of the exercise. Click **Run all**.

# COMMAND ----------

import pandas as pd

BASE_URL = "https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/daten/"
SCHEMA = "workspace.gipfelwerk"

# Table name -> columns to store as DATE
TABLES = {
    "verkaeufe": ["datum"],
    "kunden": ["registriert_am"],
    "retouren_tickets": ["datum"],
    "bewertungen": ["datum"],
    "kampagnen": ["start", "ende"],
}

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {SCHEMA}")

# COMMAND ----------

counts = []
for table, date_columns in TABLES.items():
    df = pd.read_csv(f"{BASE_URL}{table}.csv")
    for column in date_columns:
        df[column] = pd.to_datetime(df[column]).dt.date
    # Store empty cells as NULL: NaN would sort above every number
    df = df.astype(object).where(df.notna(), None)
    # No cleaning and no comments on purpose: the exercise needs the raw state
    spark.createDataFrame(df).write.mode("overwrite").saveAsTable(f"{SCHEMA}.{table}")
    counts.append((table, spark.table(f"{SCHEMA}.{table}").count()))

display(spark.createDataFrame(counts, "tabelle string, zeilen long"))
