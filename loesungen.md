# Lösungen

Zuerst selber versuchen, dann aufklappen. Eure Zahlen können leicht abweichen, wenn Genie eine Frage anders versteht. Fragt dann nach: «Wie hast du das gerechnet?»

## Aus dem Kurs

<details>
<summary>Schritt 2 und 3: die zwei Zahlen</summary>

| | Richtig (CHF) |
| --- | ---: |
| A: Umsatz online 2026 | **1'989'354** |
| B: Umsatz Kanton Zürich, 3. Quartal 2026 | **458'218** |

Wir haben beide Fragen mehrmals gestellt, immer mit denselben Daten.

**Ohne Kontext** kam in elf Versuchen nie die richtige Zahl als Antwort, und die Antworten waren nicht einmal gleich:

| Frage | Genies Antwort (CHF) | Was passiert ist |
| --- | ---: | --- |
| A | 1'590'659 | `kn = 1` für online gehalten. Das ist der Umsatz der **Filialen**. |
| A | 1'605'713 | Auch die Filialen, und Retouren mit Stornierungen verwechselt. |
| A | keine Zahl | Genie fragt zurück, welcher Code online bedeutet. Einmal nannte es die richtige Zahl als Möglichkeit: «Falls Kanal 2 online ist …» Das ist die ehrlichste Antwort. |
| B | 128'846 | Nur «Zürich» und «Zurich», ohne «ZH» und «Zuerich». |
| B | 91'771 | Nur «Zürich», und die stornierten Bestellungen sind noch dabei. |
| B | 6'503 | Nur «Zürich», und den Status verkehrt herum verstanden: Das sind genau die **stornierten** Bestellungen. |

**Mit Kontext** waren acht von acht Antworten richtig, und Genie brauchte dafür meist weniger Zeit.

Die falschen Zahlen klangen fast immer sicher. Geändert haben wir weder die KI noch die Daten, nur die Beschreibungen.

</details>

<details>
<summary>Schritt 4: die Fangfrage</summary>

Der Gewinn lässt sich nicht berechnen. Es gibt Umsätze und Kampagnenbudgets, aber keine Einkaufspreise, Löhne oder Mieten. In unserem Test hat Genie das gemerkt und gesagt, welche Kosten fehlen.

Bei Frage A hat es manchmal nachgefragt und manchmal einfach geraten. Der Unterschied: Die Kosten **fehlen ganz**, das fällt auf. Die Spalte `kn` ist **da, aber nicht erklärt**, also rät Genie oft. Gefährlich ist nicht nur, was fehlt, sondern was niemand beschrieben hat.

</details>

<details>
<summary>Schritt 5: Daten kombinieren</summary>

| Kategorie | Umsatz 2026 (CHF) | Deckungsbeitrag 2026 (CHF) |
| --- | ---: | ---: |
| Bekleidung | 970'736 | **533'905** |
| Ski & Snowboard | 1'298'526 | 493'440 |
| Velo | **3'652'136** | 438'256 |
| Schuhe | 828'429 | 372'793 |
| Camping | 623'845 | 249'538 |
| Zubehör | 185'128 | 111'077 |
| unbekannt | 150'031 | 60'013 |
| **Total** | **7'708'832** | **2'259'021** |

Velos bringen fast die Hälfte des Umsatzes, beim Deckungsbeitrag stehen sie nur auf Platz drei. Das sieht man erst, wenn man Verkäufe und Kosten verbindet.

Der Gewinn ist das noch nicht: Löhne, Mieten, Werbung und Retouren sind nicht abgezogen. Kommt ihr auf 2'199'009 Franken, fehlen die Bestellungen ohne Kategorie. Das ist uns im Test auch passiert. Geholfen hat ein einziger Satz mehr in der Beschreibung: «Ist die Kategorie in verkaeufe leer, gilt die Zeile "unbekannt".»

</details>

<details>
<summary>Schritt 6: der Bericht und der Fall</summary>

Seit **April 2026** kommt vor allem der **Trailschuh Lumo** zurück, weil er **zu klein ausfällt**.

- Vor April waren es 2026 in der Romandie 12 bis 18 Retouren pro Monat, danach 29 bis 57.
- Von 350 Retouren zwischen April und November betreffen 280 den Lumo.
- Bei 250 dieser 280 steht als Grund «Grösse/Passform».
- In den Bewertungen steht zum Beispiel: «Le guide des tailles est faux, une pointure de moins.» (Die Grössentabelle stimmt nicht, eine Nummer zu klein.)

Das stand in Genies Bericht, als wir die Übung getestet haben:

| Im Bericht | In den Daten |
| --- | --- |
| Retourenquote Romandie 9.4 %, übrige Schweiz 5.3 % | Der Durchschnitt über zwei Jahre. Vor April 2026 waren beide fast gleich (5.6 und 5.5 %), seither sind es 14.9 gegen 4.8 %. Den Sprung hat der Bericht nicht erwähnt. |
| 16.2 % der Schuhe kommen als Lumo zurück | Geteilt durch **alle** verkauften Schuhe, nicht durch die verkauften Lumos. Wie schlimm es wirklich ist, zeigt [Bonus 6](README.md#bonus-6-welche-grösse-sollen-wir-empfehlen). |
| Bestellungen ohne Kategorie: 0 % Retouren | Es sind 10 von 112, also 8.9 %. |
| Die Grössentabelle ist wohl schuld | Eine Vermutung. Den Beleg liefern erst die Bewertungen. |

Wir haben die Frage danach noch dreimal gestellt und drei verschiedene Berichte bekommen: Einer nannte den Sprung im April, einer nur den Lumo, und einer sprach allgemein von Schuhen, ohne den Lumo zu erwähnen. Die drei Prüffragen bleiben dieselben.

**Der Preis:** 298 Lumo-Retouren in der ganzen Schweiz seit April zu je 25 Franken sind **7'450 Franken** für Rückversand und Prüfung. Entgangene Verkäufe und verärgerte Kunden kommen dazu.

</details>

## Bonus

<details>
<summary>Bonus 1: Ist das Marketing schuld?</summary>

Am 1. April 2026 startete die Kampagne «Trailrunning mit Lumo». Sie kostete 28'000 Franken und brachte 100'171 Franken zugeordneten Umsatz. Für das Marketing ist das ein Erfolg.

| Zeitraum 2026 | Retouren des Lumo |
| --- | ---: |
| Vor der Kampagne (Januar bis März) | 11 |
| Während der Kampagne (April und Mai) | 65 |
| Nach der Kampagne (Juni bis November) | **233** |

Wäre die Kampagne der Grund, müssten die Retouren ab Juni zurückgehen. Sie bleiben aber hoch, mit 45 im November. Die Kampagne hat den Schuh höchstens bekannter gemacht. Zurück kommt er, weil er zu klein ausfällt.

In unserem Test titelte Genie trotzdem einmal: «Marketing-Kampagne löste Retourenwelle … aus». Dass zwei Dinge gleichzeitig passieren, ist ein Hinweis, aber kein Beweis.

Was sich nicht sagen lässt: ob die Retouren im Kampagnenumsatz schon abgezogen sind. Das steht in keiner Beschreibung.

</details>

<details>
<summary>Bonus 2: Wer bezahlt die Retouren?</summary>

Es zählen nur Retouren mit dem Grund «Grösse/Passform», und nur in Quartalen mit mehr als 50 davon (§ 5).

| Quartal 2026 | Retouren | Zu 20 Franken | Antrag bis (§ 6) | Am 18. Dezember |
| --- | ---: | ---: | --- | --- |
| 1. Quartal | 2 | 0 | | Schwelle nicht erreicht |
| 2. Quartal | 91 | 1'820 | 30. Juli 2026 | verfallen |
| 3. Quartal | 84 | 1'680 | 30. Oktober 2026 | verfallen |
| 4. Quartal (bis November) | 81 | **1'620** | **30. Januar 2027** | noch möglich |

**3'500 Franken sind verloren**, weil niemand den Vertrag und die Retouren gleichzeitig angeschaut hat. Im Dezember können noch Retouren dazukommen, diese Daten haben wir nicht.

**Der Haken ist § 7:** Der Lieferant zahlt nicht, wenn Gipfelwerk die Grössentabelle nicht in allen Sprachen richtig veröffentlicht hat. Und dafür spricht viel:

- 250 der 256 Retouren kommen aus der Romandie.
- In den Bewertungen steht: «Le guide des tailles est faux, une pointure de moins.»

Wahrscheinlich ist also die französische Tabelle falsch. Wer sie verschuldet hat, sagen die Daten nicht: Hat Gipfelwerk sie falsch veröffentlicht, gibt es kein Geld. Hat der Lieferant sie schon falsch geliefert, sieht es anders aus. Das muss jemand nachschauen, bevor der Antrag rausgeht.

**Das lief in unseren Tests schief:**

- Einmal schrieb Genie zu § 7 zuerst «hier nicht relevant». Auf die zweite Frage hin war derselbe Paragraf plötzlich ein sehr gutes Argument für den Lieferanten. Fragt darum immer auch nach der Gegenseite.
- Einmal stand als Frist der 30. Dezember 2026 statt der 30. Januar 2027. Alle Beträge stimmten, nur dieses Datum nicht.

</details>

<details>
<summary>Bonus 3: Wer springt als Nächstes ab?</summary>

| | Abgewandert | Aktiv |
| --- | ---: | ---: |
| Anzahl Kunden | 714 | 3'286 |
| Support-Anfrage mit mehr als 72 Stunden Bearbeitungszeit | 54 % | 8 % |
| Kein Kauf seit 1. Juni 2026 | 100 % | 15 % |

**46 aktive Kunden** zeigen beide Merkmale. Stornierte Bestellungen zählen dabei nicht als Kauf. Wer sie mitzählt, kommt auf 44. Diese Liste könnte der Kundendienst am Montag durchtelefonieren.

Genie beschreibt ein Muster aus der Vergangenheit. Eine Prognose wäre ein eigenes Modell, das man trainiert und prüft. Und ein Muster ist noch keine Ursache: Um das zu prüfen, könnte man zum Beispiel nur für einen Teil der Kunden die Wartezeit verkürzen und vergleichen.

</details>

<details>
<summary>Bonus 4: Dashboard</summary>

Zur Kontrolle: Im Jahr 2026 (Januar bis November) gab es in der Romandie **392 Retouren**, der höchste Monat ist der Oktober mit 57. Stimmt eure grosse Zahl nicht, sind vielleicht Support-Anfragen mitgezählt, oder «Genève» fehlt.

</details>

<details>
<summary>Bonus 5: Kampagnen</summary>

«Erfolgreich» kann vieles heissen:

- **Meiste Klicks:** Winter-Challenge (196'369)
- **Höchster Umsatz:** Frühlingswandern (108'354 Franken)
- **Am meisten Umsatz pro Franken Budget:** Black Friday 2026 (9.0)

In unserem Test hat Genie den Umsatz pro Franken genommen, ohne dass wir das verlangt haben.

Die Winter-Challenge hat am meisten Klicks und gleichzeitig am wenigsten Ertrag: 21'000 Franken Umsatz bei 35'000 Franken Budget, also 0.6 pro Franken.

</details>

<details>
<summary>Bonus 6: Schuhgrössen</summary>

| Trailschuh Lumo | Bestellungen | Davon zurück |
| --- | ---: | ---: |
| Übliche Grösse bestellt | 503 | 277 (**55 %**) |
| Eine Nummer grösser bestellt | 564 | 17 (**3 %**) |

Der Satz für den Shop: «Fällt klein aus, bestelle eine Nummer grösser.» Bei den anderen Modellen kommen in der üblichen Grösse nur 5 bis 7 % zurück, dort gilt der Tipp nicht.

In der Romandie kamen seit April 279 von 774 bestellten Lumos zurück, das sind **36 %**. In der übrigen Schweiz waren es 15 von 293, also 5 %.

Sicher ist der Tipp erst nach einem Versuch: Man zeigt den Hinweis einem Teil der Kunden und vergleicht die Retouren.

</details>

<details>
<summary>Bonus 7: Suche im Shop</summary>

2'043 von 8'432 Suchen (24 %) fanden nichts.

- **Nach Wortlaut** liegt «schneeschuhe» vorne, mit 325 Suchen.
- **Nach Bedeutung** gewinnt das Mieten:

| Thema | Suchen ohne Treffer |
| --- | ---: |
| Mieten (Ski 529, Velo 383, Camping 383) | **1'295** |
| Schneeschuhe | 462 |
| Occasion | 286 |

Der Wunsch verteilt sich auf 17 Schreibweisen in drei Sprachen, darum steht kein einzelner Begriff ganz oben. Gipfelwerk könnte also nicht nur Produkte verkaufen, sondern auch vermieten.

Die Daten sagen nicht, wie viel jemand fürs Mieten bezahlen würde und ob es dieselbe Person mehrmals versucht hat. Eure Zahlen können abweichen, weil Genie die Themen selbst bildet.

**Nachzählen lohnt sich:** In unserem Test stimmte Genies Tabelle, der Text darunter aber nicht. Dort stand, 1'678 Suchen oder 82 % betreffen das Mieten. Richtig sind 1'295, also 63 %.

</details>

<details>
<summary>Bonus 8: Ideen für Gipfelwerk</summary>

- **Verbessern:** Grössentabelle des Lumo korrigieren und im Shop darauf hinweisen
- **Anreichern:** Im Shop die passende Grösse empfehlen, gestützt auf Retouren und frühere Käufe
- **Neu erfinden:** Ski, Velos und Zelte vermieten, oder die Grössenberatung als Service für andere Händler anbieten

Das sind Beispiele. Eure Idee darf ganz anders sein.

</details>
