# Mit Power Automate eine Freigabe einholen

Ein Kursentwurf soll erst nach einer dokumentierten Entscheidung weiterverarbeitet werden. Der Test endet mit einer Statusausgabe. Eine Genehmigungsaktion erzeugt eine echte Anfrage. Nutze für die Übung nur dein eigenes Testkonto und fiktive Angaben.

## Testablauf aufbauen

1. Erstelle einen sofortigen Cloud-Flow mit manuellem Auslöser. Lege die Textfelder Kurs-ID und Fassung sowie das Zahlenfeld Zusagen an.
2. Prüfe in einer Bedingung, ob beide Texte gefüllt sind und mindestens zwölf Zusagen vorliegen. Gib andernfalls mit «Verfassen» den Status «Voraussetzungen prüfen» aus und beende diesen Zweig.
3. Füge im positiven Zweig die Aktion «Genehmigung starten und auf Antwort warten» hinzu. Wähle Genehmigen oder Ablehnen mit einer antwortenden Person. Weise sie deinem Testkonto zu. Zeige Kurs-ID, Fassung und Zahl der Zusagen in der Anfrage an.
4. Vergleiche das Ergebnis der Aktion mit dem positiven Rückgabewert des gewählten Genehmigungstyps. Prüfe den tatsächlichen Wert im Testverlauf. Nur eine explizite Zustimmung führt zur Ausgabe «Fassung genehmigt». Alle übrigen Antworten sperren die Weiterverarbeitung.
5. Konfiguriere einen separaten Fehlerpfad über die Ausführung nach Fehler oder Zeitüberschreitung. Gib «Manuell prüfen» aus. Entferne für den Test alle Versandaktionen ausser der Genehmigungsanfrage.

## Testdaten für die manuelle Eingabe

```text
Kurs-ID: K20
Fassung: V2
Zusagen: 12
```

## Kontrolle und Grenzen

| Versuch | Erwartung |
| --- | --- |
| Elf Zusagen | Keine Anfrage |
| Zwölf und abgelehnt | Gesperrt |
| Zwölf und keine Antwort | Wartend, bei Zeitüberschreitung manuell prüfen |
| Zwölf und genehmigt | Nur K20 V2 genehmigt |

Der Testablauf speichert keine dauerhafte Freigabe und verhindert keine Doppelstarts. Für den Betrieb braucht es einen eindeutigen Vorgangsschlüssel, eine Prüfung der aktuellen Fassung und eine verantwortliche Stelle für Fehlerfälle.

[Microsoft-Anleitung für Freigaben](https://learn.microsoft.com/en-us/power-automate/modern-approvals) · [Unterschiede der Genehmigungsaktionen](https://learn.microsoft.com/en-us/troubleshoot/power-platform/power-automate/approvals/differences-between-flow-approval-actions)

[Übersicht](../README.md) · [Dieselbe Entscheidungsregel in n8n und Make umsetzen](../automate/n8n-make.md)

Stand 21. Dezember 2026
