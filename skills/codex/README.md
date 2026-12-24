# Codex Skills für ChatGPT und Codex

Zwei eigenständige Skills für die Arbeit mit Projektdateien. Beide enthalten eine SKILL.md, UI-Metadaten, eine Anleitung und ein Python-Skript ohne zusätzliche Paketabhängigkeiten.

| Skill | Funktion |
| --- | --- |
| [Graphify Projekt](graphify-projekt/SKILL.md) | Macht Python-Importe und relative Markdown-Verweise als Graph mit Fundstellen sichtbar. Berücksichtigt vorhandene Graphify-Ausgaben. |
| [Projektgedächtnis](projektgedaechtnis/SKILL.md) | Speichert bestätigte Entscheidungen und offene Punkte im gewählten Projekt und sucht sie mit Datum und Quelle wieder. |

## In Codex verwenden

Kopiere aus der Wurzel dieses Repositorys die gewünschten Skill-Ordner nach `~/.agents/skills/` oder in `.agents/skills/` deines Projekts. Die Skills stehen nach dem erneuten Einlesen der Skill-Liste zur Verfügung.

```bash
mkdir -p ~/.agents/skills
cp -R skills/codex/graphify-projekt ~/.agents/skills/
cp -R skills/codex/projektgedaechtnis ~/.agents/skills/
```

Beispielaufträge

- «Nutze $graphify-projekt und zeige die belegten Abhängigkeiten von billing.py.»
- «Nutze $projektgedaechtnis und fasse die letzten Entscheidungen mit Quellen zusammen.»

## In ChatGPT verwenden

Wenn dein Konto eigene Skills unterstützt, öffne Plugins, dann Skills und füge den jeweiligen Skill-Ordner über die Upload-Funktion hinzu. Die Verfügbarkeit hängt von Plan und Arbeitsbereich ab. Stelle die freigegebenen Projektdateien im Chat bereit. Lokale Skripte benötigen eine passende Ausführungsumgebung. Ohne diese kann ChatGPT die Anweisungen auf die bereitgestellten Dateien anwenden. Ein Chat hat keinen automatischen Zugriff auf den Projektordner deines Computers.

## Skripte direkt verwenden

```bash
python3 skills/codex/graphify-projekt/scripts/project_graph.py build . --output projektgraph.json
python3 skills/codex/graphify-projekt/scripts/project_graph.py query projektgraph.json billing
python3 skills/codex/projektgedaechtnis/scripts/project_memory.py --root . init
python3 skills/codex/projektgedaechtnis/scripts/project_memory.py --root . add decision --source 'Projektbesprechung' --text 'Die Projektleitung prüft die Lizenzierung.'
python3 skills/codex/projektgedaechtnis/scripts/project_memory.py --root . recent
```

Der Graph erfasst einen begrenzten Teil der Beziehungen. Dynamische Aufrufe bleiben offen. Das Gedächtnis wird auf Wunsch eingerichtet und gezielt gepflegt. Es zeichnet keine Chats automatisch auf und synchronisiert keine Daten. Prüfe vor einer Veröffentlichung, ob .project-memory vertrauliche Inhalte enthält.

## Bezug zu bestehenden Projekten

Die Skills sind eigenständige Arbeitsanweisungen, keine Distributionen von [Graphify](https://github.com/safishamsi/graphify) oder [Claude-Mem](https://github.com/thedotmack/claude-mem). Die Originalprojekte bieten weitere Funktionen und eigene Installationsverfahren. Diese Sammlung installiert deren Dienste nicht.

Stand 24. Dezember 2026.
