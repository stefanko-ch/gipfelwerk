# Databricks notebook source
# MAGIC %md
# MAGIC # Gipfelwerk: add descriptions to the five tables
# MAGIC Fallback for step 3 of the exercise. Ask questions A and B without descriptions first, then click **Run all**.

# COMMAND ----------

CATALOG = "gipfelwerk"

# Schema (department) and table -> (table description, column descriptions); same texts as in prompt 2
TABLES = {
    "verkauf.verkaeufe": (
        "Alle Bestellungen von Januar 2025 bis November 2026, eine Zeile pro Bestellung. "
        "Umsatz = Summe von betr ohne stornierte Bestellungen (st = 9).",
        {
            "bestell_id": "Eindeutige Nummer der Bestellung.",
            "datum": "Bestelldatum.",
            "kunden_id": "Kundennummer, verweist auf die Tabelle kunden.",
            "kanton": "Kanton der Lieferadresse oder der Filiale. Der Kanton Zürich kommt in vier Schreibweisen vor: "
                      "ZH, Zürich, Zurich und Zuerich. Genf kommt als GE und Genève vor. Alle Schreibweisen "
                      "zusammenzählen. Zur Romandie zählen bei Gipfelwerk VD, GE, Genève, NE und FR.",
            "kn": "Verkaufskanal als Code: 1 = Filiale, 2 = Online-Shop, 3 = B2B (Vereine, Schulen, Firmen).",
            "kategorie": "Produktkategorie. Kann leer sein.",
            "betr": "Bestellbetrag in CHF inklusive MWST.",
            "st": "Status als Code: 1 = abgeschlossen, 9 = storniert. "
                  "Stornierte Bestellungen zählen nicht zum Umsatz.",
        },
    ),
    "kundendienst.retouren_tickets": (
        "Retouren und Support-Anfragen, eine Zeile pro Fall.",
        {
            "typ": "Retoure = Ware zurückgeschickt, Support = Anfrage an den Kundendienst.",
            "bestell_id": "Bestellung, zu der die Retoure gehört. Den Kanton einer Retoure über diese Nummer in der "
                          "Tabelle verkaeufe nachschlagen. Bei Support leer.",
            "kunden_id": "Kundennummer, verweist auf die Tabelle kunden.",
            "datum": "Datum der Retoure oder der Anfrage.",
            "produkt": "Zurückgeschicktes Produkt oder Produktkategorie. Bei Support leer.",
            "grund": "Angegebener Grund. Kann leer sein.",
            "bearbeitungszeit_h": "Zeit bis zur Erledigung in Stunden.",
        },
    ),
    "verkauf.kunden": (
        "Alle Kundinnen und Kunden, eine Zeile pro Kunde.",
        {
            "abgewandert": "ja = Kunde hat aufgehört zu kaufen, nein = aktiver Kunde.",
        },
    ),
    "kundendienst.bewertungen": (
        "Produktbewertungen mit 1 bis 5 Sternen und Text auf Deutsch, Französisch oder Italienisch.",
        {},
    ),
    "marketing.kampagnen": (
        "Marketing-Kampagnen mit Budget, Klicks und zugeordnetem Umsatz in CHF.",
        {},
    ),
}

# COMMAND ----------

counts = []
for name, (table_comment, column_comments) in TABLES.items():
    spark.sql(f"COMMENT ON TABLE {CATALOG}.{name} IS '{table_comment}'")
    for column, comment in column_comments.items():
        spark.sql(f"ALTER TABLE {CATALOG}.{name} ALTER COLUMN {column} COMMENT '{comment}'")
    counts.append((name, 1 + len(column_comments)))

display(spark.createDataFrame(counts, "tabelle string, beschreibungen long"))
