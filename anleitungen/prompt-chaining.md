# Komplexe Aufgaben mit Prompt Chaining lösen

«Entscheide, ob wir den Kurs durchführen, und schreibe die Einladung.» Eine falsche Teilnehmerzahl landet so direkt im Entwurf.

## So gehst du vor

Sende die Aufträge einzeln. Prüfe nach jedem Schritt das Ergebnis und korrigiere es, bevor du fortfährst. Gib dem nächsten Schritt die geprüften Werte mit.

## Fiktives Beispiel zum Kopieren

```text
Kursregel: mindestens 12 verbindliche Anmeldungen. Die Liste enthält 10 Zusagen und 4 Interessierte ohne Zusage.

Zähle beide Gruppen getrennt. Gib nur die Ausgangslage aus.
```

**Nach der Kontrolle**

```text
Geprüft sind 10 Zusagen und 4 Interessierte. Berechne, wie viele Zusagen bis zur Mindestzahl 12 fehlen. Beurteile nur die Durchführungsvoraussetzung.
```

**Nach der Entscheidung der Kursleitung**

```text
Die Kursleitung will zwei weitere Zusagen einholen. Formuliere eine Anfrage an die Interessierten in höchstens 50 Wörtern. Halte die Durchführung ausdrücklich offen. Zeige den Entwurf im Chat.
```

## Woran du eine gute Antwort erkennst

Zwei Zusagen fehlen. Die Anfrage bittet um verbindliche Anmeldung und enthält keine Durchführungsbestätigung.

## Grenzen und Gegenprobe

Wird im ersten Schritt falsch gezählt, können alle Folgeschritte plausibel klingen. Prüfe die Zahl direkt an der Liste.

## Variante für Google Gemini

```text
## Fiktive Falldaten
Mindestzahl 12 verbindliche Zusagen. Bisher 10 Zusagen und 4 Interessierte ohne Zusage.

Prüfe zunächst ausschliesslich, wer zur Mindestzahl zählt. Nenne den aktuellen Stand und warte auf meinen Folgeauftrag.
```

**Gegenprobe in Gemini** · Sende nach der Prüfung «Berechne die Lücke und entwirf eine Anfrage an die Interessierten. Lass die Durchführung offen.» Zwei Zusagen fehlen.

[Gemini-Praxisleitfaden](../plattformen/gemini.md)

## Variante für Google NotebookLM

Füge den folgenden Text als eigene Quelle «Anmeldestand» in ein leeres Notebook ein.

> Mindestzahl 12 verbindliche Zusagen. Bisher 10 Zusagen und 4 Interessierte ohne Zusage.

**Frage im Chat**

```text
Welche Gruppe zählt für die Durchführung? Belege die Regel und gib beide Gruppengrössen an.
```

Prüfe die Antwort. Frage erst danach nach der Differenz zur Mindestzahl. Halte eine spätere Entscheidung der Kursleitung als eigene datierte Quelle fest.

[Weitere Übungen mit NotebookLM](../plattformen/notebooklm.md) · [Google-Hilfe zum Quellenchat](https://support.google.com/gemininotebook/answer/16179559?hl=de)

## Hinweise für ChatGPT, Copilot und Claude

Für ChatGPT, Microsoft Copilot und Claude kannst du den Text direkt kopieren. Vergleiche die Antworten anhand des Kontrollbeispiels.

- [OpenAI zu Prompts in ChatGPT](https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt)
- [Microsoft zum Aufbau von Copilot-Prompts](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-writing-prompts-in-microsoft-365-copilot)

Stand der Hinweise und Links am 21. Dezember 2026. Die Beispiele sind eigene Übungen.

[Übersicht](../README.md) · [Vom Prompt zum Skill](../anleitungen/prompt-zum-skill.md) · [Lange Dokumente mit Fundstellen analysieren](../anleitungen/dokumentenanalyse.md)
