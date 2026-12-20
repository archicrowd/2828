# Kennzahlen – welche Zahl gilt, und was sie bedeutet

## Stand D (geltend seit v5.0.0; fortgeschrieben v5.5.0, 19.12.2026)

Quelle jeder Zahl: `daten/aggregate/stand_d.json` (geprüft mit `modell/pruefe_stand_d.py`), Schichten aus `zwei_schichten.json`. 2028, Kaufkraft 2026, Deutschland; % BIP im Mischland der zehn Staaten.
Zeitplan (E36): Diskussion bis 2032, Vorbereitung bis 2035, Start 2035. Die Rechnung nutzt das Basisjahr 2028 als Maßstab (Umstellung offen, R39).

| Größe | Wert | Bedeutung |
|---|---|---|
| Dividendenpaket je Erwachsenem | **677 €** (bar 229 €, Netz X 448 €) | Gesamtwert (E22); Netz X ist ein Versicherungswert je Einwohner, keine Auszahlung |
| Dividendenpaket je Kind | **631 €** (bar 183 €) | Kinderanteil 0,8 |
| Fester Anteil am Grundbedarf | **23,4 %**, ein Drittel um 2060; 2060 37,4 % (411 € bar) | sinkt nie; Fortschrittsregel; v5.5: −0,3 Punkte durch die Regeln E31/E32a (0,052 % BIP) |
| Regeln am Grundauskommen (E31, E32a, E37) | einheitlich: Grundbedarf × Skala (1.035 / 1.553 €), CO₂-Mehrkosten im Grundbedarf (2,7 Mrd. €), Arbeitseinkommen zur Hälfte angerechnet, auch im Alter | keine Regeln nach Alter oder Status |
| Steuern des Grundsystems | 33,75 % BIP | Arbeit ⅓, Nicht-Arbeit 40 %, Boden 2 %, Vermögensteuer 1,5 % ab 1 Mio. €, Label 7/13/19/27, CO₂ 150 €/t |
| Altlastendienst | **3,38 % BIP** = ein Zehntel der Steuern | Staatsschuld (81,3 % BIP), Beitragsansprüche B2, Übergang, Besitzstand am Boden E32b (0,012 % BIP) |
| Anteilsrente q | **93 %** des Beitragsanspruchs (mit Zinsregel 100 %, bei 3 % Zins 75 %); Altschuld am Start +5 / +10 Punkte: 91,4 / 89,8 % | abgerundet (Korrektur 101); je 1 Mrd. € nationaler Regel im Deckel −0,22 Punkte |
| Fondsschuld | Spitze 150 % BIP (2058), unter 60 % im Jahr 2098, getilgt 2117 | Fondszins 2,45 % |
| Gesamtlast | **41,2 % BIP** (Grundsystem 33,75, Altlastendienst 3,38, Vorsorge 4,1) | |
| Haushalte mit mehr als heute (gesamt) | 60,5 % (Erwerbsalter 79,4 %, Rentner 15,4 %); Mittel 165 € (Erwerbsalter +398 €, Rentner -390 €) | mit CO₂, Boden (Stundung ab 65, keine Umlage), B2; Satz auf Kapitaleinkommen und Vermögensteuer der Haushalte nicht enthalten |
| Schicht 1: Grundsystem allein (R43) | 84,0 % mit mehr, Mittel +357 € (Rentner 94,8 %, +260 €) | alte Renten unverändert gedacht; gleich gerechnet in allen Ländern |
| Schicht 2: nationale Altlast (Beispiel DE) | Rentner im Mittel -650 €, alle Haushalte -192 € | Rückgabe nach B2 (q), Besitzstand am Boden; Steuerung über den Baukasten (R44) |
| Mittel je Einkommenszehntel (gesamt) | 39 / 215 / 172 / 199 / 241 / 274 / 299 / 270 / 194 / -191 € | Zehntel 1 bis 10 |
| Altvermögen, Zielbudget | Potenzial ≈ 321 Mrd. €, Zielbudget 150 Mrd. € (sanfte Landung), Ausbaustufe 410 Mrd. € | Aufgabenheft, Prüfrechnung, nicht beschlossen |

### Stand D je Land (Prüfrechnung v5.8.0, nicht geltend)

Quelle: `daten/aggregate/stand_d_laender.json`. 2028, Kaufkraft 2026, Euro (Polen umgerechnet). Grundsystem: deutscher Pfad × Tragfähigkeit Land/DE aus dem Möglichkeitsraum (Annahme). Altlastendienst mit den eigenen Rentenansprüchen und der eigenen Staatsschuld des Landes. Die Zeile Deutschland ist die Gegenprobe mit der deutschen statt der Z-Reihe der zehn; geltend bleibt die Tabelle oben (q 93 %, mit eigener Z-Reihe 99,8 %).

| Land | Anteil am Grundbedarf | Dividende bar Erw. / Kind | Paket je Erw. | Altlastendienst |
|---|---|---|---|---|
| Deutschland | 23,4 % | 229 € / 183 € | 677 € | 3,38 % BIP, q 99,8 % |
| Frankreich | 10,6 % | 98 € / 78 € | 534 € | 3,32 % BIP, q 67,4 % |
| Italien | 18,9 % | 155 € / 124 € | 455 € | 3,29 % BIP, q 57,6 % |
| Spanien | 17,0 % | 129 € / 103 € | 415 € | 3,35 % BIP, q 84,7 % |
| Polen | 18,1 % | 114 € / 91 € | 281 € | 3,29 % BIP, q 100,0 % |
| 30 Staaten des Möglichkeitsraums | 17,3 % | 147 € / 117 € | 508 € | q 87,3 % (BIP-gewichtet), alle 30 erreichen 60 % bis 2098 |

Die folgenden Abschnitte beschreiben **Stand C** (Vorläufer, bis v4.109) und bleiben als Referenz.

# Kennzahlen Stand C (Vorläufer)

Angelegt mit v4.21 (21. Oktober 2026), fortgeschrieben bis v4.97 (16. November 2026); tragende Werte seit v4.53 maschinell geprüft (`modell/pruefe_kennzahlen.py`). Anlass: Prüfbericht vom 20.10.2026, Befunde B11, B12, B15 und B16. Dieselbe Größe erscheint in mehreren Dateien
mit verschiedenen Werten, weil die Abgrenzungen verschieden sind. Hier steht je Größe, **welcher Wert gilt** und wie die anderen zu lesen sind.
Wer eine Zahl zitiert, nennt die Zeile dieser Tabelle.

**Umstellung v4.97 (Beschluss der Initiative vom 16.11.2026).** Die geltende Rechnung beruht seit v4.97 auf belegten Einnahmen (Prüfbefund B-1,
Korrekturen 89, 91, 92) und den Regeln vom 16.11.2026:
- Satz genau ein Drittel.
- Labelstufen 7/13/19/27 % und Sonderstufe ein Drittel, mit Stufenwanderung.
- Grundbedarf im Tarif 12.072 € (ohne Gesundheitspflege und Bildung).
- Erbschaftsfreibetrag 2 × Grundbedarf, Stundungskredit 1 % für das selbst bewohnte Elternhaus.

Die maschinell geprüften Werte (`pruefe_kennzahlen.py`) und die Abschnitte Transformationsdividende, Gesamtlast und Deckungspositionen sind
nachgezogen. In den übrigen Abschnitten können erläuternde Zahlen aus v4.96 stehen; maßgeblich sind dann die genannten Dateien.

## Transformationsdividende

| Wert | Datei | Bedeutung | Status |
|---|---|---|---|
| **245 € (2028) → 175 (2035) → 112 (2050) → 104 € (2060)** je Erwachsenem, ohne Kinderanteil 0,8 | `netz33.json`, `beschluss.reihe` | Dividende nach dem Netz-Beschluss (v3.51) mit erwarteter Dynamik (mittlerer Fall, seit v4.85; statisch `reihe_statisch`: 237 → 165 → 100 → 90 €; bis v4.96: 384 → 309 → 249 → 256 €), Kaufkraft 2026, DE; Kinder rechnerisch zur Hälfte | **geltender Pfad** (v4.97, Regeln vom 16.11.2026; vorher: 384) |
| **232 € je Erwachsenem, 186 € je Kind (2028)** (v4.97; v4.85–v4.96: 364 / 291 €; bis v4.84: 354 / 283 €) | `netz33.json` × Topf `regel_boden.json: topf` = 0,948 | derselbe Pfad mit Kinderanteil 0,8 (R1): gleicher Topf, anders verteilt | **geltend auf Seite und im Konzept** |
| 296 € (2028) → 217 (2035) → 161 € (2050) | `projektion33.json` | Vorstufe vor dem Netz-Beschluss (v3.47/v3.48), ohne Gesundheitskatalog −5 % und ohne Mindestrente | **archiviert**, nur Zwischenschritt der Rechenkette |
| Mindestniveau 217–239 € | `projektion33.json`, `systemvarianten.json` | Prüfgröße aus Stand B („Mindestdividende“). In Stand C ist die Dividende ein Rest, ihr Sinken ist gewollt; die Sicherung leistet das Grundauskommen | **keine Zusage**, Information |

Empfindlichkeit (v4.97): Der geltende Pfad liegt 2060 mit 104 € (mit Dynamik; statisch 90 €) über dem Ziel der Initiative von rund 100 €
(Entscheidungsvorlage E5). Je Zehntelpunkt BIP mehr oder weniger Netz oder Einnahmen ändert sich die Dividende 2060 um rund 7 € je Erwachsenem.

## Altlasten

| Wert | Datei | Bedeutung | Status |
|---|---|---|---|
| **Fondsbeitrag 5,32 % BIP, Zuschlag 17,3 % auf alle Steuern, Spitze 151,3 % (2055), getilgt 2098 (v4.85 mit erwarteter Dynamik; ohne Dynamik 5,15 / 15,4 / 147,5 %, v4.72, Rentnerregel BS35 mit Kürzungssatz je Staat; v4.26–v4.71 Regel E: 5,17 / 15,5 / 148,1; vorher 5,14 / 15,4 / 147,3); Zins 2,45 % (Mittel Euroraum 2006–2025)** | `fonds_geltend.json` | gemeinsamer Fonds der 30 Staaten (Beschluss 21.10.2026): Beschluss der zehn × Verhältnis 30/10 aus dem Möglichkeitsraum (Annahme). Bis v4.19: zehn Staaten, 2,5 %, 5,28 / 15,8 / 149,6 % (`altlasten.json`, `beschluss`; bei 2,45 % und Regel E: 5,26 / 15,7 / 150,2 %), Rentenregel E (v4.26; vorher Kürzung 7,5 %), anteilige Verrechnung, Grundauskommen im Bestand, gekoppelter Rentenbeginn | **geltend auf allen Seiten und im Konzept** (Beschluss 20.10.2026 zu B11, v4.17); Länderrechnungen FR, IT, ES, PL mit demselben Zuschlag 15,8 % (v4.97, Regeln vom 16.11.2026; vorher: 5,04; 15,1; 144,4) |
| DE 4,76 % / 14,2 % / 138 % (2055); FR 6,65 / 20,3 / 196 (2054); IT 6,88 / 20,7 / 206; ES 5,52 / 16,5 / 161; PL 4,20 / 12,7 / 122 | `laenderseiten.json`, `staaten.*.fonds_eigen` | **eigener Fonds je Staat** zum gemeinsamen Zins 2,5 % (Altlasten Sache der Staaten) | **Vergleich** („allein trüge …“), `staaten.*.fonds_eigen`; bis v4.16 auf den Länderseiten FR, IT, ES, PL geltend |
| Z 2028 = 9,93 % BIP | `altlasten.json`, `beschluss.verhandlungsmasse_z_2028_pct_bip` | Altrentenansprüche über der Dividende im Klubschnitt, nach Regel BS35 mit Kürzungssatz je Staat (v4.72; v4.37–v4.71 Regel E: 9,42; Kennzahl bis v4.45 nicht nachgezogen, Korrektur 74; v4.26: 9,45 bei 6,95 % für alle; vorher 9,38 bei 7,5 %) | geltend (v4.97, Regeln vom 16.11.2026; vorher: 9,35) |
| Z 2028 = 10,23 % BIP | `systemvarianten.json` | dieselbe Größe im Variantenvergleich v3.43, **ohne** Rentenkürzung | Variantenvergleich |
| Z 2028 = 8,6 % BIP | `laenderseiten.json`, `DE.fonds.z_2028` | Deutschland allein, eigenes BIP | Länderwert |

## Gesamtlast

| Wert (2028, % BIP) | Datei | Bedeutung | Status |
|---|---|---|---|
| heute 40,76 | `gesamtrechnung.json` | Steuern und Sozialbeiträge 2024 (Eurostat, ohne D995) | Vergleichswert |
| **36,54** | `gesamtlast33.json`, A | Steuern 31,22 (mit Progression aus der Dynamik) + Fondsbeitrag 5,32 (v4.97; v4.85–v4.96: 33,60 + 5,04; v4.72–v4.84: 38,68; v4.26–v4.71: 38,70; vorher 38,67) | **geltend** (v4.97, Regeln vom 16.11.2026; vorher: 38,64) |
| **40,64** | `gesamtlast33.json`, B | A + Pflichtvorsorge 4,10 (eigenes Konto, vererbbar; v4.85; v4.72–v4.84: 42,78; bis v4.71: 42,80) | **geltend**, alle Pflichtzahlungen (v4.97, Regeln vom 16.11.2026; vorher: 42,74) |
| 43,78 / 47,88 | `gesamtlast33.json`, `c_ohne_fonds_2028` | Steuern 31,15 + Altlasten im selben Jahr 12,63 (ohne Streckung), mit Pflichtvorsorge 4,10 (v4.97; bis v4.96: 45,58 / 49,68 aus 33,53 + 12,05; v4.46, Korrektur 73; vorher 45,46/49,56 hier und 45,47/49,57 in den Dateien) | Vergleich „ohne Fonds“ (v4.97, Regeln vom 16.11.2026; vorher: 45,58) |
| 45,47 / 49,57 | `systemvarianten.json`, `gesamtlast_ohne_route` / `_mit_route` | dieselbe Größe mit dem Steuerbedarf 33,42 statt der Deckung 33,53 (Variantenvergleich) | Variantenvergleich |

Die Streckung über den Fonds senkt die laufende Last; ihr Preis ist die Fondsschuld bis 151,3 % BIP (2055; bis v4.96: 148,1 %).

**Zitierregel (v4.82, Prüfung vom 14.11.2026, Befund B-4; Werte v4.97 mit Dynamik):** 36,54 % gegen heute 40,76 % ist ein Kassenvergleich. 2028
fallen Altlasten von 12,41 % des BIP an (feste Beträge, mit der größeren Wirtschaft kleiner im Anteil; statisch 12,63 %); der Fonds erhebt 5,32 %
und nimmt rund 7,09 % des BIP neu auf. Wer 36,54 % nennt, nennt diese Neuaufnahme mit; ohne Streckung lautet der Vergleichswert
43,64 % (statisch 43,78 %; `gesamtlast33.json → c_ohne_fonds_2028_dynamisch`). Gilt für Konzept, Working Paper und Prüfunterlagen; die Webseite nennt keine Gesamtlast in % des BIP
(Entscheidung der Initiative vom 14.11.2026: Erstinformation ohne diese Einzelheiten).

## Haushalte

| Größe | Basis |
|---|---|
| „Durchschnittslohn“ in Aussagen über Vielfache (z. B. „3-facher Durchschnittslohn“) | OECD Taxing Wages 2025, DE 63.288 € (Vollzeit, Alleinstehende). Wer das Durchschnittsentgelt der Rentenversicherung (~50.000 €) nimmt, kommt auf andere Prozentzahlen (Prüfbericht B14) |
| Grenzbelastung je Euro Bruttolohn, alleinstehend (v4.47): heute / neu 2028 / neu nach Tilgung | 42.000 €: 43,8 / 42,2 / 35,3 %; 60.000 €: 48,8 (bereinigt um den Rentenanspruch 44,1–39,5) / 41,8 / 35,0 %; 100.000 €: 53,1 / 40,6 / 34,3 %; 150.000 €: 44,3 / 41,8 / 35,0 %; 500.000 €: 47,5 / 41,8 / 35,0 % (v4.97, Grundbedarf im Tarif 12.072 €, Zuschlag 16,8 %; v4.85–v4.96: 40,1 / 39,8 / 39,0 / 39,9 / 39,9, nach Tilgung 34,2 / 34,1 / 33,6 / 34,1 / 34,1; bis v4.84 neu 2028: 40,3 / 40,0 / 39,1 / 40,0 / 40,0). Mit Pflichtvorsorge (Ersparnis, kein Abgabe) neu jeweils rund 9–10 Punkte mehr | `grenzbelastung33.json` | Prüfrechnung; Äquivalenz des Rentenbeitrags als Band (Annahme) (v4.97, Regeln vom 16.11.2026; vorher: 39,8; 34,1) |
| Vorsorge in Vergleichen | geltend: Pflichtvorsorge 10 % ab dem ersten Euro. Variante „Vorsorge wie heute“ (18,6 % bis zur Beitragsbemessungsgrenze) nur in `haushalte33.json` zum Vergleich |
| Grundauskommen | Grundbedarf × 1 / 0,5 je weitere/n Erwachsene/n / 0,55 je Kind; DE 1.029 € (allein), 2.675 € (Paar + 2) im Monat, 2028, Kaufkraft 2026 |
| Bestandsrenten | Regel BS35 (Beschluss 5.11.2026, ersetzt Regel E vom 22.10.2026): Zusagen (GRV, Beamtenversorgung) frei bis zum Freibetrag F = max(1 G; min(Versicherungsjahre, 35)/35 × 2 G), G = 1.029 € je Person; darüber 27,5 % bis F + 1 G, 55,1 % darüber; eigene Vorsorge ungekürzt; Grundauskommen im Bestand = heutige Grundsicherung (1.083 € allein, 1.632 € Paar); KV- und PV-Beiträge entfallen |

## Preise und Ausweichreaktionen (v4.18)

| Größe | Wert | Datei | Status |
|---|---|---|---|
| Preisniveauschub 2028 durch die Mehrwertsteuer | +1,2 bis +2,1 % (mechanisch +2,47 %) | `preisniveau33.json` | Prüfrechnung, Annahmen zu Überwälzung und Anteil |
| netto mit halber Weitergabe der Arbeitskostensenkung | +0,3 bis +1,3 % | `preisniveau33.json` | Prüfrechnung |
| Ausweichen ungünstig (Erbschaft 50 %, Vermögen 75 %) | −1,06 % BIP; Dividende −55 € (2028), −75 € (2060) | `ausweichen33.json` | Empfindlichkeit |
| Rückfluss an den Fonds bei 50 % tatsächlicher Weitergabe | 2,4 bis 2,8 % BIP | `weitergabe_rueckfall.json` | Prüfrechnung |

## Fondszins und Abgrenzung des Fonds (v4.19)

| Größe | Wert | Datei | Status |
|---|---|---|---|
| Zuschlag bei Fondszins 2,45 / 3,0 / 3,5 / 4,0 % (Fonds der 30, v4.20) | 15,5 / 17,1 / 18,7 / 20,4 % (Beitrag 5,17 / 5,73 / 6,27 / 6,82 % BIP; v4.26) | `fondszins.json` | Empfindlichkeit; Marktzins Oktober 2026: Bund 3,46 %, EU 3,95 % (Sekundärquellen) |
| Vorteil alleinstehend, 42.000 € brutto, DE 2028 | 449 / 425 / 402 / 379 € im Monat (v4.85 mit Dynamik, Fondsbeitrag je Zinsfall × 0,9785, Näherung; v4.72–v4.84: 611 / 589 / 568 / 547; v4.38–v4.71: 611 / 590 / 570 / 548; v4.38 Zuschlag DE nach Verrechnung 15,0 %; v4.29: 604 / 583 / 562 / 539) | `fondszins.json` | Kaufkraft 2026 (v4.97, Regeln vom 16.11.2026; vorher: 627; 565) |
| Gemeinsamer Satz mit Italien und Polen / alle 30 Staaten | 16,6 % / 15,5 % | `fonds_klub.json` | skaliert auf den Beschluss (Annahme) |

| Zins × nominales Wachstum (v4.46, Prüfbefund B21): Beitrag / Zuschlag bei Zins 2,45 % und Wachstum 3,0 / 2,5 / 2,0 % | 5,17 / 5,68 / 6,22 % BIP; 15,5 / 17,0 / 18,6 %; Spitze (zehn) 149,9 / 152,2 / 154,1 %. Bei festem Beschlussbeitrag und 2,0 % Wachstum Restschuld 2098 rund 87 % BIP (zehn), Spitze 191 % (2064) | `fondszins.json → zins_wachstum` | Empfindlichkeit; Z in % BIP unverändert (Annahme) |
| **Grundpfad bestätigt (14.11.2026)** | 2,45 % bleibt Grundpfad: Mittel 2006–2025 (`zins_reihe_ea`), langfristig hergeleitet; ein Tageswert gibt den Zins über 70 Jahre nicht besser wieder (Entscheidung der Initiative zum Prüfbefund B-5, der den Marktzins als Grundpfad empfahl) | `altlasten.toml` | **geltend**; 3,0 / 3,5 / 4,0 % bleiben als Empfindlichkeit ausgewiesen. Lesart: Bei Zins unter dem Wachstum entlastet die Streckung; bei Zins gleich oder über dem Wachstum verschiebt sie Last in die Zukunft |
| Zinsband 42.000 € DE (v4.38 mit Verrechnung) | Zuschlag gemeinsam 15,5 / 17,1 / 18,7 / 20,4 % = für Deutschland 2028 15,0 / 16,5 / 18,1 / 19,7 %; +611 / +590 / +570 / +548 € | `fondszins.json → varianten` | Lesart geklärt v4.46 (Prüfbefund B24, Korrektur 75) |

## Mikrosimulation (interne Prüfung, v4.21; eigene, v4.22)

| Größe | Wert | Datei | Status |
|---|---|---|---|
| Eigene Population: Haushalte mit mehr, Hauptperson Vollzeit / Teilzeit / Minijob, Weitergabe 80 % | 97,0 / 99,6 / 48,1 % (v4.85 mit Dynamik; v4.38–v4.84: 99,1 / 99,9 / 49,1 %; Korrektur 81: hier stand bis v4.52 der Stand v4.22–v4.29, 99,3 / 99,8 / 47,6 %) | `mikro_de.json` | Prüfrechnung, synthetisch geeicht (v4.22) (v4.97, Regeln vom 16.11.2026; vorher: 99,2; 99,9; 53,9) |
| Eigene Population: Bürgergeld ohne Erwerb / Rentnerhaushalte mit mehr | 22,7 % (−25 €) / 23,1 % (−197 € im Monat; allein −152, Paar −246; v4.85–v4.96: 63,7 %, −118 €, allein −95, Paar −142) (v4.85 mit Dynamik; v4.72–v4.84: 18,0 % (−34 €) / 62,9 % (−125 €; allein −100, Paar −151); v4.38–v4.71 Regel E: 31,5 % / −127 €, allein −98, Paar −159; Korrektur 81: bis v4.52 stand hier der Stand v4.26, 14,7 % / −45 € und 29,6 % / −129 €; vor Regel E 5,4 % / −145 €) | `mikro_de.json` | Prüfrechnung; Rentner mit Haushaltseinkommen (EU-SILC, ASID) (v4.97, Regeln vom 16.11.2026; vorher: 63,7; −118) |
| Eigene Population: erwerbsfähige Haushalte / alle Haushalte / alle Personen mit mehr | 79,9 / 63,1 / 70,2 % (v4.85 mit Dynamik; v4.72–v4.84: 85,1 / 78,6 / 83,6; v4.38–v4.71: 85,1 / 69,3 / 76,7; v4.38 Verrechnung; v4.36 Deckel: 84,9 / 68,9 / 76,3; v4.31: 85,1 / 69,0 / 76,5; v4.26: 89,2 / 69,6 / 78,3) | `mikro_de.json` | Prüfrechnung; Spanne der Ziehungen < 0,5 Punkte (v4.97, Regeln vom 16.11.2026; vorher: 86,1; 79,5; 84,8) |
| Nicht-Inanspruchnahme (v4.40, Variante): Quote bei Haushalten mit Erwerb / alle Haushalte mit mehr / Minijob / unterstes Zehntel | 69 % (beobachtet 4,0 Mio. gegen Anspruch 4,7 Mio.) / 78,6 → 78,9 % (v4.72; bis v4.71 69,3 → 69,6) / 49 → 64 % / 39,8 → 42,6 % (+21 → +63 €; neu voll +96 €) | `mikro_de.json` → `inanspruchnahme` | Prüfrechnung; geltend volle Inanspruchnahme (vorsichtig) |
| Validierung 2025: Bruttolohnsumme / Lohnsteuer ohne Eichung | −2,8 / −5,4 % gegen amtlich (seit v4.30 mit Kapital- und Mieteinkünften; Korrektur 81: bis v4.52 stand hier −3,2 / −4,8 % aus v4.22) | `mikro_de.json` | Prüfrechnung |
| Rentnerregel BS35 (Beschluss 5.11.2026, v4.72): Boden 1.083 / 1.632 €, Freibetrag max(1 G; min(J,35)/35 × 2 G), darüber 27,5 / 55,1 % | Rentnerhaushalte mit mehr 24,0 %, Mittel −187 €; Fünftel +8 / 0 / −49 / −162 / −739 € (v4.97; v4.85–v4.96: 65,2 %, −109 €, +32 / +50 / +19 / −68 / −584 €) (v4.85 mit Dynamik; v4.72–v4.84: 64,5 %, −116 €, +30 / +46 / +14 / −76 / −599 €); Versicherungsjahre zugeschätzt (Annahme, v4.69); Entlastung des Fonds wie E (effektiv 6,95 % der Zusagen). Bis v4.71 Regel E (15 % über 1 G): 32,2 %, −121 €; Fünftel +24 / +3 / −30 / −131 / −478 € (v4.38, Zuschlag DE nach Verrechnung 15,0 %; Korrektur 81: bis v4.52 stand hier der Stand v4.26, 30,7 % / −124 € / +21 / −1 / −33 / −134 / −479 €); gegen bisherige Regel −0,05 % BIP | `rentner_kombi.json` | **geltend** (Beschluss 5.11.2026) (v4.97, Regeln vom 16.11.2026; vorher: 65,2; −109; −584) |
| Eigene Population: Beamte, 20 % der Beihilfe-Ersparnis (geltend, v4.31) / mit Versicherungszulage (Variante) / Selbständige mit mehr | 58,1 % (+144 €) / 86,8 % (+421 €) / 79,7 % (+349 €) (v4.85 mit Dynamik; v4.38–v4.84: 56,4 % (+112 €) / 82,8 % (+389 €) / 77,7 % (+315 €); v4.36: 55,9 / 81,3 / 76,9 %; v4.31: 56,0 / 81,4 / 77,0 %) | `mikro_de.json` | Prüfrechnung; Bezüge, PKV und Haushaltsform Annahmen |
| Mehrwertsteuer nach Einkommen (v4.29): sichtbare Mehrbelastung / gezahlte Steuer im Mittel | 1,54 % / 10,76 % des Konsums gegen bisher einheitlich 2,48 % / 15,85 %; Faktor je Einkommen 0,87 (unter 1.000 €) bis 1,07 (über 5.000 €) | `mwst_verteilung.json` | geltend: Rest gleichmäßig je Euro Konsum (Annahme); Band: nur sichtbare Steuer hebt 42.000 € um rund +50 € |
| Mehrwertsteuer nach Einkommen FR (v4.54, HBS 2020): Faktor der Mehrbelastung je Fünftel Q1 … Q5 / sichtbar gezahlte Steuer heute | 0,90 / 0,91 / 1,00 / 1,06 / 1,12; 8,2 bis 9,3 % des Konsums (Mittel 8,6 % gegen rechnerisch 16,34 % auf den steuerpflichtigen Teil) | `mwst_laender.json` | geltend für FR; IT, ES, PL weiter Faktor 1 (Daten nicht abgerufen) |
| Basis Große Vermögen statisch 2028 (v4.32): Bundesbank-Befragung / DIW mit Spitze / Deckung | 0,79 / 2,06 / 1,94 % BIP | `vermoegensbasis33.json` | Prüfrechnung; je eine Studie, Pareto-Annahme |
| Verrechnung je Staat im Fonds der 30 (E11, v4.38): Zuschlag 2028 DE / FR / IT / ES / PL | 16,8 / 23,0 / 24,5 / 20,4 / 15,5 % (v4.97, gemeinsamer Satz 17,3 %; v4.85–v4.96: 14,6 / 20,6 / 21,6 / 18,0 / 13,4 %, gemeinsamer Satz 15,1 %; v4.72–v4.84: 15,0 / 21,0 / 22,0 / 18,4 / 13,7; v4.38–v4.71: 15,0 / 21,3 / 22,3 / 18,3 / 13,5; gemeinsamer Satz 15,4 %, Angleichung bis 2058); FR alleinerziehend mit mehr 100 → 73 % (v4.51 nach Korrektur 78: 100 %; v4.52 nach E16: 73 %), Durchschnittslohn FR +480 → +390 € (v4.52, E16: +286 €; v4.54 mit Mehrwertsteuer nach Einkommen: +276 €; v4.72: +281 €; v4.85: +294 €; v4.97: +127 €), IT +494 → +412 € (v4.72: +415 €; v4.85: +429 €; v4.97: +264 €) | `fonds_geltend.json`, `verrechnung_haushalte.json` | geltend (Beschluss 24.10.2026) (v4.97, Regeln vom 16.11.2026; vorher: +294) |
| Deckel der Weitergabe, einheitlich 6 × Grundbedarf (v4.36, E2; DE 74.088 €): allein bei 2× / 3× Durchschnittslohn DE / FR / IT | +429 / +55 € · +235 / −39 € · +556 / +491 € (v4.97; v4.85–v4.96: +737 / +466 · +495 / +289 · +797 / +788) (v4.85 mit Dynamik; v4.72–v4.84: +710 / +431 · +469 / +257 · +774 / +760; v4.54–v4.71: FR +459 / +243, IT +766 / +749; v4.54: FR mit Mehrwertsteuer nach Einkommen, HBS 2020; v4.52 E16: FR +480 / +269 €, Weitergabe nur aus entfallenden Beiträgen; v4.38–v4.51 FR +654 / +440; Korrektur 80: hier stand bis v4.51 der Stand v4.36, DE +689 / +400, FR +849 / +717, IT +941 / +999; vor dem Deckel DE +804 / +515, IT +1.060 / +1.574) ; Gini 2028 DE 26,2, FR 28,3 (v4.52; amtlich heute 30,4), IT 26,5 (v4.51, Korrektur 79: hier stand bis v4.50 der Stand v4.36, FR 30,4 / IT 27,4) | `deckel_einheitlich.json`, `gini.json` | geltend (Beschluss E2, einheitliche Regel; v4.33 nur FR) (v4.97, Regeln vom 16.11.2026; vorher: +737; +495; +788; 26,1; 29,0; 26,9) |
| Validierung Rentner (v4.23, ohne Eichung): Netto je Haushalt / GRV je Person / unter Grundsicherungsbedarf | +4 % gegen ASID 2023 / 1.311 € gegen DRV ≈ 1.317 € / 1,13 Mio. gegen 0,76 Mio. Empfänger | `mikro_de.json` | Rückrechnung und DRV-Bruttowert als Annahme |
| Vollzeitbeschäftigte mit mehr verfügbarem Einkommen, Beschluss / halbe / keine Weitergabe | 99,0 / 98,4 / 92,0 % | `beitraege/kvribbeck-2028/ergebnis.csv` | interne Prüfrechnung (mit einem anderen KI-Modell), eine Quelle; Formprüfung bestanden; Grenzen in der LIESMICH.md |
| Beispielhaushalte des Repositorys, Beschluss | 97,8 bis 100 % je Haushaltstyp (`haushalte33`), 98 % (`regel_boden`, mit Grundauskommen und Bedarfsleistungen) | `haushalte33.json`, `regel_boden.json` | Prüfrechnung |

## Deckungspositionen 33R 2028: Herkunft, Basis, Satz (v4.46, Prüfbefunde B22/B23)

Summe 31,15 % BIP seit v4.97 (bis v4.96: 33,53; `systemvarianten.json`, Variante 33R, `deckung_positionen`). Seit v4.97 stehen Unternehmen,
Übrige, CO₂ und Erbschaft mit den belegten Werten in der Deckung (`deckung_belegt.json`); die Beschreibung der Herkunft unten gilt für die übrigen
Positionen und für die Modellwerte bis v4.96. Die Positionen stammen aus dem nationalen Modell (Stand A,
`modell/kern/modell-2828.py`, Modellbasis 4.200 Mrd. € BIP) und dem Rahmen der Gesamtrechnung (`modell/gesamtrechnung.py`, Zeilen 01–07),
in zwei Schritten umgerechnet (v4.82, Prüfbefund B-3, Korrektur 87): (1) Das Kernmodell weist die Positionen in der Stufe 50 % beim Satz 28 % aus
(`modell/kern/modell-2828-ergebnisse.txt`, Abschnitt B; Mehrwertsteuer beim Einheitssatz 20 %); `gesamtrechnung.py` übernimmt sie in Mrd. € und
teilt durch 4.200 Mrd. €. (2) `systemvarianten.py` (`deckung`) hebt Kapital, Unternehmen und Erbschaft mit 33/28 auf den Satz 33 % und rechnet
die Mehrwertsteuer über den Bruttopreis vom Einheitssatz 20 % auf den effektiven Labelsatz um: Konsum = 375,9 × (18,84 / 118,84) / (20 / 120).
Bis v4.81 nannte diese Tabelle ältere Werte des Kernmodells (45 / 145 / 33 Mrd. € bei 25 %, Konsum 350 Mrd. € bei 18 %); die Rechnung nutzte
sie nicht. Einkommen: Tarif am Grundbedarf.

| Position | % BIP | Herkunft | Basis und Satz | Status |
|---|---|---|---|---|
| Einkommen | 10,39 (bis v4.96: 10,21) | Tarifrechnung am Grundbedarf (`tarif_grundbedarf.py`, Einkommensverteilung des Kernmodells) | alle Einkommen einschließlich Dividende, Tarif 0/11/19/25/33 % | geltend; Eichung gegen Lohn- und Einkommensteuerstatistik offen (dritte Prüfung) |
| Kapitalerträge | 1,38 (bis v4.96: 1,37; Satz ein Drittel) | Kernmodell: 48,8 Mrd. € bei 28 % (1,16 % von 4.200 Mrd. €) × 33/28 | Basis rund 174 Mrd. € Kapitalerträge (Modellbasis), Satz 33 % | Basis im Kernmodell gesetzt; extern plausibel (dritte Prüfung: Ist ≈ 1,26 % BIP) |
| Konsum (Label) | 9,16 (bis v4.96: 8,51; Label 7/13/19/27 + ein Drittel, effektiv 20,56 %) | Kernmodell: 375,9 Mrd. € beim Einheitssatz 20 % (8,95 % von 4.200 Mrd. €), über den Bruttopreis auf den effektiven Labelsatz 18,84 %: 357,5 Mrd. € | steuerpflichtiger Konsum, Labels 7/13/19/27 % + Sonderstufe ein Drittel (v4.97; bis v4.96: 5/11/17/25 %), Stufenwanderung mit dem Klimapfad | geltend; Basis +5 % gegen heutige USt-Basis (dritte Prüfung) |
| Unternehmen und Plattformen | 2,39 belegt (bis v4.96 Modellwert 4,42; `unternehmensbasis.json`, `deckung_belegt.json`) | Kernmodell: 157,6 Mrd. € bei 28 % (3,75 % von 4.200 Mrd. €) × 33/28 | implizite Basis rund 563 Mrd. € (13,4 % der Modellbasis), Satz 33 %; ersetzt Körperschaft- und Gewerbesteuer (Annahme) | **Basis nicht belegt** (B23): heute alle gewinnabhängigen Steuern ≈ 3,8 % BIP; Definition (Gewinn, Kundenort, Plattformen) offen |
| Plattformen am Ort der Nutzung (v4.86, Variante, nicht in der Deckung) | Umsatz großer Digitalkonzerne mit Nutzern im Land, aus Digitalsteuern zurückgerechnet: UK 1,42 %, FR 0,91 %, IT 0,69 % BIP (AT nur Werbung 0,42 %); Gewinnweg 33 % × Marge 15 / 25 / 35 % (Annahme); Untergrenze 33 % × 10 % des Umsatzes (3,3 %), angerechnet | Mehraufkommen 0,025 / 0,059 / 0,144 % BIP = DE 2028 1,2 / 2,9 / 7,1 Mrd. € (nominal), Dividende 1 / 3 / 8 € je Erwachsenem; Untergrenze stockt um rund 0,004 % BIP auf (`plattformen33.json`) | Variante; Grundlage teils Sekundärquelle (FR Erwartung, IT Unimpresa); ergänzt R6 um Umsätze, die außerhalb des Nutzerlands gebucht werden |
| Erbschaften | 1,31 belegt (bis v4.96: 1,16; Freibetrag 2 × Grundbedarf, Stundung 1 %; `deckung_belegt.json`) | Kernmodell: 35,9 Mrd. € bei 28 % × 33/28 (1,01 % BIP) + Baustein Freibetrag 100.000 € | Erwerbe über 100.000 € ohne Verschonung, Satz 33 %; nötige Basis 2028 173 Mrd. € gegen das steuerlich berücksichtigte Vermögen 2025 von 150,5 Mrd. € (Destatis PM 306/2026: nach Abzug der Nachlassverbindlichkeiten, vor Freibeträgen, nur Fälle mit festgesetzter Steuer, Erbschaften und Schenkungen; bis v4.81 hier „steuerpflichtiger Erwerb“); fortgeschrieben 164 Mrd. €, aus 2024 (113,2 Mrd. €, rechnerisch) nur 127 Mrd. € (`vermoegensbasis33.json`) | **offen** (v4.82, Prüfbefund B-2; v4.32: „Basis im Bereich der Daten“): 2025 ist ein Ausreißer (Übertragungen ab 20 Mio. €), Mehrjahresmittel steht aus; Schenkungen gleich behandeln (Parität) und reale Übertragungen (Schätzung IMK rund 400 Mrd. €) als Obergrenze nennen – offen (B22) |
| Große Vermögen | 0,97 | Mindeststeuer (anrechenbar) + Vermögensteuer 1 % ab 2 Mio. € | statisch 1,94 % BIP mit DIW-Spitze, 0,79 % nach Bundesbank-Befragung (`vermoegensbasis33.json`) | Ausweichen als Empfindlichkeit (`ausweichen33.json`); oberer Rand der Literatur nicht gedeckt (dritte Prüfung, M3) |
| CO₂-Preis | 1,36 belegt (bis v4.96: 1,67; 2028 1,07 statt 1,38) | 100 €/t netto + Pfad bis 150 €/t | Emissionspfad der Gesamtrechnung | geltend; **Beleg offen** (Prüfbefund B-1: Emissionen und Preis 2028 ausweisen; Überschlag des Prüfers 1,2–1,5 % BIP) |
| Subventionsabbau | 0,48 | Abbau klimaschädlicher Subventionen (20 Mrd. €) | UBA-Liste (Annahme zur Abbauquote) | geltend |
| Übrige Steuern | 2,89 belegt (bis v4.96: 3,93; ohne Emissionshandel, Grundsteuer und Zölle, Korrekturen 91, 92) | Energie, Tabak, Alkohol u. a. (165 Mrd. €) | heutige Verbrauchsteuern | geltend; **Beleg offen** (Prüfbefund B-1 vom 14.11.2026: Kassenstatistik 2024 ergibt nach Überschlag des Prüfers rund 100–110 Mrd. €; Abgrenzung VGR gegen Kasse und Überschneidung mit CO₂-Preis und Sonderstufe klären) |
| Grundstücksabgabe | 0,82 | Bodenwertabgabe (Ebene B, Satz bis 1 %) | Bodenwert | geltend |

## Erwartete Dynamik, mittlerer Fall (v4.84; seit v4.85 in der geltenden Rechnung)

Beschluss der Initiative vom 14.11.2026: Der mittlere Fall aller sieben Kanäle einschließlich Nachfrage geht in die geltende Rechnung
(`modell/dynamik_geltend.py` vor `projektion33.py`; Fonds über `fonds_klub.py`). Statische Werte stehen als `reihe_statisch` bzw. `ohne_dynamik` in
den Dateien. Die Spannen unten rechnet `wirtschaftsdynamik.py` auf dem statischen Pfad. Das Fachkräftevisum ist Variante, nicht geltend.

| Größe | mittel (vorsichtig – hoch) | Datei | Status |
|---|---|---|---|
| BIP-Niveau gegen Grundpfad 2030 / 2035 / 2045 | +2,5 / +2,5 / +2,7 % (+0,8 bis +4,6 / +0,2 bis +5,1 / −0,2 bis +6,3 %) | `wirtschaftsdynamik.json → faelle` | erwartet (mittel); sieben Kanäle addiert |
| Arbeitsvolumen, dauerhaft ab 2035 | +2,5 % (+0,6 bis +4,3 %) | ebenda | Belegstufe B |
| Dividende je Erwachsenem 2035 / 2045 (ohne Kinderanteil, Kaufkraft 2026) | geltend 309 / 261 € (`netz33.json`) statt statisch 294 / 247 €; Prüfrechnung 307 / 259 € | `netz33.json`, `wirtschaftsdynamik.json` | geltend seit v4.85 |
| Beitrag des Altlastenfonds | 5,04 statt 5,15 % BIP (vorsichtig 5,17, hoch 4,90) | `fonds_geltend.json`, `wirtschaftsdynamik.json → fonds` | geltend seit v4.85 |
| Zusätzliche Fachkräfte aus dem Ausland (Bestand ab 2037) | DE 60.000, 30 Staaten 333.000 (DE 24.000 bis 120.000) | ebenda, `fachkraefte` | Elastizität 0,25 (Annahme), Belegstufe C; Entlastung des Fonds < 0,01 % BIP |
| Nachfrageimpuls 2028 | 218 Mrd. € = 5,1 % BIP (Fonds-Neuaufnahme 6,9 %) | ebenda, `nachfrage` | vorübergehend, bis 2033 auslaufend |
| Variante gemeinsames Fachkräftevisum (v4.85; mittlerer Fall + Visum) | Zuzug DE 70.000 je Jahr, 30 Staaten 391.000 (vorsichtig 35.000, hoch 140.000); BIP 2045 +5,7 %, je Einwohner +3,6 %; Fondsbeitrag 4,81 % BIP (vorsichtig 4,92, hoch 4,61); Dividende 2045 264 € | `wirtschaftsdynamik.json → visum_mittel_plus` | Variante, nicht geltend; Größe Annahme (Belegstufe C) |

## Geltungsbereich der Kernaussagen (v4.82, Prüfung vom 14.11.2026, Befund B-6)

Die Webseite nennt die Kernaussagen ohne diese Einschränkungen (Erstinformation, Entscheidung der Initiative vom 14.11.2026). In Konzept, Working
Paper und Prüfunterlagen stehen sie mit dem Geltungsbereich:

| Aussage | Geltungsbereich | Datei |
|---|---|---|
| „Höchstens ein Drittel“ | Ein Drittel (33⅓ %, seit v4.97; vorher 33 %) ist der höchste Satz je Einkommensart. Mit dem Altlastenzuschlag liegt die Grenzbelastung je Euro Bruttolohn 2028 bei rund 40 %, nach der Tilgung (2098) bei rund 34 %; mit Pflichtvorsorge (eigenes Konto) jeweils 9–10 Punkte mehr. In den Spielregeln (v4.80) meint „ein Drittel“ zudem den Anteil des Aufkommens, den Staat und Gemeinschaft höchstens behalten | `grenzbelastung33.json` |
| „9 von 10 haben mehr“ | Haushalte mit Vollzeit- oder Teilzeit-Hauptverdiener bei 80 % Weitergabe (99,2 / 99,9 %). Alle Haushalte 79,5 %; Hauptperson Minijob 53,9 %, Beamte 58,1 %, Selbständige 79,7 %, ohne Erwerb (Bürgergeld) 22,7 %; Rentnerhaushalte 63,7 %, im Mittel −118 € im Monat (eigene Population; Rechnung der Rentnerregel `rentner_kombi.json`: 65,2 %, −109 €; Werte v4.85 mit Dynamik) | `mikro_de.json → basis.ergebnis.0.8` |
| Armut | Relative Armutsquote (Modell, 60 % des neuen Medians) insgesamt 18,3 → 18,1 %, bei Rentnern 22,3 → 30,6 %; am heutigen Median verankert 12,4 % bzw. 20,2 % (v4.85 mit Dynamik; v4.82: 30,3 / 12,5 / 20,3 %). Synthetische Modellpopulation, statisch | `mikro_de.json → armut` |

## Archivierte Dateien in `daten/aggregate/` (v4.46, Prüfbefund B19)

`deckung_quote.csv`, `gesamtrechnung.json` und ihre Begleitdateien sind Ergebnisse von **Stand B** (`modell/gesamtrechnung.py`, Quote 30,2 %,
Tarif 0/9/16/21/28 %). Sie bleiben als Regressionsprüfung in der Rechenkette, gelten aber nicht. Die geltende Deckung 33R steht in
`systemvarianten.json`.


## Validierung international (v4.51)

| Größe | Wert | Datei | Status |
|---|---|---|---|
| Steuer- und Abgabenkeil Modell (Recht 2026) gegen OECD Taxing Wages 2026 (Daten 2025): allein 100 % / Paar, ein Einkommen, 2 Kinder | DE −0,4 / −0,2; FR −1,2 / −5,6; IT −1,4 / −1,3; ES +1,0 / +1,0; PL +5,3 / +6,5 Pp | `validierung_laender.json` | Prüfrechnung; 7 von 10 Typen ±2 Pp; FR-Paar: prime d'activité (OECD offenbar ohne), PL: Abgrenzung der Beiträge (R13) |
| prime d'activité FR gegen Fälle des Arbeitsministeriums (Reform 1.4.2026), €/Monat | allein 1,15 / 1,2 / 1,4 SMIC: 211 / 182 / 66 (Ministerium 212 / 184 / 70); Paar 2 Kinder mit forfait 1,15 / 1,2: 572 / 543 (568 / 539) | `validierung_laender.json → varianten` | nach Korrekturen 77/78 |
| FR heute, halber SMIC Vollzeit, allein | 1.136 € im Monat (bis v4.50: 1.219 €); Vorteil −148 € (v4.54; v4.52 −152 €) | `verrechnung_haushalte.json` | geltend |
