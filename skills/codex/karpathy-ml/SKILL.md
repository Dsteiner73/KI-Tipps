---
name: karpathy-ml
description: Plane und beurteile kleine, reproduzierbare Experimente im maschinellen Lernen nach dem Vorgehen aus Karpathys Autoresearch. Nutze den Skill für ML-Training, Modellverbesserung, Fehlersuche und den Vergleich von Experimenten mit einer festen Validierungsmetrik.
---

# Karpathy ML

Erkläre Annahmen anhand des tatsächlichen Codes und der Messwerte. Nutze einen kleinen Versuch, um eine konkrete Hypothese zu prüfen. Lies references/experiment.md für das Protokoll.

## Ablauf

1. Bestimme Aufgabe, Datensatz, Ausgangsmodell und verfügbare Rechenzeit. Prüfe, welche Daten für Training, Validierung und abschliessende Bewertung vorgesehen sind.
2. Lege vor dem Versuch eine Hauptmetrik mit Richtung, eine Baseline und ein festes Budget fest. Halte Datenaufteilung und Evaluationsverfahren konstant.
3. Formuliere eine überprüfbare Hypothese. Ändere möglichst einen Einflussfaktor. Bewahre bestehende Änderungen des Nutzers und arbeite bei Bedarf in einem isolierten Arbeitsverzeichnis.
4. Führe nur die beauftragten Experimente innerhalb des vereinbarten Budgets aus. Installiere keine Pakete, lade keine Daten und starte keine kostenpflichtigen Ressourcen ohne entsprechende Freigabe.
5. Protokolliere Konfiguration, Seed, Laufzeit und Ergebnis. Vergleiche mit der Baseline unter gleichen Bedingungen. Nutze bei Bedarf scripts/compare_metrics.py für gepaarte Messungen.
6. Berichte Verbesserungen, Schwankungen und Fehlschläge. Empfehle die Übernahme nur bei ausreichend belastbaren Ergebnissen. Halte den Testsatz für die abschliessende Bewertung zurück.

## Grenzen

Verändere die Auswertung nicht, um eine Verbesserung vorzutäuschen. Kennzeichne fehlende Messwerte und unzureichende Wiederholungen. Beende Versuche bei ausgeschöpftem Budget oder technischen Fehlern und dokumentiere den Stand. Der Skill enthält kein vortrainiertes Modell und installiert kein Trainingssystem.
