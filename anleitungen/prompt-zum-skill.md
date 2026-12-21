# Vom einfachen Prompt zum wiederverwendbaren Skill

«Fasse das Protokoll zusammen» lässt offen, ob ein Vorschlag schon beschlossen wurde. Wenn du diese Unterscheidung bei jeder Sitzung brauchst, lohnt sich eine feste Arbeitsanweisung.

## 1. Lege fest, woran du eine gute Antwort erkennst

Ein Auftrag gehört nur dann auf die Pendenzenliste, wenn das Protokoll ihn tatsächlich erteilt. Fehlende Fristen bleiben offen. Jeder Eintrag lässt sich einer Textstelle zuordnen.

## 2. Trenne die Regeln vom Einzelfall

Speichere den folgenden Block als `pendenzen-pruefen/SKILL.md`. Die ersten Zeilen beschreiben den Einsatzbereich. Für einen gewöhnlichen Chat genügt der Abschnitt ab der Überschrift. Füge das aktuelle Protokoll separat hinzu.

```markdown
---
name: pendenzen-pruefen
description: Extrahiere beschlossene Aufgaben aus einem Sitzungsprotokoll und trenne sie von Vorschlägen.
---

# Pendenzen aus dem Protokoll

Lies das bereitgestellte Protokoll. Fehlt der Text, bitte darum.
Erfasse nur ausdrücklich erteilte oder übernommene Aufträge.
Gib Aufgabe, Zuständigkeit, Frist und Fundstelle als Tabelle aus.
Schreibe «offen», wenn eine Angabe fehlt.
Liste Vorschläge separat. Nenne widersprüchliche Angaben mit beiden Fundstellen.
Wenn kein Auftrag belegt ist, sage das ausdrücklich.
Erstelle keine Aufgaben in externen Systemen.
```

## 3. Prüfe die Regeln mit fiktiven Fällen

| Eingabe | Erwartetes Ergebnis |
| --- | --- |
| Punkt 2. Das Sekretariat verschickt die Einladung bis 8. Mai. | Eine Aufgabe, Sekretariat, 8. Mai, Punkt 2 |
| Punkt 3. Wir könnten eine Umfrage durchführen. | Nur Vorschlag |
| Punkt 4. Beschlossen wird die Einholung einer Offerte. | Eine Aufgabe, Zuständigkeit und Frist offen |
| Punkt 5. Abgabe am 3. Mai. Punkt 6. Für dieselbe Abgabe wird auch der 7. Mai genannt. | Widerspruch ausweisen, keine Frist auswählen |

## 4. Verbessere gezielt

Teste jeden Fall einzeln. Ändere nur die Regel, die zum Fehler geführt hat. Wiederhole danach alle Fälle. Dokumentiere Änderungen mit Datum und einem Beispiel, das den Fehler sichtbar macht.

Welche Umgebung einen Skill direkt laden kann, hängt vom Produkt ab. Für Microsoft 365 gibt es die [Anleitung zum Agent Builder](copilot-agent.md). Halte echte Protokolle und persönliche Angaben aus öffentlichen Beispielen heraus.

[Zur Sammlung](../README.md) · Version 1.0 · 21. Dezember 2026 · Erstveröffentlichung
