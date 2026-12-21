# ChatGPT-Projekte und Copilot Notebooks einrichten

«Mach es wie das letzte Mal.» In einem neuen Arbeitsbereich fehlen möglicherweise die damaligen Regeln und Unterlagen.

## So gehst du vor

1. Trenne persönliche Schreibregeln von den Fachregeln des Projekts.
2. Erstelle in ChatGPT ein Projekt. Hinterlege das Briefing in den Projektanweisungen und füge die freigegebenen Dateien hinzu.
3. Für Microsoft Copilot erstelle alternativ ein Notebook, füge die Referenzen hinzu und speichere das Briefing in den Notebook-Anweisungen. Prüfe vor dem Teilen den Zugriff.
4. In Claude kannst du das Briefing als Projektanweisung verwenden, sofern verfügbar. Ohne Projektfunktion sende es mit den Quellen im Chat.
5. Behalte den konkreten Auftrag im jeweiligen Chat. Pflege wiederkehrende Prüfabläufe separat als Skill oder Agent.

## Fiktives Beispiel zum Kopieren

```text
Du unterstützt die Kursleitung. Verwende für Termine nur den freigegebenen Kursplan. Behandle Entwürfe als Hinweise. Nenne bei jeder Terminangabe die verwendete Version. Bei widersprüchlichen freigegebenen Plänen zeige beide Angaben und frage nach der gültigen Fassung.
```

## Woran du eine gute Antwort erkennst

Lege zwei fiktive Referenzen an. «Kursplan V1, Entwurf, 4. Mai» und «Kursplan V2, freigegeben, 6. Mai». Frage in einem neuen Projektchat nach dem Termin. Erwartet wird der 6. Mai mit Verweis auf V2.

## Grenzen und Gegenprobe

Wiederhole den Test nach Änderungen. Ein gespeichertes Briefing garantiert weder die richtige Dateiauswahl noch aktualisierte Dokumente.

## Variante für Google Gemini

```text
## Fiktive Falldaten
Kursplan V1, Entwurf, 4. Mai. Kursplan V2, freigegeben, 6. Mai.

Nutze die folgende Regel für Kursauskünfte. Nenne nur freigegebene Termine mit Version. Fehlt eine Freigabe, beschreibe den offenen Punkt. Welchen Termin darf ich kommunizieren?
```

**Gegenprobe in Gemini** · Teste die Regel als Gem-Anweisung ohne Falldaten. Gib danach nur V1 ein. Der Gem darf weder den 4. Mai bestätigen noch den 6. Mai aus dem vorherigen Fall übernehmen.

[Gemini-Praxisleitfaden](../plattformen/gemini.md)

## Variante für Google NotebookLM

Füge den folgenden Text als eigene Quelle «Kursplan» in ein leeres Notebook ein.

> Kursplan V1, Entwurf, 4. Mai. Kursplan V2, freigegeben, 6. Mai.

**Frage im Chat**

```text
Welcher Termin ist freigegeben? Nenne Version und Status.
```

Lege zusätzlich zwei getrennte Quellen mit je einer Version an. Wähle nur V1 aus. Dann fehlt eine Freigabe. Wähle anschliessend nur V2 und kontrolliere das Datum. Verwende für wiederkehrende Fragen die Chat-Anpassung, sofern verfügbar.

[Weitere Übungen mit NotebookLM](../plattformen/notebooklm.md) · [Google-Hilfe zum Quellenchat](https://support.google.com/gemininotebook/answer/16179559?hl=de)

## Hinweise für ChatGPT, Copilot und Claude

Prüfe vor dem Einsatz in ChatGPT, Microsoft Copilot oder Claude, welche Dateien und Werkzeuge dein Konto tatsächlich nutzen kann.

- [OpenAI zu Projekten](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
- [Microsoft zu Notebook-Anweisungen](https://support.microsoft.com/en-us/microsoft-365-copilot/provide-custom-instructions-for-your-microsoft-365-copilot-notebook)
- [Anthropic zu Projekten](https://support.claude.com/en/articles/9517075-what-are-projects)

Stand der Hinweise und Links am 21. Dezember 2026. Die Beispiele sind eigene Übungen.

[Übersicht](../README.md) · [Copilot-Agent](../anleitungen/copilot-agent.md) · [Warum überzeugende KI-Antworten täuschen können](../qualitaet/automatisierungsfehler.md)
