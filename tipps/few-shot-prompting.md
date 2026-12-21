# Mit Beispielen und Gegenbeispielen arbeiten

«Schreib professionell.» Diese Vorgabe lässt offen, welche Formulierung du erwartest.

## So gehst du vor

Few-Shot-Prompting zeigt das Muster anhand weniger Fälle. Benenne die übertragbare Regel und trenne sie von den wechselnden Fakten.

## Fiktives Beispiel zum Kopieren

```text
Schreibe kurze Statusmeldungen. Übernimm aus den Beispielen nur die Satzform.

Beispiel 1
Eingabe: Offerte ausstehend, Mia fragt am Montag nach.
Ausgabe: Die Offerte fehlt. Mia fragt am Montag nach.

Beispiel 2
Eingabe: Test abgeschlossen, Abnahme offen.
Ausgabe: Der Test ist abgeschlossen. Die Abnahme steht aus.

Gegenbeispiel: «Alles läuft nach Plan.» Das verschweigt offene Punkte.

Neuer Fall: Vertrag geprüft, Unterschrift ausstehend. Formuliere nur die neue Meldung.
```

## Woran du eine gute Antwort erkennst

«Der Vertrag ist geprüft. Die Unterschrift steht aus.» Weder Mia noch der Montag gehören in die Antwort.

## Grenzen und Gegenprobe

Beispiele steuern die aktuelle Aufgabe. Sie belegen keine dauerhafte Änderung des Modells. Verwende erfundene Beispiele, wenn echte Texte vertraulich sind.

## Variante für Google Gemini

```text
## Fiktive Falldaten
Muster A: Die Offerte fehlt. Mia fragt am Montag nach. Muster B: Der Test ist abgeschlossen. Die Abnahme steht aus. Neuer Fall: Vertrag geprüft, Unterschrift ausstehend.

Erstelle für den neuen Fall eine Statusmeldung im Satzmuster der Beispiele. Schreibe darunter, welche Angaben du nur in den Mustern gefunden und deshalb weggelassen hast.
```

**Gegenprobe in Gemini** · Im Meldungstext dürfen weder Mia noch Montag auftauchen. Prüfe die Meldung getrennt von der Erläuterung.

[Gemini-Praxisleitfaden](../plattformen/gemini.md)

## Variante für Google NotebookLM

Füge den folgenden Text als eigene Quelle «Statusmeldung» in ein leeres Notebook ein.

> Muster A: Die Offerte fehlt. Mia fragt am Montag nach. Muster B: Der Test ist abgeschlossen. Die Abnahme steht aus. Neuer Fall: Vertrag geprüft, Unterschrift ausstehend.

**Frage im Chat**

```text
Welche Fakten gehören ausschliesslich zum neuen Fall? Gib sie in zwei kurzen Sätzen nach dem Muster wieder.
```

Prüfe, ob die Antwort irrtümlich Personen aus dem Muster nennt. Falls die Umformulierung scheitert, lasse nur die belegten Fakten extrahieren.

[Weitere Übungen mit NotebookLM](../plattformen/notebooklm.md) · [Google-Hilfe zum Quellenchat](https://support.google.com/gemininotebook/answer/16179559?hl=de)

## Hinweise für ChatGPT, Copilot und Claude

Für ChatGPT, Microsoft Copilot und Claude kannst du den Text direkt kopieren. Vergleiche die Antworten anhand des Kontrollbeispiels.

- [Microsoft zum Aufbau von Copilot-Prompts](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-writing-prompts-in-microsoft-365-copilot)
- [Anthropic zum Prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

Stand der Hinweise und Links am 21. Dezember 2026. Die Beispiele sind eigene Übungen.

[Übersicht](../README.md) · [Vom Prompt zum Skill](../anleitungen/prompt-zum-skill.md) · [Der universelle Prompt-Baukasten](../vorlagen/master-prompt.md)
