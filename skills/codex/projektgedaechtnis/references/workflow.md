# Projektgedächtnis verwenden

Das Skript nutzt Python 3 und die Standardbibliothek. Wähle die freigegebene Projektwurzel mit --root. Die Befehle verwenden dort .project-memory/entries.jsonl.

- Einrichtung auf Wunsch: python3 /pfad/zum/skill/scripts/project_memory.py --root /pfad/zum/projekt init
- Letzte Einträge: python3 /pfad/zum/skill/scripts/project_memory.py --root /pfad/zum/projekt recent
- Suche: python3 /pfad/zum/skill/scripts/project_memory.py --root /pfad/zum/projekt search Freigabe
- Eintrag: python3 /pfad/zum/skill/scripts/project_memory.py --root /pfad/zum/projekt add decision --source 'Beschluss im Gespräch' --text 'Freigabe erfolgt durch die Projektleitung.'

Erlaubte Arten sind decision, open und status. Ohne --text liest add den Text von der Standardeingabe. Verwende eine Fundstelle oder eine kurze Angabe zum bestätigten Gespräch als Quelle. Prüfe die Ausgabe und bearbeite falsche Einträge nachvollziehbar. Das Skript erkennt einige typische Geheimnismuster, kann vertrauliche Angaben aber übersehen.

Die Datei liegt im Projekt und kann bei einer Git-Veröffentlichung mitgesendet werden. Prüfe die Regeln des Projekts und dessen .gitignore vor einer Veröffentlichung. Einträge werden lokal gespeichert. Es gibt keine automatische Erfassung oder Cloud-Synchronisation.

Beispielauftrag: «Was haben wir zur Lizenzierung entschieden? Nenne Datum und Quelle und prüfe, ob der Beschluss noch gilt.»
