# Weitermachen: sechs Aufgaben zum Selberlösen

Ihr braucht die Tabellen und den Genie Agent aus dem [Kurs](README.md), mit den Beschreibungen aus Schritt 3. Die Reihenfolge ist frei. Für die Aufgaben 4 und 5 ladet ihr zuerst neue Daten. Rechnet mit 10 bis 20 Minuten pro Aufgabe.

Vergleicht am Schluss mit den [Lösungen](loesungen.md).

---

## Aufgabe 1: Wer springt als Nächstes ab?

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

## Aufgabe 2: Ein Dashboard für die CEO

Öffnet Genie Code, startet einen neuen Chat und schickt diesen Text ab. Lasst den Tab offen, solange Genie arbeitet.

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

## Aufgabe 3: Welche Kampagne war die beste?

```text
Welche Marketing-Kampagne war die erfolgreichste?
```

Schaut nach, woran Genie den Erfolg gemessen hat. Fragt danach mit einem anderen Massstab:

```text
Welche Kampagne hatte am meisten Klicks, und wie viel zugeordneten Umsatz brachte sie pro Franken Budget?
```

**Überlegt euch:** Welche Kampagne hätte gewonnen, wenn euer Marketing nur Klicks zählt? Was versteht ihr unter «erfolgreich»?

---

## Neue Daten für die Aufgaben 4 und 5

1. Öffnet Genie Code, startet einen neuen Chat und schickt diesen Text ab:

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

## Aufgabe 4: Welche Grösse sollen wir empfehlen?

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

## Aufgabe 5: Was suchen Kunden, das wir nicht haben?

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

## Aufgabe 6: Eure Idee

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
