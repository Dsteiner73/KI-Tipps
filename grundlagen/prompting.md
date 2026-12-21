# Sechs Grundregeln für gute Prompts

«Schreib etwas zur Schliessung.» Damit bleibt offen, wer wann handeln muss.

## So gehst du vor

1. Benenne das Ergebnis mit einem Verb, etwa «Verfasse eine Mitteilung».
2. Erkläre den Zweck und nenne die Leserschaft.
3. Zeige bei Bedarf ein Beispiel und sage, was daran gefällt.
4. Beschreibe den gewünschten Ton konkret. «Verwende Alltagssprache» ist greifbarer als «kein Amtsdeutsch».
5. Unterscheide Entwurf und Ausführung.
6. Begrenze Umfang und Quellen. Lege fest, wie mit Lücken umzugehen ist.

## Fiktives Beispiel zum Kopieren

```text
Die Bibliothek bleibt am 8. Mai wegen Inventur geschlossen. Die Rückgabebox bleibt zugänglich. Öffnungszeiten für den Folgetag fehlen.

Verfasse für das Publikum einen Aushang mit höchstens 35 Wörtern. Beginne mit dem Datum. Erkläre in Alltagssprache, wie Bücher zurückgegeben werden können. Verwende nur diese Angaben. Gib nur den Entwurf aus.
```

## Woran du eine gute Antwort erkennst

«Am 8. Mai bleibt die Bibliothek wegen Inventur geschlossen. Bücher können Sie weiterhin über die Rückgabebox zurückgeben.»

## Grenzen und Gegenprobe

Ein erfundener Öffnungstermin wäre auch in einem sprachlich perfekten Text ein Fehler. Bei einfachen Aufträgen reicht ein Satz.

## Variante für Google Gemini

```text
## Fiktive Falldaten
Am 8. Mai bleibt die Bibliothek wegen Inventur geschlossen. Die Rückgabebox bleibt zugänglich.

Erstelle zwei Aushänge für die Bibliothek, einen für die Eingangstür und einen für die Website. Beide beginnen mit dem Datum und umfassen je höchstens 35 Wörter. Verwende nur die Falldaten.
```

**Gegenprobe in Gemini** · Beide Fassungen müssen die Rückgabebox erwähnen. Vergleiche die Aussagen zum Folgetag.

[Gemini-Praxisleitfaden](../plattformen/gemini.md)

## Variante für Google NotebookLM

Füge den folgenden Text als eigene Quelle «Schliessung» in ein leeres Notebook ein.

> Am 8. Mai bleibt die Bibliothek wegen Inventur geschlossen. Die Rückgabebox bleibt zugänglich.

**Frage im Chat**

```text
Welche Angaben sind für den Aushang belegt? Formuliere daraus eine Mitteilung mit höchstens 35 Wörtern.
```

Prüfe, ob die Antwort einen unbelegten Wiedereröffnungstermin nennt.

[Weitere Übungen mit NotebookLM](../plattformen/notebooklm.md) · [Google-Hilfe zum Quellenchat](https://support.google.com/gemininotebook/answer/16179559?hl=de)

## Hinweise für ChatGPT, Copilot und Claude

Für ChatGPT, Microsoft Copilot und Claude kannst du den Text direkt kopieren. Vergleiche die Antworten anhand des Kontrollbeispiels.

- [OpenAI zu Prompts in ChatGPT](https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt)
- [Microsoft zum Aufbau von Copilot-Prompts](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-writing-prompts-in-microsoft-365-copilot)
- [Anthropic zum Prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

Stand der Hinweise und Links am 21. Dezember 2026. Die Beispiele sind eigene Übungen.

[Übersicht](../README.md) · [Vom Prompt zum Skill](../anleitungen/prompt-zum-skill.md) · [Vom vagen Auftrag zum prüfbaren Ergebnis](../tipps/prompt-verbessern.md)
