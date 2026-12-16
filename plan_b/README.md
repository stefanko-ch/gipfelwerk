# Plan B: Daten und Beschreibungen ohne Genie Code

Nur nötig, wenn ein Prompt in Genie Code nicht klappt. Es gibt drei Notebooks:

- **Notebook 1** macht dasselbe wie Prompt 1 (Schritt 1).
- **Notebook 2** macht dasselbe wie Prompt 2 (Schritt 3): Es setzt die Beschreibungen. Stellt **vorher** die Fragen A und B aus Schritt 2, sonst fehlt euch der Vergleich.
- **Notebook 3** lädt die Zusatzdaten samt Beschreibungen: Kosten (Schritt 5), Schuhgrössen und Suchanfragen (Selbststudium).

So geht es:

1. Klickt links im Menü auf **Workspace**.
2. Klickt oben rechts auf die drei Punkte und wählt **Import**.
3. Wählt **URL** und fügt die Adresse ein.

Notebook 1:

```text
https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/plan_b/daten_laden.py
```

Notebook 2:

```text
https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/plan_b/beschreibungen_setzen.py
```

Notebook 3:

```text
https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/plan_b/zusatzdaten_laden.py
```

4. Klickt auf **Import**, öffnet das Notebook und klickt auf **Run all**.

Am Schluss erscheint eine Übersicht der Tabellen. So geht es weiter:

- **Nach Notebook 1:** Vergleicht die Zeilen mit der Kontrolle in [Schritt 1](../README.md#schritt-1-daten-laden).
- **Nach Notebook 2:** Macht in [Schritt 3](../README.md#schritt-3-fragen-mit-kontext) bei Punkt 3 weiter, mit einem neuen Chat im Genie Agent.
- **Nach Notebook 3:** Fügt die neuen Tabellen eurem Genie Agent hinzu: **Configure**, **Data**, **Add**. Im Kurs braucht ihr nur `kosten`, die anderen beiden sind für das Selbststudium.
