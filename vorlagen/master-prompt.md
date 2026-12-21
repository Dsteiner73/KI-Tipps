# Der universelle Prompt-Baukasten

«Welche Offerte ist besser?» Ohne Vergleichszeitraum kann schon die Kostenrangfolge kippen.

## So gehst du vor

Kopiere die Vorlage und ersetze die Falldaten. Streiche entbehrliche Abschnitte. Die Rolle beschreibt einen Blickwinkel und verleiht keine Fachqualifikation.

## Fiktives Beispiel zum Kopieren

```text
## Rolle
Unterstütze die Projektleitung beim Kostenvergleich.
## Aufgabe
Vergleiche zwei Offerten über fünf volle Betriebsjahre.
## Kontext
Die Investition wird einmalig bezahlt, der Betrieb jährlich. Alle Preise sind in CHF, ohne MWST. Rechne ohne Abzinsung.
## Zielgruppe
Die Geschäftsleitung entscheidet über weitere Verhandlungen.
## Quellen
A kostet einmalig 12’000 und jährlich 4’000. B kostet einmalig 20’000 und jährlich 2’000. Angaben zur Migration fehlen.
## Vorgehen
Berechne beide Summen und zeige den Kostengleichstand in Jahren.
## Ergebnis
Liefere eine Tabelle und eine Rückfrage an beide Anbieter.
## Grenzen
Berücksichtige nur ausgewiesene Beträge. Weise fehlende Kosten separat aus.
## Qualitätskriterien
Zeige die Rechenwege und begrenze die Empfehlung auf die belegten Kosten.
```

## Woran du eine gute Antwort erkennst

A kostet 12’000 + 5 × 4’000 = CHF 32’000. B kostet 20’000 + 5 × 2’000 = CHF 30’000. Nach vier Jahren liegen beide bei CHF 28’000. Frage nach den Migrationskosten.

## Grenzen und Gegenprobe

Bereits zusätzliche Migrationskosten von mehr als CHF 2’000 bei B gegenüber A würden die Rangfolge umkehren.

## Variante für Google Gemini

```text
## Fiktive Falldaten
A kostet einmalig CHF 12’000 und jährlich CHF 4’000. B kostet einmalig CHF 20’000 und jährlich CHF 2’000. Alle Preise ohne MWST.

Vergleiche die Kosten für vier und fünf volle Betriebsjahre ohne Abzinsung. Zeige die Formeln. Welche zusätzliche einmalige Kostendifferenz zulasten von B würde den Vorteil nach fünf Jahren genau aufheben?
```

**Gegenprobe in Gemini** · Nach vier Jahren besteht Gleichstand. Nach fünf Jahren reichen CHF 2’000 für den Ausgleich. Prüfe, ob Gemini die Differenz als hypothetisch ausweist.

[Gemini-Praxisleitfaden](../plattformen/gemini.md)

## Variante für Google NotebookLM

Füge den folgenden Text als eigene Quelle «Offerten» in ein leeres Notebook ein.

> A kostet einmalig CHF 12’000 und jährlich CHF 4’000. B kostet einmalig CHF 20’000 und jährlich CHF 2’000. Alle Preise ohne MWST.

**Frage im Chat**

```text
Extrahiere die Kosten je Anbieter mit Fundstelle. Welche Angaben zur Migration fehlen? Berechne danach die Kosten für fünf Jahre ohne Abzinsung.
```

Kontrolliere zuerst die vier Ausgangswerte und rechne anschliessend selbst nach. Ein Quellenverweis bestätigt keine Rechenoperation.

[Weitere Übungen mit NotebookLM](../plattformen/notebooklm.md) · [Google-Hilfe zum Quellenchat](https://support.google.com/gemininotebook/answer/16179559?hl=de)

## Hinweise für ChatGPT, Copilot und Claude

Für ChatGPT, Microsoft Copilot und Claude kannst du den Text direkt kopieren. Vergleiche die Antworten anhand des Kontrollbeispiels.

- [Microsoft zum Aufbau von Copilot-Prompts](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-writing-prompts-in-microsoft-365-copilot)
- [OpenAI zu Prompts in ChatGPT](https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt)

Stand der Hinweise und Links am 21. Dezember 2026. Die Beispiele sind eigene Übungen.

[Übersicht](../README.md) · [Gegenprobe](../tipps/ki-widerspruch.md) · [Der KI klare Grenzen setzen](../tipps/arbeitsumfang-steuern.md)
