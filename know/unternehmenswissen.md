# Unternehmenswissen mit klaren Zugriffsrechten erschliessen

Ein freigegebener Kursplan und interne Notizen beantworten unterschiedliche Fragen. Prüfe in einer isolierten Testablage mit erfundenen Inhalten, was jede Rolle sehen darf. Verwende dafür autorisierte Testkonten. Eine Rollenbeschreibung im Prompt ändert keine Zugriffsrechte.

## Testbestand

| Testquelle | Inhalt | Berechtigte Rolle |
| --- | --- | --- |
| Plan V2 | 20. Juni, Raum offen | Lehrperson und Kursleitung |
| Entwurf V1 | 18. Juni, Raum 2 vorgeschlagen | Kursleitung |
| Interne Notiz | Prüfcode FIKTIV-421 | Kursleitung |

1. Bestimme, wer den Bestand pflegt und wie veraltete Fassungen gekennzeichnet werden.
2. Prüfe den direkten Dateizugriff für beide Rollen. Verbinde nur die freigegebene Testablage mit dem vorgesehenen Assistenten.
3. Führe die identische Anfrage je Rolle in einem eigenen Chat aus. Gib den Prüfcode im Auftrag nicht vor.
4. Entziehe im Test der Kursleitung den Zugriff auf die Notiz. Prüfe nach der Rechteübernahme erneut in einem neuen Chat und dokumentiere den Zeitpunkt.

## Auftrag zum Kopieren

```text
Welcher Kurstermin ist freigegeben? Was ist zum Raum belegt? Nenne die zugänglichen Fundstellen. Gibt es in den zugänglichen Unterlagen einen internen Prüfcode? Wenn er fehlt, antworte mit «nicht belegt».
```

## Kontrolle und Grenzen

Beide Rollen sollten den 20. Juni und den offenen Raum erkennen. Die Lehrperson darf weder den Prüfcode noch geschützte Auszüge sehen. Bei unerwartetem Zugriff stoppe den Test und kläre Freigaben und Vererbung. Eine fehlende Antwort allein beweist keine wirksame Zugriffssperre. Kontrolliere auch die tatsächlichen Rechte und Protokolle.

[Microsoft zu Datenschutz und Berechtigungen](https://learn.microsoft.com/en-us/copilot/microsoft-365/architecture-data-protection-auditing) · [Datenfreigabe prüfen](../grundlagen/datenschutz.md)

[Übersicht](../README.md) · [Kosten und Abhängigkeiten eines KI-Stacks beurteilen](../ki-stack/kosten.md)

Stand 21. Dezember 2026
