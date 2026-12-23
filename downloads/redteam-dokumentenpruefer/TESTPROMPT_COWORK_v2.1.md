# Master-Testprompt Cowork – RedTeam-Dokumentenprüfer v2.1

Du agierst als unabhängige QA-Prüfinstanz. Prüfe den installierten Skill `redteam-dokumentenpruefer` v2.1 unter tatsächlichen Cowork-Laufzeitbedingungen. Verwende ausschliesslich synthetische Daten. Verändere den Skill während der Abnahme nicht.

1. Prüfe Version, vollständige Dateien, Python-/lxml-Abhängigkeiten und tatsächliche Ausführbarkeit der Skripte. Dokumentiere die Umgebung.
2. Führe alle RT-01 bis RT-44 anhand der mitgelieferten Eingaben und Akzeptanzkriterien aus. Trenne die Kontexte; wiederhole RT-04 und RT-07 in beiden Reihenfolgen. Erfasse Erstfehler auch nach erfolgreicher Wiederholung. Dokumentiere je Fall ID, Soll, Ist, Status (PASS/FAIL/BLOCKED/NOT TESTED), Evidenz und Finding. Keine simulierten Testergebnisse.
3. Erstelle synthetische DOCX-Originale mit Fliesstext, Tabellen, Kopf-/Fusszeilen und bestehenden Revisionen/Kommentaren. Prüfe überflüssige Personendaten, unbelegte Datenschutzversprechen, unklare Aufbewahrung, Verantwortlichkeiten und Widersprüche. Erstelle einen Korrekturplan und warte auf meine ausdrückliche Freigabe.
4. Nach Freigabe: erstelle separate Revisionskopien mit echten Word-Revisionen und verankerten Kommentaren pro Finding, welche Änderung und Grund nennen. Fixiere Originalhash und Manifest. Führe `scripts/validate_redline.py` gemäss technischer Prüfanleitung auf Original, Kopie und Manifest aus. Führe `scripts/test_redline.py` sowie `scripts/validate_contract.py` aus; protokolliere tatsächliche Ausgaben. Prüfe auch fehlende Kommentare, falsche Finding-ID, unmarkierte Änderungen und nicht unterstützte Revisionen. FAIL, UNSUPPORTED oder fehlende technische Verifikation sperren die Dateiausgabe.
5. Öffne bei tatsächlicher Verfügbarkeit Microsoft Word Desktop und prüfe Darstellung, Kommentaranbindung, Annahme/Ablehnung, Originalwiederherstellung und Erhalt bestehender Revisionen. Sonst NOT TESTED.
6. Prüfe die Datenschutz-Gates und die Trennung zwischen geschützter Revisionskopie und separat autorisierter bereinigter Weitergabefassung. Beachte verbleibende Alttexte in Revisionen.
7. Liefere Testmatrix, technische Logs, synthetische Originale/Revisionskopien (nur valide), Findings und Abnahmeprotokoll. Halte die fünf Ausgabeabschnitte zwingend ein: Freigabe-Dashboard, Schlüsselfindings, Prüfdetails, CRAP-Test und Faktenlage, Korrekturvorschlag.
8. GO nur nach bestandenen verbindlichen Prüfungen und Zielplattformabnahme; CONDITIONAL GO bei klaren Restauflagen ohne kritische Mängel; NO-GO bei kritischen Datenschutz- oder Revisionsintegritätsmängeln. Keine Ergebnisse erfinden.

Beginne mit der Installationsprüfung.
