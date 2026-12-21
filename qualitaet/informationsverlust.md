# Wie Aussagen beim Zusammenfassen ihren Sinn ändern

«Kürze die letzte Zusammenfassung nochmals.» Mit jeder Fassung kann eine Bedingung verschwinden.

## So gehst du vor

Behalte das Original als Referenz. Vergleiche jede neue Fassung direkt damit. Achte besonders auf Verfahrensstand, Bedingungen und Bezugszeitraum.

## Fiktives Beispiel zum Kopieren

```text
Original: Die Kommission beantragt für 2027 einmalig bis zu CHF 80’000, sofern der Bund die Hälfte übernimmt. Der Parlamentsentscheid steht aus.
Zwischenfassung: Die Kommission will CHF 80’000 für 2027.
Kurzmeldung: Das Parlament bewilligt jährlich CHF 80’000.

Vergleiche beide Fassungen einzeln mit dem Original. Ordne Abweichungen als Auslassung, Widerspruch oder unbelegte Ergänzung ein. Formuliere eine korrekte Kurzmeldung.
```

## Woran du eine gute Antwort erkennst

Die Zwischenfassung verliert Obergrenze, Einmaligkeit, Bedingung und offenen Entscheid. Die Kurzmeldung erfindet eine wiederkehrende Bewilligung. Korrekt wäre «Die Kommission beantragt für 2027 einmalig bis zu CHF 80’000 bei hälftiger Bundesbeteiligung. Das Parlament entscheidet noch.»

## Grenzen und Gegenprobe

Eine korrekte Wiedergabe belegt nur die Übereinstimmung mit dem Original. Prüfe vor einer Publikation zusätzlich den aktuellen Verfahrensstand.

## Variante für Google Gemini

```text
## Fiktive Falldaten
Original: Die Kommission beantragt für 2027 einmalig bis zu CHF 80’000, sofern der Bund die Hälfte übernimmt. Der Parlamentsentscheid steht aus. Zwischenfassung: Die Kommission will CHF 80’000 für 2027. Kurzmeldung: Das Parlament bewilligt jährlich CHF 80’000.

Prüfe Zwischenfassung und Kurzmeldung unabhängig am Original. Erstelle eine korrigierte Meldung mit maximal 35 Wörtern. Markiere danach, welche Wörter den Verfahrensstand und die Bedingung sichern.
```

**Gegenprobe in Gemini** · Kontrolliere auch nach dem Kürzen in Canvas, ob «einmalig», die Obergrenze und die ausstehende Entscheidung erkennbar bleiben.

[Gemini-Praxisleitfaden](../plattformen/gemini.md)

## Variante für Google NotebookLM

Füge den folgenden Text als eigene Quelle «Original und Fassungen» in ein leeres Notebook ein.

> Original: Die Kommission beantragt für 2027 einmalig bis zu CHF 80’000, sofern der Bund die Hälfte übernimmt. Der Parlamentsentscheid steht aus. Zwischenfassung: Die Kommission will CHF 80’000 für 2027. Kurzmeldung: Das Parlament bewilligt jährlich CHF 80’000.

**Frage im Chat**

```text
Welche Aussagen der Kurzmeldung widersprechen dem Original? Zitiere für jeden Vergleich ausschliesslich das Original als Beleg.
```

Trenne die Fassungen in einzelne Quellen und wähle zuletzt allein das Original an. Kontrolliere, ob der Parlamentsentscheid weiterhin als offen erscheint.

[Weitere Übungen mit NotebookLM](../plattformen/notebooklm.md) · [Google-Hilfe zum Quellenchat](https://support.google.com/gemininotebook/answer/16179559?hl=de)

## Hinweise für ChatGPT, Copilot und Claude

Verwende in ChatGPT, Microsoft Copilot und Claude je einen neuen Chat mit denselben Falldaten. Prüfe die Ergebnisse am Original.

- [OpenAI zu Prompts in ChatGPT](https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt)
- [Microsoft zum Aufbau von Copilot-Prompts](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-writing-prompts-in-microsoft-365-copilot)

Stand der Hinweise und Links am 21. Dezember 2026. Die Beispiele sind eigene Übungen.

[Übersicht](../README.md) · [CRAP-Faktencheck](../skills/faktencheck/SKILL.md) · [Warum eine Quellenangabe noch kein Beweis ist](../qualitaet/quellenkompetenz.md)
