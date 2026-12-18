# Fragen an Daten: der Fall Gipfelwerk

<img src="assets/gipfelwerk_plakat.svg" alt="Plakat der Gipfelwerk AG: Ausrüstung, die passt." width="240" align="right">

Ihr seid das neue Datenteam der **Gipfelwerk AG**, eines Schweizer Sport- und Outdoor-Händlers. Die CEO will zwei Zahlen und eine Erklärung:

> Warum haben wir in der Romandie so viele Retouren?

Ihr findet es heraus, ohne eine Zeile Code zu schreiben. Ihr arbeitet mit **Genie**, der KI in Databricks, und kopiert dafür drei Texte von dieser Seite.

Das Unternehmen und alle Daten sind erfunden.

## Vor dem Kurs (10 Minuten)

1. Eröffnet ein kostenloses Konto: [Databricks Free Edition](https://login.databricks.com/?dbx_source=docs&intent=CE_SIGN_UP)
2. Meldet euch einmal an und prüft, ob die Startseite erscheint.

Ladet keine Daten aus eurem Unternehmen hoch. Das Konto ist nur zum Üben da.

---

## Schritt 1: Daten laden

1. Klickt oben rechts auf das Symbol von Genie Code (roter Pfeil im Bild). Das öffnet Genie Code am rechten Rand.

   <img src="assets/genie_code_symbol.png" alt="Oben rechts in Databricks: das Symbol von Genie Code, links neben dem Symbol mit den neun Punkten" width="434">

2. Kopiert den ganzen Text unten (Symbol rechts oben im Kasten), fügt ihn unten in das Textfeld von Genie Code ein und schickt ihn ab.

   <img src="assets/genie_code_fenster.png" alt="Das Fenster von Genie Code am rechten Rand, mit dem Textfeld unten und dem Plus für einen neuen Chat oben" width="300">

3. Fragt Genie nach einer Erlaubnis, klickt auf **Allow**. Lasst den Browser-Tab offen, bis Genie fertig ist.

**Prompt 1**

```text
Lade fünf CSV-Dateien aus dem Internet und speichere sie als Tabellen. Erstelle dafür ein neues Python-Notebook mit dem Namen "gipfelwerk_laden" und führe es aus.

Führe im Notebook zuerst genau diese SQL-Befehle aus, jeden einzeln mit spark.sql(...):
CREATE CATALOG IF NOT EXISTS gipfelwerk
CREATE SCHEMA IF NOT EXISTS gipfelwerk.verkauf
CREATE SCHEMA IF NOT EXISTS gipfelwerk.kundendienst
CREATE SCHEMA IF NOT EXISTS gipfelwerk.marketing

Dateien und Tabellen:
- https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/daten/verkaeufe.csv -> gipfelwerk.verkauf.verkaeufe
- https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/daten/kunden.csv -> gipfelwerk.verkauf.kunden
- https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/daten/retouren_tickets.csv -> gipfelwerk.kundendienst.retouren_tickets
- https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/daten/bewertungen.csv -> gipfelwerk.kundendienst.bewertungen
- https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/daten/kampagnen.csv -> gipfelwerk.marketing.kampagnen

So gehst du vor:
- Lies jede Datei mit pandas.read_csv direkt von der Adresse und speichere sie mit spark.createDataFrame(...).write.mode("overwrite").saveAsTable(...).
- Speichere die Spalten datum, registriert_am, start und ende als Datum (DATE).
- Speichere leere Werte als NULL, nicht als NaN.

Wichtig:
- Ändere keine Spaltennamen und keine Werte. Bereinige nichts, auch wenn dir etwas auffällt.
- Schreibe keine Beschreibungen oder Kommentare zu Tabellen und Spalten.
- Erstelle keine Pipeline, kein Dashboard und keinen Genie Agent.

Zeige mir am Schluss nur eine Übersicht: Tabellenname und Anzahl Zeilen.
```

**Kontrolle:** Die Zahlen müssen genau stimmen.

| Abteilung (Schema) | Tabelle | Zeilen |
| --- | --- | ---: |
| verkauf | verkaeufe | 28'248 |
| verkauf | kunden | 4'000 |
| kundendienst | retouren_tickets | 4'432 |
| kundendienst | bewertungen | 3'485 |
| marketing | kampagnen | 11 |

Die Daten liegen wie in einer echten Firma bei verschiedenen Abteilungen.

Klappt es nicht, schreibt an Genie: «Es hat nicht funktioniert, bitte prüfe den Fehler und versuche es nochmals.» Hilft auch das nicht, nehmt [Plan B](plan_b/README.md).

---

## Schritt 2: Fragen ohne Kontext

1. Klickt links im Menü auf **Genie Agents** (roter Pfeil im Bild), dann oben rechts auf **New**.

   <img src="assets/genie_agents_menue.png" alt="Das Menü links in Databricks, mit dem Eintrag Genie Agents im Bereich Analytics" width="300">

2. Öffnet den Katalog `gipfelwerk` und wählt alle fünf Tabellen aus den drei Abteilungen `verkauf`, `kundendienst` und `marketing`. Klickt dann auf **Create**.
3. Genie schlägt euch Beschreibungen und Beispiele vor. **Nehmt nichts davon an.** Das ist wichtig für das Experiment.
4. Stellt diese zwei Fragen und schreibt die Antworten auf:

**Frage A**

```text
Wie viel Umsatz haben wir 2026 online gemacht, ohne stornierte Bestellungen?
```

**Frage B**

```text
Wie viel Umsatz machte der Kanton Zürich im 3. Quartal 2026, ohne stornierte Bestellungen?
```

| | Unsere Antwort | Trauen wir ihr? (ja / nein) |
| --- | --- | --- |
| A | | |
| B | | |

Fragt Genie zurück, statt eine Zahl zu nennen? Dann schreibt «fragt nach» auf, **antwortet nicht** und macht mit der nächsten Frage weiter.

Schreibt beide Ergebnisse an die Tafel und vergleicht sie mit den anderen Teams. Haben alle dieselbe Zahl?

---

## Schritt 3: Fragen mit Kontext

Genie kennt bisher nur Spalten wie `kn` und `st`. Jetzt erklärt ihr, was sie bedeuten.

1. Öffnet Genie Code wieder über das Symbol oben rechts und startet mit dem **+** oben im Fenster einen **neuen Chat**.
2. Kopiert Prompt 2 hinein und schickt ihn ab.

**Prompt 2**

```text
Schreibe Beschreibungen zu den fünf Tabellen im Katalog gipfelwerk (Schemas verkauf, kundendienst und marketing). Nimm genau die Texte unten. Speichere sie als Kommentare der Tabellen und Spalten in Unity Catalog. Ändere keine Daten und erfinde keine weiteren Beschreibungen.

Tabelle verkaeufe: Alle Bestellungen von Januar 2025 bis November 2026, eine Zeile pro Bestellung. Umsatz = Summe von betr ohne stornierte Bestellungen (st = 9).
- bestell_id: Eindeutige Nummer der Bestellung.
- datum: Bestelldatum.
- kunden_id: Kundennummer, verweist auf die Tabelle kunden.
- kanton: Kanton der Lieferadresse oder der Filiale. Der Kanton Zürich kommt in vier Schreibweisen vor: ZH, Zürich, Zurich und Zuerich. Genf kommt als GE und Genève vor. Alle Schreibweisen zusammenzählen. Zur Romandie zählen bei Gipfelwerk VD, GE, Genève, NE und FR.
- kn: Verkaufskanal als Code: 1 = Filiale, 2 = Online-Shop, 3 = B2B (Vereine, Schulen, Firmen).
- kategorie: Produktkategorie. Kann leer sein.
- betr: Bestellbetrag in CHF inklusive MWST.
- st: Status als Code: 1 = abgeschlossen, 9 = storniert. Stornierte Bestellungen zählen nicht zum Umsatz.

Tabelle retouren_tickets: Retouren und Support-Anfragen, eine Zeile pro Fall.
- typ: Retoure = Ware zurückgeschickt, Support = Anfrage an den Kundendienst.
- bestell_id: Bestellung, zu der die Retoure gehört. Den Kanton einer Retoure über diese Nummer in der Tabelle verkaeufe nachschlagen. Bei Support leer.
- kunden_id: Kundennummer, verweist auf die Tabelle kunden.
- datum: Datum der Retoure oder der Anfrage.
- produkt: Zurückgeschicktes Produkt oder Produktkategorie. Bei Support leer.
- grund: Angegebener Grund. Kann leer sein.
- bearbeitungszeit_h: Zeit bis zur Erledigung in Stunden.

Tabelle kunden: Alle Kundinnen und Kunden, eine Zeile pro Kunde.
- abgewandert: ja = Kunde hat aufgehört zu kaufen, nein = aktiver Kunde.

Tabelle bewertungen: Produktbewertungen mit 1 bis 5 Sternen und Text auf Deutsch, Französisch oder Italienisch.

Tabelle kampagnen: Marketing-Kampagnen mit Budget, Klicks und zugeordnetem Umsatz in CHF.

Zeige mir am Schluss die gespeicherten Beschreibungen der Tabelle verkaeufe.
```

   Klappt es nicht, nehmt Notebook 2 aus [Plan B](plan_b/README.md).

3. Öffnet euren Genie Agent wieder, startet auch dort einen **neuen Chat** und stellt Frage A und Frage B nochmals.
4. Schreibt die neuen Zahlen neben die alten an die Tafel.

**Was hat sich verändert, und warum?** Klickt bei beiden Antworten auf das kleine Symbol neben der Zahl. Dort steht, wonach Genie gesucht hat. Vergleicht, was bei `kn` und bei `kanton` steht.

---

## Schritt 4: Die Fangfrage

```text
Wie viel Gewinn haben wir 2026 gemacht?
```

Merkt Genie, dass etwas fehlt? Und wie war es bei Frage A im ersten Versuch: Hat Genie gesagt, dass es die Spalte `kn` nicht versteht, oder hat es einfach geraten?

---

## Schritt 5: Daten kombinieren

Für den Gewinn fehlen die Kosten. Die Finanzabteilung schickt euch eine kleine Tabelle mit sieben Zeilen. Jetzt verbindet ihr sie mit den Verkäufen.

1. Geht zu Genie Code, startet mit dem **+** einen **neuen Chat** und schickt Prompt 3 ab.

**Prompt 3**

```text
Lade eine CSV-Datei aus dem Internet und speichere sie als Tabelle gipfelwerk.finanzen.kosten. Erstelle dafür ein neues Python-Notebook mit dem Namen "gipfelwerk_kosten" und führe es aus.

Führe im Notebook zuerst diesen SQL-Befehl mit spark.sql(...) aus:
CREATE SCHEMA IF NOT EXISTS gipfelwerk.finanzen

Datei: https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/daten/kosten.csv

Lies die Datei mit pandas.read_csv und speichere sie mit spark.createDataFrame(...).write.mode("overwrite").saveAsTable(...). Ändere keine Werte und keine anderen Tabellen.

Speichere danach genau diese Beschreibungen als Kommentare in Unity Catalog:

Tabelle kosten: Kosten pro Produktkategorie, eine Zeile pro Kategorie. Verbindung zur Tabelle verkaeufe über die Spalte kategorie. Ist die Kategorie in verkaeufe leer, gilt die Zeile "unbekannt". Deckungsbeitrag = Summe von betr * (100 - kosten_prozent) / 100, ohne stornierte Bestellungen (st = 9). Löhne, Mieten, Werbung und Retouren sind darin nicht abgezogen.
- kategorie: Produktkategorie. Die Zeile "unbekannt" gilt für alle Bestellungen, bei denen die Kategorie in verkaeufe leer ist.
- kosten_prozent: Anteil von betr in Prozent, der für Einkauf, MWST und Versand weggeht.
- kosten_pro_retoure: Aufwand in CHF pro Retoure für Rückversand und Prüfung. Die Kategorie einer Retoure über bestell_id in der Tabelle verkaeufe nachschlagen.

Zeige mir am Schluss die Tabelle kosten.
```

   Klappt es nicht, nehmt Notebook 3 aus [Plan B](plan_b/README.md).

2. Öffnet euren Genie Agent, klickt auf **Configure**, dann auf **Data** und fügt mit **Add** die Tabelle `kosten` aus der Abteilung `finanzen` hinzu.
3. Überlegt zuerst selbst: Womit verdient Gipfelwerk am meisten? Startet dann einen **neuen Chat** und fragt:

```text
Wie viel Umsatz und wie viel Deckungsbeitrag brachte jede Kategorie im Jahr 2026? Sortiere nach Deckungsbeitrag.
```

**Was überrascht euch?** Und ist das jetzt der Gewinn?

---

## Schritt 6: Den Bericht prüfen

Zurück zur Frage der CEO. Startet einen **neuen Chat** und stellt sie Genie:

```text
Warum haben wir in der Romandie so viele Retouren?
```

Genie schreibt euch einen ganzen Bericht, vielleicht mit Diagrammen und Empfehlungen. Er klingt überzeugend. **Schickt ihn noch nicht der CEO**, sondern prüft ihn mit eigenen Fragen:

1. **War das schon immer so?** Der Bericht zeigt womöglich nur einen Durchschnitt.
2. **Was steckt genau dahinter?** Eine Region, eine Kategorie oder ein einzelnes Produkt?
3. **Wo ist der Beweis?** Was ist belegt, und was vermutet Genie nur?

Dann schreibt ihr der CEO einen Satz:

> Seit ________ kommt vor allem ________ zurück, weil ________. Das sehen wir an ________.

Steckt ihr fest? Öffnet einen Tipp nach dem anderen.

<details>
<summary>Tipp 1: War das schon immer so?</summary>

Fragt nach den Retouren in der Romandie pro Monat, für 2025 und 2026. Wo ist der Sprung?

</details>

<details>
<summary>Tipp 2: Was steckt dahinter?</summary>

Fragt, welche Produkte ab diesem Monat in der Romandie am häufigsten zurückkamen und welche Gründe angegeben wurden.

</details>

<details>
<summary>Tipp 3: Wo ist der Beweis?</summary>

Fragt, was die Kunden in den Bewertungen zu diesem Produkt schreiben, mit Beispielen. Genie kann auch Französisch.

</details>

**Fertig?** Dann gebt dem Fall einen Preis. Setzt Produkt und Monat ein:

```text
Wie viele Retouren gab es seit ________ in der ganzen Schweiz für das Produkt ________, und was kosteten uns Rückversand und Prüfung?
```

Immer noch Zeit? Dann weiter zum [Bonus für Schnelle](bonus.md).

---

## Zum Schluss

- Welcher Zahl hättet ihr geglaubt, wenn es die Tafel nicht gäbe?
- Was habt ihr im Bericht gefunden, das die CEO in die Irre geführt hätte?
- Wer schreibt bei euch im Unternehmen auf, was eine Spalte bedeutet?
- Welche zwei Datenquellen habt ihr noch nie miteinander verbunden?

## Weitermachen

Schon fertig und noch Zeit? Im [Bonus für Schnelle](bonus.md) geht der Fall Lumo weiter: Ist das Marketing schuld, und wer bezahlt die Retouren?

Für zu Hause gibt es [sechs weitere Aufgaben](selbststudium.md): abgewanderte Kunden, ein Dashboard für die CEO, Kampagnen, Schuhgrössen, die Suche im Shop und eure eigene Idee.
