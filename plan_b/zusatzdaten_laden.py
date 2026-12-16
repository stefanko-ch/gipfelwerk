# Databricks notebook source
# MAGIC %md
# MAGIC # Gipfelwerk: load the three add-on tables, including descriptions
# MAGIC Fallback for step 5 and for the self-study tasks 4 and 5. Click **Run all**.

# COMMAND ----------

import pandas as pd

BASE_URL = "https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/daten/"
CATALOG = "gipfelwerk"

# Schema (department) and table -> (table description, column descriptions); same texts as in the prompts
TABLES = {
    "finanzen.kosten": (
        "Kosten pro Produktkategorie, eine Zeile pro Kategorie. Verbindung zur Tabelle verkaeufe über die Spalte "
        "kategorie. Ist die Kategorie in verkaeufe leer, gilt die Zeile \"unbekannt\". Deckungsbeitrag = Summe von "
        "betr * (100 - kosten_prozent) / 100, ohne stornierte Bestellungen (st = 9). Löhne, Mieten, Werbung und Retouren sind darin nicht abgezogen.",
        {
            "kategorie": "Produktkategorie. Die Zeile \"unbekannt\" gilt für alle Bestellungen, bei denen die Kategorie "
                         "in verkaeufe leer ist.",
            "kosten_prozent": "Anteil von betr in Prozent, der für Einkauf, MWST und Versand weggeht.",
            "kosten_pro_retoure": "Aufwand in CHF pro Retoure für Rückversand und Prüfung. Die Kategorie einer "
                                  "Retoure über bestell_id in der Tabelle verkaeufe nachschlagen.",
        },
    ),
    "verkauf.schuhgroessen": (
        "Schuhbestellungen von Privatkunden seit April 2026, eine Zeile pro Bestellung. Ob ein Schuh zurückkam: Er "
        "wurde zurückgeschickt, wenn seine bestell_id in der Tabelle retouren_tickets mit typ = Retoure vorkommt.",
        {
            "bestell_id": "Nummer der Bestellung, verweist auf die Tabelle verkaeufe.",
            "modell": "Name des Schuhs.",
            "uebliche_groesse": "Schuhgrösse, die der Kunde normalerweise trägt (EU).",
            "bestellte_groesse": "Schuhgrösse, die der Kunde bestellt hat (EU).",
        },
    ),
    "marketing.suchanfragen": (
        "Suchen im Online-Shop von Januar bis November 2026, eine Zeile pro Suche, ohne Angaben zur Person.",
        {
            "such_id": "Eindeutige Nummer der Suche.",
            "datum": "Datum der Suche.",
            "suchbegriff": "Eingegebener Text, auf Deutsch, Französisch oder Italienisch.",
            "sprache": "Sprache des Shops: de, fr oder it.",
            "treffer": "Anzahl gefundene Produkte. 0 = der Shop hat nichts Passendes.",
            "danach_bestellt": "ja = nach der Suche wurde etwas bestellt.",
        },
    ),
}

# SQL on purpose: Free Edition cannot create a catalog through the API
spark.sql(f"CREATE CATALOG IF NOT EXISTS {CATALOG}")
for schema in sorted({name.split(".")[0] for name in TABLES}):
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.{schema}")

# COMMAND ----------

counts = []
for name, (table_comment, column_comments) in TABLES.items():
    df = pd.read_csv(f"{BASE_URL}{name.split('.')[1]}.csv")
    if "datum" in df.columns:
        df["datum"] = pd.to_datetime(df["datum"]).dt.date
    spark.createDataFrame(df).write.mode("overwrite").saveAsTable(f"{CATALOG}.{name}")
    spark.sql(f"COMMENT ON TABLE {CATALOG}.{name} IS '{table_comment}'")
    for column, comment in column_comments.items():
        spark.sql(f"ALTER TABLE {CATALOG}.{name} ALTER COLUMN {column} COMMENT '{comment}'")
    counts.append((name, spark.table(f"{CATALOG}.{name}").count()))

display(spark.createDataFrame(counts, "tabelle string, zeilen long"))
