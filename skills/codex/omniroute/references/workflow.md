# OmniRoute konfigurieren und aufrufen

Voraussetzung ist eine laufende, autorisierte OmniRoute-Instanz mit OpenAI-kompatibler API. Setze OMNIROUTE_URL in der Ausführungsumgebung auf deren Basisadresse, beispielsweise http://localhost:20128. Hinterlege OMNIROUTE_KEY als Umgebungsvariable, falls die Instanz Authentisierung verlangt. Teile Schlüssel nicht in Prompts oder Dateien.

Das Skript benötigt Python 3. Es fragt GET /v1/models ab und verwendet für Nachrichten POST /v1/chat/completions. Verwende den Pfad zum Skript im Skill-Ordner.

```bash
python3 scripts/omniroute_client.py models
python3 scripts/omniroute_client.py chat --model MODELLKENNUNG --allow-send
```

Beim zweiten Aufruf liest das Skript die Nachricht von der Standardeingabe bis zum Dateiende. Ersetze MODELLKENNUNG durch eine tatsächlich gelistete Kennung. Mit --max-tokens lässt sich die Obergrenze der Ausgabe setzen. Die Anfrage kann Kosten verursachen.

HTTP ist nur für Loopback-Adressen erlaubt. Für entfernte Gateways verwendet das Skript HTTPS. Weiterleitungen werden nicht verfolgt. Die Ausführungsumgebung muss die Adresse erreichen können. Ein Chat in der Cloud erreicht den lokalen Rechner gewöhnlich nicht.

Referenz für die Gateway-Funktionen und Konfiguration: https://github.com/diegosouzapw/OmniRoute
