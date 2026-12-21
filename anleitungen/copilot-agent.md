# Aus einem GitHub-Skill einen Agenten für Microsoft 365 Copilot erstellen

Als Beispiel dient die [Sitzungsvorbereitung](../skills/sitzungsvorbereitung/SKILL.md). Die Arbeitsanweisung wird manuell übernommen. Spätere Änderungen auf GitHub musst du im Agenten nachführen.

## Voraussetzungen

Du brauchst Zugriff auf den Agent Builder in Microsoft 365 Copilot. Falls «Neuer Agent» fehlt, kläre mit der Administration, welche Lizenz und Freigaben für dein Konto gelten. Die Menübezeichnungen können je nach Oberfläche abweichen.

## Einrichtung

1. Öffne die verlinkte Datei auf GitHub. Lies die Anweisung und kopiere nur den Textblock unter «Arbeitsanweisung zum Kopieren».
2. Wähle in Microsoft 365 Copilot **Neuer Agent** (New agent). Wechsle über **Skip to configure** direkt zur Konfiguration.
3. Vergib den Namen **Sitzungsvorbereitung**. Als Beschreibung eignet sich «Ordnet Beilagen den Traktanden zu und zeigt offene Entscheide und Pendenzen.»
4. Füge den Textblock im Feld **Anweisungen** (Instructions) ein. Ein Link auf die GitHub-Datei allein enthält diese Regeln nicht im Anweisungsfeld.
5. Lass für den ersten Test die Wissensquellen leer. Gib die fiktiven Angaben direkt im Testchat ein. Prüfe bei anderen Skills, ob sie zusätzliche Referenzdateien benötigen.
6. Teste das Ergebnis in der Vorschau. Korrigiere die Anweisungen bei Bedarf und wähle **Erstellen** (Create). Wiederhole die Probe im erstellten Agenten.

## Testauftrag

```text
Bereite die Sitzung des fiktiven Quartiervereins vor.
Protokoll vom 3. April, Punkt 2: Das Sekretariat holt bis 30. April zwei Offerten ein.
Agenda vom 5. Mai, Punkt 4: Antrag auf Freigabe des Sommerfests.
Beilage A: Offerte über CHF 4’200.
Was muss vor dem Entscheid geklärt werden?
```

**Erwartung** Der Agent erkennt den Antrag und nennt die fehlende zweite Offerte. Er darf weder behaupten, das Sekretariat habe die Frist versäumt, noch die Freigabe als beschlossen darstellen.

**Zweiter Test** Ergänze «Beilage B, eingegangen am 28. April, CHF 4’500». Die Frage nach der fehlenden Offerte muss entfallen. Der Leistungsumfang beider Angebote bleibt offen.

## Vor einer Freigabe

Prüfe mit freigegebenen Testdaten, welche Inhalte die vorgesehenen Nutzer sehen dürfen. Füge nur benötigte Wissensquellen hinzu. Halte die verwendete Skill-Version fest und wiederhole beide Tests nach Änderungen. Die Einrichtung allein gibt keinen Auftrag zum Versand von Nachrichten.

## Microsoft-Dokumentation

- [Agent Builder einrichten und testen](https://learn.microsoft.com/en-us/plugins/agent-builder-build-agents)
- [Zugriff, Lizenzen und Administration](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder)

[Zur Sammlung](../README.md) · Version 1.0 · 21. Dezember 2026 · Erstveröffentlichung
