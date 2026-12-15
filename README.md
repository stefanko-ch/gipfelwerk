# Fragen an Daten: der Fall Gipfelwerk

<img src="assets/gipfelwerk_plakat.svg" alt="Plakat der Gipfelwerk AG: Ausrüstung, die passt." width="240" align="right">

Ihr seid das neue Datenteam der **Gipfelwerk AG**, eines Schweizer Sport- und Outdoor-Händlers. Die CEO will zwei Zahlen und eine Erklärung:

> Warum kommen in der Romandie so viele Schuhe zurück?

Ihr findet es heraus, ohne eine Zeile Code zu schreiben. Ihr arbeitet mit **Genie**, der KI in Databricks, und kopiert dafür drei Texte von dieser Seite.

Das Unternehmen und alle Daten sind erfunden.

## Vor dem Kurs (10 Minuten)

1. Eröffnet ein kostenloses Konto: [Databricks Free Edition](https://login.databricks.com/?dbx_source=docs&intent=CE_SIGN_UP)
2. Meldet euch einmal an und prüft, ob die Startseite erscheint.

Ladet keine Daten aus eurem Unternehmen hoch. Das Konto ist nur zum Üben da.

---

## Schritt 1: Daten laden

1. Klickt auf der Startseite im Eingabefeld auf **Code**. Das öffnet Genie Code.
2. Kopiert den ganzen Text unten (Symbol rechts oben im Kasten), fügt ihn ein und schickt ihn ab.
3. Fragt Genie nach einer Erlaubnis, klickt auf **Allow**. Lasst den Browser-Tab offen, bis Genie fertig ist.

**Prompt 1**

```text
Lade fünf CSV-Dateien aus dem Internet und speichere sie als Tabellen. Erstelle dafür ein neues Python-Notebook mit dem Namen "gipfelwerk_laden" und führe es aus.

Ziel: Katalog "workspace", Schema "gipfelwerk". Lege das Schema an, falls es noch nicht existiert.

Dateien und Tabellennamen:
- https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/daten/verkaeufe.csv -> verkaeufe
- https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/daten/kunden.csv -> kunden
- https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/daten/retouren_tickets.csv -> retouren_tickets
- https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/daten/bewertungen.csv -> bewertungen
- https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/daten/kampagnen.csv -> kampagnen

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

| Tabelle | Zeilen |
| --- | ---: |
| verkaeufe | 28'248 |
| kunden | 4'000 |
| retouren_tickets | 4'432 |
| bewertungen | 3'485 |
| kampagnen | 11 |

Klappt es nicht, schreibt an Genie: «Es hat nicht funktioniert, bitte prüfe den Fehler und versuche es nochmals.» Hilft auch das nicht, nehmt [Plan B](plan_b/README.md).

---

## Schritt 2: Fragen ohne Kontext

1. Klickt links im Menü auf **Genie Agents**, dann oben rechts auf **New**.
2. Wählt die fünf Tabellen aus `workspace` › `gipfelwerk` und klickt auf **Create**.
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

Schreibt beide Zahlen an die Tafel.

---

## Schritt 3: Fragen mit Kontext

Genie kennt bisher nur Spalten wie `kn` und `st`. Jetzt erklärt ihr, was sie bedeuten.

1. Geht zurück zu Genie Code und startet einen **neuen Chat**.
2. Kopiert Prompt 2 hinein und schickt ihn ab.

**Prompt 2**

```text
Schreibe Beschreibungen zu den Tabellen im Schema workspace.gipfelwerk. Nimm genau die Texte unten. Speichere sie als Kommentare der Tabellen und Spalten in Unity Catalog. Ändere keine Daten und erfinde keine weiteren Beschreibungen.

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

3. Öffnet euren Genie Agent wieder, startet auch dort einen **neuen Chat** und stellt Frage A und Frage B nochmals.
4. Schreibt die neuen Zahlen neben die alten an die Tafel.

**Was hat sich verändert, und warum?**

---

## Schritt 4: Die Fangfrage

```text
Wie viel Gewinn haben wir 2026 gemacht?
```

Schaut genau hin: Woher nimmt Genie die Antwort? Steht das wirklich in unseren Daten?

---

## Schritt 5: Daten kombinieren

Für den Gewinn fehlen die Kosten. Die Buchhaltung schickt euch eine kleine Tabelle mit sieben Zeilen. Jetzt verbindet ihr sie mit den Verkäufen.

1. Geht zu Genie Code, startet einen **neuen Chat** und schickt Prompt 3 ab.

**Prompt 3**

```text
Lade eine CSV-Datei aus dem Internet und speichere sie als Tabelle workspace.gipfelwerk.kosten. Erstelle dafür ein neues Python-Notebook mit dem Namen "gipfelwerk_kosten" und führe es aus.

Datei: https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/daten/kosten.csv

Lies die Datei mit pandas.read_csv und speichere sie mit spark.createDataFrame(...).write.mode("overwrite").saveAsTable(...). Ändere keine Werte und keine anderen Tabellen.

Speichere danach genau diese Beschreibungen als Kommentare in Unity Catalog:

Tabelle kosten: Kosten pro Produktkategorie, eine Zeile pro Kategorie. Verbindung zur Tabelle verkaeufe über die Spalte kategorie. Deckungsbeitrag = Summe von betr * (100 - kosten_prozent) / 100, ohne stornierte Bestellungen (st = 9). Löhne, Mieten, Werbung und Retouren sind darin nicht abgezogen.
- kategorie: Produktkategorie. Bestellungen ohne Kategorie gehören zur Zeile "unbekannt".
- kosten_prozent: Anteil von betr in Prozent, der für Einkauf, MWST und Versand weggeht.
- kosten_pro_retoure: Aufwand in CHF pro Retoure für Rückversand und Prüfung. Die Kategorie einer Retoure über bestell_id in der Tabelle verkaeufe nachschlagen.

Zeige mir am Schluss die Tabelle kosten.
```

2. Öffnet euren Genie Agent, klickt auf **Configure**, dann auf **Data** und fügt mit **Add** die Tabelle `kosten` hinzu.
3. Überlegt zuerst selbst: Womit verdient Gipfelwerk am meisten? Startet dann einen **neuen Chat** und fragt:

```text
Wie viel Umsatz und wie viel Deckungsbeitrag brachte jede Kategorie im Jahr 2026? Sortiere nach Deckungsbeitrag.
```

**Was überrascht euch?** Und ist das jetzt der Gewinn?

---

## Schritt 6: Den Fall lösen

**Warum kommen in der Romandie so viele Schuhe zurück?** Fragt Genie, was ihr wollt. Fragt auch nach, wenn eine Antwort komisch wirkt.

Ihr habt den Fall gelöst, wenn ihr diesen Satz ergänzen könnt:

> Seit ________ kommt vor allem ________ zurück, weil ________.

Steckt ihr fest? Öffnet einen Tipp nach dem anderen.

<details>
<summary>Tipp 1: Seit wann?</summary>

Fragt nach den Retouren in der Romandie pro Monat im Jahr 2026. Wo ist der Sprung?

</details>

<details>
<summary>Tipp 2: Was?</summary>

Fragt, welche Produkte ab diesem Monat in der Romandie am häufigsten zurückkamen.

</details>

<details>
<summary>Tipp 3: Warum?</summary>

Fragt nach den Retourengründen für dieses Produkt.

</details>

<details>
<summary>Tipp 4: Und was sagen die Kunden?</summary>

Fragt, was in den Bewertungen zu diesem Produkt steht. Genie kann auch Französisch.

</details>

**Fall gelöst?** Dann gebt ihm einen Preis. Setzt das Produkt ein, das ihr gefunden habt:

```text
Wie viele Retouren gab es seit April 2026 in der ganzen Schweiz für das Produkt ________, und was kosteten uns Rückversand und Prüfung?
```

---

## Zum Schluss

- Welcher Zahl hättet ihr geglaubt, wenn es die Tafel nicht gäbe?
- Wer schreibt bei euch im Unternehmen auf, was eine Spalte bedeutet?
- Welche zwei Datenquellen habt ihr noch nie miteinander verbunden?

## Weitermachen

Für zu Hause gibt es [sechs weitere Aufgaben](selbststudium.md): abgewanderte Kunden, ein Dashboard für die CEO, Kampagnen, Schuhgrössen, die Suche im Shop und eure eigene Idee.
