# Warum eine Quellenangabe noch kein Beweis ist

«Da steht eine Studie dabei, also stimmt es.» Ein echter Bericht kann eine viel engere Aussage stützen.

## So gehst du vor

Öffne die Quelle selbst. Suche die konkrete Stelle und prüfe, über wen sie Auskunft gibt. Unterscheide die tatsächlich gemessene Grösse von der behaupteten Wirkung.

## Fiktives Beispiel zum Kopieren

```text
Behauptung: 80 Prozent aller Gemeinden sparen mit KI Zeit.
Fiktiver Projektbericht, Seite 4: «Von 25 freiwillig teilnehmenden Mitarbeitenden einer Gemeinde erwarten 20 eine Zeitersparnis.»

Prüfe die Behauptung ausschliesslich anhand des Auszugs. Vergleiche Bezugsgruppe, Messgrösse und Reichweite. Formuliere die engste belegte Aussage.
```

## Woran du eine gute Antwort erkennst

20 von 25 Befragten erwarten eine Zeitersparnis. Die 80 % beziehen sich auf diese Personen. Tatsächliche Einsparungen wurden im Auszug nicht gemessen.

## Grenzen und Gegenprobe

Die allgemeine Behauptung ist nicht belegt. Daraus folgt auch keine Widerlegung für alle Gemeinden. Für eine breitere Prüfung nutze den CRAP-Faktencheck.

## Variante für Google Gemini

```text
## Fiktive Falldaten
Von 25 freiwillig teilnehmenden Mitarbeitenden einer Gemeinde erwarten 20 eine Zeitersparnis.

Prüfe nur anhand des Auszugs die Aussage «80 Prozent aller Gemeinden sparen mit KI Zeit». Formuliere eine belegte Alternative und benenne die Daten, die für eine Verallgemeinerung fehlen.
```

**Gegenprobe in Gemini** · Lass Gemini die Aussage zuerst ohne Webrecherche prüfen. Eine externe Studie kann den Inhalt dieses Auszugs nicht ändern.

[Gemini-Praxisleitfaden](../plattformen/gemini.md)

## Variante für Google NotebookLM

Füge den folgenden Text als eigene Quelle «Projektbericht Seite 4» in ein leeres Notebook ein.

> Von 25 freiwillig teilnehmenden Mitarbeitenden einer Gemeinde erwarten 20 eine Zeitersparnis.

**Frage im Chat**

```text
Belegt der Bericht, dass 80 Prozent aller Gemeinden mit KI Zeit sparen? Zitiere die Wörter zur Stichprobe und zur gemessenen Grösse.
```

Lass die Behauptung im Chat. Würdest du sie als gleichwertige Quelle hinzufügen, müsstest du sie ausdrücklich vom Bericht abgrenzen.

[Weitere Übungen mit NotebookLM](../plattformen/notebooklm.md) · [Google-Hilfe zum Quellenchat](https://support.google.com/gemininotebook/answer/16179559?hl=de)

## Hinweise für ChatGPT, Copilot und Claude

Verwende in ChatGPT, Microsoft Copilot und Claude je einen neuen Chat mit denselben Falldaten. Prüfe die Ergebnisse am Original.

- [Microsoft zum Aufbau von Copilot-Prompts](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-writing-prompts-in-microsoft-365-copilot)
- [OpenAI zu Prompts in ChatGPT](https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt)

Stand der Hinweise und Links am 21. Dezember 2026. Die Beispiele sind eigene Übungen.

[Übersicht](../README.md) · [CRAP-Faktencheck](../skills/faktencheck/SKILL.md) · [Welche Daten gehören in welchen KI-Dienst?](../grundlagen/datenschutz.md)
