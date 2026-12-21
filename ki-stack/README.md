# Den eigenen KI-Stack zusammenstellen

Ein KI-Stack umfasst die Werkzeuge und Regeln, mit denen ein Team seine Aufgaben erledigt. Beginne mit einem wiederkehrenden Fall. Hier soll ein Kurssekretariat nach einer Sitzung zuverlässig Auskunft geben können.

## Dank und Herkunft

Herzlichen Dank an **Roger Basler de Roca** für den Anstoss. Seine [High-Five-Methode](https://rogerbasler.ch/welche-ki-tools-brauchen-kmu-wirklich/) beschreibt Create, Research, Know, Automate und Capture. Für KI-Tipps ergänze ich **Verify** als sechste Fähigkeit. Die Übungen und Prüfkriterien sind eigene Ausarbeitungen von Dominik Steiner.

## So entsteht der erste Entwurf

1. Beschreibe das Arbeitsergebnis und wer es freigibt. Miss an einigen bisherigen Fällen Bearbeitungszeit und Zahl der Korrekturen.
2. Ordne jeder benötigten Fähigkeit einen primären Arbeitsweg zu. Ein Werkzeug darf mehrere Aufgaben abdecken. Für manche Schritte genügt eine bestehende Liste.
3. Teste den Normalfall und eine Ausnahme mit fiktiven Daten. Lege vorab fest, wann ein Mensch übernehmen muss.
4. Vergleiche die Ergebnisse mit dem bisherigen Vorgehen. Streiche Werkzeuge ohne belegten Nutzen.

## Fiktives Beispiel aus einem Kurssekretariat

| Fähigkeit | Arbeitsweg | Prüffrage |
| --- | --- | --- |
| Capture | Sekretariat führt ein Entscheidungsprotokoll | Wer hat was beschlossen? |
| Know | Kursleitung pflegt die freigegebene Fassung in einer Dokumentablage | Welche Version gilt? |
| Research | Fachperson prüft bei Bedarf öffentliche Vorgaben im Original | Gilt die Quelle für diesen Kurs? |
| Create | Sekretariat erstellt den Mailentwurf im freigegebenen Assistenten | Sind alle Aussagen belegt? |
| Verify | Zweite Person vergleicht den Entwurf mit Protokoll und Anmeldeliste | Wurde die Durchführung bewilligt? |
| Automate | Ein Workflow legt den geprüften Entwurf zur Freigabe vor | Was geschieht bei ausbleibender Antwort? |

Die Reihenfolge hängt vom Fall ab. Verify greift bereits bei der Erfassung und erneut vor jeder Aktion mit Aussenwirkung.

## Auftrag zum Kopieren

```text
Kursregel: zwölf verbindliche Zusagen und ein ausdrücklicher Entscheid der Kursleitung. Es liegen zwölf Zusagen vor. Der Entscheid fehlt. Verfügbar sind eine Anmeldeliste, ein Textassistent und eine gemeinsame Aufgabenliste.

Ordne jeder der sechs Fähigkeiten Capture, Know, Research, Create, Verify und Automate einen Arbeitsweg und eine verantwortliche Rolle zu. Kennzeichne entbehrliche Schritte. Welche Aktion bleibt gesperrt?
```

## Kontrolle und Grenzen

Die Zahl ist erreicht. Die Bestätigung bleibt gesperrt. Eine Aufgabe an die Kursleitung genügt. Eine öffentliche Recherche kann den internen Entscheid nicht ersetzen. Teste danach eine schriftliche Freigabe mit abweichendem Kursdatum. Auch dann braucht es eine Klärung.

## Weiterführende Leitfäden

- [Mit Perplexity recherchieren und Belege prüfen](../research/perplexity.md)
- [Welches KI-Werkzeug passt zur Aufgabe?](../create/werkzeugwahl.md)
- [Eine zweite KI als Gegenprüfung einsetzen](../verify/gegenpruefung.md)
- [Vom Meeting zum strukturierten Wissen](../capture/meeting.md)
- [Mit Power Automate eine Freigabe einholen](../automate/power-automate.md)
- [Dieselbe Entscheidungsregel in n8n und Make umsetzen](../automate/n8n-make.md)
- [Chatbot, Assistent, Agent und Workflow unterscheiden](../automate/arbeitsformen.md)
- [Unternehmenswissen mit klaren Zugriffsrechten erschliessen](../know/unternehmenswissen.md)
- [Kosten und Abhängigkeiten eines KI-Stacks beurteilen](../ki-stack/kosten.md)

[Übersicht](../README.md) · [Mit Perplexity recherchieren und Belege prüfen](../research/perplexity.md)

Stand 21. Dezember 2026
