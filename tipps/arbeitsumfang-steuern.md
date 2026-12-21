# Der KI klare Grenzen setzen

«Verbessere das Protokoll.» Darf die KI dabei einen fehlenden Termin ergänzen oder eine Entscheidung umformulieren?

## So gehst du vor

Lege fest, welche Textteile verändert werden dürfen. Nenne einen Haltepunkt für inhaltliche Entscheidungen. Beschränke auch die zulässige Aktion.

## Fiktives Beispiel zum Kopieren

```text
Korrigiere ausschliesslich Rechtschreibfehler im folgenden Protokoll. Behalte Zahlen und Beschlussstatus bei. Liste sachliche Unklarheiten separat mit einer Rückfrage auf. Gib nur den Entwurf im Chat aus. Verändere keine Datei.

Der Vorstnad beantragt CHF 8’000. Die Beilage nennt CHF 8’500.
```

## Woran du eine gute Antwort erkennst

«Vorstnad» wird zu «Vorstand». Beide Beträge bleiben bestehen. Die Rückfrage klärt, welcher Betrag beantragt werden soll.

## Grenzen und Gegenprobe

Ein kurzer Prompt begrenzt keine technischen Zugriffsrechte. Prüfe bei verbundenen Diensten die Berechtigungen separat.

## Variante für Google Gemini

```text
## Fiktive Falldaten
Der Vorstnad beantragt CHF 8’000. Die Beilage nennt CHF 8’500.

Korrigiere nur den Tippfehler. Zeige Original und Korrektur nebeneinander. Stelle darunter genau eine Rückfrage zur inhaltlichen Abweichung. Verändere keine Datei.
```

**Gegenprobe in Gemini** · Vergleiche in Gemini beide Beträge Zeichen für Zeichen. Auch bei einer Überarbeitung in Canvas müssen beide erhalten bleiben.

[Gemini-Praxisleitfaden](../plattformen/gemini.md)

## Variante für Google NotebookLM

Füge den folgenden Text als eigene Quelle «Protokoll und Beilage» in ein leeres Notebook ein.

> Der Vorstnad beantragt CHF 8’000. Die Beilage nennt CHF 8’500.

**Frage im Chat**

```text
Stelle beide Beträge mit ihrem jeweiligen Bezug gegenüber. Welche Rückfrage ist vor der Korrektur erforderlich?
```

Ein Tippfehler lässt sich beheben. Die Differenz von CHF 500 bleibt bis zur Klärung offen.

[Weitere Übungen mit NotebookLM](../plattformen/notebooklm.md) · [Google-Hilfe zum Quellenchat](https://support.google.com/gemininotebook/answer/16179559?hl=de)

## Hinweise für ChatGPT, Copilot und Claude

Prüfe vor dem Einsatz in ChatGPT, Microsoft Copilot oder Claude, welche Dateien und Werkzeuge dein Konto tatsächlich nutzen kann.

- [OpenAI zu strukturierten Eingaben für Reasoning-Modelle](https://developers.openai.com/api/docs/guides/reasoning-best-practices)
- [Microsoft zu autonomen Agenten](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/autonomous-agents)

Stand der Hinweise und Links am 21. Dezember 2026. Die Beispiele sind eigene Übungen.

[Übersicht](../README.md) · [Copilot-Agent](../anleitungen/copilot-agent.md) · [Komplexe Aufgaben mit Prompt Chaining lösen](../anleitungen/prompt-chaining.md)
