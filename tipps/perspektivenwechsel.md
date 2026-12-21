# Eine Vorlage aus mehreren Perspektiven prüfen

«Gefällt dir das Konzept?» Zustimmung sagt wenig darüber aus, wer die vorgeschlagene Änderung umsetzen kann.

## So gehst du vor

Wähle Perspektiven mit unterschiedlichen Interessen. Verlange je Einwand eine konkrete Textstelle und eine Frage, die eine reale Person beantworten kann.

## Fiktives Beispiel zum Kopieren

```text
Konzept: «Ab August werden Gesuche ausschliesslich online eingereicht. Der Schalter schliesst Ende Juli. Für die Umstellung stehen CHF 15’000 bereit.»

Prüfe die Vorlage aus Sicht von Bevölkerung, Schalterpersonal und Finanzkommission. Nenne je Perspektive eine Textstelle, eine mögliche Folge und eine konkrete Rückfrage. Markiere Vermutungen. Überarbeite den Text noch nicht.
```

## Woran du eine gute Antwort erkennst

Mögliche Fragen betreffen den Zugang ohne eigenes Gerät, die Zuständigkeit für Hilfestellungen und die Finanzierung des laufenden Supports.

## Grenzen und Gegenprobe

Die Antworten sind Hypothesen. Prüfe sie mit Betroffenen. Eine simulierte Stellungnahme ist kein Befragungsergebnis.

## Variante für Google Gemini

```text
## Fiktive Falldaten
Ab August werden Gesuche ausschliesslich online eingereicht. Der Schalter schliesst Ende Juli. Für die Umstellung stehen CHF 15’000 bereit.

Erstelle eine Tabelle mit den Sichtweisen von Bevölkerung, Personal und Finanzkommission. Trenne je Zeile die wörtliche Grundlage von einer möglichen Sorge. Formuliere eine neutrale Interviewfrage je Sichtweise.
```

**Gegenprobe in Gemini** · Frage beispielsweise «Wie würden Sie ein Gesuch einreichen?» Eine Behauptung über die tatsächliche Akzeptanz ist nicht belegt.

[Gemini-Praxisleitfaden](../plattformen/gemini.md)

## Variante für Google NotebookLM

Füge den folgenden Text als eigene Quelle «Schalterkonzept» in ein leeres Notebook ein.

> Ab August werden Gesuche ausschliesslich online eingereicht. Der Schalter schliesst Ende Juli. Für die Umstellung stehen CHF 15’000 bereit.

**Frage im Chat**

```text
Welche Fragen zu Zugang, Unterstützung und laufenden Kosten lässt das Konzept offen? Ordne jeder Frage die auslösende Textstelle zu.
```

Prüfe, ob mögliche Bedenken fälschlich als Aussagen der Bevölkerung erscheinen.

[Weitere Übungen mit NotebookLM](../plattformen/notebooklm.md) · [Google-Hilfe zum Quellenchat](https://support.google.com/gemininotebook/answer/16179559?hl=de)

## Hinweise für ChatGPT, Copilot und Claude

Für ChatGPT, Microsoft Copilot und Claude kannst du den Text direkt kopieren. Vergleiche die Antworten anhand des Kontrollbeispiels.

- [OpenAI zu Prompts in ChatGPT](https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt)
- [Microsoft zum Aufbau von Copilot-Prompts](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-writing-prompts-in-microsoft-365-copilot)

Stand der Hinweise und Links am 21. Dezember 2026. Die Beispiele sind eigene Übungen.

[Übersicht](../README.md) · [RedTeam-Dokumentenprüfer](../skills/redteam-dokumentenpruefer/SKILL.md) · [Aufträge mit Markdown und XML gliedern](../anleitungen/strukturierte-prompts.md)
