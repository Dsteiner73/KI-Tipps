# Aufträge mit Markdown und XML gliedern

«Hier sind Notizen und Anweisungen. Mach daraus eine Mail.» Im Fliesstext ist oft unklar, welcher Satz zum Material gehört.

## So gehst du vor

Verwende Überschriften für gut lesbare Abschnitte. XML-Tags eignen sich, wenn du mehrere Textblöcke eindeutig benennen willst. Teste beide Varianten mit derselben Aufgabe.

## Fiktives Beispiel zum Kopieren

```text
## Auftrag
Formuliere für die Kursteilnehmenden eine Terminmeldung mit höchstens 25 Wörtern. Nenne nur bestätigte Termine.
## Material
Dienstag ist bestätigt. Donnerstag ist eine Reserve.
```

**Gleicher Auftrag mit XML**

```xml
<auftrag>Formuliere für die Kursteilnehmenden eine Terminmeldung mit höchstens 25 Wörtern. Nenne nur bestätigte Termine.</auftrag>
<material>Dienstag ist bestätigt. Donnerstag ist eine Reserve.</material>
```

## Woran du eine gute Antwort erkennst

Beide Varianten sollten nur Dienstag als Termin nennen. Vergleiche die Aussagen und die Wortzahl.

## Grenzen und Gegenprobe

Tags sind Gliederungshilfen. Sie bieten keine technische Abschottung gegenüber Anweisungen aus fremden Dokumenten.

## Variante für Google Gemini

```text
## Fiktive Falldaten
Dienstag ist bestätigt. Donnerstag ist eine Reserve.

## Auftrag
Erstelle eine Terminmeldung mit höchstens 25 Wörtern. Nenne nur bestätigte Termine.
## Prüfung
Gib darunter separat an, welchen Eintrag du weshalb ausgeschlossen hast.
```

**Gegenprobe in Gemini** · Wiederhole den Auftrag in einem neuen Gemini-Chat mit XML-Tags um die Abschnitte. Nur in der Prüfung darf Donnerstag vorkommen.

[Gemini-Praxisleitfaden](../plattformen/gemini.md)

## Variante für Google NotebookLM

Füge den folgenden Text als eigene Quelle «Kursplanung» in ein leeres Notebook ein.

> Dienstag ist bestätigt. Donnerstag ist eine Reserve.

**Frage im Chat**

```text
Welcher Termin ist bestätigt? Nenne die Textstelle.
```

Teste anschliessend beide Formate aus der Übung mit derselben ausgewählten Quelle. Lass den Materialblock jeweils weg und vergleiche, ob Donnerstag korrekt ausgeschlossen bleibt.

[Weitere Übungen mit NotebookLM](../plattformen/notebooklm.md) · [Google-Hilfe zum Quellenchat](https://support.google.com/gemininotebook/answer/16179559?hl=de)

## Hinweise für ChatGPT, Copilot und Claude

Verwende in ChatGPT, Microsoft Copilot und Claude je einen neuen Chat mit denselben Falldaten. Prüfe die Ergebnisse am Original.

- [OpenAI zu strukturierten Eingaben für Reasoning-Modelle](https://developers.openai.com/api/docs/guides/reasoning-best-practices)
- [Anthropic zum Prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

Stand der Hinweise und Links am 21. Dezember 2026. Die Beispiele sind eigene Übungen.

[Übersicht](../README.md) · [Vom Prompt zum Skill](../anleitungen/prompt-zum-skill.md) · [ChatGPT-Projekte und Copilot Notebooks einrichten](../anleitungen/projektbriefing.md)
