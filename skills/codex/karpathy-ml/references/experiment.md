# Experimentprotokoll

Halte pro Versuch die Hypothese, die Änderung, den Code-Stand und die Datenversion fest. Notiere Seed, Hardware, Budget, Laufzeit, Hauptmetrik und Fehler. Vergleiche nur Läufe mit derselben Auswertung. Prüfe bei kleinen Unterschieden mehrere Seeds und berichte die Streuung.

Beispiel einer Messdatei für compare_metrics.py

```json
{"metric":"val_loss","direction":"min","split":"validation-v1","budget":"300s","runs":[{"seed":1,"value":0.52},{"seed":2,"value":0.50}]}
```

Erstelle je eine Datei für Baseline und Kandidat. Halte Metrik, Richtung, Split, Budget und Seeds identisch. Ergänze Hardware und Konfiguration im separaten Versuchsprotokoll.

```bash
python3 scripts/compare_metrics.py baseline.json kandidat.json
```

Das Skript liefert Mittelwerte und die Differenz je Seed. Eine positive Verbesserung bedeutet eine bessere Kandidatenmetrik. Die Ausgabe belegt keine statistische Signifikanz. Prüfe zusätzlich Datenqualität und mögliche Unterschiede in der Laufumgebung.

Quelle für die Arbeitsweise https://github.com/karpathy/autoresearch
