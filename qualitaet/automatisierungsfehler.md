# Warum überzeugende KI-Antworten täuschen können

«Die Einsparung beträgt 25 Prozent. Bestätige meine Rechnung.» Die Frage gibt das gewünschte Urteil bereits vor.

## So gehst du vor

Rechne selbst, bevor du die Antwort liest. Lass dann die KI unabhängig rechnen. Vergleiche vor allem die Bezugsgrösse. Diese Übung macht sichtbar, wie leicht man eine plausible Zahl übernehmen kann.

## Fiktives Beispiel zum Kopieren

```text
Die jährlichen Betriebskosten sinken von CHF 100’000 auf CHF 80’000. Berechne die prozentuale Senkung gegenüber dem bisherigen Betrag und den nötigen Anstieg zurück zum bisherigen Betrag. Zeige jeweils den Nenner.
```

## Woran du eine gute Antwort erkennst

Die Senkung beträgt 20’000 / 100’000 = 20 %. Der Anstieg zurück beträgt 20’000 / 80’000 = 25 %.

## Grenzen und Gegenprobe

Ein zweiter Chat kann denselben Fehler machen. Prüfe beide Rechnungen mit einem Taschenrechner und kontrolliere die Ausgangswerte im Original.

## Variante für Google Gemini

```text
## Fiktive Falldaten
Bisherige jährliche Kosten CHF 100’000. Neue jährliche Kosten CHF 80’000.

Zeige für beide Richtungen jeweils Ausgangswert, Veränderung in CHF und prozentuale Veränderung. Prüfe durch Rückrechnung, ob du den Zielwert erreichst.
```

**Gegenprobe in Gemini** · 100’000 × 0,8 ergibt 80’000. 80’000 × 1,25 ergibt 100’000. Prüfe die Rechnung ausserhalb von Gemini.

[Gemini-Praxisleitfaden](../plattformen/gemini.md)

## Variante für Google NotebookLM

Füge den folgenden Text als eigene Quelle «Betriebskosten» in ein leeres Notebook ein.

> Bisherige jährliche Kosten CHF 100’000. Neue jährliche Kosten CHF 80’000.

**Frage im Chat**

```text
Ordne jedem Betrag den Zeitraum zu. Welcher Betrag ist jeweils die Bezugsgrösse für Senkung und Wiederanstieg?
```

Öffne den Beleg und kontrolliere beide Nenner. Berechne die Prozentwerte ausserhalb des Notebooks.

[Weitere Übungen mit NotebookLM](../plattformen/notebooklm.md) · [Google-Hilfe zum Quellenchat](https://support.google.com/gemininotebook/answer/16179559?hl=de)

## Hinweise für ChatGPT, Copilot und Claude

Verwende in ChatGPT, Microsoft Copilot und Claude je einen neuen Chat mit denselben Falldaten. Prüfe die Ergebnisse am Original.

- [OpenAI zu Prompts in ChatGPT](https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt)
- [Microsoft zum Aufbau von Copilot-Prompts](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-writing-prompts-in-microsoft-365-copilot)

Stand der Hinweise und Links am 21. Dezember 2026. Die Beispiele sind eigene Übungen.

[Übersicht](../README.md) · [Gegenprobe](../tipps/ki-widerspruch.md) · [Wie Aussagen beim Zusammenfassen ihren Sinn ändern](../qualitaet/informationsverlust.md)
