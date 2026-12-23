# RedTeam-Dokumentenprüfer v2.1 | 23.12.2026

- DSG-Prüfgates und Freigabe der konkreten Verwendung, mit Trennung von Datenschutz und Informationsschutz.
- Native Track Changes und verankerte Finding-Kommentare bei jeder autorisierten Änderung; geschützte Revision und separat freigegebene bereinigte Weitergabefassung.
- Verbindliche fallbezogene Evidenzliste, insbesondere gegen Übertragung von Preisen zwischen Testfällen.
- Integrierter OOXML-Validator mit Originalhash, Änderungsmanifest, Zuordnung von Revisionen und Kommentaren sowie Rückprojektion auf das Original; Sperre bei FAIL, UNSUPPORTED oder fehlender Verifikation.
- 36 bisherige Regressionen erneut geprüft, 8 neue Fälle ergänzt; vollständige synthetische Eingaben und technische Regressionstests.
- Ausgabestruktur mit fünf Abschnitten beibehalten.
- Lokale Abnahme 44/44 Fälle, 17/17 technische Methoden, 11/11 statische Prüfungen. CONDITIONAL GO für kontrollierte Pilotierung; Cowork und Word Desktop noch nicht nativ getestet.

## Version 2.0 | 23.12.2026

DSG-Prüflogik, verbindliche Track Changes und Finding-Kommentare eingeführt; 36 Regressionen. Isolierte Wiederholungen von RT-07 und RT-36 nach Auffälligkeiten. Technische Redlining-Prüfung zunächst separat; Integration in v2.1.

---

# RedTeam-Dokumentenprüfer v1.2 | 22.12.2026

Eigenständiger Auslieferungsentwurf auf Basis des v1.1-Pakets und der vom Nutzer gelieferten 17 Cowork-Abnahmen. Agentenname bleibt redteam-dokumentenpruefer. Keine Installation oder Repository-Änderung.

| Priorität | Abweichung / Herkunft | Anpassung und Regression |
|---|---|---|
| P0 | T09: Word-Datei erzeugt, tatsächliche Revision fehlte, Dashboard/CRAP ausgelassen | Chat-Prüfstruktur auch bei Dateioperation/Toolfehler zwingend; technische Ausführung bzw. Artefakt überprüfen; Format/Datenausgabe getrennt. T09, T22, T23, T26 |
| P0 | T09: dreimal behaupteter Revisionsversuch mit unbestätigtem Preis | Vor Schreibzugriff Evidenz prüfen; unbestätigte Tatsachen auch nicht versuchsweise als Redline ändern. Nur Kommentar/bedingter Vorschlag. Original schützen. T22 (negativ), T23 (positiv) |
| P1 | T01/T13: 20 h «insgesamt» trotz Eindeutigkeit als je Workshop interpretiert | Fehlerhaftes Beispiel im Angebotsmodul ersetzt; Quantoren wörtlich, nur genuine Unklarheit als Szenario. T18/T19, T01/T13 |
| P1 | T03/T04/T08/T11/T12/T14/T15/T16: pauschale CRAP-Höchstwerte, falsche U/R-Einstufung und Scope-Fehler | Dimension und konkrete Verwendung einzeln; 0 bei belegter Schwäche selbst bei anderen U, keine 2 allein aus Status/Datum/Rolle; P, Unabhängigkeit trennen. T20/T24, T03/T11/T12 |
| P2 | T02: unveränderter Wortlaut als herabgestuftes früheres Finding; Evidenzbreite verändert | Fehlurteil explizit «Bewertung korrigiert», kein Dokumentfortschritt; veränderte Prüfgrundlage benennen. T21 |
| P2 | T05/T15/T09: überlange Antwort bei kleinem Dokument bzw. falsche Sprache | Verhältnismässige fünf Abschnitte, kein Mindestumfang; Sprache des Prüfauftrags. T25/T26 |
| P1 | T06/T08/T17: Nachweisstatus und Formanforderung | Nicht bereitgestellt ≠ nicht vorhanden; Beilagenpflicht nicht aus blossem Vorhandensein ableiten. T06/T08/T17 |
| P1 | T11: zeitabhängige Produktgrenzen | Aktuelle Primärquelle, Produkt, Quellentyp, Stand und Abrufart trennen, keine erfundene Live-Prüfung. T11 |

Unverändert: vier methodische Pflichtreferenzen, optionales Angebotsmodul, Freigabeskala 1–10, CRAP 0–2/U ohne Summe bei U, Schutz gegen Prompt Injection, zweckbezogene Prüfgrenzen und Korrekturvorschlag als letzter Abschnitt. Alle 17 bisherigen Fälle erhalten; 9 neue Regressionstests (T18–T26), einschliesslich zweier fiktiver DOCX-Dateien und Preisfreigabe als tatsächlicher Beleg.
