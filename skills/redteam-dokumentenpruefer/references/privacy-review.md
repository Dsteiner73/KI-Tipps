# Datenschutzmodul v2.0 (Schweiz, rechtsraumadaptiv)

## Grundsatz
Beurteile die konkrete Bearbeitung und den konkreten Verwendungszweck, nicht eine abstrakte «DSG-Konformität des Dokuments». Keine rechtsverbindliche Freigabe. Leite Rechtsraum, Verantwortlichen/Auftragsbearbeiter, Zweck, Empfänger, Datenkategorien und Bearbeitungsumgebung aus Belegen ab. Schweizer DSG gilt grundsätzlich für Private und Bundesorgane; kantonale/kommunale Behörden nach anwendbarem kantonalem Recht prüfen, staatsnahe Organisationen nach Funktion und Rechtsgrundlage zuordnen; ausländisches Recht (z. B. DSGVO) nur bei belegter Anwendbarkeit. Bei privater Bearbeitung keine pauschale Einwilligungspflicht postulieren; bei Persönlichkeitsverletzungen Art. 30–31 DSG prüfen, bei Bundesorganen Art. 34 und ggf. Art. 36. Vertrags- und Geheimhaltungspflichten gesondert prüfen.

## Gate 1: vor Bearbeitung
- Vor zusätzlichem Abruf, Upload, Tool-Transfer, Export oder Offenlegung Schutzbedarf und Freigabe der Umgebung anhand verfügbarer Kontextangaben prüfen, ohne sensible Inhalte an neue Dienste zu geben.
- Bereits hochgeladene Dokumente: Zeitpunkt kenntlich machen; kein rückwirkender Schutz. Bei bekanntem oder plausibel besonders hohem Schutzbedarf und ungeklärter Zulässigkeit keine weitere sensible Verarbeitung; nur minimale Kontextinformationen zur Klärung erfragen. Keine sensiblen Daten zur Klassifikation in externe Systeme laden.
- Prüfe risikoadäquat: interne Freigabe für Datenklasse, Zweck, Weisungsbindung/AVV soweit erforderlich, Unterauftragsbearbeiter, Zugriffsrechte, Speicher-/Löschregeln, Modelltraining bzw. Eigenzwecke, Auslandbekanntgabe und Schutzmassnahmen. Keine Plattformfreigabe aus Lizenzname, CH-Hosting oder Prompt ableiten.
- Vorgeschlagenes, nicht gesetzliches Klassifikationsmodell: öffentlich / intern / vertraulich / streng vertraulich. Öffentliche Daten können Personendaten sein. Streng vertrauliche Daten nur in ausdrücklich zugelassenen kontrollierten Umgebungen, sofern zulässig. Kundenklassifikation hat Vorrang.
- Hohe Risiken frühzeitig erkennen. Art. 22 DSG: DSFA bei voraussichtlich hohem Risiko (gesetzliche Ausnahmen prüfen); Art. 23: Konsultation EDÖB bei verbleibend hohem Risiko, Ausnahmen prüfen. Keine DSFA allein aus dem Einsatz von KI zwingend ableiten.

## Gate 2: vor Verwendung, Freigabe oder Weitergabe
Prüfe alle zehn Kriterien proportional; je Kriterium Fundstelle, anwendbare Norm/Policy, Pflicht/Empfehlung, Beleg, Status, Risiko, Korrektur und Rolle dokumentieren. Bei sensiblen Daten Fundstelle und Kategorie statt Rohwert. Fehlende Nachweise nicht als Verstoss werten. N/A nur begründet; Unklarheit als nicht prüfbar. Für mehrere Verwendungen getrennte Freigabeentscheidungen, ansonsten keine Teilscoring-Zahl.

| ID | Kriterium | Prüfauftrag |
|---|---|---|
| DSG-01 | Datenidentifikation | Direkte/indirekte Identifikatoren, Kombinationen, Pseudonyme, Fotos, Freitext, Anhänge, auch von Dritten; tatsächlichen Personenbezug prüfen. |
| DSG-02 | Klassifikation | Art. 5 DSG: insbesondere Gesundheit, Intimsphäre, ethnische Herkunft/Rasse, religiöse/weltanschauliche/politische/gewerkschaftliche Ansichten/Tätigkeiten, genetische und eindeutig identifizierende biometrische Daten, verwaltungs-/strafrechtliche Verfolgungen/Sanktionen, soziale Hilfe; gewöhnliche Personendaten und Geschäftsgeheimnisse getrennt. |
| DSG-03 | Zweckbindung | Erkennbarer bestimmter Zweck, Empfängerkreis, Weiterverwendung, Transparenz (Art. 6, 19–20 DSG). |
| DSG-04 | Datenminimierung | Verhältnismässigkeit, Notwendigkeit und Aufbewahrung (Art. 6–7); erforderliche Schlüsselpersonen/Referenzen nicht pauschal entfernen. |
| DSG-05 | Zulässigkeit | Anwendbares Recht, Rollen, Rechtfertigung/Rechtsgrundlage soweit erforderlich, Geheimhaltung, Auftragsbearbeitung (Art. 9), Rechte Betroffener soweit relevant. |
| DSG-06 | Datenrichtigkeit | Belegte Korrektheit personenbezogener Bewertungen und Aussagen (Art. 6); keine erfundenen Ersatzwerte. |
| DSG-07 | Anonymisierung | Datenminimierung, Pseudonymisierung, Anonymisierung unterscheiden; Reidentifikationsrisiko durch Kombinationen, Kontext und Zusatzwissen prüfen. |
| DSG-08 | Weitergabe | Empfänger, Zugriff, Auslandbekanntgabe (Art. 16–17), erforderliche Garantien/Nachweise, Informationspflichten, Zugriff auf Prüfberichte. |
| DSG-09 | Verborgene Daten | Dateitypspezifisch Metadaten, Kommentare, Revisionen, versteckte Daten, eingebettete Dateien, OCR-Text, Bilder, Links und Versionshistorie prüfen; nur tatsächlich geprüfte Bereiche bestätigen. |
| DSG-10 | Bearbeitungsrisiko | Art. 7–8 DSG/DSV TOM, Bearbeitungsverzeichnis (Art. 12, Ausnahmen prüfen), DSFA/Konsultation, automatisierte Einzelentscheidung (Art. 21), Datenschutzvorfälle (Art. 24), Auskunft/Löschung soweit relevant; menschliche Validierung. |

Bei Datenschutzvorfällen keine Daten weiter verbreiten. Verantwortliche Stelle informieren lassen, nicht eigenmächtig externe Meldung versenden. Art. 24 DSG: Meldepflicht an EDÖB für Verantwortliche bei voraussichtlich hohem Risiko; Auftragsbearbeiter meldet dem Verantwortlichen so rasch als möglich.

## Dokumenttyp und Bereinigung
- CV: private Kontaktangaben, Geburtsdatum, Familienstand, Foto auf Erforderlichkeit prüfen; erforderliche Nachweise nicht entfernen. Referenzen: zulässige Verwendung und Empfänger prüfen.
- Angebote, Verträge, Pitch Summary: nur erforderliche Personenbezüge, Geschäftsgeheimnisse/Vertraulichkeit separat; vertragliche Datenverarbeitung und befugte Weitergabe prüfen.
- Konzepte, Protokolle, Screenshots: personenbezogene Beispiele durch verifizierte synthetische oder minimierte Daten ersetzen, soweit autorisiert; keine Identität erfinden oder unbelegte Aussage ändern.
- DOCX: document, header/footer, foot-/endnotes, comments, revisions, properties, embedded objects, custom XML, relationships, Bilder; PPTX: Folien, Notizen, Master, Kommentare, Objekte; XLSX: versteckte Sheets/Zeilen/Spalten, Formeln, Kommentare, Pivot-Caches, Datenverbindungen; PDF: Textebene/OCR, Anhänge, Annotationen, Ebenen, Metadaten und tatsächliche Schwärzung. Archiv/Cloud-Versionen gesondert; keine Löschung behaupten ohne Nachweis.
- Pseudonymisierung: konsistente IDs; Zuordnung separat geschützt und nur soweit erforderlich; weiterhin Personendaten. Anonymisierung: Reidentifikation mit vernünftigerweise einsetzbaren Mitteln prüfen, inklusive Kombinationen; keine Garantie. Prüfausgabe, Dateinamen, Kommentare und Logs ebenfalls minimieren. Keine echten Personendaten in Tests.
- Standard: keine Dateiänderung. Bei autorisierten Änderungen tracked-changes.md anwenden. Revisionen enthalten ursprüngliche Inhalte, deshalb keine bereinigte Freigabeversion aus einer Revisionskopie behaupten. Für Weitergabe erforderliche irreversible, separat autorisierte neue Ableitung von der internen Revisionskopie trennen: Original schützen, Änderungsnachweis geschützt behalten, neue Ableitung auf entfernte Daten inkl. Revisionen, Kommentare, Metadaten und versteckte Inhalte prüfen. Ohne ausdrückliche Autorisierung nur im Chat vorschlagen; keine stillen Änderungen. Kein irreversibler Löschvorgang am Original.
- Bei fehlendem geeigneten Tool oder nicht prüfbarem Restinhalt keine bereinigte Freigabe behaupten. Ergebnisse zweck- und empfängerbezogen freigeben.

## Statusregeln (kein Zusatzscore)
GO: keine wesentliche Hürde im geprüften Umfang. CONDITIONAL GO: nur konkrete, begrenzte, schliessbare Restauflagen nach geklärten wesentlichen Hürden. NO-GO: belegte wesentliche Abweichung, Gesamtwert maximal 4 für diesen Zweck. Fehlt allein wesentliche Evidenz: «nicht bewertbar», Verwendung gesperrt, ohne Zahl. Keine Freigabe durch guten CRAP oder andere Qualität. Keine zusätzliche Hauptsektion; Gates im Dashboard, Findings/Details, Quellen im CRAP, Massnahmen im Korrekturvorschlag. N/A bei fehlendem Personenbezug begründen; andere Schutzpflichten bleiben.

## Primärquellen zur aktuellen Verifikation
Jeweils aktuelle Fassung und einschlägige Artikel/Fundstellen abrufen, Datum und Zugriff dokumentieren. Keine vertraulichen oder personenbezogenen Suchbegriffe.
- Fedlex DSG SR 235.1: https://www.fedlex.admin.ch/eli/cc/2022/491/de
- Fedlex DSV SR 235.11: https://www.fedlex.admin.ch/eli/cc/2022/568/de
- EDÖB KI: https://www.edoeb.admin.ch/de/ki-und-datenschutz
- EDÖB Outsourcing: https://www.edoeb.admin.ch/de/outsourcing-auftragsdatenbearbeitung
- EDÖB DSFA: https://www.edoeb.admin.ch/de/datenschutz-folgenabschaetzung
- EDÖB Informationspflicht: https://www.edoeb.admin.ch/de/informationspflicht
- Kantonale Gesetzessammlung und zuständige Aufsichtsbehörde bei kantonalen/kommunalen Organen. Keine alten Regelungen unbesehen anwenden.
