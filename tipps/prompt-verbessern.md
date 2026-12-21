# Vom vagen Auftrag zum prüfbaren Ergebnis

«Fasse die Sitzung zusammen.» Im Ergebnis landen Vorschläge schnell neben Beschlüssen.

## So gehst du vor

Ändere zuerst nur ein Kriterium. Vergleiche die freie Zusammenfassung mit einer Fassung, die den Status jedes Punkts ausweist. Ergänze erst danach die gewünschte Tabellenform.

## Fiktives Beispiel zum Kopieren

```text
Protokollauszug
1. Lea schlägt einen zweiten Kurs vor.
2. Der Vorstand beschliesst, den ersten Kurs weiterzuführen.
3. Amir klärt den Raumbedarf bis 12. Juni.

Ordne jede Zeile als Vorschlag, Beschluss oder Pendenz ein. Gib Zeilennummer, Status, Inhalt, zuständige Person und Frist als Tabelle aus. Markiere fehlende Angaben mit «offen».
```

## Woran du eine gute Antwort erkennst

Zeile 1 bleibt ein Vorschlag. Nur die Weiterführung ist beschlossen. Amir hat einen Prüfauftrag mit Frist.

## Grenzen und Gegenprobe

Ersetze «beschliesst» durch «diskutiert». Jetzt darf kein Beschluss übrig bleiben. Wenn doch, präzisiere die Regel und wiederhole beide Fälle.

## Variante für Google Gemini

```text
## Fiktive Falldaten
1. Lea schlägt einen zweiten Kurs vor. 2. Der Vorstand beschliesst, den ersten Kurs weiterzuführen. 3. Amir klärt den Raumbedarf bis 12. Juni.

Erstelle eine Tabelle mit Ziffer, Status, zuständiger Person und Frist. Zitiere das Verb, das den Status begründet. Prüfe anschliessend, welche Zeile sich ändert, wenn «beschliesst» durch «diskutiert» ersetzt wird.
```

**Gegenprobe in Gemini** · Nur Zeile 2 verliert den Beschlussstatus. Leas Vorschlag und Amirs Auftrag bleiben unverändert.

[Gemini-Praxisleitfaden](../plattformen/gemini.md)

## Variante für Google NotebookLM

Füge den folgenden Text als eigene Quelle «Protokoll» in ein leeres Notebook ein.

> 1. Lea schlägt einen zweiten Kurs vor. 2. Der Vorstand beschliesst, den ersten Kurs weiterzuführen. 3. Amir klärt den Raumbedarf bis 12. Juni.

**Frage im Chat**

```text
Ordne jeder Ziffer einen Status zu. Belege jeden Beschluss mit dem entscheidenden Verb.
```

Ändere in einer zweiten Quelle «beschliesst» zu «diskutiert». Wähle jeweils nur eine Fassung aus und vergleiche den Status.

[Weitere Übungen mit NotebookLM](../plattformen/notebooklm.md) · [Google-Hilfe zum Quellenchat](https://support.google.com/gemininotebook/answer/16179559?hl=de)

## Hinweise für ChatGPT, Copilot und Claude

Verwende in ChatGPT, Microsoft Copilot und Claude je einen neuen Chat mit denselben Falldaten. Prüfe die Ergebnisse am Original.

- [OpenAI zu Prompts in ChatGPT](https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt)
- [Microsoft zum Aufbau von Copilot-Prompts](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-writing-prompts-in-microsoft-365-copilot)

Stand der Hinweise und Links am 21. Dezember 2026. Die Beispiele sind eigene Übungen.

[Übersicht](../README.md) · [Vom Prompt zum Skill](../anleitungen/prompt-zum-skill.md) · [Mit Beispielen und Gegenbeispielen arbeiten](../tipps/few-shot-prompting.md)
