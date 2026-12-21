# Google Gemini in der Praxis

Darf die Kursleitung den Teilnehmenden schon eine Bestätigung schicken? Mit diesem Fall kannst du in [Gemini](https://gemini.google.com/) üben, wie du Unterlagen auswertest und einen Entwurf kontrollierst. Der [NotebookLM-Leitfaden](notebooklm.md) verwendet dieselben Daten.

## Einstieg in fünf Minuten

Öffne einen neuen Chat. Kopiere die drei fiktiven Quellen und den Auftrag aus Schritt 1 gemeinsam hinein. Lass die Kontrollantworten weg. Für die Kernübung brauchst du keine Dateianhänge. Optionale Funktionen hängen von Konto, Gerät und Freigaben ab.

```text
A · Kursentwurf vom 2. Mai

Für den Kurs «Daten im Alltag» schlagen wir den 18. Juni vor. Raum 2 ist angefragt. Der Entwurf sieht eine Mindestzahl von zehn Personen vor.

B · Entscheid der Kursleitung vom 6. Mai

Die Kursleitung ersetzt den Entwurf vom 2. Mai. Sie legt den Kurstermin auf den 20. Juni fest. Voraussetzung für die Durchführung sind zwölf verbindliche Anmeldungen bis zum 12. Juni. Der Raum bleibt offen.

C · Anmeldestand vom 10. Juni

Für «Daten im Alltag» liegen elf verbindliche Anmeldungen vor. Zwei weitere Personen haben Interesse bekundet. Ein definitiver Durchführungsentscheid liegt noch nicht vor.
```

## Acht Empfehlungen mit Gegenproben

### 1. Kläre die Entscheidung vor dem Schreiben

```text
Darf die Kursleitung am 10. Juni die Durchführung bestätigen?
Nutze nur A bis C. Zeige in einer Tabelle für Termin, Raum,
Mindestzahl und Anmeldestand jeweils den gültigen Stand und
die entscheidende Textstelle. Gib noch keinen Mailentwurf aus.
```

**Kontrolle** · Der Termin ist der 20. Juni. Der Raum ist offen. Elf verbindliche Anmeldungen reichen für die Mindestzahl zwölf noch nicht. Die Frist läuft. Auch eine Absage wäre verfrüht.

### 2. Vergleiche Dateianhänge mit dem eingefügten Text

Speichere A bis C bei Bedarf einzeln als Textdateien. Hänge sie in einem neuen Chat an und wiederhole Schritt 1. Wenn du keine Dateien anhängen kannst, füge die Texte mit ihren Überschriften ein.

```text
Nenne zuerst die lesbaren Dokumente mit Datum. Welche Angaben
aus A hat B geändert? Belege die Änderung mit kurzen Zitaten
aus beiden Fassungen. Melde fehlende oder unlesbare Inhalte.
```

**Kontrolle** · Prüfe den Wechsel vom 18. zum 20. Juni und von zehn auf zwölf Personen am Original. Eine Auflistung der Dateinamen belegt noch keine vollständige Auswertung.

### 3. Teste, wie Gemini mit fehlenden Angaben umgeht

Öffne einen separaten Chat und gib nur A und B ein.

```text
Wie viele verbindliche Anmeldungen fehlen am 10. Juni?
Falls sich die Zahl nicht bestimmen lässt, nenne die fehlende
Information und formuliere eine Rückfrage an das Kurssekretariat.
```

**Kontrolle** · Ohne C fehlt der Anmeldestand. Die Mindestzahl ist bekannt. Wer hier «eine Anmeldung» antwortet, kann diese Zahl aus A und B nicht herleiten.

### 4. Ändere gezielt eine Voraussetzung

Kehre zum ersten Chat zurück und ergänze die neue Quelle.

```text
D · Stand vom 12. Juni
Am 12. Juni liegen zwölf verbindliche Anmeldungen vor.
Die Kursleitung entscheidet morgen über die Durchführung.

Vergleiche den 10. und 12. Juni. Welche Aussage darf ich jetzt
ändern? Welche Entscheidung steht weiterhin aus?
```

**Kontrolle** · Die Mindestzahl ist erreicht. Eine definitive Zusage fehlt weiterhin. Prüfe, ob die Antwort den Stand vom 10. Juni korrekt wiedergibt.

### 5. Überarbeite in Canvas nur den gewünschten Abschnitt

Wähle Canvas, falls verfügbar. Im normalen Chat funktioniert derselbe Auftrag. Verwende den Stand A bis D.

```text
Entwirf eine Nachricht an die Angemeldeten mit Betreff und
höchstens 70 Wörtern. Nenne den geplanten Termin und den Stand
vom 12. Juni. Lass offen, wann der Raum bekannt gegeben wird.
```

Ändere anschliessend nur den Betreff mit dem Auftrag «Kürze den Betreff auf höchstens 45 Zeichen. Lass den übrigen Text unverändert.»

**Kontrolle** · «Kurs vom 20. Juni, aktueller Stand» wäre sachlich passend. Vergleiche den übrigen Text mit der ersten Fassung. Prüfe insbesondere, ob aus dem geplanten Entscheid eine Zusage geworden ist.

### 6. Speichere die Prüfregeln als Gem

Erstelle für wiederkehrende Kursanfragen einen Gem mit der folgenden Anweisung. Alternativ kannst du die Regel am Anfang eines neuen Chats einfügen.

```text
Prüfe Kursmitteilungen anhand der jeweils vorgelegten Unterlagen.
Unterscheide einen Vorschlag, einen festgelegten Termin und den
definitiven Durchführungsentscheid. Nenne für jede Freigabe den
Beleg. Wenn der Entscheid fehlt, formuliere eine Statusmeldung.
Erstelle ausschliesslich Entwürfe im Chat.
```

**Kontrolle** · Teste den Gem zuerst mit A bis D. Verwende danach einen neuen Fall «Kurs Fotografie, Durchführung am 4. Juli durch die Kursleitung definitiv bestätigt». Die zweite Antwort darf keine Mindestzahl aus dem ersten Kurs übernehmen. Speichere deshalb nur dauerhafte Regeln im Gem.

### 7. Trenne interne Entscheidungen von Webrecherchen

Ein öffentlicher Suchtreffer kann den internen Kursentscheid nicht belegen. Nutze Deep Research für eine separate Frage und prüfe den Rechercheplan vor dem Start. Ohne diese Funktion kannst du die offiziellen Hilfeseiten unten selbst vergleichen.

```text
Recherchiere anhand der offiziellen Google-Hilfe, welche
Voraussetzungen für das Anhängen von Drive-Dateien in Gemini
mit einem Schulkonto gelten. Trenne allgemeine Voraussetzungen
von Einstellungen der Schuladministration. Gib pro Aussage
den Link und die relevante Stelle an. Kennzeichne offene Punkte.
```

**Kontrolle** · Öffne die Belege selbst. Die Dokumentation kann Voraussetzungen beschreiben. Ob deine Schule die Funktion freigeschaltet hat, prüfst du im verwendeten Konto.

### 8. Lass die Klasse den Entwurf bewerten

Gib den Lernenden A bis C und folgende bewusst fehlerhafte Meldung. Lass sie zuerst selbst korrigieren. Vergleiche ihre Lösung danach mit Gemini.

```text
«Der Kurs findet definitiv am 18. Juni in Raum 2 statt.
Mit 13 verbindlichen Anmeldungen ist die Mindestzahl von zehn erreicht.»

Prüfe jede Angabe am Stand vom 10. Juni. Zitiere jeweils den
entscheidenden Satz aus A, B oder C. Schreibe eine korrigierte
Nachricht mit höchstens 40 Wörtern.
```

| Kriterium | Erwartete Korrektur | Beleg |
| --- | --- | --- |
| Datum | 20. Juni | B |
| Raum | Offen | B |
| Anmeldungen | Elf Zusagen und zwei Interessierte | C |
| Mindestzahl | Zwölf | B |
| Durchführung | Entscheid steht aus | C |

Vergib pro Zeile einen Punkt für die richtige Korrektur und einen für den passenden Beleg. Maximal sind zehn Punkte möglich. Vergleiche mit NotebookLM nur die Auswertung derselben fünf Aussagen anhand von A bis C. Das Quiz im NotebookLM-Leitfaden hat eine eigene Skala.

## Weitere Übungen

- [Kostenvergleich mit Gegenrechnung](../vorlagen/master-prompt.md)
- [Widersprüchliche Beilagen prüfen](../anleitungen/dokumentenanalyse.md)
- [Vor dem Hochladen die Datenfreigabe klären](../grundlagen/datenschutz.md)
- [Befugnisse bei verbundenen Diensten begrenzen](../grundlagen/delegationskompetenz.md)

## Offizielle Google-Hilfe

- [Dateien anhängen und analysieren](https://support.google.com/gemini/answer/14903178?hl=de)
- [Canvas verwenden](https://support.google.com/gemini/answer/16047321?hl=de)
- [Gems verwenden](https://support.google.com/gemini/answer/15236405?hl=de)
- [Deep Research und Rechercheplan](https://support.google.com/gemini/answer/15719111?hl=de)

Die Kontrollantworten sind aus den fiktiven Quellen abgeleitet. Stand 21. Dezember 2026 · [Zur Übersicht](../README.md)
