---
name: omniroute
description: Nutze ein freigegebenes OmniRoute Gateway, um verfügbare KI-Modelle abzufragen und auf ausdrücklichen Wunsch eine Anfrage an ein Modell zu senden. Verwende den Skill bei Fragen zu OmniRoute, dessen OpenAI-kompatibler Schnittstelle oder OMNIROUTE_URL.
---

# OmniRoute

Ermittle die konfigurierte Gateway-Adresse aus OMNIROUTE_URL. Lies den Schlüssel nur aus OMNIROUTE_KEY, falls die Instanz einen verlangt. Gib Schlüssel niemals aus. Lies references/workflow.md für Aufrufe und Grenzen.

## Ablauf

1. Kläre, ob der Auftrag eine Modellabfrage oder eine Nachricht an ein Modell verlangt. Prüfe die konfigurierte Adresse und die verfügbaren Ausführungsrechte.
2. Frage bei Bedarf die Modelle mit scripts/omniroute_client.py models ab. Nutze die zurückgegebenen Modellkennungen. Erfinde keine Verfügbarkeit.
3. Sende Inhalte nur, wenn der Nutzer die Nutzung des Gateways für diese Anfrage autorisiert hat. Prüfe vor dem Versand Datenfreigabe und mögliche Kosten. Verwende chat mit --allow-send und einer konkreten Modellkennung.
4. Fasse das Ergebnis und bei Fehlern den HTTP-Status zusammen. Prüfe bei 401 oder 403 die Konfiguration und Berechtigung, bei Verbindungsfehlern Erreichbarkeit und Adresse. Fordere keine Schlüssel im Chat an.

## Grenzen

Der Skill richtet kein Gateway ein und ändert keine Routingregeln. Er nutzt nur die freigegebene Adresse. ChatGPT kann einen lokalen Dienst nur erreichen, wenn die Ausführungsumgebung Zugriff darauf hat. Ohne Zugriff liefere die nötigen Schritte und kennzeichne die fehlende Verbindung.
