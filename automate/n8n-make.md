# Dieselbe Entscheidungsregel in n8n und Make umsetzen

Eine Kursanfrage soll genau einem Bearbeitungsweg folgen. Die Regel ist eindeutig und braucht kein Sprachmodell. Verwende einen manuellen Test ohne produktive Verbindungen.

## Eingaben und Regeln

Nutze kurs als Text, zusagen als nicht negative ganze Zahl und entscheid als Text mit den Werten offen, ja oder nein. Prüfe zuerst die Gültigkeit. Unbekannte Werte gehen zur manuellen Prüfung.

| Priorität | Bedingung | Ausgabe |
| --- | --- | --- |
| 1 | Eingabe fehlt oder ist ungültig | Prüfen |
| 2 | Gültig und Entscheid nein | Abgelehnt |
| 3 | Gültig, mindestens zwölf Zusagen und Entscheid ja | Entwurf vorbereiten |
| 4 | Übrige gültige Fälle | Warten |

## Umsetzung in n8n

Starte mit Manual Trigger. Lege die Werte in Edit Fields mit passenden Datentypen an. Verwende nacheinander If-Knoten für die ersten drei Zeilen. Verbinde jeweils den zutreffenden Ausgang mit einem Edit-Fields-Knoten, der den Status setzt. Der andere Ausgang führt zur nächsten Prüfung. Der letzte verbleibende Ausgang setzt «Warten».

## Umsetzung in Make

Erzeuge die Testwerte mit Tools und «Set multiple variables». Prüfe mit «Run once» die Datentypen. Leite ungültige Werte zuerst über einen Router zur Prüfung. Nur gültige Eingaben gehen in einen zweiten Router. Verwende dort getrennte Filter für «nein» und «ja mit mindestens zwölf Zusagen». Richte «Warten» als Fallback ein. Setze den jeweiligen Status über «Set variable». Mehrere passende Filter können mehrere Wege auslösen.

## Eingabe für einen Testlauf

```text
{"kurs":"K20","zusagen":12,"entscheid":"offen"}
```

## Kontrolle und Grenzen

Erwartet wird genau einmal «Warten». Ändere offen in ja und prüfe «Entwurf vorbereiten». Teste anschliessend nein mit elf Zusagen und erwarte «Abgelehnt». Eine leere Kurskennung führt zu «Prüfen». Kontrolliere jeweils die Zahl der durchlaufenen Endpunkte. Eine Statusausgabe löst keinen Versand aus.

[n8n If-Knoten](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.if/) · [Make Router und Fallback](https://help.make.com/router)

[Übersicht](../README.md) · [Chatbot, Assistent, Agent und Workflow unterscheiden](../automate/arbeitsformen.md)

Stand 21. Dezember 2026
