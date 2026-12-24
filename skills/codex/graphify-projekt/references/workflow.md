# Projektgraph verwenden

Das Skript benötigt Python 3 und die Standardbibliothek. Es schreibt ohne Ausgabeoption nur auf die Standardausgabe. Verwende den absoluten Pfad zum Skript im Skill-Ordner.

- Aufbau: python3 /pfad/zum/skill/scripts/project_graph.py build /pfad/zum/projekt
- Speichern auf ausdrücklichen Wunsch: denselben Aufruf mit --output /pfad/zur/neuen/graph.json ergänzen. Bestehende Dateien werden geschützt.
- Abfrage: python3 /pfad/zum/skill/scripts/project_graph.py query /pfad/zur/graph.json suchbegriff
- Das Ergebnis enthält Dateien und gerichtete Kanten mit Quellzeile und Beziehungstyp. Die Abfrage zeigt Kanten, deren Quelle oder Ziel den Suchbegriff enthält.

Das Skript überspringt versteckte Verzeichnisse, symbolische Links, übliche Abhängigkeitsordner und Dateien über 1 MiB. Es erfasst Python-Importe innerhalb des Projekts und relative Markdown-Links auf vorhandene Dateien. Externe Links, dynamische Importe und Aufrufe bleiben unberücksichtigt. Fehlende Kanten belegen daher keine Unabhängigkeit.

Graphify kann zusätzliche Beziehungen liefern. Prüfe Format und Erstellungsdatum vorhandener Ausgaben. Gib Graphify-Ergebnisse nur mit überprüften Fundstellen als gesichert aus.

Beispielauftrag: «Welche Dateien hängen von billing.py ab? Zeige die belegten Importe und die Grenzen der Analyse.»
