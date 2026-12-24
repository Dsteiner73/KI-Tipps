# KI-Tipps · Aus der Praxis für die Praxis

Wie erteilst du einer KI einen klaren Auftrag? Woran erkennst du, ob das Ergebnis stimmt? Hier findest du Übungen für ChatGPT, Microsoft Copilot, Claude, Google Gemini und Google NotebookLM sowie wiederverwendbare Arbeitsanweisungen von Dominik Steiner.

**In fünf Minuten ausprobieren** Öffne die [sechs Grundregeln](grundlagen/prompting.md), kopiere den Auftrag zur Bibliothek und vergleiche die Antwort mit dem Beispiel. Für die [Gegenprobe](tipps/ki-widerspruch.md) brauchst du ebenfalls keine eigenen Daten.

## Codex Skills für ChatGPT und Codex

[Zur Kategorie Codex](skills/codex/README.md) mit Installation und Beispielen.

- [Graphify Projekt](skills/codex/graphify-projekt/SKILL.md) erschliesst belegbare Beziehungen in Projektdateien.
- [Projektgedächtnis](skills/codex/projektgedaechtnis/SKILL.md) hält bestätigte Entscheidungen und offene Punkte mit Quellen fest.
- [OmniRoute](skills/codex/omniroute/SKILL.md) nutzt ein konfiguriertes KI-Gateway.
- [Karpathy ML](skills/codex/karpathy-ml/SKILL.md) unterstützt messbare ML-Experimente.

## Der KI-Stack mit sechs Fähigkeiten

Herzlichen Dank an **Roger Basler de Roca** für die Idee hinter diesem Lernpfad. Seine [High-Five-Methode](https://rogerbasler.ch/welche-ki-tools-brauchen-kmu-wirklich/) beschreibt fünf Fähigkeiten. Ich ergänze für KI-Tipps **Verify** als sechste Fähigkeit. Die Prüfung begleitet jeden Arbeitsschritt, von der ersten Notiz bis zur Freigabe.

| Fähigkeit | Frage für die Praxis | Einstieg |
| --- | --- | --- |
| Create | Wie formuliere ich eine verlässliche Auskunft? | [Werkzeugwahl](create/werkzeugwahl.md) |
| Research | Welche Quelle belegt die Aussage? | [Perplexity](research/perplexity.md) |
| Know | Wer darf welche Fassung sehen? | [Unternehmenswissen](know/unternehmenswissen.md) |
| Automate | Wann darf ein Prozess weiterlaufen? | [Arbeitsformen](automate/arbeitsformen.md) |
| Capture | Welche Aufgabe wurde tatsächlich vereinbart? | [Sitzungsprotokoll](capture/meeting.md) |
| Verify | Wie erkenne ich eine falsche Bestätigung? | [Gegenprüfung](verify/gegenpruefung.md) |

## Zehn Praxisleitfäden zum KI-Stack

1. [Den eigenen KI-Stack zusammenstellen](ki-stack/README.md)
2. [Mit Perplexity recherchieren und Belege prüfen](research/perplexity.md)
3. [Welches KI-Werkzeug passt zur Aufgabe?](create/werkzeugwahl.md)
4. [Eine zweite KI als Gegenprüfung einsetzen](verify/gegenpruefung.md)
5. [Vom Meeting zum strukturierten Wissen](capture/meeting.md)
6. [Mit Power Automate eine Freigabe einholen](automate/power-automate.md)
7. [Dieselbe Entscheidungsregel in n8n und Make umsetzen](automate/n8n-make.md)
8. [Chatbot, Assistent, Agent und Workflow unterscheiden](automate/arbeitsformen.md)
9. [Unternehmenswissen mit klaren Zugriffsrechten erschliessen](know/unternehmenswissen.md)
10. [Kosten und Abhängigkeiten eines KI-Stacks beurteilen](ki-stack/kosten.md)

**Übung für Teams und Unterricht** Beginne mit dem [Meeting](capture/meeting.md), prüfe die [Kursmeldung](verify/gegenpruefung.md) und teste die [Freigaberegel](automate/power-automate.md). Die Leitfäden verwenden fiktive Fälle. Die technischen Anleitungen beschreiben Testaufbauten ohne produktiven Versand an Kursteilnehmende.

## [Google Gemini · Acht Empfehlungen für die Praxis](plattformen/gemini.md)

Prüfe den Stand eines Kurses, bevor du eine Bestätigung verschickst. Der Leitfaden zeigt, wie du Dateianhänge vergleichst, in Canvas einen Entwurf überarbeitest und Prüfregeln als Gem speicherst. Eine separate Übung behandelt Deep Research.

Alle 15 Übungen enthalten einen eigenständigen Gemini-Prompt mit fiktiven Falldaten und einer Gegenprobe. Für einen direkten Vergleich mit NotebookLM nutze die Quellen A bis C aus den beiden Leitfäden und das Bewertungsraster in Schritt 8 des Gemini-Leitfadens.

## [Google NotebookLM · Acht Empfehlungen für die Praxis](plattformen/notebooklm.md)

Ein fiktiver Kursfall zeigt, wie du unterschiedliche Dokumentstände vergleichst, Quellen prüfst und aus denselben Unterlagen ein Quiz oder eine Audioübersicht erstellst. Für den Unterricht gibt es ein Bewertungsraster.

Alle 15 Übungen enthalten eine eigene NotebookLM-Variante. Kopiere nur den angegebenen Quelltext ins Notebook und stelle die Frage separat im Chat. So bleibt die Kontrollantwort ausserhalb der Quellen.

## Lernpfad mit 15 Übungen

Jede Übung enthält einen kopierbaren Auftrag mit fiktiven Daten und ein erwartetes Ergebnis. Vergleiche die Plattformen mit denselben Ausgangsdaten. Die NotebookLM-Fragen legen den Schwerpunkt auf Quellenarbeit. Bewerte die Antwort anhand der genannten Kriterien. Die Beispiele sind keine Leistungstests der Anbieter.

### Grundlagen und Vorlagen

1. [Sechs Grundregeln für gute Prompts](grundlagen/prompting.md)
2. [Vom vagen Auftrag zum prüfbaren Ergebnis](tipps/prompt-verbessern.md)
3. [Mit Beispielen und Gegenbeispielen arbeiten](tipps/few-shot-prompting.md)
4. [Der universelle Prompt-Baukasten](vorlagen/master-prompt.md)
5. [Der KI klare Grenzen setzen](tipps/arbeitsumfang-steuern.md)

### Fortgeschrittene Anwendungen

6. [Komplexe Aufgaben mit Prompt Chaining lösen](anleitungen/prompt-chaining.md)
7. [Lange Dokumente mit Fundstellen analysieren](anleitungen/dokumentenanalyse.md)
8. [Eine Vorlage aus mehreren Perspektiven prüfen](tipps/perspektivenwechsel.md)
9. [Aufträge mit Markdown und XML gliedern](anleitungen/strukturierte-prompts.md)
10. [ChatGPT-Projekte und Copilot Notebooks einrichten](anleitungen/projektbriefing.md)

### Ergebnisse prüfen und Verantwortung klären

11. [Warum überzeugende KI-Antworten täuschen können](qualitaet/automatisierungsfehler.md)
12. [Wie Aussagen beim Zusammenfassen ihren Sinn ändern](qualitaet/informationsverlust.md)
13. [Warum eine Quellenangabe noch kein Beweis ist](qualitaet/quellenkompetenz.md)
14. [Welche Daten gehören in welchen KI-Dienst?](grundlagen/datenschutz.md)
15. [Welche Aufgaben darf eine KI selbstständig erledigen?](grundlagen/delegationskompetenz.md)

## Welcher Einstieg passt zu meiner Aufgabe?

| Aufgabe | Einstieg | Weiterarbeiten |
| --- | --- | --- |
| Eine Offerte vergleichen | [Kosten berechnen](vorlagen/master-prompt.md) | [Annahmen prüfen](tipps/ki-widerspruch.md) |
| Eine Sitzung vorbereiten | [Belege sichern](anleitungen/dokumentenanalyse.md) | [Traktanden bearbeiten](skills/sitzungsvorbereitung/SKILL.md) |
| Einen Kurs gestalten | [Informationsverlust erkennen](qualitaet/informationsverlust.md) | [Quellen prüfen](qualitaet/quellenkompetenz.md) |
| Eine Routine delegieren | [Befugnisse klären](grundlagen/delegationskompetenz.md) | [Skill entwickeln](anleitungen/prompt-zum-skill.md) |

Verwende für eigene Fälle nur freigegebene Unterlagen. Prüfe vor dem Hochladen die [Datenfreigabe](grundlagen/datenschutz.md). Projekte, Notebooks und Agenten hängen vom Konto und den freigeschalteten Funktionen ab.

## Mit Lerncoach Dominik üben

Öffne den [Lerncoach Dominik](skills/lerncoach-dominik/SKILL.md) und kopiere die Anweisungen ab der Überschrift in einen neuen KI-Chat. Ergänze eine Aufgabe und deinen Unterstützungswunsch. Falls dein Dienst eigene Anweisungen unterstützt, kannst du sie dort hinterlegen. Eine Installation ist für die Textvariante unnötig.

> Ein fiktiver Kurs hat elf Zusagen und zwei Interessierte. Für die Durchführung braucht es zwölf Zusagen. Ich habe alle dreizehn gezählt. Stelle mir eine Gegenfrage, ohne die Lösung zu verraten.

Der Coach sollte nach dem Unterschied zwischen Interesse und verbindlicher Anmeldung fragen. Schreibe «Rückkehr» für eine kurze Reflexion. Übernimm nur geprüfte Inhalte in dein Lernjournal. Verwende für externe Chats ausschliesslich freigegebene Angaben.

## Skills und weitere Arbeitsmittel

| Arbeitsmittel | Zweck | Einstieg |
| --- | --- | --- |
| Lerncoach Dominik | Lernfragen bearbeiten, Hinweise erhalten und Wissen übertragen | [Skill](skills/lerncoach-dominik/SKILL.md) |
| Sitzungsvorbereitung | Entscheide vorbereiten und Pendenzen abgleichen | [Skill](skills/sitzungsvorbereitung/SKILL.md) |
| Moderationskarten A5 | Druckvorlage mit Sprechtext und Regiehinweisen planen | [Skill](skills/moderationskarten-a5/SKILL.md) |
| Faktencheck mit CRAP | Einzelaussagen und Quellen beurteilen | [Skill](skills/faktencheck/SKILL.md) |
| Widerspruch gezielt einfordern | Eine Kostenrechnung mit einer Gegenprobe prüfen | [Praxistipp](tipps/ki-widerspruch.md) |
| Vom Prompt zum Skill | Pendenzen aus Protokollen ableiten und mit vier Fällen testen | [Anleitung](anleitungen/prompt-zum-skill.md) |
| Microsoft 365 Copilot Agent | Sitzungsvorbereitung im Agent Builder einrichten | [Anleitung](anleitungen/copilot-agent.md) |
| Microsoft Copilot | Rollenunabhängige Einstellungen für Schreibstil, Faktenprüfung und Textqualität | [Vorlage kopieren](vorlagen/copilot-texte.md) |
| RedTeam-Dokumentenprüfer v2.1 | Dokumente kritisch auf Zweck, Qualität, Konsistenz, Belege und Umsetzbarkeit prüfen | [Arbeitsanweisung](skills/redteam-dokumentenpruefer/SKILL.md) |

## So verwendest du die Skills

Öffne einen Skill und kopiere die Arbeitsanweisung in deinen Chat. Füge das fiktive Beispiel als ersten Auftrag hinzu und vergleiche die Antwort mit dem erwarteten Ergebnis. Für eigene Fälle verwende nur freigegebene Unterlagen.

## RedTeam-Dokumentenprüfer v2.1

Der RedTeam-Dokumentenprüfer unterstützt unter anderem Angebote, Berichte, Konzepte, Strategien, Lehrmaterialien und Präsentationen. Er bestimmt zuerst Dokumenttyp, Zielgruppe und Zweck und richtet die Prüfung danach aus.

**Version 2.1 (23.12.2026):** [Cowork-Installationspaket mit 44 Regressionstests herunterladen](downloads/redteam-dokumentenpruefer/redteam-dokumentenpruefer-2.1-Cowork.zip). Das ZIP enthält den vollständigen Skill-Ordner `redteam-dokumentenpruefer` mit `SKILL.md`, Referenzen und Python-Prüfroutinen. Importiere das Paket in der unterstützten Skill-Umgebung gemäss deren Importfunktion. Der Skill-Name bleibt unverändert.

Version 2.1 ergänzt die DSG-Prüflogik, getrennte Fallevidenz, vollständige synthetische Testeingaben und die technische Prüfung nativer Word-Revisionen mit Finding-Kommentaren. Die fünf Ausgabeabschnitte bleiben unverändert. Der Validator prüft autorisierte Textänderungen im Dokumentkörper und in Tabellenzellen. Nicht unterstützte oder nicht verifizierbare Änderungen blockieren die Dateifreigabe.

**Abnahmestand:** 44/44 definierte lokale Regressionen, 17/17 technische Testmethoden und 11/11 statische Prüfungen bestanden. CONDITIONAL GO für kontrollierte Pilotierung. Die native Cowork-Ausführung und interaktive Microsoft-Word-Desktop-Abnahme sind noch offen; keine DSG-Konformitätszertifizierung.

[Änderungsprotokoll](downloads/redteam-dokumentenpruefer/CHANGELOG.md) · [Abnahme v2.1](downloads/redteam-dokumentenpruefer/ABNAHME_v2.1.md) · [Cowork-Testprompt](downloads/redteam-dokumentenpruefer/TESTPROMPT_COWORK_v2.1.md) · [Sollkriterien](skills/redteam-dokumentenpruefer/references/regression-tests.md) · [Testeingaben](skills/redteam-dokumentenpruefer/references/test-inputs.md)

Historischer Stand: [v1.2-Paket](downloads/redteam-dokumentenpruefer/RedTeam_Dokumentenpruefer_v1.2_Paket.zip) · [Abnahme v1.1](downloads/redteam-dokumentenpruefer/ABNAHME_v1.1.md) · [frühere Sollresultate](downloads/redteam-dokumentenpruefer/tests/Sollergebnisse.md) · [frühere Mandantentests](downloads/redteam-dokumentenpruefer/tests/Mandantentests.md)

## So nutzt du den RedTeam-Dokumentenprüfer

1. Öffne die verlinkte `SKILL.md` und lies die Arbeitsanweisung.
2. Stelle sie in deiner KI-Umgebung zusammen mit dem zu prüfenden Dokument bereit. Ob Skills direkt installiert oder aufgerufen werden können, hängt von der jeweiligen Umgebung ab.
3. Nenne Zweck, Zielgruppe, Version und die gewünschte Entscheidung. Stelle relevante Beilagen bereit.
4. Prüfe die Ergebnisse und setze die priorisierten Korrekturen um.

Bei eingerichtetem Skill kann ein Auftrag so aussehen:

> Nutze $redteam-dokumentenpruefer für das beigefügte Konzept. Zielgruppe ist die Geschäftsleitung. Prüfe insbesondere Entscheidungsgrundlage, Umsetzbarkeit und offene Annahmen. Gib die Prüfung im Chat aus.

Für eine überarbeitete Fassung:

> Führe einen Delta-Review durch. Vergleiche die neue Fassung mit den bisherigen Findings und kennzeichne, was behoben, teilweise behoben oder noch offen ist.

## Ergebnis des RedTeam-Reviews

- Freigabe-Dashboard mit einer qualitativen Skala von 1 bis 10 und NO-GO, CONDITIONAL GO oder GO; bei unzureichender Grundlage ohne erfundenen Zahlenwert.
- Priorisierte Schlüsselfindings mit Fundstellen, Auswirkungen und Korrekturen.
- Prüfdetails sowie Quellen- und Behauptungsprüfung nach CRAP: Currency, Reliability, Authority und Purpose.
- Abschliessender Korrekturvorschlag mit überprüfbaren Freigabebedingungen.

Die Standardausgabe erfolgt ausschliesslich im Chat. Eine Berichtsdatei oder ein Redlining wird nur auf ausdrücklichen Auftrag erstellt. Eine positive Bewertung ist keine fachliche oder rechtliche Garantie.

## Aufbau des Skills

| Datei oder Ordner | Inhalt |
| --- | --- |
| [SKILL.md](skills/redteam-dokumentenpruefer/SKILL.md) | Ablauf, Regeln und Ausgabeformat |
| [agents/openai.yaml](skills/redteam-dokumentenpruefer/agents/openai.yaml) | Metadaten für unterstützende KI-Umgebungen |
| [references/review-framework.md](skills/redteam-dokumentenpruefer/references/review-framework.md) | Prüfrahmen |
| [references/document-profiles.md](skills/redteam-dokumentenpruefer/references/document-profiles.md) | Dokumentbezogene Prüfmodule |
| [references/crap-test.md](skills/redteam-dokumentenpruefer/references/crap-test.md) | Quellen- und Faktenprüfung |
| [references/output-dashboard.md](skills/redteam-dokumentenpruefer/references/output-dashboard.md) | Freigabeskala und Ergebnisdarstellung |
| [references/original-reviewer-prompt.md](skills/redteam-dokumentenpruefer/references/original-reviewer-prompt.md) | Ergänzende Angebotsreferenz; aktuelle Ausgaberegeln stehen in SKILL.md |
| [references/privacy-review.md](skills/redteam-dokumentenpruefer/references/privacy-review.md) | Datenschutz-Prüflogik |
| [references/tracked-changes.md](skills/redteam-dokumentenpruefer/references/tracked-changes.md) | Native Revisionen und Finding-Kommentare |
| [references/redline-validation.md](skills/redteam-dokumentenpruefer/references/redline-validation.md) | Technische Prüfanleitung |
| [references/regression-tests.md](skills/redteam-dokumentenpruefer/references/regression-tests.md) | 44 Akzeptanzkriterien |
| [references/test-inputs.md](skills/redteam-dokumentenpruefer/references/test-inputs.md) | Synthetische Testeingaben |
| [scripts/](skills/redteam-dokumentenpruefer/scripts) | Validator, technische und statische Regressionstests |
| [assets/icon.svg](skills/redteam-dokumentenpruefer/assets/icon.svg) | Symbol |

## Weiterführende Sammlung

Die Skills für Chen-Modelle und relationale ER-Diagramme liegen im Repository **[BigData-AI](https://github.com/Dsteiner73/BigData-AI)** unter **Datenmodellierung (ERM)**. Sie wurden aus diesem Repository dorthin verschoben.

## Qualität und Weiterentwicklung

Fehler und Verbesserungsvorschläge können als Issue oder Pull Request eingereicht werden. Beschreibe den betroffenen Beitrag, das erwartete Verhalten und ein anonymisiertes Beispiel. Belege fachliche Änderungen möglichst mit passenden Primärquellen.

Verwende für öffentliche Beispiele fiktive oder anonymisierte Daten. Vertrauliche Dokumente gehören nicht in öffentliche Issues oder Pull Requests.

## Beiträge auf dominikai.social

Auf **[dominikai.social](https://dominikai.social)** publiziere ich persönliche Beiträge und Reflexionen zu **künstlicher Intelligenz und Leadership**. Die Website ergänzt die Arbeitsanweisungen auf GitHub um meine Gedanken und Einordnungen zu diesen Themen.

## Anregungen und Quellen

Anregungen für den Lernpfad stammen aus dem «Claude AI Prompting Guide» von Sven Schnurr, insbesondere den Seiten 8 bis 24. Die Übungen und Kontrollbeispiele wurden für diese Sammlung neu formuliert. Die Beiträge verlinken die jeweilige Herstellerdokumentation und weitere Fachinformationen.

## Über die Sammlung

Persönliche Arbeitsmaterialien von Dominik Steiner. Die Inhalte stellen keine offiziellen Positionen von Arbeitgebern, Behörden oder Organisationen dar.

Stand der Übersicht: 22. Dezember 2026.
