# Abnahmeübersicht v2.1 – 23. Dezember 2026

**CONDITIONAL GO für kontrollierte Pilotierung**

| Prüfung | Ergebnis |
|---|---|
| Bisherige Regressionen | 36/36 |
| Neue Regressionen | 8/8 |
| Eindeutige lokale Testfälle | 44/44 |
| Technische Testmethoden | 17/17 |
| Statische Prüfungen | 11/11 |
| Tatsächliche Modellantworten mit fünf Ausgabeabschnitten | 35/35 |
| Native Cowork-Laufzeit / Word Desktop | Nicht getestet |

Die 32 fachlichen und 16 technischen Fall-IDs ergeben nach Abzug von vier Überschneidungen 44 Fälle. Die Modelltests wurden in drei getrennten Läufen mit logisch separierten Fällen durchgeführt, nicht in 44 einzelnen Sessions. RT-04 und RT-07 wurden zusätzlich in beiden Reihenfolgen getestet; keine Übertragung von Preisangaben festgestellt. RT-36 wurde mit vollständiger Eingabe geprüft. Technische Tests wurden mit synthetischen OOXML-Fixtures direkt aus dem entpackten Paket ausgeführt. Die statischen Tests zählen nicht zusätzlich zu den 44 Fällen.

Der Validator prüft Textrevisionen im Dokumentkörper bzw. in Tabellen und zugehörige Kommentare. Nicht unterstützte Revisionen (z.B. Format- oder Strukturänderungen sowie modern-comment-spezifische Strukturen) führen zur Sperre. Er erzeugt selbst keine Revisionen und ersetzt weder die fachliche Prüfung noch eine interaktive Word-Abnahme. Keine allgemeine DSG-Konformitätszertifizierung.

**Offene Auflagen:** Import und tatsächliche Ausführung in Cowork; interaktive Word-Desktop-Abnahme einschliesslich Annahme/Ablehnung von Revisionen. Keine uneingeschränkte Produktionsfreigabe.

Paket SHA-256: `9b545a2adc815af61c9010fc64c603920c8b44819c118fabb977d363070d9c82`.

[Regressionen](../../skills/redteam-dokumentenpruefer/references/regression-tests.md) · [Technische Prüfanleitung](../../skills/redteam-dokumentenpruefer/references/redline-validation.md) · [Testprompt](TESTPROMPT_COWORK_v2.1.md).
