# Plan B: Daten laden ohne Genie Code

Nur nötig, wenn das Laden mit Genie Code nicht klappt. Es gibt zwei Notebooks:

- **Notebook 1** macht dasselbe wie Prompt 1 (Schritt 1).
- **Notebook 2** lädt die Zusatzdaten samt Beschreibungen: Kosten (Schritt 5), Schuhgrössen und Suchanfragen (Selbststudium).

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
https://raw.githubusercontent.com/stefanko-ch/gipfelwerk/main/plan_b/zusatzdaten_laden.py
```

4. Klickt auf **Import**, öffnet das Notebook und klickt auf **Run all**.

Am Schluss erscheint eine Übersicht der Tabellen. Nach Notebook 1 vergleicht ihr sie mit der Kontrolle in [Schritt 1](../README.md#schritt-1-daten-laden). Nach Notebook 2 fügt ihr die neuen Tabellen eurem Genie Agent hinzu: **Configure**, **Data**, **Add**.
