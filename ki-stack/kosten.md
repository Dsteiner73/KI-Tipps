# Kosten und Abhängigkeiten eines KI-Stacks beurteilen

Vergleiche zwei Varianten bei gleichem Leistungsumfang über drei Jahre. Die folgenden CHF-Beträge sind frei erfunden. Sie sind keine Marktpreise.

| Position | Variante A | Variante B |
| --- | ---: | ---: |
| Einrichtung einmalig | 3’000 | 9’000 |
| Lizenzen pro Person und Monat | 30 | 15 |
| Betrieb pro Jahr | 2’400 | 3’600 |
| Geplanter Ausstieg am Ende | 4’000 | 2’000 |

## Annahmen und Vorgehen

Rechne mit 20 Personen, 36 Monaten, konstanten Preisen und einem Ausstieg nach drei Jahren. Beträge ohne MWST und ohne Abzinsung. Ergänze für einen realen Vergleich Schulung, internen Aufwand, nutzungsabhängige Gebühren und bestehende Lizenzrechte. Vermeide Doppelzählungen.

## Auftrag zum Kopieren

```text
A kostet CHF 3’000 Einrichtung, CHF 30 je Person und Monat, CHF 2’400 Betrieb pro Jahr und CHF 4’000 Ausstieg. B kostet entsprechend 9’000, 15, 3’600 und 2’000 CHF.

Berechne für 20 und 10 Personen jeweils die Gesamtkosten über 36 Monate inklusive einmaligem Ausstieg, ohne MWST und Abzinsung. Ab welcher ganzen Personenzahl ist B günstiger? Zeige den Rechenweg.
```

## Kontrolle und Grenzen

| Personen | A | B | Günstiger |
| --- | ---: | ---: | --- |
| 20 | CHF 35’800 | CHF 32’600 | B um CHF 3’200 |
| 10 | CHF 25’000 | CHF 27’200 | A um CHF 2’200 |

A kostet 14’200 + 1’080 × Personenzahl. B kostet 21’800 + 540 × Personenzahl. B wird ab 15 Personen günstiger, denn 7’600 / 540 ergibt rund 14,07.

## Ausstieg praktisch testen

Exportiere einen fiktiven Arbeitsablauf mit Vorlagen und Quellenverweisen. Stelle ihn in einer zweiten Umgebung wieder her. Prüfe die Rechte erneut und miss den Arbeitsaufwand. Halte fest, welche Teile manuell nachgebaut werden müssen. Kläre vertraglich, wie Restdaten gelöscht werden. Wenn der Export scheitert, bleibt die Kostenschätzung für den Ausstieg offen.

[Offerten mit dem Prompt-Baukasten vergleichen](../vorlagen/master-prompt.md)

[Übersicht](../README.md) · [Zurück zum Einstieg](../ki-stack/README.md)

Stand 21. Dezember 2026
