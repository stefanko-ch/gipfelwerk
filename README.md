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
4. Am Schluss zeigt Genie Code unten das neue Notebook `gipfelwerk_laden`. Klickt auf **Accept all**.

   <img src="assets/genie_code_accept.png" alt="Unten im Fenster von Genie Code: 1 asset, das Notebook gipfelwerk_laden, daneben die Knöpfe Reject all und Accept all" width="300">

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

Die Daten liegen wie in einer echten Firma bei verschiedenen Abteilungen. Schaut sie euch an: Klickt links im Menü auf **Catalog** (roter Pfeil im Bild) und öffnet den Katalog `gipfelwerk`, dann die Abteilungen und ihre Tabellen.

<img src="assets/catalog_menue.png" alt="Das Menü links in Databricks, mit dem Eintrag Catalog" width="300">

So sieht es aus, wenn ihr die Abteilung `kundendienst` aufklappt:

<img src="assets/catalog_gipfelwerk.png" alt="Der Katalog gipfelwerk mit den Abteilungen kundendienst, marketing und verkauf; unter kundendienst die Tabellen bewertungen und retouren_tickets" width="450">

Klappt es nicht, schreibt an Genie: «Es hat nicht funktioniert, bitte prüfe den Fehler und versuche es nochmals.» Hilft auch das nicht, nehmt [Plan B](plan_b/README.md).

---

## Schritt 2: Fragen ohne Kontext

1. Klickt links im Menü auf **Genie Agents** (roter Pfeil im Bild), dann oben rechts auf **New** und auf **Create manually**.

   <img src="assets/genie_agents_menue.png" alt="Das Menü links in Databricks, mit dem Eintrag Genie Agents im Bereich Analytics" width="300">

   <img src="assets/genie_agents_new.png" alt="Die Seite Genie Agents, oben rechts der Knopf New" width="600">

   <img src="assets/genie_agents_create_manually.png" alt="Das Menü des Knopfs New mit den Einträgen Create with Genie Code und Create manually; der Pfeil zeigt auf Create manually" width="350">

2. Öffnet den Katalog `gipfelwerk` und wählt alle fünf Tabellen aus den drei Abteilungen `verkauf`, `kundendienst` und `marketing`. Unten bei **Selected** seht ihr, was schon ausgewählt ist. Klickt dann auf **Create manually**.

   <img src="assets/genie_agents_tabellen.png" alt="Das Fenster Connect your data: im Katalog gipfelwerk die Abteilung verkauf mit den Tabellen kunden und verkaeufe, unten die ausgewählten Tabellen und der Knopf Create manually" width="450">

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

Immer noch Zeit? Dann weiter zum [Bonus](#bonus).

---

## Zum Schluss

- Welcher Zahl hättet ihr geglaubt, wenn es die Tafel nicht gäbe?
- Was habt ihr im Bericht gefunden, das die CEO in die Irre geführt hätte?
- Wer schreibt bei euch im Unternehmen auf, was eine Spalte bedeutet?
- Welche zwei Datenquellen habt ihr noch nie miteinander verbunden?

## Bonus

Fertig mit Schritt 6 und noch Zeit? Hier geht es weiter, im Kurs oder zu Hause. Ihr braucht euren Genie Agent mit den Beschreibungen aus Schritt 3. Beginnt mit der Aufgabe, die euch am meisten reizt. Für Bonus 6 und 7 ladet ihr zuerst neue Daten.

1. [Ist das Marketing schuld?](#bonus-1-ist-das-marketing-schuld)
2. [Wer bezahlt die Retouren?](#bonus-2-wer-bezahlt-die-retouren)
3. [Wer springt als Nächstes ab?](#bonus-3-wer-springt-als-nächstes-ab)
4. [Ein Dashboard für die CEO](#bonus-4-ein-dashboard-für-die-ceo)
5. [Welche Kampagne war die beste?](#bonus-5-welche-kampagne-war-die-beste)
6. [Welche Grösse sollen wir empfehlen?](#bonus-6-welche-grösse-sollen-wir-empfehlen)
7. [Was suchen Kunden, das wir nicht haben?](#bonus-7-was-suchen-kunden-das-wir-nicht-haben)
8. [Eure Idee](#bonus-8-eure-idee)

Vergleicht am Schluss mit den [Lösungen](loesungen.md#bonus).

---

### Bonus 1: Ist das Marketing schuld?

Ihr wisst, dass der Trailschuh Lumo seit April 2026 so oft zurückkommt. Aber warum gerade seit April? Startet in eurem Genie Agent einen **neuen Chat** und fragt:

```text
Seit April 2026 kommt der Trailschuh Lumo viel häufiger zurück. Was ist zu dieser Zeit sonst noch passiert? Suche auch in den Tabellen der anderen Abteilungen.
```

Genie findet etwas und hat womöglich schnell einen Schuldigen. Prüft das im gleichen Chat nach:

```text
Wie viele Retouren des Trailschuhs Lumo gab es in jedem Monat des Jahres 2026? Und wie viele davon fielen in die Zeit der Kampagne, wie viele kamen nach ihrem Ende?
```

**Überlegt euch:**
- Was müsste ab Juni passieren, wenn die Kampagne der Grund wäre?
- Das Marketing meldet einen Erfolg. Was würde der Kundendienst dazu sagen?
- Zwei Dinge passieren gleichzeitig. Wann ist das eine der Grund für das andere?

---

### Bonus 2: Wer bezahlt die Retouren?

In der Einkaufsabteilung liegt der [Liefervertrag für den Lumo](dokumente/lieferantenvertrag_lumo.pdf), eine Seite als PDF. Muss der Lieferant vielleicht mitbezahlen?

Der Vertrag kennt die Regeln, aber keine Zahlen. Eure Tabellen kennen die Zahlen, aber keine Regeln. Ihr braucht beides zusammen.

1. Öffnet den Vertrag und lest ihn durch. Das dauert zwei Minuten.
2. Startet im Genie Agent einen **neuen Chat** und fügt diese Frage ein. Schickt sie **noch nicht** ab:

```text
Heute ist der 18. Dezember 2026. Muss unser Lieferant laut Vertrag für Retouren des Trailschuhs Lumo bezahlen? Rechne pro Quartal aus, wie viel Geld uns zusteht und ob wir es noch verlangen können. Nenne zu jeder Regel den Paragrafen. Das ist der Vertrag:
```

3. Markiert im PDF den ganzen Text, kopiert ihn und fügt ihn direkt hinter der Frage ein. Schickt jetzt alles zusammen ab.
4. Vergleicht die Antwort mit dem PDF: Stimmen Betrag, Schwelle und **Frist**? Was sagt Genie zu § 7?
5. Wechselt dann die Seite und fragt im gleichen Chat:

```text
Wie könnte der Lieferant die Zahlung ablehnen? Suche in unseren Daten nach Hinweisen, die für ihn sprechen.
```

<details>
<summary>Das Kopieren aus dem PDF klappt nicht? Hier ist der Vertragstext.</summary>

```text
Liefervertrag Trailschuh Lumo
Vertrag Nr. GW-2025-017, gültig ab 1. Januar 2025, mit Änderungen vom 1. März 2026
Übungsdokument: Firmen, Vertrag und Zahlen sind erfunden.
Händler: Gipfelwerk AG, Schweiz
Lieferant: Calzature Esempio S.r.l., Italien
§ 1 Gegenstand
Der Lieferant stellt den Trailschuh Lumo her und liefert ihn an den Händler. Der Händler verkauft ihn in seinen Filialen, im Online-Shop und an Geschäftskunden in der Schweiz.
§ 2 Lieferung und Preise
1. Der Händler bestellt jeweils bis zum 15. des Monats für den Folgemonat.
2. Die Preise stehen in der jährlichen Preisliste. Sie verstehen sich ohne Mehrwertsteuer.
3. Rechnungen sind innert 45 Tagen zu bezahlen.
§ 3 Neue Passform ab 1. April 2026
1. Ab dem 1. April 2026 liefert der Lieferant den Lumo mit neuer Passform. Der Schuh fällt dadurch rund eine Nummer kleiner aus als bisher.
2. Der Lieferant stellt dem Händler dafür bis zum 15. März 2026 eine angepasste Grössentabelle auf Deutsch, Französisch und Italienisch zur Verfügung.
3. Der Händler veröffentlicht die angepasste Grössentabelle bis zum 1. April 2026 in allen Sprachen seines Online-Shops und in seinen Filialen.
§ 4 Defekte Ware
Defekte Schuhe ersetzt der Lieferant kostenlos. Der Händler meldet sie innert 14 Tagen, nachdem er den Defekt festgestellt hat.
§ 5 Beteiligung an Retouren
1. Kommen in einem Quartal mehr als 50 Schuhe des Modells Lumo mit dem Grund «Grösse/Passform» zurück, zahlt der Lieferant dem Händler 20 Franken für jede dieser Retouren.
2. Gezählt werden alle Retouren aus der ganzen Schweiz. Massgebend ist das Datum der Retoure.
3. Retouren aus anderen Gründen oder ohne Angabe eines Grundes zählen nicht.
§ 6 Antrag und Frist
1. Der Händler verlangt die Zahlung schriftlich und legt eine Liste der Retouren bei.
2. Der Antrag muss spätestens 30 Tage nach dem Ende des Quartals beim Lieferanten eintreffen. Danach verfällt der Anspruch für dieses Quartal.
§ 7 Ausnahme
Der Lieferant zahlt nicht, wenn der Händler die Grössentabelle nach § 3 nicht in allen Sprachen richtig veröffentlicht hat und die Retouren darauf zurückgehen.
§ 8 Dauer und Kündigung
Der Vertrag gilt bis zum 31. Dezember 2027. Beide Seiten können ihn mit einer Frist von sechs Monaten auf das Ende eines Quartals kündigen.
```

</details>

**Überlegt euch:**
- Passen Genies zwei Antworten zusammen? Was hättet ihr ohne die zweite Frage geglaubt?
- Würdet ihr das Geld verlangen? Was müsst ihr vorher im Unternehmen abklären?
- Welche Verträge liegen bei euch als PDF, und niemand vergleicht sie mit den Daten?

---

### Bonus 3: Wer springt als Nächstes ab?

Gipfelwerk hat Kunden verloren. Fragt euren Genie Agent:

```text
Was haben abgewanderte Kunden gemeinsam? Vergleiche sie mit aktiven Kunden, vor allem bei Support-Anfragen und Bearbeitungszeit.
```

```text
Welche aktiven Kunden zeigen dasselbe Muster: mindestens eine Support-Anfrage mit mehr als 72 Stunden Bearbeitungszeit und kein Kauf seit dem 1. Juni 2026?
```

**Überlegt euch:**
- Sagt Genie hier die Zukunft voraus, oder beschreibt es die Vergangenheit?
- Ist die lange Wartezeit der Grund für die Abwanderung? Wie könntet ihr das herausfinden?
- Was würdet ihr diesen Kunden am Montag anbieten?

---

### Bonus 4: Ein Dashboard für die CEO

Öffnet Genie Code über das Symbol oben rechts, startet mit dem **+** einen neuen Chat und schickt diesen Text ab. Lasst den Tab offen, solange Genie arbeitet.

```text
Erstelle ein Dashboard mit dem Namen "Gipfelwerk Retouren" aus den Tabellen im Katalog gipfelwerk. Beachte die Beschreibungen der Tabellen und Spalten. Das Dashboard ist für die CEO und hat eine Seite.

Zeige nur Retouren (typ = Retoure) aus dem Jahr 2026:
1. Eine grosse Zahl: Anzahl Retouren in der Romandie
2. Ein Säulendiagramm: Retouren in der Romandie pro Monat
3. Ein Balkendiagramm: die fünf Produkte mit den meisten Retouren in der Romandie
4. Ein Balkendiagramm: Retourengründe in der Romandie

Gib jedem Diagramm einen Titel, der in einem Satz sagt, was man sieht.
```

Passt danach **eine** Sache an, in euren eigenen Worten. Zum Beispiel: «Färbe die Säulen ab April 2026 orange.»

**Überlegt euch:**
- Welche Entscheidung kann die CEO mit diesem Dashboard treffen?
- Was würdet ihr weglassen?

---

### Bonus 5: Welche Kampagne war die beste?

```text
Welche Marketing-Kampagne war die erfolgreichste?
```

Schaut nach, woran Genie den Erfolg gemessen hat. Fragt danach mit einem anderen Massstab:

```text
Welche Kampagne hatte am meisten Klicks, und wie viel zugeordneten Umsatz brachte sie pro Franken Budget?
```

**Überlegt euch:** Welche Kampagne hätte gewonnen, wenn euer Marketing nur Klicks zählt? Was versteht ihr unter «erfolgreich»?

---

### Neue Daten für Bonus 6 und 7

1. Öffnet Genie Code über das Symbol oben rechts, startet mit dem **+** einen neuen Chat und schickt diesen Text ab:

```text
Lade zwei CSV-Dateien aus dem Internet und speichere sie als Tabellen im Katalog gipfelwerk. Erstelle dafür ein neues Python-Notebook mit dem Namen "gipfelwerk_zusatzdaten" und führe es aus.

- https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/daten/schuhgroessen.csv -> gipfelwerk.verkauf.schuhgroessen
- https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/daten/suchanfragen.csv -> gipfelwerk.marketing.suchanfragen

Lies jede Datei mit pandas.read_csv und speichere sie mit spark.createDataFrame(...).write.mode("overwrite").saveAsTable(...). Speichere die Spalte datum als Datum (DATE). Ändere keine Werte und keine anderen Tabellen.

Speichere danach genau diese Beschreibungen als Kommentare in Unity Catalog:

Tabelle schuhgroessen: Schuhbestellungen von Privatkunden seit April 2026, eine Zeile pro Bestellung. Ob ein Schuh zurückkam: Er wurde zurückgeschickt, wenn seine bestell_id in der Tabelle retouren_tickets mit typ = Retoure vorkommt.
- bestell_id: Nummer der Bestellung, verweist auf die Tabelle verkaeufe.
- modell: Name des Schuhs.
- uebliche_groesse: Schuhgrösse, die der Kunde normalerweise trägt (EU).
- bestellte_groesse: Schuhgrösse, die der Kunde bestellt hat (EU).

Tabelle suchanfragen: Suchen im Online-Shop von Januar bis November 2026, eine Zeile pro Suche, ohne Angaben zur Person.
- such_id: Eindeutige Nummer der Suche.
- datum: Datum der Suche.
- suchbegriff: Eingegebener Text, auf Deutsch, Französisch oder Italienisch.
- sprache: Sprache des Shops: de, fr oder it.
- treffer: Anzahl gefundene Produkte. 0 = der Shop hat nichts Passendes.
- danach_bestellt: ja = nach der Suche wurde etwas bestellt.

Zeige mir am Schluss nur eine Übersicht: Tabellenname und Anzahl Zeilen.
```

2. Kontrolle: `schuhgroessen` hat 2'161 Zeilen, `suchanfragen` 8'432.
3. Fügt beide Tabellen (aus `verkauf` und `marketing`) eurem Genie Agent hinzu: **Configure**, **Data**, **Add**.

Klappt das Laden nicht, hilft [Plan B](plan_b/README.md).

---

### Bonus 6: Welche Grösse sollen wir empfehlen?

Im Kurs habt ihr herausgefunden, warum der Trailschuh Lumo zurückkommt. Könnte Gipfelwerk das verhindern? Und wie schlimm ist es wirklich? In den bisherigen Daten steht nur, wie viele Schuhe insgesamt verkauft wurden. Die neue Tabelle sagt, wie viele davon Lumos waren.

```text
Vergleiche beim Trailschuh Lumo zwei Gruppen: Kunden, die ihre übliche Grösse bestellt haben, und Kunden, die eine Nummer grösser bestellt haben. Wie viele Bestellungen gab es je Gruppe, und wie viel Prozent davon kamen zurück?
```

```text
Zeige dasselbe für die anderen Schuhmodelle.
```

**Überlegt euch:**
- Welchen Satz würdet ihr beim Lumo in den Shop schreiben?
- Gilt der Tipp auch für die anderen Modelle?
- Wie würde daraus ein Service, für den andere Händler bezahlen?

---

### Bonus 7: Was suchen Kunden, das wir nicht haben?

```text
Welche zehn Suchbegriffe ohne Treffer wurden am häufigsten eingegeben?
```

Schaut euch die Liste an. Meinen einige Begriffe dasselbe? Fragt nochmals:

```text
Fasse alle Suchbegriffe ohne Treffer nach ihrer Bedeutung zusammen, über alle drei Sprachen. Wie viele Suchen gab es pro Thema? Zeige auch, welche Begriffe du zu welchem Thema gezählt hast.
```

**Überlegt euch:**
- Wie verändert sich die Rangliste, wenn man nach Bedeutung zählt?
- Welches neue Angebot steckt darin?
- Stimmen die Zahlen in Genies Text mit seiner eigenen Tabelle überein? Zählt nach.
- Was verraten diese Daten nicht?

---

### Bonus 8: Eure Idee

Ihr wisst jetzt, warum die Schuhe zurückkommen. Was macht Gipfelwerk aus seinen Daten? Wählt einen Weg:

| Weg | Frage |
| --- | --- |
| Verbessern | Was machen wir ab morgen besser? |
| Anreichern | Wie wird unser Angebot dank Daten wertvoller? |
| Neu erfinden | Womit könnten wir neu Geld verdienen? |

Ergänzt diesen Satz:

> Wir lösen das Problem ________ für ________, indem wir ________. Dafür brauchen wir diese Daten: ________.

Und dann für euer eigenes Unternehmen:

> Die erste Frage, die wir unseren Daten stellen würden: ________. Beschreiben müsste die Daten: ________.
