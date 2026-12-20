# Stellungnahme zur Nachprüfung, 4. Etappe (Re-Baseline auf v5.5.1), vom 20. Dezember 2026

Initiative 28:28 · 20. Dezember 2026 · Modellstand v5.7.1

Gegenstand: Prüfbericht der internen Prüfung, Abschnitt 10, Prüflog 18 bis 22 (Umstellung der Nachprüfung auf v5.5.1, Befunde B30 und B31,
D3′ erster Teil). Bericht: `beitraege/kvribbeck-2028/pruefung4/PRUEFBERICHT-2026-12-20.md` (ohne E-Mail-Adresse und Kontonamen).
Die Angaben des Berichts wurden, soweit sie sich am Repository prüfen lassen, nachgeprüft (Abschnitt 1).

## 1 Nachprüfung der Angaben des Berichts

| Prüflog | Angabe | Ergebnis der Nachprüfung |
|---|---|---|
| 18 | v5.5.1 = Commit `51d82aa` (19.12.2026); v5.0.0 Standwechsel am 17.12.2026; „über 30 Commits“ | bestätigt. Zwischen `f8fc0f3` (v4.63) und v5.5.1 liegen 57 Commits |
| 19 | Prüfgüter D3–D9 alle geändert | bestätigt für `validierung_laender.json`, `sozial_laender.json`, `verrechnung_haushalte.json`, `laenderseiten.json`, `mikro_de.json`, `gini.json`, `KENNZAHLEN.md` (Blob-Summen je Datei verschieden) |
| 20 (a) | FR ohne forfait logement „nachgerechnet“: Anteile 35,6 → 33,3 / 17,8 → 6,7 / 17,8 → 0,0 | Zahlen bestätigt. **Ursache ist aber keine Nachrechnung der Variante**, sondern die Umstellung auf die belegten Einnahmen in v4.97 (Dividende Frankreich 2028 von 200 auf 105 € je Erwachsenem bei Kinderanteil 0,5). Ergänzend: In v5.5.1 sind die Anteile **mit und ohne forfait gleich** (vorher 62,2 / 33,3 / 33,3 gegen 35,6 / 17,8 / 17,8). Nachgeprüft: Der forfait verschiebt die Beträge um bis zu 919 € (allein), 1.839 € (alleinerziehend) und 2.275 € (Paar) im Jahr, kehrt aber an keinem Punkt der Lohnverteilung das Vorzeichen um. Kein Rechenfehler |
| 20 (b) | `sozial_laender.json`: Dividende 373 → 245 €, Verhältnis Kindergeld/Dividende 0,69 → 1,06 | bestätigt (v4.97) |
| 20 (e) | `verrechnung_haushalte.json` trägt v4.57, B27 dort behoben | **nicht zutreffend**: Der Inhalt hat sich danach in v4.72, v4.85 und v4.97 geändert; das Feld ist erneut veraltet (Abschnitt 2, B27) |
| 21 | weitere Instanzen von B27 | bestätigt und systemisch: 68 von 88 Ergebnisdateien mit Versionsfeld tragen ein Feld, das älter ist als die letzte inhaltliche Änderung |
| 22 (a) | Parameter der prime d'activité an Quelle | Bonusrate 59,85 %, Montant forfaitaire 638,28 €, forfait logement 76,59 € stimmen mit dem Parameterfile überein (`modell/heute_laender.toml`). **Abweichung, die der Bericht nicht nennt:** Das Modell setzt die Bonifikation mit höchstens 239,00 € an (previssima.fr, Sekundärquelle), der Bericht nennt 240,63 € (Barème April 2026, aide-sociale.fr, ebenfalls Sekundärquelle) |
| 22 (d) | Restabweichung −15 bis −22 € bei eigener Nachrechnung | erklärbar aus der Formel des Modells: Die Bonifikation steigt linear von 0,5 bis 1,15 SMIC auf ihren Höchstwert (`heute_laender.py`, Zeile 113; Annahme nach Sekundärquelle). Der Bericht interpoliert zwischen anderen Schwellen (726,29 und 1.698,78 €) und rechnet mit einem anderen SMIC-Stand |
| 22, offen | konstante Differenz 190 € bei Paar und Alleinerziehenden „nicht eindeutig hergeleitet“ | Es ist der forfait logement für Haushalte ab drei Personen, 189,57 € (Parameterfile; Paar mit zwei Kindern = vier, alleinerziehend mit zwei Kindern = drei Personen). Für zwei Personen setzt das Modell 153,19 € an. Quelle moneyvox.fr (Sekundärquelle), an DREES Fiche 30 zu prüfen |

## 2 Befunde

| Nr. | Befund | Bewertung | Umsetzung (v5.7.1) |
|---|---|---|---|
| B27 (Fortsetzung) | Versionsfelder veraltet | zutreffend, systemisch (68 Dateien) | Das Feld „version“ wird nicht mehr als Nachweis des Inhalts geführt. Neu ist die Stufe `modell/versionsstand.py` in der Prüfkette. Sie ermittelt je Ergebnisdatei aus `git log` die letzte Version, in der sich der Inhalt ohne das Feld „version“ geändert hat, und schreibt `daten/aggregate/versionsstand.csv` (Datei, Versionsfeld, letzte inhaltliche Änderung, Commit, Feld veraltet). Damit folgen wir der Empfehlung „Nachweise per Git-Diff, nicht von Hand“. Die 68 Felder werden nicht von Hand nachgezogen; veraltete Felder bleiben ein Hinweis in der Kette |
| B30 | Einfrierregel durch den Standwechsel gegenstandslos | zutreffend | Wir nehmen die Umstellung auf v5.5.1 an (R1) und die Rollforward-Klausel für künftige Prüfprogramme („geprüft wird der Stand bei Abschluss“). Seit v5.5.1 geändert (v5.6.0, v5.7.0, v5.7.1): Webseite, neues Skript `rechner_d.py` (Werte für den Einkommensrechner der Seite, mit Gegenprobe), Erweiterung der Rückgabe von `co2_boden_haushalte` ohne Wertänderung, die Stufe `versionsstand.py` und `CITATION.cff`. `stand_d.json`, `zwei_schichten.json` und `haushaltsplan_d.json` sind seit v5.5.0 inhaltlich unverändert (laut `versionsstand.csv`). Angekündigt ist v5.8.0 mit einer Länderrechnung für Stand D (Frankreich, Italien, Spanien, Polen, Mittel der 30); diese gehört nicht zum Umfang v5.5.1 |
| B31 | Zitierkette hinkt dem Modellstand hinterher | zutreffend | `CITATION.cff` nennt jetzt den Modellstand des Repositorys (v5.7.1, Stand D) und weist darauf hin, dass Forschungsseite und Archiv (DOI 10.5281/zenodo.23855733, letzte archivierte Fassung v4.58) noch Stand C beschreiben. Release und DOI-Schnappschuss erst nach Abschluss der Nachprüfung (R6). Einschränkung: Aus der Arbeitsumgebung der Rechnung lassen sich keine Tags übertragen (HTTP 403); auf GitHub fehlen derzeit die Tags v5.0.0 bis v5.7.1. Tags und Releases setzt die Initiative |

Bewegte Zahl: keine. Neu sind `daten/aggregate/versionsstand.csv` und eine Stufe der Prüfkette.

## 3 D3′ und die übrigen Punkte

- **D3′:** Wir stellen das Parameterfile der prime d'activité nach Abschluss von D3′ auf Primärquellen um (CAF-Barème für Bonifikation und forfait
  logement, DREES Fiche 30). Eine Änderung vor Abschluss würde den Prüfgegenstand verschieben. Wirkung der Bonifikation 239,00 gegen 240,63 €:
  höchstens 1,63 € im Monat für Haushalte ab 1,15 SMIC (geschätzt, nicht gerechnet).
- **Stand C und Stand D:** `validierung_laender`, `sozial_laender`, `verrechnung_haushalte`, `laenderseiten` und `gini` rechnen weiter auf
  Stand C (v4.97). Für Stand D gibt es bisher nur die deutsche Rechnung. Die Länderrechnung für Stand D (v5.8.0) wird die Länderzahlen ersetzen;
  D4′, D6′ und D7′ sollten sich auf sie beziehen, sobald sie vorliegt.
- **Weiter offen:** D1″/D2″ (Stand D), D4′ bis D7′, D9′ (Working Paper und Konzept sind noch Stand C, R34); die inhaltlichen Bedingungen
  B22, B23, M3 und M4.

## 4 Bezeichnung

Wie in der Stellungnahme vom 2. November 2026: Alle Prüfungen sind interne Prüfungen, von der Initiative veranlasst und mit einem anderen
KI-Modell durchgeführt als dem, mit dem die Rechnung entwickelt wird.
