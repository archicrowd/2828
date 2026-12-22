# Projektstatus (erzeugt von projekt/pruefe_projekt.py)

Modellstand v4.104 · höchste Korrekturnummer 102 · 765 Dateien im Repository

## Bausteine

| ID | Baustein | Stand | Status | Prüfung |
|---|---|---|---|---|
| B01 | Logbuch | A+B | geprueft | projekt/pruefe_projekt.py (Nummernfolge, Version) |
| B02 | Parameterfile | B | geprueft | modell/lauf.py |
| B03 | Rahmenmodell, Original | B | geprueft | modell/pruefe_konstanten.py;projekt/pruefsummen.sha256 |
| B04 | Zweitrechnung Rahmenmodell | B | geprueft | modell/vergleich_original.py |
| B05 | Kennzahlen | B | geprueft | modell/pruefe_aussagen.py |
| B06 | Aussagenregister | B | geprueft | modell/pruefe_aussagen.py |
| B07 | Gesamtkonzept | B | geprueft | modell/pruefe_konzept.py |
| B08 | Nationales Gesamtmodell (Kern) | A | ungeprueft | keine |
| B09 | Einzelrechnungen R1 bis R16 | A | ungeprueft | keine |
| B10 | Audit der Gesamtlogik | A | ungeprueft | keine |
| B11 | Webseite Stand A | A | veraltet | keine |
| B12 | Seite zum Stand B | B | geprueft | modell/pruefe_konzept.py |
| B13 | Ergebnisdateien | A+B | geprueft | modell/alles.py |
| B14 | Herkunft Drittdateien | A | ungeprueft | keine |
| B15 | Schnittstelle für Dritte | C | geprueft | schnittstelle/pruefe_beitrag.py;projekt/pruefe_projekt.py |
| B16 | Archiv eigener Dateien | A | veraltet | keine |
| B17 | Projektverwaltung | A+B | geprueft | modell/alles.py |
| B18 | Werkzeuge | B | geprueft | modell/pruefe_konzept.py |
| B19 | Hintergrunddokumente Stand A | A | veraltet | keine |
| B20 | Gesamtrechnung | B | geprueft | modell/gesamtrechnung.py (Selbstprüfung gegen final.pfad);modell/pruefe_konzept.py |
| B21 | Datenzugang für Dritte | A+B | geprueft | projekt/manifest.py;modell/eingangswerte.py |
| B22 | Länderrechnungen nach Standard | B | geprueft | modell/laender/rechne.py |
| B23 | Ländervergleich nach den Kriterien der Webseite | B | geprueft | modell/laendervergleich.py |
| B24 | Übergangsrechnung Dividende je Land | B | geprueft | modell/uebergang.py (Selbstprüfung V3a gegen Gesamtrechnung) |
| B25 | Anreizbewertung je Land (Abgabenkeil) | B | geprueft | modell/anreize.py |
| B26 | Nachfrageprüfung | B | geprueft | modell/nachfrage.py |
| B27 | Tragfähigkeitsprüfung | B | geprueft | modell/tragfaehigkeit.py |
| B28 | Sozialschutz und Übergang (Gemeinsames/Eigenes/Zugesagtes; Hütte/Route/Seil) | B | geprueft | modell/sozialschutz.py |
| B29 | Systemvarianten 25:25 und 33:33 | B | geprueft | modell/systemvarianten.py |
| B30 | Altlastenfonds | B | geprueft | modell/altlasten.py |
| B31 | Drittel-System: Zeitpfad, Haushalte, Webseitenentwurf | B | geprueft | modell/projektion33.py;modell/haushalte33.py |
| B32 | Länderseiten: Referenzland je Sprachversion | B | geprueft | modell/heute_laender.py (OECD-Abgleich, Selbstprüfung Raster) |

## Nahtstellen

| ID | von | nach | Status |
|---|---|---|---|
| N01 | B02 Parameterfile | B04 Zweitrechnung | ok |
| N02 | B03 Rahmenmodell | B05 Kennzahlen | ok |
| N03 | B05 Kennzahlen | B06 Aussagen | ok |
| N04 | B03 Rahmenmodell | B02 Parameterfile | ok |
| N05 | B08 Kern (Stand A) | B03 Rahmenmodell (Stand B) | offen |
| N06 | B08 Kern | B11 Seite Stand A | ungeprueft |
| N07 | B03 Rahmenmodell | B11 Seite Stand A | fehlt |
| N08 | B20 Gesamtrechnung | B12 Seite Stand B | ok |
| N09 | B07 Gesamtkonzept | B01 Logbuch | ok |
| N10 | B15 Schnittstelle | extern: Mikrosimulation | entwurf |
| N11 | B09 Einzelrechnungen | B08 Kern | ungeprueft |
| N12 | B03 Rahmenmodell | B20 Gesamtrechnung | ok |
| N13 | B20 Gesamtrechnung | B07 Gesamtkonzept | ok |
| N14 | B21 Datenzugang | extern: Dritte | ok |
| N15 | B22 Länderrechnungen | B23 Ländervergleich | ok |
| N16 | B23 Ländervergleich | B12 Seite zum Stand B | ok |
| N17 | B20 Gesamtrechnung | B24 Übergangsrechnung | ok |
| N18 | B25 Anreizbewertung | B24 Übergangsrechnung | ok |
| N19 | B26 Nachfrageprüfung | B20 Gesamtrechnung | ok |
| N20 | B20 Gesamtrechnung | B07 Gesamtkonzept | ok |
| N21 | B28 Sozialschutz und Übergang | B20 Gesamtrechnung | geschlossen |
| N22 | B30 Altlastenfonds | B20 Gesamtrechnung | geschlossen |
| N23 | B31 Drittel-System | B20 Gesamtrechnung | offen |
| N24 | B32 Länderseiten | B31 Drittel-System | offen |
| N25 | B31/B32 Haushaltsrechnungen | B31 Drittel-System | geschlossen |
| N26 | B32 Länderseiten | B31 Drittel-System | geschlossen |
| N27 | B32 Länderseiten | B31 Drittel-System | offen |
| N28 | B32 Länderseiten | B31 Drittel-System | geschlossen |
| N29 | B30 Altlastenfonds | B31 Drittel-System | offen |
| N30 | B31 Drittel-System | B32 Länderseiten | offen |
| N31 | B30 Altlastenfonds | B32 Länderseiten | geschlossen |
| N32 | B32 Länderseiten | B31 Drittel-System | offen |
| N33 | B31 Drittel-System | B32 Länderseiten | offen |
| N34 | B32 Länderseiten | B31 Drittel-System | offen |
| N35 | B30 Altlastenfonds | B31 Drittel-System | geschlossen |
| N36 | B32 Länderseiten | B31 Drittel-System | offen |
| N37 | B30 Altlastenfonds | B32 Länderseiten | geschlossen |
| N38 | B31 Drittel-System | B32 Länderseiten | offen |
| N39 | B32 Länderseiten | B31 Drittel-System | offen |
| N40 | B31 Drittel-System | B01 Logbuch | geschlossen |
| N41 | B32 Länderseiten | B31 Drittel-System | offen |
| N42 | B31 Drittel-System | B01 Logbuch | offen |
| N43 | B31 Drittel-System | B01 Logbuch | offen |
| N44 | B31 Drittel-System | B01 Logbuch | offen |
| N45 | B32 Länderseiten | B31 Drittel-System | offen |
| N46 | B31 Drittel-System | B32 Länderseiten | offen |
| N47 | B32 Länderseiten | B31 Drittel-System | offen |
| N48 | B31 Drittel-System | B32 Länderseiten | offen |
| N49 | B31 Drittel-System | B31 Drittel-System | offen |
| N50 | B31 Drittel-System | B31 Drittel-System | offen |
| N51 | B31 Drittel-System | B31 Drittel-System | offen |
| N52 | B31 Drittel-System | B31 Drittel-System | offen |
| N53 | Fonds | Fonds | offen |
| N54 | B31 Drittel-System | B31 Drittel-System | offen |
| N55 | B31 Drittel-System | B31 Drittel-System | offen |
| N56 | B31 Drittel-System | B31 Drittel-System | ok |
| N57 | B31 Drittel-System | B32 Länderseiten | offen |
| N58 | B31 Drittel-System | Webseite | ok |
| N59 | B32 Länderseiten | B32 Länderseiten | offen |
| N60 | B31 Drittel-System | B31 Drittel-System | offen |
| N61 | B31 Drittel-System | B31 Drittel-System | offen |
| N62 | B31 Drittel-System | B31 Drittel-System | offen |
| N63 | B31 Drittel-System | B32 Länderseiten | offen |
| N64 | B31 Drittel-System | B31 Drittel-System | offen |
| N65 | B31 Drittel-System | B31 Drittel-System | offen |
| N66 | B31 Drittel-System | B31 Drittel-System | offen |
| N67 | B31 Drittel-System | B31 Drittel-System | offen |
| N68 | B31 Drittel-System | B31 Drittel-System | offen |
| N69 | B31 Drittel-System | B31 Drittel-System | offen |
| N70 | B31 Drittel-System | B31 Drittel-System | offen |
| N71 | B31 Drittel-System | B31 Drittel-System | offen |
| N72 | B31 Drittel-System | B31 Drittel-System | offen |
| N73 | B31 Drittel-System | B31 Drittel-System | offen |
| N74 | B31 Drittel-System | B31 Drittel-System | offen |
| N75 | B31 Drittel-System | B31 Drittel-System | offen |
| N76 | B31 Drittel-System | B31 Drittel-System | offen |
| N77 | B31 Drittel-System | B31 Drittel-System | offen |
| N78 | B31 Drittel-System | B31 Drittel-System | offen |
| N79 | B31 Drittel-System | B31 Drittel-System | offen |
| N80 | B31 Drittel-System | B31 Drittel-System | offen |
| N81 | B31 Drittel-System | B31 Drittel-System | offen |

## Ergebnis dieses Laufs

- keine Fehler
- Hinweis: Naht N05 offen: B08 Kern (Stand A) -> B03 Rahmenmodell (Stand B): v3.12: auf deutscher Basis 29,85 % nachgewiesen (Kern + Bausteine + Bodenwert), Lücke 0,95 Punkte zur Quote 30,8 % (v3.19: 1,05 Punkte zu 30,9 %; v3.20: 2,05 Punkte zu 31,9 %; v3.21: 1,79 Punkte; v3.22: 1,73 Punkte, Tarif 0/9/16/21/28 am Grundbedarf); Klubebene fehlt (deckung_quote.csv)
- Hinweis: Naht N07 fehlt: B03 Rahmenmodell -> B11 Seite Stand A: Seite hat Rahmenwechsel nie gesehen
- Hinweis: Naht N23 offen: B31 Drittel-System -> B20 Gesamtrechnung: v3.47: Entscheidung über Dauerhaftigkeit der Dividende (hinnehmen, Bodenwertabgabe, Bürgerfonds)
- Hinweis: Naht N24 offen: B32 Länderseiten -> B31 Drittel-System: v4.1: Entscheidung der Initiative zur französischen Variante; feinere Lohnverteilungen je Land | v4.33: Deckel senkt Gini FR 32,7 → 30,5; kleine Löhne weiter im Minus (R5) | v4.35: Mindestsicherung heute IT (ADI), ES (IMV), PL (zasiłek) eingerechnet; Anteile unverändert, Vorteil bei 15 % Durchschnittslohn kleiner (IT alleinerziehend +932 → +180 €)
- Hinweis: Naht N27 offen: B32 Länderseiten -> B31 Drittel-System: v4.7: Vergleich DK/SE; Vorschlag H1–H3, K1, G1–G5 zur Entscheidung; Kosten von H1–H3 und K1 nicht gerechnet (Mietdaten nach Haushaltstyp fehlen) | v4.8: H1–H3 und G1–G5 nach Empfehlung angenommen und grob gerechnet; Kindergewicht 0,55 vorgeschlagen; Freigabe der Initiative offen; Mietdaten weiter offen | v4.39: H1 aus den anerkannten KdU im Bürgergeld (BT-Drs. 21/1069): 38 € je aufstockendem Äquivalenzerwachsenem statt 75 € (Annahme); H1 DE 0,04–0,09 % BIP; Mietdaten anderer Länder offen
- Hinweis: Naht N29 offen: B30 Altlastenfonds -> B31 Drittel-System: v4.10: Vorschlag A (Kürzung 7,5 %), B1, T1, L1 (⅔-Kopplung); Rentenalter 65/67 vereinheitlichen; Korrektur 65 | v4.11: beschlossen und gerechnet; Fonds +0,69 % BIP (T1 +0,50); Rentenalter 67 einheitlich; offen: DRV-Rentenverteilung, Eigentumsschutz | v4.26: Regel E beschlossen und gerechnet; offen nur Rechtsprüfung (Art. 14 GG)
- Hinweis: Naht N30 offen: B31 Drittel-System -> B32 Länderseiten: v4.12: DE trägt auch ohne Weitergabe (+149…+433 €), FR/ES nicht; Durchsetzungsregel fehlt | v4.13: Gesetz zur Vertragsanpassung bis zum Stichtag beschlossen; offen Nachweis, Sanktion, neue Verträge | v4.18: Monitoring und Rückfallregel (Differenz an den Fonds, 2,4–2,8 % BIP bei 50 %); offen: neue Verträge nach dem Stichtag | v4.27: offen nur neue Verträge nach dem Stichtag (E8)
- Hinweis: Naht N32 offen: B32 Länderseiten -> B31 Drittel-System: v4.15: Pflichtquote 6,19 → 7,29 % BIP, Kasse 2,65 → 3,09 % (Annahmen), Irland 261 € je Einwohner und Monat bei BIP-Bemessung
- Hinweis: Naht N33 offen: B31 Drittel-System -> B32 Länderseiten: v4.15: nicht gerechnet | v4.16: 400 Kreise (Eurostat): Formel P90/P10 1,05, Strukturzuschlag 10 % hebt dünn besiedelte Kreise auf Index 111; heutige Gemeindeeinnahmen je Kreis fehlen (robots.txt)
- Hinweis: Naht N34 offen: B32 Länderseiten -> B31 Drittel-System: v4.16: 50 % der Verteidigung gemeinsam = 15,1 % der Mehrwertsteuer 2035; Gesamtlast unverändert
- Hinweis: Naht N36 offen: B32 Länderseiten -> B31 Drittel-System: v4.22: Vollzeit 99,3 %, Teilzeit 99,8 %, Minijob 47,6 %, Bürgergeld ohne Erwerb 14,7 %, Rentner 0 %; Validierung Lohnsumme −3,2 %, Lohnsteuer −4,8 %; Grundsicherung im Alter nicht bestanden (Rentenverteilung je Rente) | v4.23: Rentner mit Haushaltseinkommen: 5,4 % mit mehr, −145 € im Mittel; Prüfwerte bestanden; Ausgleich offen | v4.24: Vorschlag E (Boden 1.083/1.632 €, 15 % auf Zusagen über dem Grundbedarf): unteres Fünftel +21 €, oberes −477 €, gegen Beschluss −0,05 % BIP; Entscheidung offen | v4.26: E beschlossen und eingerechnet (Fonds 5,17 %, Zuschlag 15,5 %); Webseitentexte offen | v4.28: Beamte 83 % (Zulage), Selbständige 78 % | v4.40: Nicht-Inanspruchnahme als Variante (Quote 69 %): alle 69,3 → 69,6 %, Minijob 49 → 64 %; Korrektur 72 (Vergleichsgröße)
- Hinweis: Naht N38 offen: B31 Drittel-System -> B32 Länderseiten: v4.48: qualitative Voruntersuchung (projekt/Verhaltenswirkungen-Voruntersuchung-2026-10-24.md), Belegstufen A/B/C je Baustein, Übertragbarkeit DE/FR/IT/ES/PL; Stufe 2 als R12 (V1–V6) | v4.49: Gestaltungsfragen E12–E15 beantwortet bzw. Vorschlag; V3 mit Zertifizierungsfall | v4.50: E12 Antrag mit Hinweis; Restquote Nicht-Inanspruchnahme als Variante
- Hinweis: Naht N39 offen: B32 Länderseiten -> B31 Drittel-System: v4.51: 7 von 10 Haushaltstypen ±2 Pp; Korrekturen 77/78 (prime d'activité); offen R13 (Abgrenzung AG-Abgaben, Gesundheitsbeitrag PL, Paar mit zwei Einkommen, Alleinerziehende FR) | v4.52: Abgrenzung beschlossen und umgesetzt (E16)
- Hinweis: Naht N41 offen: B32 Länderseiten -> B31 Drittel-System: v4.54: FR aus Eurostat hbs_str_t223 (2020); IT, ES, PL Faktor 1 bis zum gesicherten Abruf
- Hinweis: Naht N42 offen: B31 Drittel-System -> B01 Logbuch: v4.56: Prüfsumme der Quellen in docs/downloads/quellen.sha256, Stufe schlägt fehl bis --pdf; Veröffentlichung über GitHub Pages durch die Initiative (P9) v4.57: englische Hauptfassung im Wurzelverzeichnis, deutsch unter docs/de/, gemeinsame Prüfsumme beider Kits; öffentliches Repository goldenes-drittel v4.59: Zenodo-Archiv, Concept-DOI 10.5281/zenodo.23855733
- Hinweis: Naht N43 offen: B31 Drittel-System -> B01 Logbuch: v4.58: geprüft bis v4.42; Nachprüfung nach projekt/Pruefprogramm-Delta-v4.42-v4.63.md; Zahl der Korrekturen und Stufen aus Logbuch und Kette gelesen (Korrektur 83) v4.64: Prüfprogramm bis v4.63 (D9 Working Paper) v4.65: D1, D2 bestanden; B25–B29 beantwortet v4.66: Bezeichnung interne Prüfung festgelegt
- Hinweis: Naht N44 offen: B31 Drittel-System -> B01 Logbuch: v4.60: Prüfsumme dokumente/working-paper/quellen.sha256, Stufe schlägt fehl bis --pdf; Entwurf zur Durchsicht v4.61: Ziele und Zielkonflikte im Text v4.62: Label und Rechtsrahmen im Text v4.63: veröffentlicht; Seite prüft die Text-Prüfsumme des Papiers mit
- Hinweis: Naht N45 offen: B32 Länderseiten -> B31 Drittel-System: v4.67: SDG 1.2/10.1 aus der Dezil-Rekonstruktion (Sekundärquelle für amtliche Quoten); Arbeitspapier projekt/Nachhaltigkeitsziele-und-internationales-Modell-2026-11-04.md v4.68: Rentnervarianten N2/3 u. a. (projekt/Rentner-Varianten-2026-11-04.md) v4.69: Freibetrag je Versicherungsjahr gerechnet, kein Vorteil gegen N2/3 in DE v4.70: Beispielrechner N2/3 (seite/entwurf/rentner-n23/rechner.html) v4.71: BS35 (Sockel 1 G) als internationale Fassung v4.72: BS35 geltend; Armutsquote DE aus der Mikrosimulation (Rentner relativ 30,3 %, Boden als Hebel) v4.73: Staatenauswahl liest fonds_klub (Auswahl aus den 30) v4.74: fonds_5050 liest fonds_klub, fonds_geltend und staatenauswahl.toml v4.76: gemeinschaft_kasse liest dach_beitrag
- Hinweis: Naht N46 offen: B31 Drittel-System -> B32 Länderseiten: v4.80: Übersetzungen en/fr/it/es/pl durch KI, gegenzulesen; Dividende 2060 im mittleren Pfad je Referenzland aus den Seitendaten; Kontrollfassung seite/entwurf/gemeinschaft/de-kontrolle.html
- Hinweis: Naht N47 offen: B32 Länderseiten -> B31 Drittel-System: v4.82: Belege der vier Deckungspositionen (B-1) und Mehrjahresmittel Erbschaft (B-2) stehen aus
- Hinweis: Naht N48 offen: B31 Drittel-System -> B32 Länderseiten: v4.84: entschieden 14.11.2026, mittlerer Fall ausgewiesen in Kennzahlen, Konzept 6.5 und Working Paper; Webseite unverändert; nutzt einwanderung33.fonds
- Hinweis: Naht N49 offen: B31 Drittel-System -> B31 Drittel-System: v4.85: Eingangswerte Impuls 5,08 % BIP und Netto-Anreiz 0,184 fest aus v4.84 (Zirkularität vermieden); BS35-Sätze beschlossen 27,5/55,1, fondsneutral mit Dynamik 27,7/55,4 (Toleranz)
- Hinweis: Naht N50 offen: B31 Drittel-System -> B31 Drittel-System: v4.86: Entscheidung, ob der Plattformanteil in die Deckung geht, erst nach dem Beleg der Unternehmensposition (B-1)
- Hinweis: Naht N51 offen: B31 Drittel-System -> B31 Drittel-System: v4.87: Entscheidung A/B/C der Initiative; bei Übernahme Korrektur der Doppelzählung CO₂
- Hinweis: Naht N52 offen: B31 Drittel-System -> B31 Drittel-System: v4.88: Entscheidungen E1–E5; Rechnung intern; v4.90: E2, E3, E4 beschlossen; E1 und E5 offen
- Hinweis: Naht N53 offen: Fonds -> Fonds: v4.92: Brücke festgelegt (wahlweise, 25/33/50 %); Webseite Regel 4; Fortschrittskriterium offen; rechtsstaat_zweitquelle liest staatenauswahl.toml und fonds_5050.toml
- Hinweis: Naht N54 offen: B31 Drittel-System -> B31 Drittel-System: v4.93: intern; Lösungsbereich in der Kopie erweitert; v4.96: Labelregel [label] in deckung_varianten.toml, gelesen von projektion33 (nur Kopie); Varianten Aplus aus e5_hebel.json
- Hinweis: Naht N55 offen: B31 Drittel-System -> B31 Drittel-System: v4.95: Konten getrennt; Grundsteuer doppelt (Korrektur 92) behoben in einnahmen_belege; Prüfpunkt Subventionsabbau gegen Einkommen ohne Abzüge
- Hinweis: Naht N57 offen: B31 Drittel-System -> B32 Länderseiten: v4.97: konzept33-bau.js liest G26T nicht aus der Datei (Wert 12072 von Hand, zu prüfen bei Änderung)
- Hinweis: Naht N59 offen: B32 Länderseiten -> B32 Länderseiten: v4.98: Prüfrechnung; Werte [alt] bei Änderung von v4.96-Daten nicht automatisch nachgezogen
- Hinweis: Naht N60 offen: B31 Drittel-System -> B31 Drittel-System: v4.98: Befund B-3 (freie Zuteilung) und B-4 (CO₂-Kosten fehlen in den Haushalten) offen, R17/R18
- Hinweis: Naht N61 offen: B31 Drittel-System -> B31 Drittel-System: v4.99: Prüfrechnung; Zuordnungen Annahme; EU-27 Einnahmen 2024 und Ausgaben 2023 aus verschiedenen Jahren
- Hinweis: Naht N62 offen: B31 Drittel-System -> B31 Drittel-System: v4.100: Prüfrechnung; Gegenprobe geltend 174/102/81/47/48 gegen projektion33 174/102/81/47/49; Verbrennerstufe im Label fest 33 (projektion33.label)
- Hinweis: Naht N63 offen: B31 Drittel-System -> B32 Länderseiten: v4.101: Prüfrechnung; Gegenprobe 246/175/112/103 gegen netz33 245/175/112/104; Rentnerzeilen der Mikrosimulation ohne R4
- Hinweis: Naht N64 offen: B31 Drittel-System -> B31 Drittel-System: v4.102: Prüfrechnung; Gegenprobe geltend 246/175/153/112/103 unverändert; Eingaben dynamik_geltend weiter v4.84 (R25)
- Hinweis: Naht N65 offen: B31 Drittel-System -> B31 Drittel-System: v4.103: Prüfrechnung; Wirkungen überwiegend Annahmen; Rücklage ohne Zins
- Hinweis: Naht N66 offen: B31 Drittel-System -> B31 Drittel-System: v4.104: Prüfrechnung; Netz X je Einwohner aus netz33 mit Dividende E; Lasten außerhalb der Mikrosimulation pauschal
- Hinweis: Naht N67 offen: B31 Drittel-System -> B31 Drittel-System: v4.105: Prüfrechnung; Eigentümer und Mieter als gewichtete Teilfälle; Bodenwert und Eigentümerquote nach Einkommen Annahmen
- Hinweis: Naht N68 offen: B31 Drittel-System -> B31 Drittel-System: v4.106: Prüfrechnung; Reihenfolge der Kette: co2_boden_haushalte vor anteil_drittel
- Hinweis: Naht N69 offen: B31 Drittel-System -> B31 Drittel-System: v4.107: Prüfrechnung; ändert sich fonds_c, muss pfad() nachgezogen werden
- Hinweis: Naht N70 offen: B31 Drittel-System -> B31 Drittel-System: v4.108: Prüfrechnung; ändert sich z_pfad, muss die Kopie nachgezogen werden
- Hinweis: Naht N71 offen: B31 Drittel-System -> B31 Drittel-System: v4.109: Prüfrechnung; Rentnermikro mit Steuern und Label des geltenden Stands
- Hinweis: Naht N72 offen: B31 Drittel-System -> B31 Drittel-System: v5.0.0: geltende Rechnung; Kette: co2_boden_haushalte, neustart, rentenanspruch, zehntel vor stand_d, pruefe_stand_d danach
- Hinweis: Naht N73 offen: B31 Drittel-System -> B31 Drittel-System: v5.1.0: Prüfrechnung und Entwurf; ändert sich die Seite Stand C, Ersetzungen im Bauskript nachziehen
- Hinweis: Naht N74 offen: B31 Drittel-System -> B31 Drittel-System: v5.2.0: Prüfrechnungen; ändert stand_d seine Eingaben, beide nachziehen
- Hinweis: Naht N75 offen: B31 Drittel-System -> B31 Drittel-System: v5.3.0: Prüfrechnung
- Hinweis: Naht N76 offen: B31 Drittel-System -> B31 Drittel-System: v5.4.0: Prüfrechnung
- Hinweis: Naht N77 offen: B31 Drittel-System -> B31 Drittel-System: v5.5.0
- Hinweis: Naht N78 offen: B31 Drittel-System -> B31 Drittel-System: v5.7.0
- Hinweis: Naht N79 offen: B31 Drittel-System -> B31 Drittel-System: v5.8.0
- Hinweis: Naht N80 offen: B31 Drittel-System -> B31 Drittel-System: v5.9.0
- Hinweis: Naht N81 offen: B31 Drittel-System -> B31 Drittel-System: v5.10.0
