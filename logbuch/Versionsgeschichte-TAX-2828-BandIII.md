# TAX 28:28 — Logbuch, Band III: ab v3.5.1

**Fortsetzung von `Versionsgeschichte-TAX-2828-BandII.md`.** Band II endet mit
v3.5 und Korrektur 46. Dieser Band führt ab v3.5.1 weiter und ist der erste, der
direkt in diesem Repository entsteht und nicht aus dem Projektraum übernommen
wurde.

Stand: 21. November 2026 · Modellstand **v4.104**

---

## 3 | Versionen, Fortsetzung

### v3.5.1 — Parameterstand aus Logbuch und Gesamtkonzept, Prüfregeln

**Art der Änderung: PATCH.** Keine Zahl des Modells ändert sich, keine Position
ändert sich inhaltlich, es gibt keine neue Rechnung. Neu ist, dass die
Strukturgrößen erstmals in einer maschinenlesbaren Datei mit Pflichtfeldern
stehen, und dass Unstimmigkeiten sichtbar wurden, die im Fließtext nicht
auffielen.

**Anlass.** Aufbau des Repositorys `archicrowd/2828`. Die Regel „Zahlen
tragen Einheit, Bezugsjahr und Preisbasis" (Korrekturen 42 bis 46) wurde als
Prüfregel im Lauf-Skript umgesetzt, und die vorhandenen Größen wurden dagegen
gehalten.

**Was neu ist**
- `modell/parameter.toml`: 25 Parameter. Status: 20 × „modellrechnung", 5 × „annahme",
  0 × „belegt". Jeder Eintrag nennt Quelle und, wo nötig, einen Hinweis zur Prüfbarkeit.
- `modell/lauf.py`: lehnt ab (a) Geldbeträge ohne Preisbasis, (b) reale Werte ohne
  Preisjahr, (c) „belegt" mit der Quelle „eigene Setzung", (d) fehlende Pflichtfelder,
  (e) doppelte Namen. Getestet mit fünf absichtlich eingebauten Fehlern; alle fünf
  wurden gemeldet.
- `daten/aggregate/ergebnis.json`: maschinenlesbare Ergebnisdatei mit Modellstand und
  Prüfsumme des Parameterfiles. Die Ergebnisliste ist noch leer.
- `daten/aggregate/nicht-eingetragen.md`: Größen, die nicht eingetragen wurden, und
  die Unstimmigkeiten B1 bis B4 (unten).

**Quellen der Parameter.** Logbuch Band I (bis v3.1) und Band II (v3.2 bis v3.5)
sowie das Gesamtkonzept im Chat „Steuerkonzept von 2525 auf 3030 umstellen"
(Zeitpfad-Tabelle und Seitentext vom 4. Oktober 2026). **Keiner der Werte ist gegen
Rohdaten oder ein Rechenskript geprüft.** Die Skripte `modell/basis.py`, `pfad.py`,
`final.py`, `tilgung.py` und `aufschlag.py`, die Band II nennt, liegen nicht vor.

**Was die Nachrechnung ergab**
- Bestätigt: 12.157 × 1,13535 = 13.802 (Logbuch 13.803, Rundung). 14.227 ÷ 12.157 =
  1,17027 (Logbuch 1,17024, Rundung). 6.072 € je Kopf und Jahr entsprechen 11,21 % des
  BIP bei 255,1 Mio Personen (6.066 €) und 506 € je Monat.
- Die Dividendenreihe 550 → 512 → 707 € gilt für **Deutschland** (je Kopf und Monat,
  Preise 2028). Der Klubschnitt ist 506 → 472 → 651 €. Das Verhältnis beträgt in allen
  drei Stützjahren 1,087 (506 × 1,087 = 550; 472 × 1,087 = 513; 651 × 1,087 = 707,6).
  Auch die „49 € je BIP-Punkt und Monat" gelten für Deutschland.

**Wodurch es auffiel.** Beim Nachrechnen der Dividende gegen die Basis von 255,1 Mio
Personen. Die Auflösung stand im Gesamtkonzept, nicht im Logbuch.

*Skripte: `modell/lauf.py`. Dateien: `modell/parameter.toml`,
`daten/aggregate/ergebnis.json`, `daten/aggregate/nicht-eingetragen.md`.
Commits: `cf189a2`, `262e984`, `23b7050`.*

---

### v3.6 — Zeitpfad rekonstruiert und gegen die Tabelle des Gesamtkonzepts geprüft

**Art der Änderung: MINOR** (neue Rechnung). Keine bestehende Zahl des Modells
ändert sich. 5. Oktober 2026.

**Anlass.** Auftrag, die Rechnung wieder in sich stimmig zu stellen. Das Skript
`pfad.py` (und `dyn.py`) liegt nicht vor. Es wurde aus den Parametern und aus
Fragmenten des Originals rekonstruiert, die im Chat zu sehen waren
(Konstanten `A_OHNE_V`, `B_AUFG`, `V_START`, `D_START`, `I_ALT`, `REST`, Aufbau von
`verteidigung()` und `zins_eff()`).

**Was neu ist**
- `modell/pfad.py`: Rekonstruktion des Zeitpfads 2028 bis 2060. Aufbau im Kopf der
  Datei. Kern: nominaler Schuldenstand konstant (Quote fällt mit 3,0 % nominalem
  Wachstum), Altbestand läuft linear über 7,5 Jahre auf den Zielzins 2,5 % aus,
  Verteidigung steigt linear bis 2035 auf 2,5 %, Dividende ist Restgröße.
- 4 Parameter ergänzt (jetzt 29): `b_fachaufgaben_bip_2028`,
  `a_ohne_verteidigung_zins_bip_2028`, `zins_effektiv_altbestand`,
  `restlaufzeit_schulden`.
- `daten/aggregate/referenz_gesamtkonzept.csv`: 23 Referenzwerte, aus dem Chat
  abgeschrieben (Zeitpfad-Tabelle, Mindestquote).
- Ausgaben: `pfad.csv` (Jahre 2028–2060), `pfad_abgleich.csv`,
  `pfad_sensitivitaet.csv`.

**Ergebnis des Abgleichs.** 23 von 23 Werten innerhalb der Toleranz (0,01 Punkte
des BIP; 1,5 EUR je Kopf und Monat). Größte Abweichung bei den Anteilen: 0,0053
Punkte (2040). Dividende je Kopf und Monat (Klub, real, Preise 2028): 505,4 gegen
506 (2028), 471,1 gegen 472 (2035), 649,9 gegen 651 (2060). Mindestquote: 30,616
gegen 30,61 (ohne Wachstum), 29,971 gegen 29,97 (Zentralfall). Die Tabelle ist
in sich rechenbar: in allen sechs Spalten gilt Dividendenanteil = 30,6 − A gesamt − 10,35.

**Beweiskraft, offen gesagt**
1. Eine Rekonstruktion, die die Tabelle trifft, zeigt Übereinstimmung, nicht, dass
   das Original so gerechnet hat. Andere Strukturen könnten dieselben Werte liefern.
2. Die Spalte 2028 ist nicht unabhängig: `a_ohne_verteidigung_zins_bip_2028` ist
   die Restgröße aus der Dividende 2028 (6,439).
3. Zinsdienst, A gesamt und Dividendenanteil hängen über zwei Gleichungen
   zusammen. Unabhängig sind etwa neun Werte (Zinsdienst 2030 bis 2060, Dividende
   je Kopf 2035 und 2060, die zwei Mindestquoten).
4. Die Toleranzen wurden festgelegt, nachdem ein Prototyp gelaufen war. Sie
   entsprechen der Rundung der Referenz, aber die Wahl ist kein unabhängiger Test.
5. Die Referenzwerte sind Sekundärquelle (Chat), nicht das Ergebnis des Originalskripts.

**Befunde**
- **„1,0 % reales Wachstum je Kopf" ist (1,03 / 1,02) − 1 = 0,980 %.** Mit 0,980 %
  trifft die Rekonstruktion die Mindestquote 29,97 (29,971) und Klub 2060 mit
  649,9 gegen 651. Mit exakt 1,0 % ergeben sich 29,958 und 654,0. Der Parameter
  `wachstum_real_je_kopf = 1.0` ist damit eine gerundete Bezeichnung, nicht der
  gerechnete Wert. **Auflösung von B2 (Hypothese):** 707 (2060) und 512 (2035) passen
  zu 0,980 % (Klubwert mal 1,087: 706,5 und 512,0); 712 und 513 passen zu 1,0 % (710,9
  und 512,7; Rest −0,1 %, wie bei den Klubwerten). Die beiden Werte gehören zu zwei
  Wachstumsraten, nicht zu zwei Rechenfehlern. Am Original nicht geprüft.
- **B5: Ebene A.** Band II (v3.2) nennt 8,94 % des BIP, die Zeitpfad-Tabelle für
  2028 „A gesamt" 9,04 %. Die Differenz von 0,10 Punkten ist nicht erklärt. Der
  Pfad rechnet mit 9,04.
- **B6: Die Ausgangslage von 2024 steht im Modell als 2028.** Schuldenquote 78,4 %
  (9.537 Mrd EUR geteilt durch 12.157 Mrd EUR, Stand 2024), effektiver Zins 1,53 %
  (2024) und Verteidigung 1,401 % (COFOG 2024) werden als Werte für 2028 geführt.
  Das Auslaufen des Altbestands beginnt dadurch im Modell 2028, im Bestand aber
  schon 2024. Gleichzeitig unterstellt das Modell, dass die Schuldenquote von 2024
  bis 2028 bei 78,4 % bleibt; das ist eine Annahme (Defizite gleichen das Wachstum
  aus), keine Rechnung.
  Sensitivität (`zinsauslaufen_ab_2024_statt_2028`, `a_ohne_verteidigung_zins_bip_2028`
  unverändert): Zinsdienst 2028 1,61 % statt 1,20 %; Dividende 2028 487 statt 505
  EUR (−18 EUR, −3,6 %); 2030 478 statt 495; 2035 469 statt 471; ab 2040 gleich.
  Mindestquote 30,01 statt 29,97. Der Tiefpunkt ändert sich kaum, die ersten Jahre schon.
- **Zielzins.** Der Pfad setzt für den gesamten Altbestand 2,5 %. Der Klubdurchschnitt
  mit Garantie liegt nach der Rechnung vom 4. Oktober bei etwa 2,45 % (2,78 % Markt
  minus 31,5 Mrd EUR Ersparnis auf 9.537 Mrd EUR). 2,5 % ist also ein Mittelwert,
  nicht der Zins, den jeder Staat zahlt.

**Annahmen ohne Datengrundlage, durchgerechnet** (`pfad_sensitivitaet.csv`)

| Annahme | Wert | Mindestquote | Dividende Klub 2035 (EUR/Monat, real 2028) |
|---|---|---|---|
| Restlaufzeit | 5,0 Jahre | 30,01 % | 469 |
| Restlaufzeit | 7,5 Jahre (Zentralfall) | 29,97 % | 471 |
| Restlaufzeit | 10,0 Jahre | 29,83 % | 478 |
| Zielzins | 2,30 % | 29,85 % | 477 |
| Zielzins | 2,50 % (Zentralfall) | 29,97 % | 471 |
| Zielzins | 2,78 % (Marktzins 2024, keine Garantie) | 30,14 % | 463 |

Die Steuerquote von 30,6 % deckt alle getesteten Fälle. Der kleinste Abstand beträgt
0,46 Punkte (Zielzins 2,78 %). Das gilt für die Annahmen der Rekonstruktion, nicht
für ein Fälligkeitsprofil der zehn Staaten, das nicht vorliegt.

**Wodurch es auffiel.** Beim Gegenrechnen der Tabelle: die Mindestquote 29,97
stimmte nur mit 0,980 % statt mit 1,0 % überein, und die Zinsdienst-Reihe stimmte nur,
wenn die Ausgangslage 2024 als 2028 geführt wird.

*Skripte: `modell/pfad.py`. Dateien: `modell/parameter.toml`,
`daten/aggregate/referenz_gesamtkonzept.csv`, `pfad.csv`, `pfad_abgleich.csv`,
`pfad_sensitivitaet.csv`. Quellen der Eingaben unverändert Sekundärquellen, siehe v3.5.1.*

---

### v3.7 — Offene Punkte aus dem Chat geklärt, zweite Rekonstruktion

**Art der Änderung: MINOR** (Annahmen und offene Punkte durch Quellen ersetzt, eine neue
Rechnung). Keine Zahl des Modells ändert sich. Berichtigt werden Aussagen aus v3.5.1
und v3.6, siehe „Arbeitsfehler" unten. 5. Oktober 2026.

**Datenquelle.** Suche im Chat „Steuerkonzept von 2525 auf 3030 umstellen": Fragmente
der Originalskripte (`altschuld.py`), der Auftrag für die unabhängige Nachrechnung,
Seitentext, Tabellen. **Sekundärquelle**: die Originalskripte selbst wurden nicht
eingesehen, nur Teile ihres Codes und ihrer Ausgabe im Chat.

**Was geklärt ist**
- **B5, kein Widerspruch.** 8,94 % ist die A-Summe der Rahmenstruktur *mit* Verteidigung
  bei 2,50 % (Ziel 2035). Im Startjahr steht Verteidigung bei 1,40 %: A-Aufgaben 2028 =
  8,94 − 2,50 + 1,40 = 7,84 %; mit Zinsdienst 1,20 % ergibt das 9,04 %. 2035:
  8,94 + 1,55 = 10,49 %. Eine frühere Tabelle im Chat nennt genau diese
  Aufteilung (A-Aufgaben 7,84 und 8,94, Zinsdienst 1,20 und 1,55).
- **6,44 ist abgeleitet, keine Restgröße.** 6,44 = 3,75 + 0,77 + 0,74 + 0,30 + 0,30 +
  0,29 + 0,29 (die sieben A-Posten ohne Verteidigung) = 8,94 − 2,50. Die Spalte 2028 der
  Zeitpfad-Tabelle ist damit ein **unabhängiger** Test, nicht nur eine Kalibrierung.
- **B2, nachgerechnet.** Die Sensitivitätstabelle koppelt das nominale Wachstum an das
  reale: g_nominal = (1 + r) × (1 + 2,0 %) − 1. Die Zeile „1,0 % Zentralfall" rechnet
  also mit 3,02 % nominal, der Seitentext mit 3,0 % nominal und damit 0,980 % real.
  `modell/pfad.py` trifft alle zehn Werte der Tabelle (2035 und 2060, fünf Zeilen) auf
  höchstens 0,8 EUR und die Textwerte 512 und 707 auf 0,03 bzw. 0,5 EUR. Ohne die
  Kopplung weicht die Zeile 2,0 % um bis zu 20 EUR ab. Der Chat gibt die Rechenvorgabe
  selbst an („das reale Wachstum je Kopf ist also (1.03/1.02 - 1)").
  **Folge:** Seitentext (707 EUR) und Tabelle (712 EUR) sind zwei verschiedene Läufe
  mit 0,02 Punkten Unterschied im nominalen Wachstum, nicht ein Rechenfehler. Dass beide
  als „Zentralfall" auf derselben Seite stehen, bleibt ein Darstellungsproblem.
- **Obergrenze von A: Bezugsgröße geklärt.** 36 % beziehen sich auf den **Einzug von A**
  = 30,60 − 0,82 = 29,78 % des BIP. Gegenrechnung: 36 % × 29,78 = 10,72 % des BIP;
  geteilt durch 78,4 % Schuldenquote 13,7 % (Seitentext: 13,7 %); A 2028 mit 9,04 %
  geteilt durch 78,4 % ergibt 11,5 % (Seitentext: 11,5 %). Der Höchstbedarf von 10,49 %
  des BIP (2035) entspricht 35,2 % des Einzugs. Die ältere Angabe 40 % bezog sich auf
  eine überholte Fassung mit Steuerquote 27,91 % (10,49 / 27,09 = 38,7 %).
- **Territorialer Aufschlag: Einheit geklärt, nachgerechnet.** Einheit EUR je Kopf und
  **Jahr** (Startjahr, schmilzt über dreißig Jahre ab), nominal 2028 (die Rechnung nutzt
  die nominale BIP-Fortschreibung; ausdrücklich dokumentiert ist die Preisbasis nicht).
  `modell/aufschlag.py` ergibt +253 EUR (Frankreich) bis −726 EUR (Irland) gegen +254
  und −728 in Korrektur 44; Summe über alle Gebiete null. Die Abweichung von 1 bis 2 EUR
  liegt vermutlich an gerundeten Schuldenquoten (Summe 78,45 % gegen 78,4 %).
- **B3, überholt, nicht entschieden.** Beide Werte meinen 2028. 4.884 Mrd EUR nennt der
  frühe Audit (Band I, v3.0) als „amtlich fortgeschrieben", ohne Quelle für den Pfad.
  4.914,9 Mrd EUR ergibt sich aus Eurostat-Ist 2024 (4.329,0) mal 1,13535 (= 1,033 ×
  1,028 × 1,038 × 1,03) und ist seit v3.3 die Basis. Differenz 30,9 Mrd EUR = 0,63 %.
  Woher 4.884 stammt, bleibt unbekannt; die Basis ändert sich dadurch nicht.
- **B4, Sachstand geklärt, Entscheidung offen.** Das Klubmodell rechnet mit dem
  **BIP** Irlands: 561.940 Mio EUR (Eurostat `nama_10_gdp`, 2024) in der Länderliste, und
  der Seitentext nennt Irlands BIP je Kopf das 2,19-Fache des Klubschnitts (Nachrechnung:
  118.240 EUR gegen 54.120 EUR = 2,185, 2028). Die ältere Seitenfassung „Klub der Neun"
  rechnete die Dividendenkosten für Irland dagegen mit GNI\* (334,0 gegen 602,4 Mrd EUR,
  2025). Beide Bezugsgrößen stehen also im Konzept. **Größenordnung** bei Ersatz durch
  GNI\* (Annahme: Verhältnis 0,5545 aus 2025 gilt auch 2024): Klub-BIP 2024 um etwa
  250 Mrd EUR (2,1 %) niedriger, Schuldenquote 80,1 % statt 78,4 %, Dividende im
  Klubschnitt etwa 2 % niedriger (rund 496 statt 506 EUR 2028). Einfache Skalierung,
  keine Neurechnung der Anteile.
- **B6, präzisiert.** Der Seitentext nennt „10,8 Billionen EUR = 78,4 %". Das ist 78,4 %
  des **BIP 2028** (0,784 × 13.803 = 10.822 Mrd EUR). Der Eurostat-Stand 2024 beträgt
  9.537 Mrd EUR. Das Modell unterstellt damit, dass der Schuldenstand von 2024 bis 2028
  um 13,5 % in Euro wächst (Quote konstant), ab 2028 aber konstant bleibt, und dass das
  Auslaufen des Altbestands erst 2028 beginnt. Der Seitentext nennt kein Bezugsjahr.
  Sensitivität unverändert (v3.6).
- **Zwei Fassungen im Chat.** Eine ältere Zeitpfad-Tabelle (Dividende 8,52 %, 396 EUR
  Klub, 418 EUR Deutschland, Steuerquote 27,91 %) steht im selben Chat und ist
  überholt. Maßgeblich sind 30,6 % und die Tabelle in v3.6.

**Was neu ist:** `modell/aufschlag.py`, `daten/aggregate/laender_2024.csv` (Länderliste,
Sekundärquelle, an der Quelle zu prüfen), `aufschlag.csv`; in `pfad.py` der Abgleich der
Sensitivitätstabelle (jetzt 35 Referenzwerte); Parameter `obergrenze_a_anteil_einzug`
(30 Parameter); berichtigte Hinweise zu `a_ohne_verteidigung_zins_bip_2028`,
`b_fachaufgaben_bip_2028`, `dividende_de_monat_2060`, `wachstum_real_je_kopf`.

**Wodurch es auffiel.** Suche nach 8,94 und 9,04 im Chat; dabei erschien die Tabelle
mit 7,84 + 1,20. Die Abweichung der 0,0-Zeile der Sensitivitätstabelle (−13 EUR in 2060)
legte die Kopplung nahe.

**Beweiskraft.** Wie in v3.6: Rekonstruktion, Übereinstimmung ist kein Beweis für das
Original. Neu ist, dass dieselbe Struktur nun drei voneinander getrennte Tabellen trifft
(Zeitpfad, Sensitivität, Aufschlag) und dass die Kopplungsannahme aus dem Chat selbst
stammt und nicht aus meiner Anpassung. Die Kopplung wurde aber nach Sicht der Abweichung
getestet; ihre Wahl ist deshalb nur durch die zehn Treffer gestützt, nicht vorab festgelegt.

*Skripte: `modell/pfad.py`, `modell/aufschlag.py`. Quellen wie v3.6, Sekundärquelle Chat.*

---

### v3.8 — Vollständiges Logbuch und Originalskripte aus dem Export, Lückenaussage berichtigt

**Art der Änderung: MINOR** (Rekonstruktionen werden an Originalen geprüft, ein vollständiger
Logbuchband ersetzt eine unvollständige Abschrift). Keine Zahl des Modells ändert sich.
5. Oktober 2026.

**Datenquelle.** Paket `6001ff54-2828-export.zip`, vom Vorchat „Steuerkonzept von 2525 auf
3030 umstellen" aus dessen Ausgabeordner zusammengestellt (171 Dateien) und hier
hochgeladen. **Sekundärquelle** im Sinne von `CLAUDE.md`: Es ist das Material des Verfassers,
aber nicht amtlich. Die Eurostat-Werte darin sind feste Zahlen in `basis.py`, an Eurostat
nicht geprüft (die Shell erreicht `ec.europa.eu` nicht).

**Was neu im Repository liegt**
- `logbuch/Versionsgeschichte-TAX-2828.md` (Band I) ist jetzt die **Originaldatei**: 1.070 Zeilen,
  v0.1 bis v3.4, Korrekturen 1 bis 41. Vorher lag eine Abschrift bis v3.1 vor.
- `modell/rahmen/`: sieben Originalskripte des Rahmenmodells (`basis.py`, `pfad.py`, `final.py`,
  `tilgung.py`, `aufschlag.py`, `altschuld.py`, `kurve.py`), unverändert kopiert.
- `modell/vergleich_original.py` und `daten/aggregate/vergleich_original.csv`: Zweitrechnung
  (`modell/pfad.py`, `modell/aufschlag.py`) gegen die Originale.

**Prüfung der Logbuch-Abschrift.** Band II im Repository ist zeilengleich mit dem Original
(`diff`: 0 Zeilen Unterschied, SHA-256 `438a4cd8…`). Band I im Repository war bis v3.1 bis auf
einen Zeilenumbruch (Zeilen 664/665) gleich dem Original; es fehlten v3.2 bis v3.4 und die
Korrekturen 31 bis 41. Damit ist der in `HERKUNFT.md` genannte „ungeprüfte" Teil geprüft.

**Berichtigung der Lückenaussage.** Band II behauptet, die Einträge v3.2 bis v3.4 und die
Korrekturen 31 bis 41 seien verloren. Das ist falsch (Korrektur 47). Ich habe die Aussage in
`README.md`, `CLAUDE.md`, `HERKUNFT.md` und in Band III (v3.5.1 bis v3.7) übernommen, ohne den
Ausgabeordner des Vorchats prüfen zu können; das ist ein eigener Fehler (siehe Arbeitsfehler).

**Befunde aus dem Vergleich mit den Originalskripten**
1. **Zeitpfad bestätigt.** `final.py` liefert im Zentralfall für Deutschland 550 € (2028), 512 €
   (2035, Tiefpunkt) und 707 € (2060) bei 0,980 % realem Wachstum je Kopf (= 1,03/1,02 − 1);
   die Zweitrechnung trifft alle 33 Jahreswerte des Dividendenanteils innerhalb 0,01 Punkten.
2. **B2 gegen das Original bestätigt.** `tilgung.py` rechnet die Sensitivität mit
   g_nom = (1+g)·1,02 − 1; die Zeile „1,0 %" liefert 513 € (2035) und 712 € (2060). Die
   Abweichung 707/712 ist die Kopplung des nominalen an das reale Wachstum, wie in v3.7 vermutet.
3. **Mindestquote.** Original: 30,611 % ohne reales Wachstum (Bisektion auf `KOPF_DE`), 29,97 %
   in Preisen von 2028. Die Zweitrechnung nennt 30,616 %: sie skaliert 479 € mit 506/550 statt
   direkt mit `KOPF_DE`. Differenz 0,005 Punkte, Näherungsfehler der Zweitrechnung.
4. **Obergrenze von A.** `pfad.py`: Höchstbedarf 10,49 % (2035) geteilt durch 29,78 %
   (Einzug) = 35,2 %; „vertraglich" wird `round(35,2 + 0,8)` = 36 %. Die 36 % sind also eine
   **Setzung mit Aufschlag von 0,8 Punkten**, nicht abgeleitet. In v3.4 (Original) stand noch 40 %.
5. **Territorialer Aufschlag.** `aufschlag.py` liefert +254 (FR) bis −728 (IE) EUR je Kopf und
   Jahr, die Zweitrechnung +253 bis −726; die Differenz stammt wahrscheinlich aus den Einwohnerzahlen (Befund 6; nicht getrennt nachgerechnet).
   Das Skript druckt „null, wie gefordert", rechnet aber 0,0955 Mrd EUR, weil `D_START` dort
   auf den gerundeten Wert 78,4 gesetzt ist (berechnet: 78,445). Rundungsartefakt, kein Fehler im Verfahren.
6. **Einwohnerzahlen weichen ab.** Für acht Länder (ES, NL, IE, BE, AT, DK, SI, EE) liegen die
   Werte in `daten/aggregate/laender_2024.csv` um 0,004 bis 0,076 Mio (bis 0,16 %) über denen
   in `basis.py`; DE und FR sind gleich. Welche stimmen, ist ohne Eurostat-Zugriff nicht zu
   entscheiden. Für die Gesamtkonzept-Zahlen maßgeblich ist `basis.py`. Die Datei `laender_2024.csv`
   wird **nicht geändert**, solange die Quelle nicht geprüft ist.
7. **`altschuld.py` ist eine andere Methode als `aufschlag.py`.** `altschuld.py` bemisst den
   Beitrag je Kopf am Klubschnitt (+185 FR bis −531 EE), `aufschlag.py` am BIP des Gebiets
   (+254 FR bis −728 IE). Beide stehen in `modell/rahmen/`; der Gesamtkonzept-Wert stammt aus
   `aufschlag.py`. Dass die Spanne vom Bemessungsprinzip abhängt, steht bisher nirgends im Text.
   Die in `altschuld.py` gedruckte Zahl „Dokument nennt +364 bis −1.045" ist der Wert aus v3.4.
8. **Gegenprobe zur alten Quote.** Bei 27,91 % liegt die Dividende 2028 bei 418 € (DE, Preise
   2028) und unterschreitet 479 € in 25 Jahren (2028 bis 2052); ohne reales Wachstum in allen 33.
9. **Aktive Tilgung** (0,50 % des BIP, `tilgung.py`): Dividendenverzicht 25 € je Monat im
   Startjahr, kumuliert −5.859 € je Kopf bis 2050; Break-even nach 2070.
10. **Basis-Probe.** `basis.py` meldet selbst: Klub-BIP 2028 aus der Fortschreibung des Istwerts
    13.802,7 Mrd €, im Dokument 14.227 (Faktor 1,17024 der alten Kalibrierung, 3,07 % höher).
    Welche Beträge in `TAX-2828-Gesamtkonzept.docx` auf welcher Basis stehen, ist **noch nicht
    geprüft**; die Datei liegt im Export, aber noch nicht im Repository.
11. **v3.4 im Original.** Dort gilt Quote 27,91 %, Obergrenze 40 %, Dividende Klub 396 € (2028)
    und 941 € (2060), Gesamtlast 35,66 %. Die Quote 30,6 % gehört erst zu v3.5
    (Korrekturen 42 bis 46). Die „Rekonstruktion" in Band II schreibt sie v3.4 zu (Korrektur 48).

**Nicht gelesen.** `zahlen.py`, `pfad.json`, `zahlen.json`, `gesamtkonzept-bau.js`, das Gesamtkonzept
selbst und alle übrigen Pakete (Kern, Webseite, Dokumente, Einzelrechnungen, Uploads).

**Noch nicht ins Repository übernommen.** Eine Sammelkopie des restlichen Exports wurde in
dieser Sitzung vom Berechtigungsfilter abgelehnt und nicht umgangen. Offen ist deshalb, ob und
wie `modell/kern/`, `seite/`, `dokumente/`, `modell/rechnungen/` und das Manifest der Drittdateien
(SHA-256, ohne die Dateien) eingecheckt werden. Die Drittdateien (PDF, xlsx) gehören nicht hinein.

*Skripte: `modell/rahmen/*.py` (Original), `modell/vergleich_original.py`. Quelle: Export des Vorchats.*

---

### v3.9 — Übernahme des Exports, Einwohnerzahl berichtigt, Wegweiser

**Art der Änderung: MINOR** (Quelle ersetzt Annahme: Einwohnerzahl; neue Dateien kommen hinzu).
6. Oktober 2026. Auftrag des Verfassers: Dateien lesen und danach einchecken (Frage 1), Band II im
Projektraum berichtigen (Frage 2), übrige Entscheidungen nach meinem Ermessen (Frage 3).

**Bewegte Zahl.** Klub-Einwohner 2024: **255,1 → 254,8 Mio** (Parameter `klub_einwohner_2024`).
Folge: Mindestquote der Zweitrechnung 29,960 → 29,965 % (zentral) und 30,604 → 30,610 % (streng),
Original 29,966 und 30,611. Dividende Klub 2028: 505,4 → 506,0 € je Monat, wie im Gesamtkonzept.
Neuer Parameter `de_einwohner_2024` (83,516593 Mio). Keine Zahl des Gesamtkonzepts ändert sich.

**Wodurch es auffiel.** Das Gesamtkonzept (Abschnitt 9) nennt 254,8 Mio; die Summe der Einwohner in
`basis.py` ist 254.823.736. Logbuch Band I (v3.1) und mein Parameter nannten 255,1 Mio. Ursache der
Differenz im Logbuch nicht geklärt; ob sie Korrektur 49 wird, entscheidet der Verfasser (zusammen
mit B1). `daten/aggregate/laender_2024.csv` übernimmt seitdem die Einwohnerzahlen aus `basis.py`.

**Zweitrechnung angeglichen.** Die Mindestquote der Zweitrechnung rechnet wie das Original auf das BIP
je Kopf Deutschlands (`final.py`) statt über das Verhältnis 506/550. `vergleich_original.py` prüft jetzt
56 Größen (Einwohner, 33 Jahreswerte, Mindestquote zweifach, zehn Aufschläge), alle innerhalb der
Toleranz (Mindestquote 0,0009 Punkte, Aufschlag höchstens 1,5 €).

**Was neu im Repository liegt** (Quelle: Export des Vorchats; Sekundärquelle)
`modell/rahmen/zahlen.py`; `modell/kern/` (nationales Gesamtmodell); `modell/rechnungen/` (R1 bis R16,
ohne die Rechercheliste); `modell/audit/`; `seite/` (acht Sprachfassungen, zwei Builds, Seite zum Stand B);
`dokumente/` (Gesamtkonzept als PDF und Word, ältere Dokumente, Bauskript); `archiv/uploads-eigen/`;
`daten/herkunft/uploads-manifest.csv` (sieben Drittdateien mit Größe und SHA-256, ohne die Dateien);
`daten/aggregate/rahmen_original/` (zwei JSON-Ausgaben des Originals); `INDEX.md` und je Bereich eine
`LIESMICH.md`. Nicht eingecheckt: Drittdateien, OECD-Rohdaten, Rechercheliste (persönliche E-Mail-Adressen
von sechs externen Forschenden). Die Datei `.gitignore` bleibt unverändert.

**Gelesen und nicht gelesen.** Vollständig gelesen: Gesamtkonzept (PDF), `basis.py`, `pfad.py`, `final.py`,
`tilgung.py`, `aufschlag.py`, `altschuld.py`, `kurve.py`, `zahlen.py`, beide JSON-Dateien; vom Logbuch
Band II und III vollständig, von Band I der Eintrag v3.4, der Beginn von v3.2, die Korrekturen 31 bis 41 und
Abschnitt 7. Nur im Kopf gelesen: alle übrigen Python-Dateien (Docstring), `modell-2828.py` (Kopf), die
Seiten (Titel, externe Verweise), die ersten Zeilen der Word- und Markdown-Dokumente. Nicht gelesen:
Rechnungsergebnisse, Befunddateien, Quelltext der Seite im Einzelnen, `gesamtkonzept-bau.js`. Der
Hinweis in den `LIESMICH.md` gilt entsprechend. Durchsuchung nach Zugangsdaten und Adressen: nur
die Adresse `2828@archicrowd.de` der Seite und die Forscher-Adressen (ausgeschlossen) gefunden.

**Befunde beim Lesen des Gesamtkonzepts**
1. **B10 geschlossen.** Das Gesamtkonzept steht auf der korrigierten Basis (Klub-BIP 13.803 Mrd €,
   Aufkommen 16.575 € je Kopf, Dividende 6.072 €, Formel 3.602/12.636 €). Die Spalte „Dokument" in
   `pfad.py` bezeichnet die Vorfassung, nicht diese Datei.
2. **Wortlaut der Obergrenze.** Die Einleitung sagt, der Klub dürfe „höchstens 36 % des Aufkommens
   behalten", Abschnitt 1.2 „36 % dessen, was A einzieht". Das sind verschiedene Bezugsgrößen (30,60 gegen
   29,78 % des BIP; 11,0 gegen 10,72 % des BIP). Gerechnet ist die zweite (B13).
3. **B12: Deckung der Quote.** Das Gesamtkonzept nennt als Gegenfinanzierung „Verbrauch, CO₂, Boden und
   Unternehmen", rechnet sie aber nicht. Die Quote 30,6 % ist aus dem Versprechen von 479 € abgeleitet, nicht
   aus den Steuerpositionen aufgebaut. Das nationale Modell (Stand A) lieferte 27,91 % (Band I, v3.4).
4. **Dividendenversprechen.** Die Tabelle im Gesamtkonzept nennt 1,0 % realen Wachstum, die Rechnung
   0,980 % (3,0 % nominal, 2,0 % Preise). Bekannt aus B2; das Dokument sagt „1,0 %" und nennt
   daneben 707/512 € (Text) und 712/513 € (Tabelle).
5. **Veröffentlichte Seite.** `archicrowd.de` zeigt nach einem Abruf in dieser Sitzung den älteren
   Build (Tarif 0/9/16/21/26/28, Mehrwertsteuer 5/11/17/22/28), mit `noindex`. Kurzauszug des Abrufwerkzeugs,
   nicht Zeile für Zeile verglichen. Das Impressum der Seite nennt eine Person mit Namen.

**Projektraum.** Band I (vollständig), Band II (mit Berichtigungshinweis) und Band III sind im Projekt
„2525" unter `claude/` aktualisiert beziehungsweise neu angelegt; die Änderung erfolgte auf Weisung
des Verfassers. Der Projektraum wird nicht automatisch nachgeführt: nach jeder Version ist er neu
zu schreiben (Abweichung vom Wortlaut von `CLAUDE.md`, die das Repository als maßgeblich führt).

*Skripte: `modell/vergleich_original.py`, `modell/pfad.py`. Quellen: Export des Vorchats, Gesamtkonzept
vom 4. Oktober 2026.*

---

### v3.10 — Projektverwaltung: Bausteinregister, Aussagenregister, Schnittstelle für Dritte

**Art der Änderung: MINOR** (neue Rechnungen und Prüfungen, eine Annahme durch das Original ersetzt).
6. Oktober 2026. Auftrag des Verfassers: Überblick über alle Teile behalten, das Ineinandergreifen der
Bausteine sichern, Rechenwege prüfen und zusammenfassen, Datenverlust vermeiden.

**Bewegte Zahl.** `verteidigung_basis_cofog_2024`: **1,401 → 1,40 % des BIP**. Alle acht Originalskripte
und das Gesamtkonzept rechnen mit 1,40; die 1,401 stand nur im Logbuch. Wirkung rund 0,001 Punkte des BIP;
die Abgleiche bleiben innerhalb der Toleranz. Aufgefallen durch den neuen Konstantenvergleich.

**Neu**
- `modell/kennzahlen.py`: rund 160 benannte Größen aus den Originalskripten (`daten/aggregate/kennzahlen.csv`).
- `dokumente/aussagen.csv`, `modell/pruefe_aussagen.py`: 131 Zahlen des Gesamtkonzepts und der Seite zum
  Stand B mit Sollwert, Einheit, Toleranz und Kennzahl. Ergebnis: alle innerhalb der Toleranz, eine bekannt
  abweichend (A113, siehe B14). Die Sollwerte wurden von Hand aus der PDF übertragen: ein Tippfehler dort fiele
  auf, ein im Dokument und im Skript gleich falscher Wert nicht.
- `modell/pruefe_konstanten.py`: vergleicht die im Skript fest stehenden Konstanten der Originale mit
  `parameter.toml` (ast, ohne Ausführung). Die Originale führen dieselben Konstanten bis zu achtmal doppelt.
  `modell/rechnungen/pfad/dyn.py` (Verteidigungsziel 3,5 %) wird als veraltet gemeldet.
- `projekt/bausteine.csv` (19 Bausteine), `projekt/nahtstellen.csv` (11 Nähte), `projekt/pruefsummen.sha256`
  (Originale), `projekt/pruefe_projekt.py` (Register gegen Dateisystem, einheitlicher Modellstand, lückenlose
  Korrekturnummern, keine fremden E-Mail-Adressen, keine Rohdatenformate, Prüfsummen).
- `modell/alles.py`: ein Befehl für alle acht Stufen (letzter Lauf 8 von 8 ohne Fehler).
- `schnittstelle/` (Entwurf Mikrosimulation, Ergebnisformat, Formprüfung), `beitraege/`, `CONTRIBUTING.md`,
  `CITATION.cff` (Autor und Projektverantwortlicher: Arndt Hermann), `LIZENZ-VORSCHLAG.md` (keine Lizenz
  festgelegt, keine Rechtsberatung).

**Befunde aus dem Vorchat** (nur Suche in den Textstellen; Sekundärquelle, der Chat wurde nicht befragt)
1. **B12 bestätigt.** Der Chat nennt 30,6 % ausdrücklich abgeleitet (Quote, bei der die Dividende 479 EUR hält).
   In v3.1 steht 31,20 % Bedarf gegen 27,91 % Erhebung (Lücke 3,29 Punkte). Eine Aufstellung, wie die
   Steuerpositionen 30,6 % aufbringen, wurde nicht gefunden.
2. **B9 teilweise geklärt.** Chat-Code: Höchstbedarf 2035 = 35,2 % des Einzugs, „Deckelung 36 %". Der Abstand
   von 0,8 Punkten ist die Aufrundung auf volle Prozent; eine Begründung als Sicherheitsabstand steht nicht dabei.
3. **B7 Quelle gefunden.** 255,1 Mio stammen aus `modell/rechnungen/rahmen/daten.py` (v3.1), 254,8 Mio aus
   `basis.py` (v3.5) und dem Gesamtkonzept. Warum acht Länder abweichen, sagt der Chat nicht.
4. **B14 neu.** Gesamtkonzept und Chat: Steuern 25,95 + Sozialbeiträge 14,88 = 40,83, genannt wird 40,76.
   Differenz 0,07 Punkte (rund 10 Mrd EUR), ungeklärt. Die Entlastung von 2,41 Punkten bezieht sich auf 40,76.

**Soll der Vorchat nochmals befragt werden?** Ja, gezielt und mit Verlangen nach Fundstelle (Datei, Zeile):
B9 (Begründung des Aufschlags), B7 (Abrufdatum), B12 (gibt es eine Aufbaurechnung der Quote?), B14 (Herkunft
von 40,76), B8 (Wahl der BIP-Bemessung). Der Vorchat hat sich schon einmal geirrt (Korrektur 47) und bleibt
Sekundärquelle, bis eine Datei die Antwort belegt. Entscheidungen des Autors (B4, B6, mittlere Tarifstufen)
kann er nicht treffen.

*Skripte: siehe oben. Quellen: Gesamtkonzept vom 4. Oktober 2026; Vorchat (Sekundärquelle).*

---

### v3.11 — Korrektur 49 (Einwohnerzahlen), B14 geschlossen, B8 geklärt

**Art der Änderung: PATCH** (Eingangsdaten der Zweitrechnung korrigiert; Originalskripte und Gesamtkonzept unverändert).
6. Oktober 2026. Auftrag des Verfassers: notwendige Korrekturen ausführen, kleine Fehler begradigen und runden.

**Bewegte Zahl.** `klub_einwohner_2024`: **254,8 → 255,061 Mio**; acht Länderwerte in `laender_2024.csv` ersetzt
(ES, NL, IE, BE, AT, DK, SI, EE). Datenquelle: Eurostat `demo_gind`, Indikator AVG, 2024, zehn Staaten einzeln am
6. Oktober 2026 abgerufen (Web-Abruf, Antwort maschinell gelesen, an der Quelle zu prüfen). Aufgefallen durch den Hinweis des
Vorchats (Sekundärquelle) und anschließenden Abruf. Alle zehn Werte stimmen mit `daten.py` überein; `basis.py` weicht bei acht ab
(DE und FR gleich). Die Summe steigt um 0,24 Mio; die Kopfbeträge sinken um 0,09 %.
`alles.py`: 8 von 8 Stufen ohne Fehler; die Einwohnerzeilen in `vergleich_original.csv` weichen gegen `basis.py` ab (gemeldet, informativ).

**Bewusst nicht geändert.** `modell/rahmen/basis.py` (Prüfsumme) und das Gesamtkonzept rechnen weiter mit 254,8 Mio.
Gemäß Rundungsvorgabe des Verfassers gelten die Abweichungen des Konzepts (Formel 3.602/12.636 statt etwa 3.599/12.625; Dividende
505,5 gegen 506 EUR je Monat) als kleine Fehler; sie sind hier offen benannt und werden bei der nächsten Überarbeitung des Konzepts
neu gerechnet. Die Aussage A121 prüft das Konzept und bleibt bei 254,8.

**Weitere Einträge.**
- **B14 geschlossen (keine Korrektur).** 40,76 % ist das Eurostat-Aggregat `D2_D5_D91_D61_M_D995`; die Posten summieren sich
  BIP-gewichtet auf 40,82 (eigene Nachrechnung: 25,947 + 14,877 = 40,823 gegen 40,760, Differenz 0,063). Dänemark meldet
  D995 = 0,3 % des BIP (Eurostat `gov_10a_taxag`); für die übrigen Länder nicht abgerufen, ein Rest ist Rundung der Posten auf eine
  Nachkommastelle. Es fehlt im Gesamtkonzept eine Fußnote; Aussage A113 bleibt „bekannt".
- **B8 geklärt.** `altschuld.py` ist laut Vorchat ein verworfener erster Versuch; die BIP-Bemessung folgt aus der Finanzierung nach
  BIP-Anteil (Gesamtkonzept Abschnitt 5). In `modell/LIESMICH.md` als überholt gekennzeichnet. Sekundärquelle, aus dem Konzepttext
  nachvollziehbar.
- **B9.** Die Obergrenze 36 % ist eine Aufrundung (35,2 + 0,8, `pfad.py`). Nach Angabe des Vorchats (Tabelle nicht nachgerechnet)
  trägt sie Einzelabweichungen und deren Häufung (36,0 %), nicht aber 3,5 % Verteidigung (38,6 %). Entscheidung des Autors.
- **B12.** Nach Angabe des Vorchats gab es nie eine Aufbaurechnung der Quote; sie entsteht über das Dividendenversprechen. Lücke zum
  nationalen Modell 2,69 Punkte (rund 371 Mrd EUR, nicht nachgerechnet). Wichtigste offene Rechnung.
- **Berichtigung zu Band III.** Die wiederholte Aussage „die Shell erreicht ec.europa.eu nicht" gilt für die Shell, nicht für das Web-Abrufwerkzeug.
  Eurostat-Abrufe sind je Land und Dimension einzeln möglich (Sammelabrufe lieferten heute erneut nur ein Land).

*Skripte: `modell/alles.py`. Quellen: Eurostat `demo_gind`, `gov_10a_taxag`; Vorchat (Sekundärquelle), Dokument `Antworten-B7-B8-B9-B12-B14.md` im Projektraum.*

---

### v3.12 — Gesamtrechnung, Entscheidungen, neue Fassung des Gesamtkonzepts, Lizenz

**Art der Änderung: MAJOR** (Quote, Dividende und Text des Gesamtkonzepts ändern sich).
6. Oktober 2026. Auftrag des Verfassers: Lizenzvorschlag angenommen; offene Entscheidungen im Sinne des
Konzepts treffen; Gesamtrechnung ausführen; Gesamtkonzept mit den rechnerischen Erkenntnissen aktualisieren.

**Bewegte Zahlen** (Fassung 4. Oktober → Fassung 6. Oktober 2026; Klub, Preise 2028)

| Größe | vorher | jetzt | Ursache |
|---|---|---|---|
| Steuerquote | 30,6 % | **30,8 %** | Auslauf ab 2024 (B6) und strenge Lesart des Kriteriums (Korrektur 51) |
| effektiver Zins 2024 | 1,53 % (146 Mrd EUR) | **1,90 %** (180,9 Mrd EUR) | Korrektur 50 |
| Zinsdienst 2028 | 1,20 % des BIP | **1,74 %** (240 Mrd EUR) | Korrektur 50 und B6 |
| A 2028 | 9,04 % | **9,58 %** | ebenso |
| Dividende Klub 2028 / 2035 / 2060 | 506 / 472 / 651 EUR | **490 / 479 / 662 EUR** | ebenso |
| Dividende Deutschland 2028 / Tiefpunkt / 2060 | 550 / 512 / 707 EUR | **533 / 521 / 720 EUR** | ebenso |
| Formel je Einwohner / je Kind | 3.602 / 12.636 EUR | **3.599 / 12.625 EUR** | Korrektur 49 |
| Obergrenze von A | 36 % (Setzung) | **36 %** (abgeleitet, berechnet 35,1 %) | B9 |
| Entlastung | 2,41 Punkte | **2,21 Punkte** (305 Mrd EUR) | höhere Quote |
| größter Aufschlag / größte Entlastung | +254 FR / −728 IE | **+367 FR / −1.053 IE** EUR je Kopf und Jahr | Zinssatz 2028 2,22 statt 1,53 % |

Datenquellen: Eurostat `gov_10a_main` (D41PAY, S13, 2024, neun Staaten einzeln am 6. Oktober 2026 abgerufen, Antworten
maschinell gelesen, an der Quelle zu prüfen; Belgien vorläufig; **Estland geschätzt 0,2 Mrd EUR**, Abruf an Ratenbegrenzung
gescheitert); `demo_gind` (v3.11); übrige Eingänge aus `basis.py` (Abrufe 2. bis 4. Oktober, nicht erneut geprüft).

**Neu**
- `modell/gesamtrechnung.py` mit `modell/gesamtrechnung.toml`: eine Rechnung für alle Zahlen des Konzepts. Formeln der
  Originale; **Selbstprüfung**: mit den alten Eingängen trifft sie `final.pfad()` in allen 33 Jahren exakt. Ergebnis
  `daten/aggregate/gesamtrechnung.json`, `gesamtrechnung_pfad.csv`, `gesamtrechnung_obergrenze.csv`, `deckung_quote.csv`.
- `daten/aggregate/zinsausgaben_2024.csv` (Aggregat, Quelle je Zeile).
- `dokumente/werkzeuge/gesamtkonzept-bau.js` liest die Zahlen aus der JSON-Datei; im Text steht keine Zahl mehr von Hand.
  Doppelter Titelblock der alten Fassung entfernt. Neue Fassung `dokumente/TAX-2828-Gesamtkonzept.{docx,pdf}` (12 Seiten);
  alte Fassung nach `dokumente/archiv/TAX-2828-Gesamtkonzept-2026-10-04.{docx,pdf}` verschoben, Prüfsummen deshalb
  bewusst mit `--aktualisieren` auf die neuen Pfade gesetzt (Inhalt unverändert).
- `modell/pruefe_konzept.py`: sucht 27 Kernzahlen in der Schreibweise des Dokuments im PDF-Text und meldet veraltete
  Werte. Negativtest: die alte PDF schlägt 29-fach an.
- `LICENSE` (MIT, Skripte), `LICENSE-DOKUMENTE.md` (CC BY 4.0), `LIZENZ.md` (vorher `LIZENZ-VORSCHLAG.md`), `CITATION.cff`.
- `parameter.toml` bleibt die Basis der Fassung vom 4. Oktober (Regression); Aussagenregister ebenso.

**Entscheidungen des Bearbeiters im Auftrag des Verfassers** (im Sinne des Konzepts; jede ist ein Parameter oder ein Satz
im Bauskript und kann zurückgenommen werden)

| Punkt | Entscheidung | Begründung |
|---|---|---|
| B1 Dividendenreihe ohne Bezug | als Korrektur 52 geführt | Fehler offen führen |
| B2 zwei Zentralfälle | ein Zentralfall: 3,0 % nominal = 0,98 % real; Tabelle mit Zeile 0,98 % | eine Rechnung, eine Zahl |
| B4 Irland BIP oder GNI* | BIP, im Text begründet; Größenordnung GNI* (−2 %) genannt | A's Einnahmen sind ein Anteil am BIP; Steuern knüpfen am Ort der Wertschöpfung an |
| B6 Ausgangslage | Auslaufen des Altbestands ab 2024; Schuldenquote 2028 = 78,4 % als Annahme, Sensitivität 82 % | der Zins von 2024 ist ein Stand von 2024; Vorsicht (Abschnitt 8 des Konzepts) |
| B9 Obergrenze | Regel: höchster Bedarf im Zentralfall und in jedem einzelnen Finanzierungsrisiko (Zielzins 2,78 %, Wachstum 1,5 %, Schuld 82 %), auf volle Prozent aufgerundet → 36 % | trägt alle Einzelrisiken (bis 35,7 %), nicht deren Häufung (36,7 %) und nicht 3,5 % Verteidigung (38,5 %); das verlangt eine Vertragsänderung |
| B13 Bezugsgröße | überall „dessen, was A einzieht" | einheitlich |
| Tarifstufen | 0/9/16/21/26/28 % | einzige durchgerechnete Fassung (nationales Modell); 9/19/24/27 nie gerechnet; vorläufig bis zur Mikrosimulation |
| Quotenregel | strenge Mindestquote, auf 0,1 aufgerundet | Abrunden bräche das Versprechen |
| Reihenfolge | Mikrosimulation erst nach Prüfung der Aggregate (Vorgabe des Verfassers) | |

**B12: Deckung der Quote.** Erstmals gerechnet, auf deutscher Basis: das nationale Modell (Kern, Stufe 50 %) ergibt
27,91 % der Modellbasis, mit den gesondert ausgewiesenen Bausteinen (Vermögensteuer, Subventionsabbau, CO₂-Pfad) 29,03 %,
mit der Bodenwertabgabe dieses Entwurfs (0,82 statt 0,48) 29,85 %. **Lücke zur Quote 30,8 %: 0,95 Punkte**, auf den Klub
übertragen rund 131 Mrd EUR (2028, nominal). Annahmen: Dividende einkommensteuerpflichtig wie im Kern; deutsche
Steuerstruktur stellvertretend für den Klub (nicht zutreffend, Dänemark etwa hat kaum Sozialbeiträge und 31 % D5); Basis 4.200
Modell-Mrd mit den bekannten Kalibrierfragen (Korrekturen 26, 42). Der Vorchat nannte 2,69 Punkte (Kern ohne Bausteine);
die Bausteine standen im Kern gesondert und sind hier mitgezählt. Im Konzept als Abschnitt 7.1 und als wichtigste offene
Rechnung geführt.

**Unabhängige Prüfung.** Ein getrennter Prüfagent hat die Kernzahlen ohne Import der Gesamtrechnung nachgerechnet
(alle bestätigt) und den Text gelesen. Befunde und Umgang:
1. *Fehler:* Die strenge Ableitung des Originals hält den Kopfbetrag fest, lässt die Schuld aber mit 3 % nominal
   schrumpfen; „real kein Wachstum" heißt nominal 2 %. In stimmiger Lesart 30,764 % statt 30,651 %. **Übernommen**
   (Korrektur 51), Quote 30,8 %; die Tabellenzeile 0,0 % liegt jetzt über 479 EUR (481 EUR 2035).
2. „für jeden gleich" gegen „Kinder zur Hälfte": Text präzisiert, Beträge als Schnitt je Einwohner bezeichnet.
3. „größter Aufschlag 20,3 %" war die Entlastung Irlands: getrennt ausgewiesen (Frankreich +7,1 %, Irland 20,3 %).
4. Die Quote hängt am Auslauf, nicht am Zinsniveau (Höchstjahr 2035 hat ohnehin 2,5 %); Änderungsabsatz präzisiert, der
   aussagelose Risikofall „Restlaufzeit 5 Jahre" entfernt.
5. „jeder Wert einzeln abgerufen" zu pauschal: Herkunft je Datengruppe benannt.
6. und 7. Deutschland-Werte und Preisbasis gekennzeichnet (25 EUR, 49 EUR; 240 und 131 Mrd EUR 2028 nominal).
8. „86 % der kommunalen Aufgaben" nicht herleitbar: Zahl gestrichen.
9. und 10. Verteidigungsbasis belassen (DE-COFOG 1,4 % steht in `daten.py`); „Wie viel", „Gemeinschaften" statt „Communities".
Einschätzung des Prüfers zur Plausibilität der Zinsausgaben (aus eigenem Wissen, nicht an der Quelle): plausibel; 146 Mrd
waren eher zu niedrig.

**Nicht neu gebaut:** Seite zum Stand B (`seite/rahmenstruktur-seiten/`, zeigt 506/472/651), Webseite Stand A.

*Skripte: `modell/gesamtrechnung.py`, `modell/pruefe_konzept.py`, `dokumente/werkzeuge/gesamtkonzept-bau.js`, `modell/alles.py`.
Quellen: Eurostat `gov_10a_main`, `demo_gind`; nationales Modell `modell/kern/modell-2828-ergebnisse.txt`.*

---

### v3.13 — Kurzfassung des Gesamtkonzepts (zwei Seiten)

**Art der Änderung: MINOR** (neues Dokument, keine Rechnung geändert). 6. Oktober 2026.
Auftrag des Verfassers: Kurzform auf zwei Seiten mit klarer Erzählung für Laien, anknüpfend an die alte Webseite
(Komplexität, blockierte Verwaltung, Arbeit höher belastet als Kapital und Maschinen, neues Grundsystem mit gemeinsamem
Dach, „95 % haben mehr"), danach die neuen Regeln und eine Erklärung zur offenen Entwicklungsarbeit.

**Bewegte Zahl:** keine. Neu in `gesamtrechnung.toml` (nur durchgereicht, mit Quelle): Abgabenkeil Deutschland 47,9 %
und OECD-Schnitt 34,9 % (OECD, Taxing Wages 2025, Tabelle 3.1, 2024, Alleinstehende ohne Kinder, Durchschnittslohn;
über die OECD-Seite gelesen, maschinell zusammengefasst, an der Quelle zu prüfen), Abgeltungsteuer 26,375 %
(§ 32d EStG mit Solidaritätszuschlag), Anteil mit mehr Geld 95 % (Gruppenschätzung Stand A, `modell/kern`, Abschnitt F).

**Neu:** `dokumente/werkzeuge/kurzfassung-bau.js`, `dokumente/TAX-2828-Kurzfassung.{docx,pdf}` (zwei Seiten, alle Zahlen
aus `gesamtrechnung.json`); `pruefe_konzept.py` prüft zehn Kernzahlen und die Seitenzahl der Kurzfassung.

**Wo die Kurzfassung bewusst vorsichtiger ist als der Auftrag**
- „95 % haben später mehr in der Tasche": als **Gruppenschätzung des nationalen Modells** ausgewiesen. Sie stammt aus
  Stand A (Quote 27,91 %, Dividende 515 EUR je Erwachsenem), ist ohne Mikrosimulation entstanden und für Stand B nicht neu
  gerechnet. Als Tatsache stünde sie nicht im Text, solange sie sich nicht prüfen lässt.
- „Einkommen aus Arbeit höher besteuert als Kapitalerträge und maschinelle Gewinne": belegt mit dem Abgabenkeil (47,9 %)
  gegen die Abgeltungsteuer (26,4 %) und dem Umstand, dass Sozialbeiträge nur auf Arbeit anfallen. Nicht behauptet: dass
  Unternehmensgewinne insgesamt niedriger belastet seien; bei ausgeschütteten Gewinnen kommt die Unternehmensbesteuerung hinzu.
- „urwaldartig": als Bild in der Erzählung, ohne Zahl; keine unbelegten Superlative.
- „parteilos": als Selbstbeschreibung des Projekts und als Einladung formuliert.
- Das Repository ist privat; „öffentliches Logbuch" ist deshalb ersetzt durch „mit der Veröffentlichung zugänglich".
- Dividende: der Klubschnitt (490 EUR je Einwohner, Preise 2028), nicht der deutsche Wert (siehe B17).

*Skripte: `dokumente/werkzeuge/kurzfassung-bau.js`, `modell/pruefe_konzept.py`. Quellen: OECD Taxing Wages 2025; § 32d EStG;
nationales Modell (Stand A).*

---

### v3.14 — Datenzugang für Dritte (Menschen und KI-Agenten)

**Art der Änderung: MINOR** (neue Zugangsdateien und Prüfungen; Ergebnis der Rechnung unverändert). 7. Oktober 2026.
Auftrag des Verfassers: eine Sammlung von Informationen, mit denen Dritte, Menschen oder KI-Agenten, Zugriff auf die
nötigen Daten bekommen, um alle Bestandteile des Konzepts zu prüfen und weiterzubearbeiten.

**Bewegte Zahl:** keine. `gesamtrechnung.json` ist vor und nach der Umstellung schlüsselgleich und wertgleich (geprüft).

**Neu**
- `DATENZUGANG.md` (für Menschen): Zugang, Weg von der Quelle zum Dokument, Prüfen in vier Schritten, gesperrte Daten,
  Weiterbearbeiten, Begriffe. `AGENTS.md` (für KI-Agenten): Lesereihenfolge, Befehle, Invarianten, Abrufregeln,
  Kennzeichnung, Rückgabeformat.
- `daten/quellen.csv`: 21 Quellen mit Herausgeber, Datensatz, Verwendung, Datei, Status, Zugang und Weitergaberecht.
- `modell/eingangswerte.py` → `daten/aggregate/eingangswerte.csv`: 125 Eingangswerte, je amtlichem Wert eine Eurostat-URL
  (ein Land, eine Größe); `--abrufen` gleicht mit Netzzugang alle Werte ab (in der Projektumgebung nicht ausführbar, Shell ohne Netz).
- `projekt/manifest.py` → `projekt/manifest.json`: maschinenlesbare Projektkarte; prüft Quellen-IDs und alle in den
  Zugangsdateien genannten Dateien.
- `dokumente/werkzeuge/package.json` (docx 9.7.1) für reproduzierbares Bauen der Dokumente.
- `alles.py` um zwei Stufen erweitert (Eingangswerte, Projektkarte).
- Feste Rechengrößen aus `gesamtrechnung.py` nach `gesamtrechnung.toml` verlegt (Verteidigung 1,40 und 2035, Wachstum 3,0,
  Preise 2,0, Last heute 40,76, Steuern 25,95, Sozialbeiträge 14,88, Gesundheit 7,75), je mit Quelle und Status.
- **Gesundheit 7,75 % nachgerechnet:** BIP-gewichteter COFOG-Wert GF07 (S13, 2024) der zehn Staaten = 7,750. Die Herkunft
  galt in Band I als offen. Ebenso Verteidigung 1,40 = GF02 gewichtet (1,4006).

**Externer Test.** Ein getrennter Prüfagent hat nur mit `AGENTS.md` begonnen. Ergebnis: Einstieg gelingt, `alles.py`
läuft, Zins und Einwohner lassen sich lückenlos bis zur Quelle verfolgen, die Dividende nur teilweise (Posten der
Ebenen A und B, Bodenwertabgabe, Kinderanteil, Fortschreibungsfaktor ohne Abrufadresse, siehe B19). Zwölf Befunde,
eingearbeitet: Stufenzahl, Lizenzverweis, Hinweis „alles.py schreibt", feste Größen ins Parameterfile, fehlerhafte
Spalte in `laender_2024.csv` entfernt, Status „gelesen" statt „belegt" für die OECD-Werte, Abschnitt 7 nachgeführt,
irreführende Schlusszeilen zweier Stufen, `package.json`, nicht gemeldeter Wert (Estland D91) ausdrücklich geführt.
Drei Abrufformen getestet (nama_10_gdp, gov_10dd_edpt1, gov_10a_exp für DE): alle eindeutig.

**Befund für B15: Revision des deutschen BIP.** Eurostat meldet seit dem 6. Oktober 2026 für Deutschland ein BIP 2024 von
4.386.940 Mio EUR (vorläufig; maschinell gelesen am 7. Oktober 2026), das Modell rechnet mit 4.328.970 (+1,34 %).
Schuldenquote (62,2) und Verteidigung (1,4) stimmen. Grobe Wirkung (nicht gerechnet): Klub-BIP 2024 +0,5 %. Nicht übernommen,
weil die übrigen neun Länder nicht neu abgerufen sind und ein gemischter Datenstand schlechter wäre als ein einheitlich
älterer. Vorgehen: alle zehn BIP-Werte, Schuldenquoten und Zinsausgaben in einem Durchgang neu abrufen, dann neu rechnen;
bestätigt sich die Abweichung, als Korrektur 53 führen (Ursache: Revision, kein Übertragungsfehler).

*Skripte: `modell/eingangswerte.py`, `projekt/manifest.py`, `modell/alles.py`. Quellen: Eurostat (Abrufformen), Register.*

---

### v3.15 — Neue deutsche Webseite zum Stand B

**Art der Änderung: MINOR** (neue Seite; Rechnung um Reihen für die Seite ergänzt, keine bisherige Zahl bewegt). 7. Oktober 2026.
Auftrag des Verfassers: die Webseite aktualisieren, zunächst deutsch, unter strenger Beachtung der vorhandenen Gestaltung;
kompakt und einfach; neue Elemente gut darstellen, bisherige aktualisieren oder zur Disposition stellen; anschauliche,
spielerisch bedienbare Elemente; keine technischen Details und keine Klarstellungen zu Ungenauigkeiten; Hinweise auf
erfolgreiche Erfahrungen in anderen Ländern.

**Neu:** `seite/stand-b/de.html` (gebaut mit `seite/werkzeuge/seite_bau.py`, alle Zahlen aus `gesamtrechnung.json`; das
Stylesheet wird beim Bau wörtlich aus der veröffentlichten Seite übernommen und nur ergänzt), `seite/stand-b/QUELLEN.md`.
In `gesamtrechnung.py`: Dividende je Erwachsenem und je Kind (Klubschnitt je Einwohner / (1 − k/2), k = Anteil
Minderjähriger 16,67 %, Annahme aus dem nationalen Modell) → **535 EUR je Erwachsenem, 267 EUR je Kind** (2028, Preise 2028);
Reihen 2028–2060 je Wachstumsfall und die Anteile von Dach und Dividende für die Grafiken. `pruefe_konzept.py` prüft sechs
Kernzahlen im Quelltext der Seite.

**Aufbau der Seite:** Kopf mit drei Kennzahlen; „Zu komplex …" mit belegten Werten (Abgabenkeil, Abgeltungsteuer, fünf
Ebenen, keine Beiträge auf Maschinen); „Zwei Ebenen, ein Dach" mit Schaubild und Regler „Wohin fließen 100 € Steuern"
(2028–2060, mit Obergrenze); elf Bausteine; Rechner (Einkommensteuer nach Tarif, Dividende des Haushalts); Gemeinderechner
(Einwohner, Kinderanteil, Verwaltungsanteil → Budget und Dividendenplus); Zeitpfad der Dividende mit drei Wachstumsfällen;
fünf Sicherungen des Dachs; sechs Länderbeispiele (Estland, Dänemark, Schweiz, Alaska, Baden-Württemberg, Neuseeland);
Klub mit Einwohnern der zehn Staaten und Zeitleiste; „Offen entwickelt" mit Kurzfassung und Gesamtkonzept.

**Zur Disposition gestellt und entfallen:** Vergleich „heute gegen 28:28" je Haushalt und die zehn Musterhaushalte (Stand A;
für Stand B nicht gerechnet, weil die Finanzierung der Gesundheit außerhalb des Steuertopfs je Haushalt nicht festgelegt
ist), „Zwei Zukünfte" (Pfade des nationalen Modells), Haushaltsregeln des nationalen Modells, Länderdividenden je Land
(Stand A; im Stand B gilt eine Dividende), Kasten Irland, Belegstand-Tabelle, Anhang mit Quelltexten (ersetzt durch
„Offen entwickelt"). Die Einschränkungen stehen weiter im Gesamtkonzept und im Logbuch, nicht auf der Seite.

**Bewusst beibehalten:** der Hinweis „* Schätzung des Projekts" bei „über 95 %" (eine Zeile). Ohne ihn stünde eine
ungeprüfte Zahl als Tatsache auf der Seite.

**Geprüft:** Darstellung bei 1280 und 390 Pixel Breite; Bedienelemente automatisch getestet (Regler, Schaltflächen,
Rechenwerte: Steuer bei 80.000 EUR 13.389 EUR; Dividende 2060 für zwei Erwachsene und zwei Kinder 2.168 EUR je Monat;
Verwaltung auf 5,8 % → +46 EUR); keine Skriptfehler; fehlende Ressourcen nur die Schriftdateien (`fonts/`, liegen auf dem Server).

**Korrektur 53** (siehe Abschnitt 4): Die veröffentlichte Seite nennt für Estland ab 2026 einen Satz von 24 %; es bleiben 22 %.

*Skripte: `seite/werkzeuge/seite_bau.py`, `modell/gesamtrechnung.py`, `modell/pruefe_konzept.py`. Quellen: `seite/stand-b/QUELLEN.md`.*

---

### v3.16 — Webseite: Überarbeitung nach Durchsicht des Verfassers, Möglichkeitsraum

**Art der Änderung: PATCH** (Text und Bedienelemente der Seite; keine Zahl der Rechnung bewegt). 7. Oktober 2026.

**Umgesetzt nach Vorgabe des Verfassers:** „keine Sozialabgaben" aus Kopf und Kennzahl entfernt; „sichert die gemeinsamen
Interessen"; Leitzeilen „Das heutige System:" und „Das Konzept:" in großer Schrift; „frustriert"; Abgabenkeil als
Durchschnitt in Deutschland ausgewiesen (der OECD-Schnitt bleibt als Vergleich, damit die Aussage stimmt); „Gelder und
Aufgaben werden hin und her verwaltet, Ziele nicht erreicht"; im Schaubild „Steuerbeitrag" und „mindestens 64 % gehen weiter
an die Gemeinde" (64 = 100 − Obergrenze 36; „mindestens", weil das Dach meist weniger braucht, 2028 rund 32 %); neuer Kasten
„Warum eine Dividende?" (Rückfluss aus gemeinsam geerbtem Fortschritt und Automatisierung, Ausgleich der Umbauaufgaben);
Texte zu Einzelnem, Gemeinde (Mitgliedschaften in Kreisen und Verbünden) und Dach (Mehrheit der Mitglieder); Regler startet
2033; Zeitpfad-Text „bis 2035 müssen alte Fehler gekittet werden …" (im Auftrag stand „bis 2025"; gemeint ist der Tiefpunkt
2035, so umgesetzt); Beispiele Baden-Württemberg und Neuseeland entfernt; Abschnitt „Ein Klub mit Raum zum Wachsen" mit
wählbaren Staaten (31 europäische und Kanada), Schwelle Vereinigte Staaten, Vorwahlen und Kästen zu Großbritannien,
Kanada und „Sechs genügen".

**Neu:** `daten/aggregate/moeglichkeitsraum.csv` (33 Zeilen: zehn Klubstaaten aus `laender_2024.csv`, 21 Staaten aus der
Möglichkeitsraum-Seite des Vorchats als Sekundärquelle, Kanada nach Statistics Canada 2025, Schwelle USA). Quellen in
`seite/stand-b/QUELLEN.md`.

**B17 präzisiert (Frage des Verfassers: gleiche Dividende überall oder das halbe Existenzminimum am Wohnort?).**
Drei Lesarten, Dividende je Erwachsenem 2028 (Preise 2028), eigene Rechnung:
1. *Gleicher Eurobetrag im ganzen Klub* (jetziger Text): 535 EUR überall. Einfach, aber ungleiche Kaufkraft (in Estland viel
   mehr wert als in Dänemark) und Anreiz, von der Dividende in günstige Regionen zu ziehen.
2. *Gleicher Anteil am örtlichen BIP je Kopf* (so rechnet `final.py` für Deutschland): DE 582, FR 479, ES 366, NL 695, BE 587,
   AT 604, DK 751, SI 356, EE 326, **IE 1.168 EUR**. Das irische BIP (Konzernbuchungen) verzerrt diese Lesart; ungeeignet.
3. *Halbes Existenzminimum am Wohnort* (Vorschlag des Verfassers): gleiche Kaufkraft statt gleicher Eurobetrag. Für einen
   Klub braucht es ein einheitliches Maß; nationale gesetzliche Existenzminima sind politisch gesetzt und schwer vergleichbar.
   Neutraler wäre ein Klubwert, der mit dem Preisniveau des Wohnlandes gewichtet wird (Eurostat, Preisniveauindizes
   für den Konsum). Umzugsregel: Anspruch auf den neuen Satz erst nach einer Wartezeit mit Wohnsitz und Steuerpflicht
   (Vorbild Alaska: ein volles Kalenderjahr Wohnsitz). Rechnerisch nicht umgesetzt; braucht die Preisniveaus der zehn
   Staaten (Abruf) und eine Entscheidung, ob auch die Formel der Gemeinden nach Preisniveau gewichtet wird.
Entscheidung des Verfassers. Bis dahin nennt die Seite die Dividende im Klubschnitt und behauptet keine Gleichheit mehr
(„dieselbe Dividende" im Klubabschnitt entfernt).

*Skript: `seite/werkzeuge/seite_bau.py`. Quellen: `seite/stand-b/QUELLEN.md`, Statistics Canada, EAD.*

---

### v3.17 — Autorschaft Initiative 28:28, Preisniveaus und Ländervarianten (B17), Grafiken der Webseite

**Art der Änderung: MINOR** (neue Rechnung ohne Wirkung auf die geltende Quote; Texte und Seite). 7. Oktober 2026.

**Autorschaft.** Auf Wunsch der Initiative steht als Autorin durchgängig „Initiative 28:28": `CITATION.cff`, `LICENSE`,
`LICENSE-DOKUMENTE.md`, `LIZENZ.md`, `CONTRIBUTING.md`, `DATENZUGANG.md`, `CLAUDE.md`, Projektkarte, Gesamtkonzept,
Kurzfassung, Fußzeile der neuen Seite. Der Name des Verantwortlichen steht nur noch im Impressum der Webseite. Nicht geändert:
frühere Logbucheinträge (Geschichte) und die archivierten Seiten des Stands A. Hinweis: Eine Initiative ohne Rechtsform ist
keine Rechtsperson; Urheber im Rechtssinn bleiben die beteiligten Personen (Einschätzung, keine Rechtsberatung).

**Preisniveaus (neu, Quelle Q22).** Eurostat `prc_ppp_ind`, Preisniveauindex des Individualverbrauchs 2024 (EU27 = 100), je Land
einzeln abgerufen, maschinell gelesen: DE 109,1 · FR 107,9 · ES 90,7 · NL 121,0 · IE 141,2 · BE 118,7 · AT 119,7 · DK 142,8 ·
SI 91,0 · EE 96,5; einwohnergewichtet 108,2. → `daten/aggregate/preisniveau_2024.csv`.

**Ländervarianten (neu, `modell/laendervarianten.py`).** Dividende je Erwachsenem 2028 (Preise 2028):

| | DE | FR | ES | NL | IE | BE | AT | DK | SI | EE |
|---|---|---|---|---|---|---|---|---|---|---|
| V1 gleicher Betrag | 535 | 535 | 535 | 535 | 535 | 535 | 535 | 535 | 535 | 535 |
| V2 Anteil am örtlichen BIP | 582 | 479 | 366 | 695 | 1.168 | 587 | 604 | 751 | 356 | 326 |
| V3a Preisniveau, budgetneutral | 539 | 533 | 448 | 598 | 698 | 587 | 592 | 706 | 450 | 477 |
| V3b halbes Existenzminimum, verankert | 514 | 509 | 428 | 571 | 666 | 560 | 564 | 673 | 429 | 455 |

V3b setzt in Deutschland die Hälfte des Grundfreibetrags 2026 an (12.348 / 24 = 514,50 EUR) und überträgt mit dem Preisniveau;
der Dividendentopf 2028 deckt das zu **104,8 %**. Die Lesart ist also mit der geltenden Quote finanzierbar, mit kleiner Reserve.
Gemeinden als Pro-Kopf-Variante des Länderbeitrags (10,35 % des BIP je Kopf des eigenen Landes): DE 6.091, FR 5.015, ES 3.833,
NL 7.283, IE 12.237, BE 6.147, AT 6.326, DK 7.869, SI 3.724, EE 3.415 EUR je Einwohner und Jahr (Klubschnitt 5.601). Keine
Umverteilung zwischen den Ländern über die Gemeindebudgets; die Irland-Anomalie wird nach Entscheidung der Initiative
hingenommen (Begründung der Initiative: Mit der Besteuerung am Ort der Nutzung entfällt die Gewinnverlagerung, das irische BIP
normalisiert sich).

**Offen (Entscheidung der Initiative):** V3a oder V3b; Wartezeit der Umzugsregel; ob das Quotenkriterium künftig am halben
Existenzminimum (514,50 EUR je Erwachsenem in Deutschland) statt an 479 EUR je Kopf gemessen wird. Erst dann Neurechnung von
Quote, Gesamtkonzept und Seite.

**Webseite.** Grafik „Wohin die Reise geht" hinter „Sechs genügen" wiederhergestellt, mit zwei Reitern: Staatsschulden
(Euroraum 2010–2025 nach Eurostat, Klub ab 2028 aus der Gesamtrechnung) und CO₂-Emissionen Deutschlands (2010–2025, Klimaziele
2030, 2040, 2045 nach Umweltbundesamt und Klimaschutzgesetz). Nicht wiederhergestellt: „Einkommensungleichheit" und „Belastung
Durchschnittsverdienst" der früheren Seite; beide stammen aus dem nationalen Modell und gelten für Stand B nicht ohne
Haushaltsmikrosimulation und ohne geklärte Finanzierung der Gesundheit.

*Skripte: `modell/laendervarianten.py`, `seite/werkzeuge/seite_bau.py`. Quellen: Eurostat prc_ppp_ind, gov_10dd_edpt1;
Umweltbundesamt; § 32a EStG.*

---

### v3.18 — Sprachfassungen der Webseite, Prognoselinie Staatsschulden

**Art der Änderung: MINOR** (Seite in sechs Sprachen; keine Zahl der Rechnung bewegt). 7. Oktober 2026.
Auftrag der Initiative: Staatsschulden-Grafik um eine gestrichelte Prognose für den fehlenden Zeitraum ergänzen; Länderversionen
zunächst als Übersetzungen mit Referenzland Deutschland; Frage nach einer international tragfähigen Rechtsform.

**Seite.** Die Vorlage ist von den Texten getrennt: `seite/werkzeuge/vorlage.html` (Aufbau, Grafiken, Rechner),
`seite/werkzeuge/sprachen/<sprache>.json` (alle Texte, 250 Schlüssel), `seite_bau.py` prüft, dass jede Sprache genau die Schlüssel der
deutschen Fassung hat, und formatiert Zahlen, Euro und Prozent je Sprache. Sprachen: Deutsch (Referenz), Englisch, Französisch,
Italienisch, Spanisch, Polnisch – die Sprachen der „Sechs genügen", Englisch zugleich für Großbritannien, Irland und Kanada.
Ländernamen im Möglichkeitsraum kommen aus dem Browser (`Intl.DisplayNames`). Alle Zahlen und Länderangaben beziehen sich auf
Deutschland; das steht in jeder Übersetzung im Abschnitt „Das heutige System" und in der Fußzeile. Gesamtkonzept und Kurzfassung
bleiben deutsch (Hinweis an den Links). Übersetzungen durch das KI-System, **nicht muttersprachlich gegengelesen**.

**Staatsschulden-Grafik.** Gestrichelte Linie 2024–2028 für den Klub: von der BIP-gewichteten Schuldenquote 2024 (78,45 %) zur
Startannahme 2028 (78,4 %), beschriftet „Klub bis zum Start (Schätzung)". Sie füllt die Lücke zwischen Euroraum-Reihe und Klubpfad.

**Geprüft:** alle sechs Seiten gebaut und automatisch bedient (Regler, Rechner, Gemeinde, Möglichkeitsraum, Grafiken); Rechenwerte in
allen Sprachen gleich (Steuer bei 80.000 EUR 13.389 EUR, Dividende 2060 zwei Erwachsene und zwei Kinder 2.168 EUR, Verwaltung 5,8 % →
+46 EUR); keine Skriptfehler. `pruefe_konzept.py` prüft je Sprachfassung Modellstand und Formelbetrag.

**Rechtsform (Antwort an die Initiative, keine Rechtsberatung).** Siehe Antwort im Gespräch; kurz: Einstieg als eingetragener Verein
in Deutschland oder als Verein nach Schweizer ZGB; europäisches Dach später als belgische AISBL; die geplante EU-Richtlinie über
europäische grenzüberschreitende Vereine (Parlament März 2024) ist noch nicht verabschiedet.

*Skripte: `seite/werkzeuge/seite_bau.py`, `seite/werkzeuge/vorlage.html`, `seite/werkzeuge/sprachen/*.json`, `modell/pruefe_konzept.py`.*

---

### v3.19 — Staatsschulden: Fortschreibung des Status quo bis zum Systemwechsel

**Art der Änderung: MINOR, bewegt Zahlen der Rechnung.** 7. Oktober 2026.
Auftrag der Initiative: „Die Strichlinie in der Grafik soll sich aus einer Prognose der Weiterentwicklung des Status quo darstellen
bis zum Systemwechsel und folgt erst dann dem neuen Pfad."

**Daten.** Bruttoschuldenstand (GD) 2010–2025 und Finanzierungssaldo (B9) 2025 der zehn Klubstaaten, Eurostat `gov_10dd_edpt1`
(Sektor S13, % des BIP), abgerufen 7. Oktober 2026 über das Web-Abrufwerkzeug, je Land und Größe ein Abruf. Ablage als Aggregat
`daten/aggregate/schulden_2010_2025.csv` (eine Zeile je Land, keine Rohantwort). Prüfung: die Werte 2024 stimmen mit `basis.py`
überein. Werte 2025 sind die Meldung vom Oktober 2026 und können noch revidiert werden (**vorläufig**).

**Rechnung (`modell/schuldenpfad.py`).** Klubquote je Jahr BIP-gewichtet (Gewichte BIP 2024 aus `basis.py`; Annahme: feste Gewichte
über den ganzen Zeitraum, vereinfachend). Fortschreibung 2026–2028 mit `d(t) = d(t−1)/(1+g) − saldo_2025`, g = 3,0 % nominal
(`gesamtrechnung.toml`), Saldo 2025 gewichtet −2,93 % des BIP, als gleich bleibend angenommen (**Annahme „Status quo"**: keine
Konsolidierung, keine Verteidigungsaufwüchse über 2025 hinaus). Ergebnis: Klub 2025 79,5 %, 2026 80,1 %, 2027 80,7 %, **2028 81,3 %**.
Ausgabe `daten/aggregate/schuldenpfad.json`.

**Folge für das Modell.** Damit der neue Pfad an die Strichlinie anschließt, startet die Gesamtrechnung 2028 mit 81,3 % statt der
Annahme 78,4 % (Stand 2024). Der Risikofall „Schuldenquote 2028 höher" ist jetzt +3,5 Punkte (84,8 %), vorher 82 %.

**Bewegte Zahlen** (alle Preise 2028, Klub):

| Größe | v3.18 | v3.19 |
|---|---:|---:|
| Schuldenquote 2028 | 78,4 % (Annahme) | 81,3 % (Fortschreibung) |
| strenge Mindestquote | 30,76 % | 30,83 % |
| **Quote (aufgerundet)** | **30,8 %** | **30,9 %** |
| Ebene A 2028 | 9,58 % BIP | 9,64 % BIP |
| Zinsdienst 2028 | 1,74 % BIP | 1,80 % BIP |
| Dividende 2028 je Einwohner/Monat | 490,2 € | 491,8 € |
| Tiefpunkt 2035 | 478,8 € | 480,8 € |
| Dividende 2060 | 662,4 € | 666,8 € |
| Erwachsene 2028 / Kinder 2028 | 534,8 / 267,4 € | 536,6 / 268,3 € |
| Obergrenze berechnet / festgesetzt | 35,14 % / 36 % | 35,21 % / 36 % |
| Entlastung (deutsche Basis) | 2,21 Punkte = 305 Mrd € | 2,11 Punkte = 291 Mrd € |
| Deckungslücke zur Quote | 0,95 Punkte = 131 Mrd € | 1,05 Punkte = 145 Mrd € |

Die Dividende steigt trotz höherer Schuld leicht, weil die Quote auf 30,9 % aufgerundet wird und der Rundungsüberschuss in die Dividende
fließt. Eine Quote von 30,83 % (streng) ergäbe etwa die alte Dividende. **Kritisch:** die Fortschreibung hängt an einer einzigen
Saldo-Annahme; bei einem Defizit von −2 % statt −2,93 % läge die Quote 2028 bei 78,6 % (2,7 Punkte tiefer), die strenge Mindestquote
bei rund 30,77 %, also aufgerundet wieder 30,8 % (nachgerechnet mit `pfad(d0=…)`). Die Quote steht damit genau an einer Rundungsschwelle.

**Grafik der Seite.** Linie „Klub der zehn bis heute" 2010–2025 (ersetzt die Euroraum-Reihe), gestrichelt „Fortschreibung bis zum
Systemwechsel" 2025–2028, durchgezogen „mit 28:28 ab 2028" von 81,3 % auf 32 % 2060. Beschriftungen in allen sechs Sprachen.
Gesamtkonzept §8 und Kurzfassung neu gebaut.

**Wodurch aufgefallen:** Auftrag der Initiative; bei der Umsetzung zeigte sich, dass eine Strichlinie aus dem Status quo nicht an die
Startannahme 78,4 % anschließt (Bruch von knapp 3 Punkten), daher die Änderung des Startwerts.

**Geprüft:** `python3 modell/alles.py` (14 Stufen); Selbstprüfung der Gesamtrechnung gegen `final.pfad()` (mit dessen Startwert, unverändert 33 Jahre gleich);
Grafik auf `de.html` als Bildschirmfoto gesichtet (Anschluss 2028 ohne Sprung).

*Skripte: `modell/schuldenpfad.py` (neu), `modell/gesamtrechnung.py`, `modell/gesamtrechnung.toml`, `seite/werkzeuge/seite_bau.py`,
`seite/werkzeuge/sprachen/*.json`, `dokumente/werkzeuge/gesamtkonzept-bau.js`, `modell/alles.py`.*

---

### v3.20 — Dividende nach Preisniveau, Umzugsregel, Quotenkriterium halbes Existenzminimum (B17)

**Art der Änderung: MINOR, bewegt die Quote.** 7. Oktober 2026.
Entscheidungen der Initiative: „Länderbezogene Anpassung der Dividende (mein Vorschlag). Umzugswartedauer 3 Jahre mit Nachweis
einer Steuerzahlung. Deine Entscheidung zur Quote."

**1. Dividende je Land (entschieden).** Lesart V3a aus v3.17: Der Dividendentopf des Klubs wird nach Einwohnern × Preisniveau
verteilt (Eurostat `prc_ppp_ind`, Individualverbrauch 2024, EU27 = 100; Klub einwohnergewichtet 108,17), Kinder zur Hälfte.
Deutschland erhält das Klubmittel × 1,0086. Der ganze Topf wird ausgezahlt. **Vereinfachung (Annahme):** gleicher
Minderjährigenanteil in allen Ländern; sonst ist die Verteilung nicht exakt budgetneutral.

**2. Umzugsregel (entschieden).** Bei Umzug innerhalb des Klubs gilt die Dividende des bisherigen Landes, bis drei Jahre Wohnsitz und
eine nachgewiesene Steuerzahlung im neuen Land vorliegen (`umzug_wartezeit_jahre = 3`). Ohne Wirkung auf die Rechnung. **Offen**
(Gesamtkonzept Abschnitt 8): was als Steuerzahlung gilt (Rentner, Studierende, Personen ohne Einkommensteuer), Kinder, und die
Vereinbarkeit mit Freizügigkeit und Gleichbehandlung (Art. 45 AEUV, VO 883/2004) beim Umzug in ein teureres Land. Keine Rechtsprüfung.

**3. Quotenkriterium (Entscheidung des KI-Systems im Auftrag der Initiative).** Neu: Die Quote ist die kleinste, bei der der
Klubtopf in jedem Jahr 2028–2060 das halbe Existenzminimum am Wohnort deckt, bei null realem Wachstum (strenge Lesart, Korrektur 51).
Maß: halber Grundfreibetrag Deutschland 2026 (12.348 EUR, § 32a EStG), mit 2 % je Jahr in Preise 2028 fortgeschrieben = **535,29 EUR
je Erwachsenem und Monat**, mit dem Preisniveau übertragen. Das ergibt 486,48 EUR je Klub-Einwohner und Monat.

Begründung: (a) Mit der Dividende nach Preisniveau zählt der Topf des Klubs, nicht mehr das deutsche BIP je Kopf; das alte
Kriterium (479 EUR je Kopf, nach örtlichem BIP, Lesart von `final.py`) passt nicht mehr zur Auszahlungsregel. (b) 479 EUR war eine
Setzung aus dem Projektstand ohne Herleitung; das halbe Existenzminimum ist amtlich verankert und ist der Vorschlag der Initiative.
(c) Die strenge Lesart bleibt, weil ein Boden, der nur bei Wachstum hält, kein Boden ist.

| Kriterium (alle mit Dividende nach Preisniveau, außer erster Zeile) | Mindestquote | Quote |
|---|---:|---:|
| bisher: 479 EUR je Kopf DE nach örtlichem BIP, streng (v3.19) | 30,827 | 30,9 |
| 479 EUR je Kopf DE, streng | 31,590 | 31,6 |
| halbes Existenzminimum ohne Fortschreibung (514,50 EUR), streng | 31,428 | 31,5 |
| halbes Existenzminimum, Preise 2028, nur Zentralfall (3,0 % nominal) | 31,018 | 31,1 |
| **halbes Existenzminimum, Preise 2028, streng (gewählt)** | **31,847** | **31,9** |

**Kritisch.** Das gewählte Kriterium hebt die Quote um einen vollen Punkt. Folgen: Deckungslücke 1,05 → **2,05 Punkte
(283 Mrd EUR Klub 2028)**, Entlastung 2,11 → **1,11 Punkte (153 Mrd EUR)**.
Im Zentralfall liegt die Dividende dafür deutlich über dem Boden (2028: 10,4 %). Wer die Quote niedriger halten
will, wählt den Zentralfall (31,1 %); dann fällt die Dividende bei null Wachstum unter den Boden. Die Entscheidung ist ein
Parameter und kann von der Initiative revidiert werden. Das Existenzminimum ist mit der Preissteigerung fortgeschrieben (Annahme);
der Grundfreibetrag folgt tatsächlich dem Existenzminimumbericht und stieg zuletzt schneller als die Preise.

**Dividende je Erwachsenem und Monat, Preise 2028 (`tabelle_laender_div`):**

| Land | Preisniveau | Boden | 2028 | 2035 | 2060 | Tiefpunkt bei null Wachstum |
|---|---:|---:|---:|---:|---:|---:|
| Dänemark | 142,8 | 701 | 773 | 762 | 1.049 | 704 |
| Irland | 141,2 | 693 | 765 | 753 | 1.037 | 696 |
| Niederlande | 121,0 | 594 | 655 | 646 | 889 | 597 |
| Österreich | 119,7 | 587 | 648 | 639 | 879 | 590 |
| Belgien | 118,7 | 582 | 643 | 633 | 872 | 585 |
| Deutschland | 109,1 | 535 | 591 | 582 | 801 | 538 |
| Frankreich | 107,9 | 529 | 584 | 576 | 793 | 532 |
| Estland | 96,5 | 473 | 523 | 515 | 709 | 476 |
| Slowenien | 91,0 | 446 | 493 | 486 | 669 | 449 |
| Spanien | 90,7 | 445 | 491 | 484 | 666 | 447 |

**Bewegte Zahlen** (gegen v3.19): Quote 30,9 → **31,9 %**; Obergrenze von A 36 → **35 %** (Regel aus Zentralfall und Einzelrisiken,
berechnet 34,08 %, Einzelrisiken bis 34,67 %; Häufung der Risiken 35,59 %
weiterhin nicht gedeckt); Klubschnitt je Einwohner 2028 491,8 → 536,9 EUR, Tiefpunkt 480,8 (2035) → 528,7 EUR
(2032), 2060 666,8 → 728,4 EUR; Deutschland je Erwachsenem 2028 536,6 (Klubmittel, bisher auf der Seite) →
**590,8 EUR**, je Kind 295,4 EUR, 2060 801,5 EUR. Der Tiefpunkt verschiebt sich auf 2032, weil
der höhere Dividendenanteil das Wachstum stärker zur Geltung bringt. Höchstbedarf von A unverändert (10,59 % BIP, 2035).

**Geändert:** `modell/gesamtrechnung.py` (Preisniveaus, Feld `de_land`, Kriterium, Ländertabelle; Selbstprüfung gegen `final.pfad()`
unverändert 33 Jahre exakt, weil die Originalfelder erhalten bleiben), `gesamtrechnung.toml` (`versprechen_de_monat` nur Vergleich,
`umzug_wartezeit_jahre`), `laendervarianten.py` (Korrektur 54), Gesamtkonzept (1.4 neu mit Ländertabelle und Umzugsregel, Abschnitt 4
Kriterium und „Was das Kriterium kostet", Abschnitt 8 zwei neue offene Punkte, Abschnitt 9 Änderungsabsatz; die Zahlen im
Änderungsabsatz zum 4. Oktober sind jetzt fest geschrieben statt aus der laufenden Rechnung), Kurzfassung, Seite in sechs Sprachen
(Dividende Deutschland statt Klubmittel, ein Satz zur gleichen Kaufkraft; Übersetzung nicht muttersprachlich geprüft),
`pruefe_konzept.py`.

**Wodurch aufgefallen:** Entscheidung der Initiative; bei der Umsetzung zeigte sich, dass das alte Kriterium auf dem deutschen BIP
je Kopf ruhte und mit der Dividende nach Preisniveau nicht mehr gilt, und dass der Anker 514,50 EUR nicht in Preisen 2028 stand
(Korrektur 54).

**Geprüft:** `python3 modell/alles.py`; `pruefe_konzept.py` (57 Prüfungen); Seite in drei Sprachen automatisch bedient (Rechner 2060,
zwei Erwachsene und zwei Kinder: 2.404 EUR im Monat = 2 × 801 + 2 × 401); Gesamtkonzept zwölf, Kurzfassung zwei Seiten.

*Skripte: `modell/gesamtrechnung.py`, `modell/laendervarianten.py`, `dokumente/werkzeuge/gesamtkonzept-bau.js`,
`dokumente/werkzeuge/kurzfassung-bau.js`, `seite/werkzeuge/seite_bau.py`, `seite/werkzeuge/sprachen/*.json`, `modell/pruefe_konzept.py`.*

---

### v3.21 — Tarifstufen am Grundbedarf, Umzugsregel präzisiert

**Art der Änderung: MINOR, bewegt die Deckung, nicht die Quote.** 7. Oktober 2026.
Vorgaben der Initiative: „Für Studenten, Kinder entfällt der Steuernachweis, Rentner sind doch eigentlich nicht steuerbefreit? Was
den Grundbedarf (Existenzminimum) angeht, ist das ein wesentliches Kriterium als dynamische Stellschraube. Es hat Orts- und
Zeitbezug. Ggf. sollte daher auch die Steuerdynamik 0–28 in der Form reagieren, dass die Stufen vom 1-, 2-, 3-, 4-fachen
Grundbedarf ausgehen, bis sie die 28 % erreichen."

**1. Umzugsregel.** Kinder und Studierende: kein Steuernachweis, die drei Jahre Wohnsitz gelten weiter. Rentner: Renten sind in
Deutschland einkommensteuerpflichtig (Besteuerungsanteil bei Rentenbeginn 2026: 84 %, § 22 EStG; Zahl aus Sekundärquellen, amtlich
zu prüfen); im Entwurf wird ohnehin das Brutto besteuert. Wer mit allen Einkünften unter dem Grundbedarf bleibt, zahlt aber keine
Einkommensteuer und kann keine Zahlung nachweisen. **Vorschlag, nicht entschieden:** Als Nachweis genügt die Veranlagung im neuen
Land (unbeschränkte Steuerpflicht), ohne Mindestzahlung. Offen auch: wer als Studierender gilt.

**2. Tarifstufen am Grundbedarf (umgesetzt).** Lesart: Die sechs Sätze 0 / 9 / 16 / 21 / 26 / 28 % beginnen beim 1-, 2-, 3-, 4- und
5-fachen Grundbedarf; 28 % gilt ab dem Fünffachen. Grundbedarf = Grundfreibetrag 2026 (12.348 EUR), mit 2 % je Jahr fortgeschrieben
(Annahme), am Wohnort mit dem Preisniveau übertragen. Deutschland 2028: **12.847 / 25.694 / 38.541 / 51.387 / 64.234 EUR** (Preise 2028). Länder 2028 (1- bis 5-fach):
DK 16.815–84.076; IE 16.627–83.134; NL 14.248–71.241; AT 14.095–70.475; BE 13.977–69.886; DE 12.847–64.234; FR 12.706–63.528; EE 11.363–56.816; SI 10.716–53.578; ES 10.680–53.401 EUR. Damit hängen Dividende (½ Grundbedarf) und Tarif an einer Größe; steigt sie, wandern die Stufen mit (keine kalte
Progression). Alternative Lesart „28 % ab dem Vierfachen" (Satz 26 % entfällt) mitgerechnet.

**Aufkommen (`modell/tarif_grundbedarf.py`).** Aufkommensfunktion des nationalen Modells (`modell/kern/modell-2828.py`,
`est_aufkommen`, Szenario Robust, Elastizität 0,35, Dividendenstufe 50 %), deutsche Basis, Modellbasis 4.200 Mrd, Euro 2026:

| Variante | Stufen (EUR 2026) | Einkommensteuer | Änderung | Steuer bei 80.000 EUR |
|---|---|---:|---:|---:|
| bisher | 12.348 / 25.000 / 40.000 / 55.000 / 70.000 | 313,3 Mrd | – | 13.389 |
| **1- bis 5-facher Grundbedarf (gewählt)** | 12348 / 24696 / 37044 / 49392 / 61740 | 324,3 Mrd | +0,26 Pkt. BIP | 14.003 |
| 1- bis 4-fach, 28 % ab 4-fach | 12348 / 24696 / 37044 / 49392 | 326,7 Mrd | +0,32 Pkt. BIP | 14.250 |

**Kritisch.** Die Funktion rechnet mit sieben Einkommensgruppen und einer Kalibrierung des Stands A; sie ist eine Größenordnung,
keine Mikrosimulation. Die Stufen liegen ab der zweiten etwas tiefer als bisher, daher das Mehraufkommen. Für die übrigen neun
Länder gibt es keine Aufkommensrechnung; die Folge der ortsbezogenen Stufen für den Klub ist offen (Mikrosimulation, nach
Entscheidung der Initiative erst, wenn alles andere geprüft ist).

**Bewegte Zahlen:** Einkommensteuer (deutsche Basis) 7,46 → 7,72 % BIP; nachgewiesene Deckung
29,85 → **30,11 %**; Deckungslücke 2,05 → **1,79 Punkte (247 Mrd EUR Klub 2028)**. Quote (31,9 %),
Dividende, Obergrenze unverändert. Rechner der Seite: Steuer bei 80.000 EUR 13.389 → **13.664 EUR** (jetzt Stufen in Preisen 2028,
Korrektur 55).

**Wodurch aufgefallen:** Vorschlag der Initiative; Korrektur 55 beim Umstellen des Rechners.

**Geprüft:** `python3 modell/alles.py` (15 Stufen, neue Stufe „Tarif nach Grundbedarf"); `pruefe_konzept.py`; Rechner nachgerechnet
(13.664 EUR von Hand mit den Stufen 2028).

*Skripte: `modell/tarif_grundbedarf.py` (neu), `modell/gesamtrechnung.py`, `gesamtrechnung.toml` (`tarif_stufenabstand_grundbedarf`),
`seite/werkzeuge/seite_bau.py`, `seite/werkzeuge/sprachen/*.json`, Bauskripte Gesamtkonzept und Kurzfassung, `modell/alles.py`.*

---

### v3.22 — Tarif 0 / 9 / 16 / 21 / 28 % mit vier Stufen am Grundbedarf; Umzugsregel: Zweck des Nachweises

**Art der Änderung: MINOR, bewegt die Deckung, nicht die Quote.** 7. Oktober 2026.
Entscheidung der Initiative: „Die alternative Lesart ist einfacher und zukunftssicherer. Der Steuernachweis trägt die Idee, dass
Umzüge nur dann belohnt werden, wenn ein neues Einkommen vor Ort gesichert ist. Man kann das zunächst ausklammern."

**1. Tarif.** Sätze 0 / 9 / 16 / 21 / 28 %, Stufen beim 1-, 2-, 3- und 4-fachen Grundbedarf; 28 % ab dem Vierfachen. Der Satz 26 %
des nationalen Modells entfällt. Deutschland 2028: **12.847 / 25.694 / 38.541 / 51.387 EUR** (Preise 2028). Länder 2028 (1- bis 4-fach): DK 16.815–67.261; IE 16.627–66.507; NL 14.248–56.992; AT 14.095–56.380; BE 13.977–55.909; DE 12.847–51.387; FR 12.706–50.822; EE 11.363–45.453; SI 10.716–42.862; ES 10.680–42.721 EUR.

**2. Umzugsregel.** Zweck des Steuernachweises im Konzept festgehalten: Ein Umzug wird nur belohnt, wenn vor Ort ein neues
Einkommen gesichert ist. Kinder und Studierende ohne Nachweis (v3.21). Personen ohne steuerpflichtiges Einkommen über dem
Grundbedarf (etwa Rentner mit kleiner Rente): **vorerst ausgeklammert**; der Vorschlag aus v3.21 (Veranlagung statt Zahlung) ist
zurückgezogen.

**Bewegte Zahlen** (grobe Aufkommensfunktion des nationalen Modells, deutsche Basis, siehe v3.21): Einkommensteuer 7,72 → **7,78 % BIP**
(gegen die festen Stufen bis v3.20: +0,32 Punkte); nachgewiesene Deckung 30,11 → **30,17 %**; Deckungslücke 1,79 →
**1,73 Punkte (239 Mrd EUR Klub 2028)**. Rechner der Seite: Steuer bei 80.000 EUR 13.664 → **13.921 EUR**
(Preise 2028, von Hand nachgerechnet). Quote 31,9 %, Dividende und Obergrenze unverändert. Dieselbe Einschränkung wie in
v3.21: Größenordnung, keine Mikrosimulation; für die übrigen neun Länder nicht gerechnet.

**Wodurch aufgefallen:** Entscheidung der Initiative.

**Geprüft:** `python3 modell/alles.py`; `pruefe_konzept.py`; Seite bedient (Rechner 13.921 EUR, keine Skriptfehler).

*Skripte: `modell/tarif_grundbedarf.py`, `modell/gesamtrechnung.py`, `gesamtrechnung.toml`, Bauskripte, `seite/werkzeuge/sprachen/*.json`.*

---

### v3.22.1 — Upload-Paket der Webseite

**Art der Änderung: PATCH** (Werkzeug, keine Zahl bewegt). 9. Oktober 2026. Auftrag der Initiative: die Dateien zusammenstellen, die
auf der Homepage ersetzt werden müssen; die Schriften liegen dort.

Neu `seite/werkzeuge/paket_bau.py`: kopiert die sechs Sprachfassungen und die beiden PDF nach `seite/paket/` (nicht im
Repository, `.gitignore`) und packt sie als Zip. Neu erzeugt: `index.html` (bisher die englische Seite; jetzt Weiterleitung nach
Browsersprache, sonst Englisch, ohne Cookies) und Weiterleitungen `da.html`, `nl.html`, `sl.html`, `et.html` auf `en.html`, weil diese
Sprachen entfallen und alte Links sonst den Stand A mit überholten Zahlen zeigen würden. `fonts/` bleibt auf dem Server; das Skript
bricht ab, wenn eine neue Seite eine Schriftdatei verlangt, die die alte Seite nicht verlangt (geprüft: sieben Dateien, alle
vorhanden in der alten Seite). Anleitung in `seite/LIESMICH.md`.

**Geprüft:** Weiterleitung im Browser mit Sprache de-DE → `de.html`, pl-PL → `pl.html`, nl-NL → `en.html`, `da.html` → `en.html`.
Nicht geprüft: ob auf dem Server weitere Dateien der alten Seite liegen (nicht einsehbar); sie bleiben unberührt.

---

### v3.23 — Frankreich: Eingangsdaten und Schuldenfortschreibung (erste länderspezifische Rechnung)

**Art der Änderung: MINOR, keine Zahl des Konzepts bewegt.** 10. Oktober 2026.
Auftrag der Initiative: länderspezifische Betrachtung für die französische Seite; Freigabe der Eurostat-Abrufe.

**Recherche (Agent, geprüft in Teilen).** Eingangsdaten zu Schulden, Sozialbeiträgen, Rente, Einkommensteuer, Kapitalsteuer,
Mehrwertsteuer, Kommunen, Verfassung, mit Status je Zeile: `daten/aggregate/frankreich_eingaben.md`. Amtlich: INSEE (Schuldenquote
2025 115,6 %, Defizit 5,1 %), Regierungsprognose (Saldo −5,4 / −5,0 / −3,9 % für 2026–2028, PLF-Anhang und RESF 2027), DGCL
(34.875 Gemeinden), DGFiP (PFU 31,4 % ab 2026, Quotient familial 1.807 € je Halbanteil). Sekundärquellen gekennzeichnet (Zinsausgaben
Cour des comptes, HCFP-Einschätzung). **Vom Agenten abgerufen, nicht von mir gegen die Originale geprüft:** alle Einträge mit
„Agent“ in der Datei.

**Eurostat, selbst abgerufen (10.10.2026):** Sozialbeiträge netto (D61) 2024: Frankreich 16,5 % BIP (Sozialversicherung 14,5 %),
Deutschland 17,5 % (vorläufig). Alterssicherung (COFOG 10.2) 2024: Frankreich 13,4 %, Deutschland 9,9 % (vorläufig). Die COR-Zahl
für Rente (14,1 %) hat eine andere Abgrenzung und ist nicht vergleichbar.

**Rechnung (`modell/frankreich.py`, neu).** Schuldenquote Frankreichs mit d(t) = d(t−1)/(1+g) − Saldo (wie `schuldenpfad.py`).
Drei Pfade: A Klubannahme (Defizit −5,1 %, g 3,0 %) 120,6 % 2028; B Regierungsdefizit, g 3,0 % 119,6 %; C Regierungsdefizit mit
implizitem Wachstum (1,49 / 2,23 / 2,70 %) 122,4 % = Regierungsprognose. Ergebnis `daten/aggregate/frankreich.json`.

**Wirkung auf den Klub (Sensitivität, kein Ersatz).** Frankreich hat 24,1 % des Klub-BIP. Klubquote 2028: 81,29 % (Konzept
unverändert), mit Frankreich auf Pfad B 81,29 %, auf Pfad C 81,96 %. Ein französisches Regierungsdefizit wirkt also neutral; das
Wachstum entscheidet. C liegt innerhalb des Risikofalls im Konzept (+3,5 Punkte, 84,8 %). **Entscheidung der Initiative:** ob die
Klubquote 2028 auf 82,0 % gesetzt wird.

**Korrigiert (Arbeitsfehler, nicht veröffentlicht):** In der Zwischenrechnung zur Klubwirkung stand 81,04 % für Pfad B. Ursache:
der Rest-Saldo wurde konstant gehalten, obwohl er sich mit dem Saldo Frankreichs jährlich ändert. Korrekt: 81,29 %. Die Ausgabe des
Skripts ist die korrekte Fassung.

**Offen:** Mehrwertsteuer-Aufkommen Frankreich (D211), Verwaltungsanteil der Gemeinden (COFOG S1313), Zuständigkeiten der
Départements und Régions, Verfassungstext (Art. 1 und 72, Abruf fehlgeschlagen), Schuldenstand 2028 in Mrd. €. Vorläufige Werte
(Eurostat „p“) sind als solche zu führen.

**Früher falsche Angabe, jetzt belegt:** Die Zahl der französischen Gemeinden lag in meiner Antwort bei „rund 35.000“. Amtlich
sind es 34.875 (1.1.2026).

**Wodurch aufgefallen:** Auftrag der Initiative; die Zwischenrechnung zur Klubwirkung ergab zunächst eine Wirkung, die sich bei
Prüfung als Rechenfehler erwies.

**Geprüft:** `python3 modell/alles.py` (16 Stufen, neue Stufe „Frankreich Schuldenpfad“); Ausgabe des Skripts gegen die Regierungs-
prognose (Pfad C reproduziert sie).

*Skripte: `modell/frankreich.py` (neu). Quellen: INSEE IR78; PLF 2027 (Rapport sur la dette); RESF 2027; DGCL Bulletin BIS 206;
DGFiP Brochure „Calcul de l'impôt“; Eurostat gov_10a_taxag, gov_10a_exp (Abruf 10.10.2026).*

---

### v3.24 — Standard für Länderrechnungen, Polen, Umstellung Frankreich

**Art der Änderung: MINOR, keine Zahl des Konzepts bewegt.** 10. Oktober 2026.
Auftrag der Initiative: Die Vergleichsrechnungen sollen einen gemeinsamen Standard haben. Der Standard soll das Rechenmodell
insgesamt festigen und 28:28 länderspezifisch kommunizieren. Danach Polen. Eine Unterscheidung der Länder nach Klub und
Möglichkeitsraum ist nicht gewünscht und kommt im Standard nicht vor.

**Standard (`modell/laender/STANDARD.md`, Fassung 1).** Jede Eingabe mit Quellenstatus (amtlich, Original geprüft / amtlich,
maschinell / Sekundärquelle / Prognose / Annahme / Lücke). Staatsschuld und Saldo aus einer gemeinsamen Quelle (Eurostat
`gov_10dd_edpt1`, S13). Drei Pfade: A Status quo, B Regierungsdefizit, C Regierungsschuldenquote (nur mit Prognose). Der
Gewichtungsschritt (Wirkung auf die Klubquote 2028) läuft nur für Länder im Gewichtsbestand der Gesamtrechnung und hat eine
Begründung, wenn er entfällt. Ein gemeinsames Skript `modell/laender/rechne.py` rechnet alle Länder gleich. Je Land eine
Parameterdatei `modell/laender/<cc>.toml` und eine Eingabedatei `daten/aggregate/laender/<cc>_eingaben.md`.

**Umstellung Frankreich.** `modell/frankreich.py` ist durch `rechne.py` ersetzt. Die neue Ausgabe reproduziert die v3.23-Werte
auf zwei Stellen: Pfad A 120,65 %, Pfad B 119,63 %, Pfad C 122,4 % (2028). Klubwirkung 81,29 % (Pfad B) und 81,96 % (Pfad C).
Die Ausgabe ist jetzt `daten/aggregate/laender/fr.json`. Keine Zahl des Konzepts ändert sich.

**Polen (erste Rechnung nach dem Standard).** Schuldenquote 2025: 59,7 % BIP (Eurostat, und GUS: gleiche Zahl). Saldo 2025:
−7,3 % BIP (Eurostat; GUS vorläufig −7,2 %). Ergebnis 2028: Pfad A (Status quo) 75,9 %; Pfad B (Haushaltsentwurf 2027 mit
−7,1 % für 2026 und 2027, 2028 gleich 2027 als Annahme) 75,3 %. Pfad C entfällt: keine Schuldenquoten-Prognose der Regierung
gefunden. Die Gewichtungsrechnung entfällt: Polen steht nicht im Gewichtsbestand der Gesamtrechnung.
- Bevölkerung 2024 (36.559.233) und BIP 2024 (852.229,8 Mio. €) aus Eurostat abgerufen. Vorher war die Bevölkerung nur
  aus einer Sekundärquelle bekannt.
- Quartalswert Schuldenquote 1. Quartal 2026: 61,6 % (Finanzministerium, Sekundärquelle, Kontrollwert, geht nicht in die Rechnung).
- Der Mittelfristplan 2024 (Ziel: Defizit unter 3 % 2028) ist überholt und nicht eingerechnet.
- **Offen:** Preisniveau Polen (PLI, EU27 = 100) nicht abrufbar, zweimal fehlgeschlagen. Ohne diesen Wert ist die
  Dividendenrechnung für Polen nicht möglich. Erneuter Abruf nötig.

**Spanien.** Die Eingaben stehen jetzt unter `daten/aggregate/laender/es_eingaben.md`. Die Rechnung ist noch nicht nach dem
Standard gerechnet (Entscheidung der Initiative ausstehend). Die Eurostat-Werte aus dem Agentenbericht vom 10.10.2026 sind
jetzt per WebFetch bestätigt: Schuld 2025 100,7 %; Saldo 2025 −2,4 %; Sozialbeiträge D61 2024 13,2 %; Umsatzsteuer D211 2024
6,4 %; Gesundheit GF07 2024 6,5 % (vorläufig); Alterssicherung GF1002 2024 10,4 % (vorläufig). Die Abrufe per Shell-Befehl
waren zuvor nicht möglich (HTTP 403). Der Status „vorläufig“ fehlt bei D61 und D211.

**Korrigiert (Arbeitsfehler, nicht veröffentlicht):** Die Datei `es_eingaben.md` hatte den Abschnitt „Abrufe (Eurostat, 10.10.2026)“
mit Werten, die ich nicht selbst abgerufen hatte; sie stammten aus dem Agentenbericht. Die Datei ist korrigiert. Die Werte sind jetzt
per WebFetch bestätigt.

**Geprüft:** `python3 modell/alles.py` (16 Stufen, Stufe „Länderpfade nach Standard“ ersetzt „Frankreich Schuldenpfad“).
Pfad C reproduziert die Regierungsquote (Prüfung in `rechne.py`). Frankreich gegen v3.23: Abweichung 0,00.

**Wodurch aufgefallen:** Auftrag der Initiative. Die Frankreich-Rechnung war nur eine Einzelrechnung; die Vergleichbarkeit
mit weiteren Ländern war nicht festgelegt.

**Offen:** Preisniveau Polen; Schuldenquoten-Prognose Polens; Spanien nach dem Standard rechnen; Umsetzung des Standards in
Webseite und Konzepttexten (Standard 6); Verfassungswortlaut Polens (Art. 15 und 16) nicht geprüft.

*Skripte: `modell/laender/rechne.py` (neu), `modell/frankreich.py` (ersetzt, entfernt). Quellen: Eurostat `gov_10dd_edpt1`,
`nama_10_gdp`, `demo_gind`, `gov_10a_taxag`, `gov_10a_exp` (WebFetch, 10.10.2026); GUS, 01.04.2026; Notes from Poland,
12.06.2026 und 28.08.2026 (Sekundärquellen); gov.pl, Mittelfristplan, 08.10.2024.*

---

### v3.25 — Polen: fehlende Werte nachrecherchiert; Standard Fassung 1.1 (Wohnort, Bestandsanpassung)

**Art der Änderung: MINOR, keine Zahl des Konzepts bewegt.** 10. Oktober 2026.
Auftrag der Initiative: intensiver nach den fehlenden Werten suchen, notfalls in seriöser Sekundärliteratur.

**Gefunden (Polen).**
- Preisniveau 2024 (Individualverbrauch, EU27 = 100): **70,2** (Eurostat `prc_ppp_ind`, WebFetch). Gegenprobe Deutschland mit derselben
  Abfrage: 109,1 = Repository-Wert, also gleiche Abgrenzung.
- Verlauf der Schuldenquote 2010–2025 (Eurostat): 53,7 … 49,5 (2023), 54,8 (2024), 59,7 (2025).
- Fortschrittsbericht der Regierung zum Mittelfristplan (Ministerrat 28.04.2026, amtlich): Saldo 2026 −6,8 %, Schuld 2026 65,1 %,
  nominales Wachstum 2026 6,2 %. Saldo 2025 −7,3 % bestätigt; die −7,2 % von GUS waren vorläufig.
- EU-Kommission, Frühjahrsprognose 21.05.2026 (amtlich): Saldo −6,5 / −6,3 %, Schuld 64,5 / 68,3 % (2026 / 2027).
- Schuldenstrategie 2027–2030 (Ministerrat Ende September 2026): Schuld nach EU-Definition 67,6 % (2026), 69,3 % (2027), 76,6 % (2030).
  **Sekundärquelle:** rp.pl, Parkiet und Interia nennen übereinstimmend dieselben Werte; das Original (Sejm-Drucksache 3150) war nicht
  abrufbar (Zugangsprüfung).

**Nicht gefunden:** Schuldenquote und Saldo 2028. In der Rechnung: Schuld 2028 **Annahme** 71,7 % (linear zwischen 2027 und 2030),
Saldo 2028 **Annahme** −7,1 % (gleich 2027). Verfassungswortlaut: Abruf wartete auf Freigabe und wurde zurückgezogen.

**Rechnung Polen (nach Standard).** Pfad A 2028: 75,9 %; Pfad B: 75,3 %; Pfad C (Regierung): 67,6 / 69,3 / 71,7 %. Pfad C liegt 2028
3,6 Punkte unter B. Grund: Der Standard setzt 3,0 % nominales Wachstum, Polen erwartet 6,2 %. **Befund:** Die einheitliche
Wachstumsannahme überzeichnet den Schuldenanstieg in Ländern mit hohem nominalem Wachstum. Entscheidung der Initiative, ob das
Wachstum je Land gesetzt wird.
**Bestandsanpassung 2026:** 4,3 Punkte. Die Strategie lässt die Quote um 7,9 Punkte steigen, Saldo und Wachstum erklären 63,3 %. Ursache
nicht geprüft. Das implizite Wachstum im Pfad C (−1,3 % für 2026) ist deshalb keine Wachstumsprognose.

**Wohnort Polen (Euro 2028, nominal).** Dividendenboden 344,43 € je Erwachsenem und Monat (Kind 172,22 €); Tarifstufen 8.266 /
16.533 / 24.799 / 33.065 €. Kaufkraftgleich zu 535,29 € und 12.847 / 25.694 / 38.541 / 51.387 € in Deutschland.

**Standard Fassung 1.1 (`modell/laender/STANDARD.md`).** Neu: lineare Interpolation einzelner Prognosejahre als Annahme (2.3);
Ausweis der Bestandsanpassung, wenn das Regierungswachstum vorliegt (2.3); Abschnitt Wohnort mit Dividendenboden und Tarifstufen
(2.6). Das Preisniveau weiterer Länder steht nur in der Länderdatei, nicht in `preisniveau_2024.csv`, weil diese Tabelle die
Gesamtrechnung speist. Prüfung: Für Frankreich reproduziert der Wohnort-Abschnitt `laendervarianten.json` (Boden 529,40 €, V3a
584,31 €) und `tarif_grundbedarf.json` (12.706 / 25.411 / 38.117 / 50.822 €). Die Stufe „Länderpfade nach Standard“ läuft jetzt
nach den Ländervarianten, weil sie deren Ergebnis liest.

**Korrigiert (Arbeitsfehler).** In v3.24 stand, das Preisniveau Polens sei „nicht abrufbar“. Ursache war meine Abfrage: A01 wurde als
`na_item` gesetzt, gehört aber zur Dimension `ppp_cat`. Mit richtiger Abfrage war der Wert sofort abrufbar. Der in v3.24 genannte
Grund war damit falsch; eine Zahl war nicht betroffen.

**Geprüft:** `python3 modell/alles.py`; Frankreich unverändert gegen v3.23/v3.24 (Pfade, Klubwirkung, Boden, Stufen).

**Wodurch aufgefallen:** Auftrag der Initiative; die Gegenprobe Deutschland machte die frühere Fehlabfrage sichtbar.

**Offen:** Schuld und Saldo Polens 2028 aus dem Original; Schuldenstrategie im Original; Verfassungswortlaut Polens; Wachstum je Land
(Entscheidung); Spanien nach dem Standard rechnen.

*Skripte: `modell/laender/rechne.py` (Wohnort, Bestandsanpassung). Quellen: Eurostat `gov_10dd_edpt1`, `prc_ppp_ind`, `nama_10_gdp`,
`demo_gind` (WebFetch 10.10.2026); Fortschrittsbericht zum Mittelfristplan, gov.pl, 28.04.2026; EU-Kommission, Frühjahrsprognose
2026; rp.pl, Parkiet (29.09.2026), Interia, Strefa Biznesu (05.10.2026), Notes from Poland (Sekundärquellen).*

---

### v3.26 — Spanien nach dem Standard, Polen nachrecherchiert, gemeinsame Klubwirkung; Korrektur 56

**Art der Änderung: MINOR, keine Zahl des Konzepts bewegt.** 10. Oktober 2026. Auftrag der Initiative: „wühl dich weiter“.

**Spanien (Rechnung nach Standard, `modell/laender/es.toml`).** Neu gefunden: Stabilitätsziele 2027–2029 (Ministerrat 07.07.2026,
Pressemitteilung des Finanzministeriums, amtlich): Defizit −1,8 / −1,6 / −1,5 %, Schuld 97,6 / 96,4 / 95,3 %. Schuld 2026 99,1 %
daraus abgeleitet. Saldo 2026 −2,1 % und Wachstum real 2,2 % / Deflator 3,1 % aus dem Informe de Progreso Anual (30.04.2026) über
El Debate (Sekundärquelle; Original für den Abruf gesperrt). EU-Kommission Frühjahr 2026 (amtlich): −2,4 / −2,0 %, 99,6 / 98,9 %.
Ergebnis 2028: Pfad A 99,2 %, B 97,5 %, C (Regierung) 96,4 %. Wohnort: Dividendenboden 445,01 €, ausgezahlt (V3a) 491,17 € je
Erwachsenem und Monat; Tarifstufen 10.680 / 21.360 / 32.041 / 42.721 € (Euro 2028, nominal). Prüfungen gegen `laendervarianten.json`
und `tarif_grundbedarf.json` bestanden. Eurostat-Werte aus dem Agentenbericht schon in v3.24 per WebFetch bestätigt.

**Gemeinsame Klubwirkung (Standard Fassung 1.2, 2.4).** Frankreich und Spanien zugleich auf ihrem Regierungspfad (37,3 % des Klub-BIP):
Klubquote 2028 **81,82 %** statt 81,29 %. Einzeln: Frankreich 81,96 %, Spanien 81,15 %; die Summe der Einzelabweichungen (+0,53) ergibt
den gemeinsamen Wert. Ausgabe `daten/aggregate/laender_klub.json`. Die Entscheidung 81,3 oder 82,0 % bleibt bei der Initiative; der
gemeinsame Wert liegt näher an 82,0 %, beruht aber auf zwei von zehn Ländern.

**Polen, nachrecherchiert.** Schuldenstrategie 2027–2030: vierte übereinstimmende Quelle (Forsal/PAP 29.09.2026); nationale Schuld
(PDP) 55,3 % (2026), 58,3 % (2030). Saldo 2027 −7,1 % für den Gesamtstaat bestätigt (PAP Biznes, Überschrift), 2026 ebenso (rp.pl,
Überschrift „tyle ile rok wcześniej“). Weiter **nicht gefunden:** Schuld und Saldo 2028; die Zahlen des mehrjährigen Finanzplans (WPFP)
sind in den erreichbaren Quellen nicht genannt. Annahmen aus v3.25 bleiben.

**Korrektur 56.** In v3.24 stand in `pl_eingaben.md` „282,6 Mrd. Zł (2027)“ in der Zeile zum Gesamtstaatsdefizit. Das ist das
Defizit des Staatshaushalts. Keine Rechnung betroffen.

**Nicht gefunden:** Zahl der Gemeinden in Spanien und Polen (keine Zahl in den erreichbaren amtlichen Seiten); Verfassungswortlaut Polens.
Gesperrt für den Abruf: Informe de Progreso Anual (Ministerium, robots), AIReF-Bericht (robots), Sejm-Drucksache 3150.

**Geprüft:** `python3 modell/alles.py`; Frankreich unverändert; gemeinsame Wirkung gegen die Summe der Einzelwirkungen.

**Wodurch aufgefallen:** Nachrecherche; die Korrektur 56 beim Abgleich der Haushaltsangaben (Forsal/PAP: „deficyt państwa“).

*Skripte: `modell/laender/rechne.py` (gemeinsame Wirkung), `modell/laender/es.toml` (neu). Quellen: Hacienda, Pressemitteilung
07.07.2026; EU-Kommission, Frühjahrsprognose 2026 (Spanien); El Debate 01.05.2026; Forsal/PAP 28.08. und 29.09.2026;
PAP Biznes und rp.pl (Überschriften, 28.08.2026).*

---

### v3.27 — Niederlande und Belgien nach dem Standard; Klubwirkung berichtigt (Korrektur 57)

**Art der Änderung: MINOR, keine Zahl des Konzepts bewegt.** 10. Oktober 2026. Auftrag der Initiative: Niederlande und Belgien, je Land
ein Rechercheagent. Die Agenten haben recherchiert; Rechnung, Eurostat-Prüfung und Gegenprüfung der tragenden Werte am Original habe
ich selbst gemacht.

**Niederlande (`modell/laender/nl.toml`).** Schuld 2025 44,4 %, Saldo −1,6 % (Eurostat, geprüft). Regierungspfad aus der Miljoenennota
2027 (15.09.2026, Tabel 1.1, am Original geprüft): Saldo −2,3 / −2,9 / −2,5 %, Schuld 45,6 / 46,9 / 47,4 %; nominales Wachstum
4,6 / 4,4 / 4,2 %. **Widerspruch:** Das CPB (MEV 2027) nennt −2,7 / −2,2 % für 2026 / 2027 (Agent, Drittseite); ungeklärt.
Ergebnis 2028: A 45,3 %, B 48,1 %, C 47,4 %. Wohnort: Boden 593,67 €, V3a 655,25 €; Stufen ab 14.248 € (Euro 2028, nominal).

**Belgien (`modell/laender/be.toml`).** Schuld 2025 107,9 %, Saldo −5,2 % (Eurostat, geprüft). Regierungspfad laut Rechnungshof
(22.05.2026, am Original geprüft): −4,9 / −5,0 / −5,1 %; Schuld nur 2026 (110,3 %), daher **kein Pfad C**. Ergebnis 2028: A 113,9 %,
B 113,3 % (FPB Februar 114,0 %, NBB 114,8 %, Sekundärquellen). Nominales Wachstum der Regierung 2,9 bis 3,3 %, nahe an 3,0 %.
Wohnort: Boden 582,39 €, V3a 642,79 €; Stufen ab 13.977 €. Haushalt 2027 wird bis 13.10.2026 vorgelegt.

**Korrektur 57 (Klubwirkung).** Bis v3.26 hielt die Klubwirkung den Klub-Gesamtsaldo bei −2,93 %: Wich ein Land vom Status quo ab,
trugen die übrigen Länder rechnerisch die Gegenbewegung. Darum ergab „Regierungsdefizit“ für jedes Land 81,29 %, und die Aussage aus
v3.23, das französische Defizit wirke neutral, war ein Artefakt. Jetzt behalten die übrigen Länder ihren eigenen Saldo 2025. Neue Werte
(Klubquote 2028, Referenz 81,29 %): Frankreich C 81,72 % (bisher 81,96 %), Spanien C 80,93 % (81,15 %), Niederlande C 81,49 %;
Frankreich, Spanien und Niederlande gemeinsam (46,4 % des Klub-BIP) **81,55 %**. Frankreich und Spanien allein, aus den Einzelwirkungen
summiert: rund 81,36 % (bisher 81,82 %). Kontrollen: Status quo ergibt die Referenz; die Einzelwirkungen addieren sich zur gemeinsamen.
**Folge für die offene Entscheidung (81,3 oder 82,0 %):** Der bisherige Hinweis „näher an 82,0 %“ trägt nicht mehr; die drei Länder
zusammen bewegen die Klubquote um +0,26 Punkte.

**Polen, Verfassung.** Freigabe der Initiative für sejm.gov.pl erteilt. Die Seite lehnte den Abruf ab („Request Rejected“); der Abruf
über isap.sejm.gov.pl wartete auf eine neue Freigabe und wurde zurückgezogen. Offen.

**Geprüft:** `python3 modell/alles.py`; Wohnort NL und BE gegen `laendervarianten.json` und `tarif_grundbedarf.json`; Frankreich-Pfade unverändert.

**Wodurch aufgefallen:** Die Ausgabe zeigte für vier Länder denselben Klubwert beim Regierungsdefizit.

*Skripte: `modell/laender/rechne.py` (Klubwirkung mit Status quo), `nl.toml`, `be.toml` (neu). Quellen: Eurostat `gov_10dd_edpt1` (WebFetch);
Miljoenennota 2027 (rijksfinancien.nl); Rekenhof Doc 56 1469/002 (lachambre.be); Rechercheagenten (CPB, CBS, Belastingdienst, FPB, NBB,
EU-Kommission, Sekundärquellen, je Zeile gekennzeichnet).*

---

### v3.28 — Ländervergleich nach den Kriterien der Webseite; Arbeitsanweisung für nachfolgende Agenten

**Art der Änderung: MINOR, keine Zahl des Konzepts bewegt.** 10. Oktober 2026. Auftrag der Initiative: Arbeitsanweisungen im
Projektraum sichern; neue Rechnung auf Basis der verfügbaren Daten; Ländervergleich nach den Kriterien der Kommunikation auf der Webseite.

**Kriterien (aus `seite/werkzeuge/sprachen/de.json`).** Dividende je Erwachsenem und je Kind 2028; höchstens 28 % mit Stufen am
Grundbedarf; Rechner (Einkommensteuer, Durchschnittssatz, Haushaltsdividende, Sozialabgaben 0); Gemeindebudget je Einwohner und je Kind;
heutige Last (Abgabenkeil, Kapitalertragsteuer, Sozialabgaben); Staatsschulden.

**Rechnung (`modell/laendervergleich.py`, neu; Eingaben `modell/laender/vergleich.toml`).** Elf Länder (zehn Klubländer und Polen).
Rechenregel des Rechners der Seite (Funktion `steuer` in `vorlage.html`). Euro 2028, nominal. Gegenproben: Deutschland 590,81 € je
Erwachsenem = `gesamtrechnung.json`; Tarifstufen und Dividendenboden gegen `tarif_grundbedarf.json` und `laendervarianten.json`.
Ergebnisse (`daten/aggregate/laendervergleich.json`, `.csv`):
- Dividende je Erwachsenem und Monat: von 344,43 € (Polen, nur Boden) und 491,17 € (Spanien) bis 773,30 € (Dänemark). In den
  Klubländern kaufkraftgleich (V3a proportional zum Preisniveau). Polen erhält nur den Boden (V3b) und liegt kaufkraftbereinigt rund
  10 % unter den Klubländern.
- Kaufkraftgleiche Musterhaushalte haben überall denselben Durchschnittssatz: 4,5 % beim 2-fachen, 11,5 % beim 4-fachen Grundbedarf.
- Gleicher Eurobetrag (40.000 € brutto): Durchschnittssatz 6,3 % (Dänemark) bis 14,4 % (Polen); Dividende minus Steuer von +6.747 €
  (Dänemark) bis −1.611 € (Polen) im Jahr.
- Familie (zwei Erwachsene, zwei Kinder, ein Einkommen beim 3-fachen Grundbedarf): Dividende minus Steuer +10.333 € (Polen) bis +23.635 €
  (Dänemark), Deutschland +18.057 €.
- Gemeinde je Einwohner (Pro-Kopf-Variante je Land, v3.17): 2.194 € (Estland) bis 7.863 € (Irland); Polen nicht gerechnet.
- Schulden 2028 im Status quo für alle elf Länder; Regierungspfad für Frankreich, Spanien, Niederlande, Polen.

**Befunde für die Kommunikation.** (1) Die Webseite zeigt die klubweite Gemeindeformel (3.599 € je Einwohner, 12.625 € je Kind),
die Entscheidung v3.17 nennt die Pro-Kopf-Variante je Land; für eine länderspezifische Seite ist das zu klären (Nahtstelle N16).
(2) Die heutige Last ist nur lückenhaft belegt: Abgabenkeil nur Deutschland (47,9 %) und OECD-Schnitt (34,9 %); Kapitalertragsteuer
für DE, FR, ES, NL; Spitzensatz für FR, NL, BE; Sozialbeiträge für DE, FR, ES. Für einen Vergleich „heute gegen 28:28“ fehlen die
Abgabenkeile je Land (OECD Taxing Wages 2025).

**Arbeitsanweisung (`modell/laender/ARBEITSANWEISUNG.md`, neu; Kopie im Projektraum `claude/Arbeitsanweisung-Laender.md`).** Ablauf je
Land, Datenzugang (Eurostat nur über WebFetch, Dimension `ppp_cat`), gesperrte Seiten, Regeln aus den Korrekturen 56 und 57,
Reihenfolge beim Abschluss einer Version, Projektraum.

**Nebenbei behoben:** `rechne.py` las jede `.toml`-Datei im Ordner als Länderdatei; jetzt nur `<cc>.toml` (zweistellig).

**Geprüft:** `python3 modell/alles.py` (17 Stufen, neu „Ländervergleich (Webseite)“); Gegenproben im Skript.

**Wodurch aufgefallen:** Auftrag der Initiative.

*Skripte: `modell/laendervergleich.py` (neu). Quellen: Ergebnisse der Gesamtrechnung, Ländervarianten, Tarif am Grundbedarf und
Länderrechnung; heutige Last je Zeile in `vergleich.toml` belegt (OECD Taxing Wages 2025, Eurostat, nationale Steuerverwaltungen,
Sekundärquellen gekennzeichnet).*

---

### v3.29 — Leitlinie „nationaler Ausgangspunkt, Angleichung durch gleiche Regeln“; Übergangsrechnung der Dividende

**Art der Änderung: MINOR, keine Zahl des Konzepts bewegt.** 10. Oktober 2026.

**Leitlinie der Initiative (10.10.2026, sinngemäß):** Mindestens für eine Übergangszeit sind unterschiedliche Preise, Dividenden usw. zu
berücksichtigen, weil die Nationalstaaten der Ausgangspunkt sind und nicht generell in Frage gestellt werden. Das spiegelt sich auch in den
Wachstumsannahmen, die auf das Modell und seine Anreize bezogen zu setzen sind. Die Angleichung soll durch die gleichen Regeln und Chancen
über die Zeit selbstständig entstehen; Wettbewerbsanreize für Gemeinden und Regionen bleiben bei allen Solidarmechanismen bestehen.

**Prüfung des geltenden Modells gegen die Leitlinie.**
- Dividende V3a (v3.20, Klubtopf nach Einwohnern × Preisniveau): Die Kaufkraft je Kopf ist vom ersten Jahr an in allen Ländern gleich; die
  Euro-Beträge unterscheiden sich nur nach Preisniveau. Rückfluss eines zusätzlichen Euro BIP je Kopf in die eigene Dividende (Anteil am
  Topf): DE 33,0 %, FR 26,9 %, ES 16,1 %, NL 7,9 %, BE 5,1 %, AT 4,0 %, DK 3,1 %, IE 2,8 %, SI 0,7 %, EE 0,5 %. Für kleine Länder
  fast kein eigener Anreiz. V3a entspricht der Leitlinie damit nicht: Angleichung ist sofort verordnet, nicht durch Regeln erwachsen.
- Gemeinden (Pro-Kopf-Variante je Land, v3.17: 10,35 % des eigenen BIP je Kopf): gleiche Regel, nationaler Ausgangspunkt, voller
  eigener Anreiz; entspricht der Leitlinie. Einen Boden für Gemeinden gibt es nicht.
- Altschulden (Aufschlag je Land über dreißig Jahre): Jedes Land trägt seine eigene Last; entspricht der Leitlinie.
- Wachstum: im ganzen Modell einheitlich (real 0,98 %, nominal 3,0 %); entspricht der Leitlinie nicht.

**Rechnung (`modell/uebergang.py`, `modell/uebergang.toml`, neu).** Derselbe Klubtopf je Jahr (Dividendenanteil am Klub-BIP aus der
Gesamtrechnung) nach zwei Regeln: V3a (geltend) und **V2B** (jedes Land erhält denselben Anteil am eigenen BIP je Kopf; Boden V3b,
halbes Existenzminimum am Wohnort, als Solidarmechanismus, budgetneutral von den übrigen Ländern getragen). Angleichung als Szenario:
beta-Konvergenz des realen Einkommens je Kopf, beta = 0 und beta = 2 % je Jahr (Literaturwert, Barro und Sala-i-Martin 1992; nicht am
Original geprüft, **Annahme**); Preisniveau folgt dem relativen Einkommen mit epsilon = 0,681 (**eigene Schätzung**, Querschnitt der neun
Klubländer ohne Irland 2028, kleine Stichprobe). Anreizzuschlag delta je Land: vorgesehen, Vorgabe 0 (keine Quelle). Selbstprüfung:
V3a ohne Angleichung reproduziert die Länderdividende der Gesamtrechnung 2028, 2035, 2060; V2B ist in jedem Jahr budgetneutral.

**Ergebnisse (Euro je Erwachsenem und Monat, Preise 2028).**
- 2028, V2B gegen V3a: DE 618 / 591, FR 529 / 584, ES 445 / 491, NL 739 / 655, IE 1.241 / 765, BE 624 / 643, AT 642 / 648,
  DK 798 / 773, SI 446 / 493, EE 473 / 523. Auf dem Boden: FR, ES, SI, EE (Aufstockung 1,9 % des Topfes). Unter V2B erhalten
  einkommensstarke Länder mehr, Länder auf dem Boden weniger als unter V3a.
- Kaufkraftspreizung unter V2B (höchste zu niedrigster, ohne Irland): 2028 1,25. Ohne Angleichung steigt sie bis 2060 auf 1,70, weil der
  Boden real konstant bleibt und die Einkommen wachsen; mit beta = 2 % sinkt sie auf 1,32 (2060), die Aufstockung endet um 2045.
- Irland: unter V2B 1.241 € (2028), Folge des verzerrten BIP (2,18-facher Klubschnitt). Unter V3a 765 €.
- Anreiz unter V2B: 100 % Rückfluss oberhalb des Bodens; **0 % für Länder auf dem Boden**, solange sie dort liegen (volle Entzugsrate).

**Entscheidungen der Initiative, die aus der Leitlinie folgen (offen).** (1) V2B als Regel statt V3a, oder ein Pfad von V2B zu V3a.
(2) Irland: BIP-Verzerrung hinnehmen (wie bei den Gemeinden) oder ein bereinigtes Maß. (3) Entzugsrate am Boden: Bei voller Aufstockung
haben Länder auf dem Boden keinen eigenen Anreiz; eine Entzugsrate unter 100 % hielte ihn, kostet aber mehr Topf. (4) Anreizzuschlag
delta je Land und nationale Wachstumsannahmen (eine Quelle fehlt). (5) Boden der Gemeinden. Bis dahin gilt V3a; die Gesamtrechnung ist
unverändert.

**Geprüft:** `python3 modell/alles.py` (18 Stufen, neu „Übergangsrechnung 2028–2060“); Selbstprüfung und Budgetneutralität im Skript.

**Wodurch aufgefallen:** Leitlinie der Initiative; Prüfung der geltenden Regeln auf eigenen Anreiz.

*Skripte: `modell/uebergang.py` (neu). Quellen: Ergebnisse der Gesamtrechnung und der Ländervarianten (Eurostat-Eingänge dort);
Barro, R. J., Sala-i-Martin, X. (1992): Convergence, Journal of Political Economy 100(2) (Literaturwert, nicht am Original geprüft).*

---

### v3.30 — Klarstellung der Leitlinie: gleiches Recht; Anreizbewertung je Land aus dem Abgabenkeil

**Art der Änderung: MINOR, keine Zahl des Konzepts bewegt.** 10. Oktober 2026.

**Klarstellung der Initiative (10.10.2026, sinngemäß).** Ausgangspunkt sind aus statistischen und politischen Gründen die
Nationalstaaten; Preise und Dividenden unterscheiden sich zwangsläufig. Die Angleichung wird nicht verordnet, sie entsteht aus
gleichen Regeln über die Zeit. Wachstumsannahmen für Prognosen werden je Land angesetzt, aus der Bewertung des Modells und seiner
Anreize (Bereitschaft, Arbeit aufzunehmen, zu investieren, Dynamisierung des Binnenmarkts), möglichst ohne neue Regeln. Gemeinden und
Regionen haben bei Nachteilen die Förderkulissen der EU; Selbstregulierung im Konzept über niedrigere Produktionskosten. Der
Irland-Effekt erfordert keine Sonderbehandlung; gleiches Recht ist zwingend; Streuung kann vorübergehend geduldet werden.

**Begriff.** In v3.29 stand „Boden“ für die Mindestdividende (halbes Existenzminimum am Wohnort, Entscheidung v3.20). „Boden“ bezeichnet
im Konzept aber die Bodenwertabgabe. Ab v3.30 heißt es „Mindestdividende“.

**Übergangsrechnung angepasst (`modell/uebergang.py`).** Hauptvariante jetzt **V2** (gleicher Anteil am eigenen BIP je Kopf, ohne
Aufstockung, ohne Sonderbehandlung Irlands). V2B (mit Aufstockung) bleibt nur als Vergleich. Ausgewiesen wird, wo V2 die Mindestdividende
unterschreitet: 2028 Frankreich 524 statt 529 €, Spanien 401 statt 445 €, Slowenien 389 statt 446 €, Estland 357 statt 473 €
(je Erwachsenem und Monat, Preise 2028). Ohne Angleichung bleiben Slowenien und Estland bis nach 2045 darunter; mit Angleichung (beta 2 %)
Estland bis etwa 2045. **Konflikt mit v3.20:** Dort sichert die Quote die Mindestdividende in jedem Jahr. Unter V2 gilt das nur im
Klubschnitt, nicht in jedem Land. Entscheidung der Initiative: Mindestdividende als Rechenkriterium der Quote im Klubschnitt (ohne
Garantie je Land) oder als Zusage je Land (verlangt eine Aufstockung, also eine Sonderregel).

**Anreizbewertung (`modell/anreize.py`, `modell/anreize.toml`, neu; Daten `daten/aggregate/abgabenkeil_2024.csv`).** Abgabenkeil heute
laut OECD Taxing Wages 2025 (Daten 2024, Alleinstehende, Durchschnittslohn; Rechercheagent, Stichprobe von sechs Werten selbst am Original
geprüft; DE 47,9 % und OECD 34,9 % gleich Repository). Keil unter 28:28: Arbeitskosten 2028 gleich, Arbeitgeberbeiträge gehen in den
Bruttolohn über (Inzidenz voll, **Annahme**; Literatur: zwei Drittel bis 90 %), Einkommensteuer nach den Stufen am Grundbedarf des Landes.
Abbau des Keils: BE 35,2, SI 34,8, EE 31,6, FR 31,3, DE 29,8, AT 29,5, ES 27,7, PL 24,4, DK 22,5, IE 20,9, NL 18,4 Punkte
(Klubschnitt, BIP-gewichtet, 28,5). Wirkung je Punkt auf das BIP-Niveau: 0,28 % (Attinasi u. a. 2019, IJCB 15(4), DSGE-Modell;
Agent las das Original) und 0,14 % (halbe Wirkung wegen Wechselwirkungen, Bassanini und Duval 2006, **Annahme**). **Eingerechnet wird nur
der Unterschied zum Klubschnitt**, aufgebaut über 10 Jahre (**Annahme**): Wachstumszuschlag von +0,19 Punkten je Jahr (Belgien) bis
−0,28 Punkte je Jahr (Niederlande). Der klubweite Niveaueffekt (zentral 8,0 %) wird nicht eingerechnet: Die Literaturwerte gelten für
Änderungen um wenige Punkte, nicht für einen Abbau um 20 bis 35 Punkte. **Einschränkung:** Der OECD-Keil enthält keine Konsumsteuern;
28:28 verlagert Last auf Kapital, Boden, Konsum und Konzerne. Der Vergleich überzeichnet deshalb die Entlastung der Arbeit.

**Ergebnis.** Die Anreize wirken in Richtung Angleichung (stärkster Zuschlag für Länder mit hohem Keil und niedrigerem Einkommen). Die
Kaufkraftspreizung unter V2 (ohne Irland) sinkt 2060 von 1,70 auf 1,64 ohne und von 1,32 auf 1,30 mit beta-Konvergenz.

**Nicht quantifiziert (Literatur widersprüchlich oder ohne passende Größe):** Investitionen und Unternehmenssteuer (Gechert und Heimberger
2021: kein Effekt nach Korrektur des Publikationsbias, gegen die OECD-Rangfolge); Dividende und Arbeitsangebot (von null, Alaska, bis
−4,2 Punkte Erwerbsbeteiligung, US-Experiment 2024); Vertiefung des Binnenmarkts (nur klubweite Szenarien, IWF 2025: +3 % in 10 Jahren);
Bodenwertabgabe (OECD: Verlagerung zur Grundsteuer am wenigsten schädlich; Größe 0,25 bis 1 % je Prozent des Aufkommens, unsicher).
Quellenliste mit Status: Agentenbericht vom 10.10.2026 (im Logbuch zusammengefasst, nicht als Datei).

**Ländervergleich ergänzt.** Abgabenkeil heute und unter 28:28 für alle elf Länder (`laendervergleich.json`).

**Geprüft:** `python3 modell/alles.py` (19 Stufen, neu „Anreize je Land (Abgabenkeil)“); Stufen gegen `tarif_grundbedarf.json`.

**Wodurch aufgefallen:** Klarstellung der Initiative; Prüfung der Variante V2 gegen die Entscheidung v3.20.

*Skripte: `modell/anreize.py` (neu), `modell/uebergang.py`, `modell/laendervergleich.py`. Quellen: OECD, Taxing Wages 2025, Tab. 1.2,
1.4, 1.7; Eurostat `ert_bil_eur_a` (Wechselkurse 2024: 7,4589 DKK, 4,3058 PLN je Euro); Attinasi u. a. (2019); Bassanini und Duval
(2006); González-Páramo und Melguizo (2013); weitere im Text.*

---

### v3.31 — Nachfrageprüfung: Umverteilung, Produktgruppen, Mehrwertsteuer-Label; Prüfbefund Konsumaufkommen

**Art der Änderung: MINOR, keine Zahl des Konzepts bewegt; ein Prüfbefund zur Deckung.** 10. Oktober 2026.
Auftrag der Initiative: Den Zusammenhang zwischen höherem verfügbaren Einkommen für rund 95 % der Bevölkerung und Nachfrage/Wachstum erneut
und nach Produkten prüfen; ob die gestaffelten Mehrwertsteuersätze regionales Wachstum vor internationalen Ressourcenkonsum setzen.

**Klarstellung zu v3.30.** Der klubweite Angebotseffekt (Abbau des Abgabenkeils, zentral 8,0 % BIP-Niveau) war dort bewusst nicht
eingerechnet, nur die Unterschiede zwischen den Ländern. Ein Nachfragekanal fehlte im Modell ganz. Der geringe Effekt in v3.30 war eine
Folge dieser Methode, kein Befund über die Wirkung.

**Rechnung (`modell/nachfrage.py`, `modell/nachfrage.toml`, neu).** Grundlagen: zwei Rechercheagenten (Konsumneigung und Multiplikatoren;
Produktgruppen, Importanteile, Elastizitäten, Erfahrungen mit ermäßigten Sätzen), je Zeile mit Status in `nachfrage.toml`.
1. **Umverteilung und Nettoentlastung.** Die Nettoentlastung insgesamt beträgt nur 1.11 % des BIP; der größere
   Teil ist Umverteilung (das Konsum-Label hebt den effektiven Satz im Kernmodell von 16,5 auf 20 % und nimmt einen Teil des Nettogewinns
   über die Preise zurück). Mehrkonsum = Umverteilung (Szenarien 2, 4, 6 % des BIP, **Annahme**, kein Verteilungsmodell für den Klub) ×
   Abstand der Konsumneigung unten gegen oben (0,1 HFCS bis 0,3 Italien) + Entlastung × Konsumneigung (0,2 bis 0,5), abzüglich
   Importanteil 20 % und Abschlag für Geldpolitik und Angebotsgrenzen (0 bis 50 %, **Annahme**). Ergebnis: BIP-Niveau
   **+0.17 bis +1.88 %**, zentral +0.71 %. Ein Niveaueffekt, dauerhaft nur, weil die Dividende dauerhaft ist; kein
   zusätzliches jährliches Wachstum. Kein Modell einer steuerfinanzierten Bürgerdividende mit Nachfragewirkung für Europa gefunden.
2. **Angebot.** Klubweiter Niveaueffekt aus dem Abbau des Abgabenkeils: Obergrenze 4,0 bis 8,0 % (lineare Übertragung, nicht gedeckt).
3. **Mehrwertsteuer-Label nach Produktgruppen** (Budgetanteile Eurostat hbs_str_t223 2020; Importanteile Insee 2019; Elastizitäten
   Labandeira u. a. 2017, Andreyeva u. a. 2010, Dybczak u. a. 2010; Weitergabe Senkung 30 %, Erhöhung 80 %; Referenz deutsche Sätze).
   Zuordnung der Gruppen ist eine **Annahme dieser Prüfung**. Ergebnis: Der Inlandsanteil am Konsum ändert sich praktisch nicht
   (+0.004 Punkte bei Zuordnung nach Datenblatt; -0.069 Punkte bei steuernder Zuordnung). Gründe: geringe Satzabstände gegenüber heute
   (17/22/5 gegen 19/19/7 %), unvollständige Weitergabe von Senkungen (Literatur 13 bis 50 %), unelastische Nachfrage. Bei unelastischer
   Nachfrage steigen die Ausgaben für teurer besteuerte Güter, obwohl die Mengen sinken (Kraftstoffe, Fahrzeuge etwa −4 bis −6 %);
   das Geld fließt nicht in regionale Dienste. Das Label senkt den Ressourcenverbrauch, lenkt aber kaum Kaufkraft in die Region.
   Erfahrungen: Reparatur-Ermäßigung Schweden 2017 ohne messbaren Effekt; Restaurants Finnland 2010 ohne, Schweden 2012 mit
   Beschäftigungseffekt (+5 Punkte je Jahr); Lebensmittel haben hohe Importanteile (Frankreich 40 bis 52 %).

**Prüfbefund Konsumaufkommen (Entscheidung offen, keine Zahl geändert).** Das Kernmodell setzt den effektiven Labelsatz mit 20 % an
(Gewichte 10/10/20/30/30 % für A+ bis D, als Annahme gekennzeichnet): 60 % des Konsums in C und D. Bei einer Zuordnung nach den
Produktgruppen des Datenblatts ergeben sich 14.94 % (Konsumaufkommen 6.98 statt 8.95 % des BIP, -1.97), bei einer
steuernden Zuordnung mit 58.9 % in C/D 16.88 % (7.76 % des BIP, -1.19). Die Deckungslücke (1,73 Punkte) würde damit
um 1,2 bis 2,0 Punkte größer. Zu entscheiden: Zuordnung der Produkte zu den Labelstufen und die Sätze; danach Neurechnung der Deckung.
Mögliche Korrektur, sobald die Zuordnung feststeht.

**Was die Prüfung für die Kommunikation bedeutet.** Die Aussage „mehr Geld für 95 %“ ist eine Verteilungsaussage. Gesamtwirtschaftlich
ist die Nachfragewirkung ein moderater Niveaueffekt; der größere mögliche Effekt liegt auf der Angebotsseite (Arbeit), ist aber nicht
belegt. Die These „Label setzt regionales Wachstum vor Ressourcenkonsum“ trägt für die Mengen (Ressourcen), nicht für die Wertschöpfung.

**Geprüft:** `python3 modell/alles.py` (20 Stufen, neu „Nachfrageprüfung“).

**Wodurch aufgefallen:** Nachfrage der Initiative; beim Abgleich der Produktgruppen mit den Labelgewichten des Kernmodells.

*Skripte: `modell/nachfrage.py` (neu). Quellen: Jappelli und Pistaferri (2014); Albacete, Fessler, Pekanov (SUERF, HFCS); Christelis u. a.
(2020); Roeger und in 't Veld (2010); Eurostat hbs_str_t223 (2020), icw_sr_10; Insee Première 1756 (2019); EZB Wirtschaftsbericht 3/2024;
Labandeira u. a. (2017); Andreyeva u. a. (2010); Dybczak u. a. (2010); Benzarti u. a. (2017); Kosonen (2015); Harju, Kosonen, Nordström
Skans (2018); Tillväxtanalys (Schweden, Restaurants); Benedek u. a. (2015, IWF). Status je Zeile in `nachfrage.toml`.*

---

### v3.32 — Nachfrageprüfung: Sichtbarkeit (Salienz) des Mehrwertsteuer-Labels

**Art der Änderung: PATCH, keine Zahl des Konzepts bewegt.** 10. Oktober 2026. Hinweis der Initiative: Ungeprüft ist, wie das Label
psychologisch wirkt; es gibt Kunden eine leichte Handhabe, umwelt- und regionalbewusster zu kaufen; vermutlich keine ausreichende Evidenz.

**Evidenz (selbst abgerufen, Kurzfassungen).** Richtung belegt, Größe nicht: Chetty, Looney, Kroft (2009, AER 99(4); FEDS 2009-11):
Ausweis des Steueranteils am Regal senkte die Nachfrage der betroffenen Produkte um 8 %; Kunden reagieren auf verdeckte Steuern zu
schwach. Potter u. a. (2021, Environment and Behavior), systematische Übersicht, 56 Studien: Umweltlabels erhöhen die Wahl nachhaltiger
Lebensmittel überwiegend (60 von 76 Vergleichen), 41 Studien hypothetisch, 39 mit unklarem oder hohem Verzerrungsrisiko, keine gepoolte
Effektgröße. Für ein Label, das Steuersatz und Umweltstufe verbindet, keine Studie gefunden. Die Vermutung der Initiative trifft zu.

**Rechnung.** Faktor auf die Preiselastizitäten bei steuernder Zuordnung (1,0 / 1,5 / 2,0 / 3,0; **Annahme**). Veränderung des
inländischen Wertschöpfungsanteils am Konsum, in % des BIP: −0,04 / +0,03 / +0,10 / +0,24 (volle Weitergabe: −0,05 / +0,04 / +0,13
/ +0,32). Die Umlenkung in die Region beginnt erst ab etwa der 1,3-fachen Preisreaktion der Literatur; selbst bei dreifacher Reaktion
bleibt sie unter 0,35 % des BIP. Der Ressourceneffekt (Mengen) wird mit der Salienz größer.

**Folge.** Für die Kommunikation tragfähig: Das Label macht den Umweltgehalt sichtbar und senkt den Ressourcenverbrauch; die Richtung der
Verhaltenswirkung ist belegt. Nicht belegt: eine nennenswerte Verlagerung von Wertschöpfung in die Region. Ein Feldversuch wäre der Weg,
die Größe zu bestimmen.

**Geprüft:** `python3 modell/alles.py`. **Wodurch aufgefallen:** Hinweis der Initiative.

*Skript: `modell/nachfrage.py`. Quellen: Chetty, Looney, Kroft (2009); Potter u. a. (2021).*

---

### v3.33 — Entscheidungen der Initiative zur nächsten Fassung; Tragfähigkeitsprüfung

**Art der Änderung: MINOR, keine Zahl des Konzepts bewegt.** 10. Oktober 2026.

**Entscheidungen der Initiative (10.10.2026): „Wir folgen allen Empfehlungen“** der Entscheidungsvorlage
(`projekt/Entscheidungsvorlage-2026-10-10.md`): E1 Mehrwertsteuer-Label Option C (steuernde Zuordnung, verbindliche Produktliste nach
Ressourcen- oder CO₂-Fußabdruck je Euro); zusätzliche Lücke über die Dividende (Lesart: Vorschlag „E1 C mit Dividende“ aus der Antwort vom
10.10.2026); E2 Dividende V2 (gleicher Anteil am eigenen BIP je Kopf), Mindestdividende als Rechenkriterium im Klubschnitt; E3 Gemeindeformel
je Land (Pro-Kopf-Variante, v3.17); E4 Schuldenquote 2028 81,3 % beibehalten. Umsetzung in der Gesamtrechnung erst mit dem Textentwurf.

**Tragfähigkeitsprüfung (`modell/tragfaehigkeit.py`, neu).**
- Deckung: Die modellierten Steuerbasen tragen bisher 30.17 % des BIP gegen eine Quote von 31.9 % (Lücke 1.73, seit v3.12 offen, B12).
  Nach E1 C 28.98 % (Lücke **2.92**).
- **Widerspruch in den Empfehlungen:** Die zusätzliche Lücke (1.19 Punkte) über die Dividende zu schließen (−10.0 %), unterschreitet die
  Mindestdividende im Klubschnitt in 10 Jahren (2028 99.3 %, Tiefpunkt 96.9 % 2035). Das verletzt das Kriterium v3.20, das nach E2 im
  Klubschnitt weiter gilt. Die ganze Lücke über die Dividende (−24.5 %) läge 23 Jahre darunter. Die Empfehlung war nicht mit dem Kriterium
  abgestimmt (Fehler der Vorlage, offen geführt).
- Tarif (grob, deutsche Basis): höhere Spitzensätze bringen wenig (32 % +0.39, 35 % +0.64 Punkte). Die Lage der Stufen wirkt stärker:
  bei 28 % Obergrenze Stufen beim 1-, 1,5-, 2- und 3-fachen Grundbedarf +1.14; Sätze 0/12/20/24/28 +0.83; 0/10/20/26/35 +1.32.
  Die Obergrenze 28 % ist nicht der Engpass; der Hebel liegt in der Progression der mittleren Einkommen.
- Wachstum: Die Quote ist nach der strengen Lesart gesetzt (real 0 % = nominal 2 %, Korrektur 51). Ohne reales Wachstum liegt die Dividende
  2060 bei 524 € statt 735 € (Deutschland, Preise 2028); die Mindestdividende hält. Das Konzept braucht kein Wachstum, um zu tragen.
- Lenkung: CO₂ trägt 1.67 % des BIP zur Deckung bei; diese Grundlage schrumpft mit Zielerreichung. Steuernde Abgaben sind keine
  dauerhafte Finanzierungsquelle.
- Wachstum und Kreislaufwirtschaft: Haberl u. a. (2020, Environmental Research Letters, doi 10.1088/1748-9326/ab842a): relative Entkopplung
  häufig, absolute langfristige Entkopplung selten; beobachtete Raten reichen für rasche absolute Minderungen nicht; Suffizienz und absolute
  Reduktionsziele nötig (Kurzfassung selbst gelesen).

**Offen (Entscheidung der Initiative):** wie die zusätzliche Lücke geschlossen wird, ohne die Mindestdividende zu verletzen: Stufen bei 28 %
tiefer legen (z. B. 1/1,5/2/3-facher Grundbedarf) oder weitere Bausteine; die alte Lücke (1,73) bleibt Aufgabe B12.

**Geprüft:** `python3 modell/alles.py` (21 Stufen, neu „Tragfähigkeit (Entscheidungen)“). **Wodurch aufgefallen:** Frage der Initiative.

*Skript: `modell/tragfaehigkeit.py` (neu). Quellen: Gesamtrechnung, Nachfrageprüfung, Kernmodell (Tarif); Haberl u. a. (2020).*

---

### v3.34 — Justierungspakete (29:29, Erbschaft, Vermögen, Mehrwertsteuer) und Stabilitätsprüfung

**Art der Änderung: MINOR, keine Zahl des Konzepts bewegt.** 10. Oktober 2026. Vorschlag der Initiative: mehrere kleine Justierungen
(29:29 in allen Konzeptteilen; Erbschaftsfreibetrag 100.000 € je Erwerb; Vermögensteuer etwas höher; Mehrwertsteuer über Produktgruppen
oder Sätze leicht anheben). Ziel: Stabilität auf allen Ebenen, keine Belastung durch kleine Ausreißer.

**Rechnung (`modell/justierung.py`, neu).** Hebel in Punkten des BIP (grob; Einkommensteuer über das Kernmodell, deutsche Basis; übrige
proportional): Einkommensteuer 29 % +0.10; mit Stufen beim 1-/1,5-/2-/3-fachen Grundbedarf +1.29; Kapital 29 % +0.04;
Konzerne 29 % +0.13; Erbschaftssatz 29 % +0.03; Erbschaftsfreibetrag 100.000 € +0.09 bis +0.18 (**Annahme**: 100.000 bis
200.000 Erwerbe über 200.000 € je Jahr in Deutschland; die Landesstatistik Rheinland-Pfalz 2024 zeigt die Konzentration, aber nur nach
heutigen Freibeträgen); Vermögensteuer 1,25 % +0.10, 1,5 % +0.19 (**Annahme**: die Hälfte der Mehreinnahme geht durch Ausweichen
verloren); Mehrwertsteuer-Label (steuernd) alle Sätze +1 +0.38 (effektiv 17.88 %), +2 +0.77 (effektiv 18.88 %).
Pakete gegen die Lücke nach E1 C (2.92):
  - P1 moderat (29:29, Erbe 100k, Vermögen 1,25 %, Label +1): +0.92 Punkte; Lücke danach 2.0; Reserve -1.12
  - P2 kräftig (29:29, Erbe 100k, Vermögen 1,5 %, Label +2): +1.4 Punkte; Lücke danach 1.52; Reserve -0.64
  - P3 wie P2, Stufen 1/1,5/2/3 bei 29 %: +2.59 Punkte; Lücke danach 0.33; Reserve 0.55

**Stabilität.** Reserve heute: Der Dividendenanteil darf um 0.88 Punkte des BIP sinken, bevor die Mindestdividende im Klubschnitt
in einem Jahr bricht (Tiefpunkt 108,7 %, 2032). Jede Deckungslücke zehrt diese Reserve auf. Schon die alte Lücke (1,73) übersteigt sie;
das geltende Konzept ist also nur stabil, wenn die Lücke tatsächlich geschlossen wird. Vorgeschlagenes Kriterium: Lücke geschlossen und
Reserve mindestens 1,0 Punkte. **Kein Paket erfüllt es**; P3 kommt am nächsten (Restlücke 0,33, Reserve 0,55). Dach: Abstand zur Obergrenze
35 % im Zentralfall 0,92 Punkte; alle drei Finanzierungsrisiken zugleich −0,59; Verteidigung 3,5 % (Haager Zusage) −2,30.

**Einordnung.** 29:29 bringt zusammen nur +0,30 Punkte; der größte Hebel ist die Lage der Tarifstufen, danach die Mehrwertsteuer. Das
Schließen der Lücke erhöht die Abgabenlast nicht über die Quote von 31,9 % hinaus; es sorgt dafür, dass die Instrumente die Quote
tatsächlich erbringen. Die Umbenennung (TAX 28:28, Initiative 28:28) wäre eine eigene Entscheidung.

**Offen (Entscheidung der Initiative):** Paket; zusätzlicher Hebel für die Reserve (etwa 0,8 Punkte, z. B. Label +3 oder Bausteine);
Stabilitätsmechanismus ohne neue Steuer (Ausgleichsrücklage, Dividende über einen gleitenden Mehrjahresdurchschnitt wie beim Alaska-Fonds);
Name 28:28 oder 29:29; Obergrenze des Dachs gegen kombinierte Risiken und Verteidigungszusage.

**Geprüft:** `python3 modell/alles.py` (22 Stufen, neu „Justierung und Stabilität“). **Wodurch aufgefallen:** Vorschlag der Initiative;
Reserve gegen Lücke gestellt.

*Skript: `modell/justierung.py` (neu). Quellen: Gesamtrechnung, Tragfähigkeit, Nachfrageprüfung, Kernmodell; Statistisches Landesamt
Rheinland-Pfalz, Erbschaft- und Schenkungsteuerstatistik 2024 (Bericht L4093, Tabelle T 5).*

---

### v3.35 — Entscheidungen: 28:28 bleibt, Verteidigung außen vor, Strategie Verwaltung; Belege zur Digitalisierung; Korrektur 58

**Art der Änderung: MINOR, keine Zahl des Konzepts bewegt.** 10. Oktober 2026.

**Entscheidungen der Initiative.** (1) Verteidigung wird weiter nicht gesondert gerechnet: Der Wert von 3,5 % ist politisch gesetzt und
sagt nichts über die Verteidigungsfähigkeit. (2) Die Obergrenze des Dachs (35 %) kann notfalls angepasst werden. (3) Statt neuer Steuern
eine Strategie und Verpflichtung zu Entbürokratisierung, Digitalisierung und Aufgabenstreichung, damit die Budgets besser wirken. (4) 28:28
bleibt; die übrigen Potenziale werden ausgeschöpft (kein 29:29).

**Belege zur Digitalisierung der Verwaltung (Rechercheagent, Kernzahlen selbst nicht am Original geprüft).** Keine Ex-post-Messung gefunden,
die einen Rückgang der Verwaltungsausgaben am BIP durch Digitalisierung zeigt. Ex-ante für Deutschland: NKR/Fraunhofer FOKUS 2015, Verwaltung
−0,7 Mrd. € je Jahr (60 Leistungen); NKR/McKinsey 2017, Verwaltung −3,9 Mrd. € je Jahr, einmalige Investition 2,5 Mrd. €; zusammen etwa
0,02 bis 0,12 % des BIP. Eurostat COFOG 2024: Verwaltungskern (GF0101) DE 2,1, DK 1,7, EE 1,8, EU 1,9 % des BIP; Estlands GF01 ist seit 2014
nicht gesunken. Kausale Belege nur für einzelne Prozesse (z. B. elektronische Steuererklärung Tadschikistan −40 % Aufwand; elektronische
Zahlungen Indien −19 bis −24 % Programmausgaben durch weniger Abfluss). Umsetzungsrisiken: OZG Ende 2022 19 % der Leistungen online
(Bundesrechnungshof); IT-Projekte im Mittel +27 % Kosten (Flyvbjerg/Budzier 2013). Als Werbung, nicht als Beleg: „2 % des BIP“ (e-Estonia,
Erwartung von 2002), „1.407 Jahre Arbeitszeit“ (Hersteller), „5 Mrd. €“ (EU, hochgerechnet aus einem dänischen Programm), „146 Mrd. €“ (ifo,
BIP-Verlust, keine Verwaltungskosten). **Annahme für das Modell:** Verwaltung netto 0,1 bis 0,3 % des BIP nach 8 bis 12 Jahren; mehr als
0,4 Punkte spekulativ. Aufgabenstreichung ist davon getrennt und nur mit benannten Aufgaben bezifferbar.

**Rechnung (`modell/justierung.py`, erweitert).** Pakete nach den Entscheidungen (28 % bleibt; Stufen beim 1-/1,5-/2-/3-fachen Grundbedarf;
Erbschaftsfreibetrag 100.000 €; Vermögensteuer 1,5 %; Mehrwertsteuer +2 oder +3; Verwaltung 0,1 oder 0,3):
  - P4 Entscheidung v3.35 (28 % bleibt, Stufen 1/1,5/2/3, Erbe 100k, Vermögen 1,5 %, Label +2, Verwaltung 0,1): +2.34; Lücke 0.58; Reserve 0.3
  - P4 wie oben, Verwaltung 0,3: +2.54; Lücke 0.38; Reserve 0.5
  - P5 wie P4, Label +3, Verwaltung 0,1: +2.71; Lücke 0.21; Reserve 0.67
  - P5 wie P4, Label +3, Verwaltung 0,3: +2.91; Lücke 0.01; Reserve 0.87
Nur mit allen Hebeln am oberen Rand (Mehrwertsteuer +3, effektiv 19.88 %, Preise etwa +2,9 % gegen heute; Verwaltung 0,3)
ist die Lücke geschlossen; die Reserve der Mindestdividende bleibt mit 0,87 Punkten unter dem Vorschlag von 1,0.

**Korrektur 58** (Abschnitt 4): Aussage im Gesamtkonzept zur Verwaltung in Estland und zu 1,02 Punkten des BIP nicht belegt.

**Offen:** Stabilitätsmechanismus ohne neue Steuer (Ausgleichsrücklage, Dividende über gleitenden Mehrjahresdurchschnitt); Liste der Aufgaben,
die gestrichen werden können; Wahl zwischen P4 und P5.

**Geprüft:** `python3 modell/alles.py`. **Wodurch aufgefallen:** Frage der Initiative nach Belegen; Abgleich mit dem Konzepttext.

*Skript: `modell/justierung.py`. Quellen: NKR/Fraunhofer FOKUS (2015); NKR/McKinsey (2017); NKR-Jahresbericht 2025 (BT-Drs. 21/3050); Eurostat
gov_10a_exp (COFOG GF01, GF0101); Okunogbe und Pouliquen (2022); Banerjee u. a. (2020); Bundesrechnungshof (2023); Flyvbjerg und Budzier (2013);
e-Estonia; Falck, Guo, Pfaffl (ifo Schnelldienst 11/2024).*

---

### v3.36 — Ablösung statt Umbau der Verwaltung; Dach auf Kernaufgaben; stabile Pakete

**Art der Änderung: MINOR, keine Zahl des Konzepts bewegt.** 10. Oktober 2026.

**Leitlinie der Initiative (10.10.2026, sinngemäß).** Größere Digitalisierungsgewinne entstehen, wenn neue Regeln von Beginn an digital
umgesetzt werden; die bisherigen Belege betreffen überwiegend nachträglich umgebaute Strukturen. 28:28 strebt eine Ablösung an, die alte
Regeln und Verfahrenswege vollständig ersetzt; 1 % des BIP erscheint dann eher vorsichtig (Vergleich: Onlinehandel gegen Ladengeschäft bei
Raum- und Personalkosten). Das Dach beschränkt sich auf die benannten Kernaufgaben; Steuerungs- und Subventionsmechanismen werden weitreichend
auf die Gemeindeebene verlagert (Beispiel Agrarförderung: Schutz über die Mehrwertsteuer und ihre Regionalität, notfalls handelt das Dach
protektionistisch, ohne einzelnen Ländern Subventionen zuzuweisen). Eine gewisse Freiheit gegenüber Studien, die im heutigen Regelwerk
verhaftet sind, ist angebracht.

**Umsetzung als prüfbare Setzung.** Statt Umbau-Studien die Verwaltungskosten der Verfahren, die 28:28 abschafft:
- Verwaltung der Sozialschutzsysteme in Deutschland: 1,12 % des BIP (Eurostat tps00098: Sozialschutzausgaben 31,28 % des BIP; tps00101:
  davon Verwaltung 3,59 %; 2024 vorläufig). Entfällt durch Steuerfinanzierung ohne Beiträge und automatische Dividende zu 40 bis 70 %
  (**Setzung**; Gesundheit und Rentenübergang bleiben zu verwalten): 0,45 bis 0,78 % des BIP. Übertragung auf den Klub: **Annahme**.
- Dach: Der Posten „Wirtschaftsraum, Agrar, Energie, Netze“ (3,75 %) entspricht den Wirtschaftsausgaben (COFOG GF04, EU27 2024: 5,3 %)
  ohne örtlichen Verkehr (1,48 bei den Gemeinden). Zerlegung EU27 2024: Verkehr 2,5; allgemeine Wirtschafts- und Arbeitsmarktangelegenheiten
  1,0; Energie 0,6; Landwirtschaft 0,3; Industrie und Bau 0,2; Rest 0,7 (`daten/aggregate/dach_verwaltung_2024.csv`). Abgabe an die
  Gemeindeebene ohne zusätzliches Gemeindebudget: S1 Landwirtschaft, Industrie, halbe Energie = 0,8; S2 dazu halbe allgemeine Wirtschafts-
  und Arbeitsmarktangelegenheiten und halber Rest = 1,65 (**Setzung**; EU27-Anteile als Annahme für den Klub; Energie 2024 noch erhöht).

**Pakete (`modell/justierung.py`, erweitert; Grundlage: 28 % bleibt, Stufen 1/1,5/2/3, Erbschaftsfreibetrag 100.000 €, Vermögensteuer 1,5 %):**
  - P6 ohne Mehrwertsteuer-Erhöhung, Ablösung 0,45, Dach S1: +2.72; Lücke 0.2; Reserve 0.68; stabil nein
  - P7 Mehrwertsteuer +1, Ablösung 0,45, Dach S1: +3.1; Lücke -0.18; Reserve 1.06; stabil ja
  - P8 ohne Mehrwertsteuer-Erhöhung, Ablösung 0,45, Dach S2: +3.57; Lücke -0.65; Reserve 1.53; stabil ja
  - P6 ohne Mehrwertsteuer-Erhöhung, Ablösung 0,78, Dach S1: +3.05; Lücke -0.13; Reserve 1.01; stabil ja
  - P7 Mehrwertsteuer +1, Ablösung 0,78, Dach S1: +3.43; Lücke -0.51; Reserve 1.39; stabil ja
  - P8 ohne Mehrwertsteuer-Erhöhung, Ablösung 0,78, Dach S2: +3.9; Lücke -0.98; Reserve 1.86; stabil ja
Ohne Mehrwertsteuererhöhung ist das Konzept stabil, wenn die Ablösung am oberen Rand gelingt (P6) oder das Dach weitreichend entlastet wird (P8).

**Rechtliche Vorbehalte (nach Kenntnis, in dieser Sitzung nicht geprüft):** Eine Mehrwertsteuer, die nach Herkunft unterscheidet, wäre mit dem
Diskriminierungsverbot (Art. 110 AEUV) und der Mehrwertsteuer-Systemrichtlinie nicht vereinbar; zulässig erscheint eine Staffelung nach
Fußabdruck, die Transportwege einschließt und so regionale Ware indirekt begünstigt. Außenzölle und Handelspolitik sind ausschließliche
Zuständigkeit der EU (Art. 3 Abs. 1 AEUV); ein Klub von EU-Staaten kann nicht selbst protektionistisch handeln.

**Offen:** Wahl des Pakets; Aufgabenliste des Dachs im Einzelnen; Stabilitätsmechanismus (Ausgleichsrücklage) als zusätzliche Sicherung.

**Geprüft:** `python3 modell/alles.py`. **Wodurch aufgefallen:** Leitlinie der Initiative.

*Skript: `modell/justierung.py`. Quellen: Eurostat gov_10a_exp (COFOG GF04 und Teilposten, EU27 2024), tps00098, tps00101 (WebFetch 10.10.2026).*

### v3.37 — Entscheidungen eingerechnet: Quote 30,2 %, Deckung ohne Lücke; Korrektur 59

**Art der Änderung: MAJOR in der Rechnung (Quote, Obergrenze, Deckung bewegt); die veröffentlichten Texte bleiben bis zur Freigabe auf
v3.36 (Fassung 7. Oktober 2026).** 10. Oktober 2026.

**Entscheidungen der Initiative (10.10.2026).** „Wir folgen allen Empfehlungen“ (E1 C, E2 V2 im Klubschnitt, E3 je Land, E4 81,3 %); Paket
P8; 28:28 bleibt; Verteidigung bleibt außer Betracht; die Obergrenze des Dachs darf sich anpassen. Zum Rechtsrahmen: „Auf den aktuellen
Rechtsrahmen der EU nehmen wir nicht zwingend Rücksicht. Eine starke Gruppe kann neue Forderungen durchsetzen.“ Die Vorbehalte aus v3.36
(Art. 110 AEUV, Art. 3 Abs. 1 AEUV) bleiben als Sachinformation im Logbuch; sie sind keine Bedingung der Rechnung mehr.

**Umsetzung in `modell/gesamtrechnung.py` (neue Parameter in `gesamtrechnung.toml`, Originale in `modell/rahmen/` unverändert):**
- `dach_kuerzung_wirtschaftsraum` 1,65: Posten „Wirtschaftsraum, Agrar, Energie, Netze“ 3,75 → 2,10 % des BIP; Summe A 8,94 → 7,29.
  Die Selbstprüfung gegen `final.pfad()` rechnet weiter mit dem Original (33 Jahre exakt).
- `label_effektiv_pct` 16,88 (E1 C): Konsum 8,95 → 7,76 % des BIP (deutsche Basis). `tragfaehigkeit.py` bricht ab, wenn der Parameter von
  `nachfrage.json` abweicht.
- `tarif_stufen_vielfache` 1/1,5/2/3: Einkommen 7,78 → 8,92 % (Kernmodell, grob); Stufen DE 2028: 12.847 / 19.270 / 25.694 / 38.541 €.
  Länderrechnungen, Anreize und Ländervergleich lesen die Vielfachen jetzt aus `tarif_grundbedarf.json`.
- Erbschaftsfreibetrag 100.000 €: +0,13 % (150.000 Erwerbe über 200.000 € je Jahr, **Annahme**; Satz 28 % statt 29 % in v3.36).
- Vermögensteuer 1,5 %: +0,19 % (Hälfte Ausweichen, **Annahme**).
- E2/E3: `tabelle_laender_div` führt V2 (gleicher Anteil am eigenen BIP je Kopf) und die Gemeindeformel je Land; V3a zum Vergleich.
  2028 unter der Mindestdividende (halbes Existenzminimum am Wohnort): FR 522/529, ES 399/445, SI 388/446, EE 356/473 €
  je Erwachsenem und Monat (Euro 2028, nominal). Das Kriterium der Quote gilt für den Klubschnitt.

**Bewegte Zahlen:**

| Größe | v3.36 | v3.37 |
|---|---|---|
| strenge Mindestquote | 31,85 | 30,20 |
| Quote (% des BIP) | 31,9 | **30,2** |
| Obergrenze (% dessen, was A einzieht) | 35 | **32** |
| Ebene A 2028 / Höchstbedarf (2035) | 9,64 / 10,59 | 7,99 / 8,94 |
| Deckung nachgewiesen (deutsche Basis) | 30,17 | **30,44** |
| Lücke (Quote minus Deckung) | 1,73 (nach E1 C 2,92) | **−0,24** (Überschuss, 33 Mrd € Klub 2028) |
| Reserve bis zur Mindestdividende / mit Überschuss | 0,88 / – | 0,84 / **1,08** (Kriterium 1,0: stabil) |
| Entlastung gegen heute | 1,11 | 2,81 Punkte (388 Mrd € Klub 2028) |
| Klubdividende 2028 je Einwohner (€ im Monat, Euro 2028) | 537 | 535 (durch das Kriterium bestimmt; Unterschied aus der Rundung der Quote) |

Die Dividende bleibt nahezu gleich, weil die Quote aus der Mindestdividende abgeleitet wird: Die Kürzung des Dachs senkt die Quote, nicht die
Dividende. Eine höhere Dividende statt einer niedrigeren Quote wäre eine eigene Entscheidung (Quote 31,9 hielte die Dividende um 1,65 Punkte
des BIP höher, die Deckung reichte dann nicht).

**Nebenwirkung der steileren Stufen (`modell/anreize.py`):** Der Abgabenkeil unter 28:28 steigt bei den Modellhaushalten um 2,3 bis 3,5
Punkte (z. B. 18,10 → 20,42 %); der Abbau des Keils gegen heute sinkt im Klubschnitt von 28,5 auf 25,8 Punkte, der nicht eingerechnete
Niveaueffekt des Angebots (Obergrenze, zentral) von 8,0 auf 7,2 %. Die Übergangsrechnung (V2B) braucht 2,03 statt 1,86 % des Topfes.

**Obergrenze 32 %:** nicht gedeckt sind die Häufung der drei Finanzierungsrisiken (32,04 %) und Verteidigung 3,5 % (33,84 %; außer Betracht).

**Korrektur 59** (Abschnitt 4): Ablösung der Sozialverwaltung in v3.36 gegen die Lücke der Quote gerechnet.

**Folgen außerhalb der Rechnung:** `modell/pruefe_konzept.py` meldet 21 von 22 Stufen; die Stufe „Gesamtkonzept gegen Rechnung“ schlägt
**bewusst** fehl, weil Gesamtkonzept, Kurzfassung und Webseite bis zur Freigabe des Textentwurfs auf v3.36 stehen. `justierung.py` rechnet
seit v3.37 auf eingefrorenen Eingängen (Stand v3.36, `daten/aggregate/justierung_basis_v336.json`) und dokumentiert die Entscheidungsgrundlage.

**Grenzen:** Deckung auf deutscher Basis (B12 auf Klubebene offen); Einkommensteuer aus dem Kernmodell mit sieben Gruppen; Erbschaft,
Vermögen, Dach S2 und die Übertragung der EU27-Anteile auf den Klub sind Annahmen oder Setzungen. Der Überschuss von 0,24 Punkten liegt
innerhalb dieser Unsicherheit.

**Geprüft:** `python3 modell/alles.py` (21 von 22, siehe oben). **Wodurch aufgefallen:** Auftrag der Initiative („P8 … Go on“).

*Skripte: `modell/gesamtrechnung.py`, `modell/tarif_grundbedarf.py`, `modell/tragfaehigkeit.py`, `modell/justierung.py`, `modell/nachfrage.py`,
`modell/laender/rechne.py`, `modell/anreize.py`, `modell/laendervergleich.py`. Quellen wie v3.33 bis v3.36.*

### v3.38 — Deutscher Textentwurf zur Freigabe; Deutschland nach V2

**Art der Änderung: MINOR (Text und Darstellung); in der Rechnung bewegt sich nur die Reihe Deutschland (V2 statt V3a).** 10. Oktober 2026.

**Entscheidung der Initiative (10.10.2026):** „Wie vorgeschlagen“: Die Ersparnis am Dach senkt die Quote (30,2 %), sie erhöht nicht die
Dividende.

**Rechnung.** `gesamtrechnung.py`: Die Reihe Deutschland (`de_land`, `erw_de_*`, `punkt_bip_eur_de`, Sensitivität, Webseite) folgt jetzt
der Entscheidung E2 (V2: BIP je Kopf Deutschland gegen Klub, Faktor `f_de` 1,0875) statt dem Preisniveau (`r_de` 1,0086, V3a).
Bewegte Zahlen (Euro je Monat, Preise 2028): Deutschland je Einwohner 2028 539 → 581, Tiefpunkt 531 → 572 (2032), 2060 732 → 789;
je Erwachsenem 2028 588 → 634, 2060 798 → 860; ein Punkt des BIP 45 → 49 € (Deutschland). Klubwerte, Quote und Deckung unverändert.
Neu ausgegeben: `gemeinde_einw_de` 3.913 €, `gemeinde_kind_de` 13.729 € (Jahr, 2028, nominal), `verw_zehntel_eur` 7 €, `laender_unter_boden_v2`.
`laendervergleich.py`: Dividende der zehn Staaten nach V2 (übrige Länder weiter Boden, als Lücke gekennzeichnet).

**Text (Entwurf, `ENTWURF=1`):** Gesamtkonzept (15 Seiten) und Kurzfassung (2 Seiten) in `dokumente/entwurf/`, Webseite Deutsch in
`seite/entwurf/de.html` mit rotem Hinweis „Entwurf zur Freigabe“. Die veröffentlichte Fassung (7. Oktober 2026) bleibt unberührt.
Inhalt der Änderungen: Dividende und Gemeindeformel nach V2/E3 mit Ländertabellen; Boden als Kriterium im Klubschnitt, vier Länder
darunter offen genannt; Dach auf Kernaufgaben (Posten 3,75 → 2,10, Herleitung COFOG GF04); Label nach Fußabdruck, effektiv 16,9 %, regionale
Wirkung nicht belegt (−0,04 % des BIP), Salienz empirisch offen; Tarifstufen 1/1,5/2/3; Erbschaft 100.000 €; Vermögen 1,5 %; Deckung mit
Überschuss 0,24 innerhalb der Unsicherheit; Stabilität (Reserve 1,08); Ablösung der Sozialverwaltung außerhalb der Quote (Korrektur 59);
Länderstandard und Klubquote 81,55 % bei Regierungspfaden FR/ES/NL; Rechtsrahmen nach Entscheidung nicht bindend, Kollisionen benannt
(Art. 113, 110, 3 AEUV); Estland-Aussage zurückgezogen (Korrektur 58); Webseite: Verwaltungsvergleich mit Estland ersetzt.

**Geprüft:** Behauptung „über 95 % haben mehr“ gegen die engeren Stufen: Im Kernmodell (`modell/kern/modell-2828.py`, Stand A, Euro 2026,
Alleinstehende ohne Kinder, Dividendenstufe 50 %, nach Mehrwertsteuer-Mehrbelastung) bleibt der Nettovorteil für alle Bruttoeinkommen von
15.000 bis 150.000 € positiv (+6.362 bis +12.157 € im Jahr statt +6.548 bis +14.071 €). Die 95 % beruhen dort auf Risikogruppen
(Transferbezieher, sehr große Vermögen), nicht auf Erwerbseinkommen; die Aussage bleibt mit Kennzeichnung „Schätzung“ stehen. **Grenze:**
Stand A (Quote 27,91 %, Label 20 %), keine Mikrosimulation.

**Prüfung:** `modell/pruefe_konzept.py --entwurf` (neu, 54 Prüfungen, 0 Fehler), neue Stufe „Textentwurf gegen Rechnung“ in `alles.py`
(23 Stufen). Die Stufe „Gesamtkonzept gegen Rechnung“ bleibt bis zur Übernahme des Entwurfs bewusst rot (v3.37).

**Wodurch aufgefallen:** Auftrag der Initiative; V2-Reihe Deutschland beim Lesen des Entwurfs (Abschnitt 4 nannte noch das Preisniveau).

*Skripte: `dokumente/werkzeuge/gesamtkonzept-bau.js`, `kurzfassung-bau.js`, `seite/werkzeuge/seite_bau.py`, `modell/pruefe_konzept.py`,
`modell/gesamtrechnung.py`, `modell/laendervergleich.py`. Quellen wie v3.33 bis v3.37.*

### v3.39 — Freigabe: Fassung 10. Oktober 2026 übernommen, sechs Sprachfassungen

**Art der Änderung: MINOR (Veröffentlichung), keine Zahl der Rechnung bewegt.** 10. Oktober 2026.

**Freigabe der Initiative (10.10.2026)** mit Korrekturen an der Webseite: Hinweis unter den Kennzahlen nur „* Schätzung des Projekts.“
(„Beträge in Preisen von 2028“ gestrichen); Zwischentitel „Das heutige System:“ und „Das Konzept:“ dunkelblau wie der übrige Text (vorher
Rot bzw. Grün); Untertitel „Starke Gemeinden, starke Bürger, ein starkes europäisches Dach“; Text „… entscheidet selbst über Finanzen und
die Weitergabe an andere Verwaltungen“; Dreiecksgrafik neu gesetzt (Dreiecksfläche, gerade Pfeile mit Beschriftung entlang der Seiten,
Dividende als Grundlinie); „Du“ statt „Sie“ mit Untertitel „klar geregelte Abgaben“, dazu „Deine Gemeinde“ (Angleichung an das Du).
Nebenbefund: In der mobilen Grafik fehlten seit v3.15 die Pfeilspitzen (Marker lagen in der ausgeblendeten breiten Grafik); behoben.

**Übernahme:** Gesamtkonzept und Kurzfassung in `dokumente/` (Fassung 10. Oktober 2026, Quote 30,2 %, Obergrenze 32 %), Webseite in sechs
Sprachen in `seite/stand-b/`. Entwurfsordner entfernt (Inhalt in v3.38). Die geänderten Textschlüssel (17) sind für EN, FR, IT, ES, PL vom
KI-System übersetzt; **muttersprachlich zu prüfen** (B16), mindestens Französisch und Polnisch. Informelle Anrede in der Grafik:
Toi / Tu / Tú / Ty.

**Geprüft:** `python3 modell/alles.py`; `pruefe_konzept.py` 59 Prüfungen ohne Fehler (die bewusst rote Stufe aus v3.37 ist damit grün);
Grafik in allen sechs Sprachen bei 1.200 und 390 Pixel Breite angesehen. **Wodurch aufgefallen:** Durchsicht des Entwurfs durch die Initiative.

### v3.40 — Webseite: Ansprache vom Kleinen zum Großen

**Art der Änderung: PATCH (Aufbau der Webseite), keine Zahl bewegt.** 12. Oktober 2026.

**Wunsch der Initiative (12.10.2026):** Nach „Das Konzept:“ folgen zuerst die Regeln für den Einzelnen („Wenige Regeln, ein Prinzip“), dann
der Rechner; der Teil zu Gemeinde und Dach („Starke Gemeinden, starke Bürger, ein starkes europäisches Dach“ mit Dreiecksgrafik, Dividende,
drei Ebenen und Verteilung von 100 €) steht danach, vor „Ihre Gemeinde rechnet selbst“.

**Umsetzung:** `seite/werkzeuge/vorlage.html`, Abschnitte umgestellt: `#konzept` (Kicker und Bausteine), `#rechner`, `#ebenen` (neu benannt,
vorher Teil von `#konzept`), `#gemeinde`. Texte und Zahlen unverändert; alle sechs Sprachfassungen neu gebaut. Navigation „Konstruktion“
und Schaltfläche „Konzept ansehen“ führen weiter auf `#konzept`, jetzt auf die Bausteine.

**Geprüft:** `python3 modell/alles.py`; `pruefe_konzept.py` 59 ohne Fehler; Seite ganz angesehen (1.200 Pixel), keine Skriptfehler.
**Wodurch aufgefallen:** Wunsch der Initiative.

### v3.41 — Gesamtkonzept als Einführung (RTF), Quellenverzeichnis

**Art der Änderung: MINOR (Text), keine Zahl der Rechnung bewegt.** 12. Oktober 2026.

**Auftrag der Initiative (12.10.2026):** Gesamtkonzept wie die Webseite vom Kleinen zum Großen umbauen; die missverständlichen Begriffe
„Boden“ und „Klub“ ersetzen; die Kooperation im Möglichkeitsraum als Möglichkeit, nicht als Bedingung, nach dem Menschen an seinem Ort
beschreiben; RTF mit kurzem Inhaltsverzeichnis und vollständigem externem Quellenverzeichnis (Titel, Autor, Jahr, Link mit Abruftag);
Begriffe und Rechnungen am Anfang des Gedankengangs herleiten; keine Bezüge auf frühere Fassungen; Einführung statt Differenzierung.

**Umsetzung:** `dokumente/werkzeuge/gesamtkonzept_rtf.py` → `dokumente/TAX-2828-Gesamtkonzept.rtf` (17 Seiten, davon 5 Quellen).
Alle Zahlen aus `gesamtrechnung.json`, `tragfaehigkeit.json`, `tarif_grundbedarf.json`, `nachfrage.json`, `moeglichkeitsraum.csv`.
Aufbau: 1 Worum es geht; 2 Der einzelne Mensch an seinem Ort (Grundbedarf als Maß, Tarif, Kapital/Erbschaft/Vermögen, Label, CO₂,
keine Sozialbeiträge und Bestandsgarantie, Dividende, Rechenbeispiel); 3 Die Gemeinde (Aufgaben, Herleitung der Formel, Grundstücksabgabe,
Selbstentscheidung); 4 Das gemeinsame Dach (Einzug und Obergrenze, Aufgaben, Unternehmen am Ort der Kunden, Mehrheit); 5 Kooperation im
Möglichkeitsraum (Nutzen, gleiche Regeln und nationaler Ausgangspunkt, Altschulden, Möglichkeitsraum); 6 Rechnung (Abgabenquote abgeleitet,
Zeitpfad, Deckung und Stabilität, Gesamtlast); 7 Offen; 8 Zahlengrundlage; Quellenverzeichnis.
Begriffe: „Staatengemeinschaft“/„teilnehmende Staaten“ statt „Klub“; „gemeinsames Dach“ statt „Ebene A“; „Mindestniveau der Dividende“
statt „Boden“; „Grundstücksabgabe (Bodenwert)“ statt „Bodenwertabgabe“; „Abgabenquote“ und „BIP“ beim ersten Gebrauch erklärt.

**Quellenverzeichnis:** `daten/quellen_verzeichnis.json`, 154 Einträge in sechs Gruppen, von einem Rechercheagenten aus den Dateien des
Repositorys zusammengestellt (DOIs teils am 12.10.2026 aufgelöst). 80 Einträge ohne Link, 28 ohne Abruftag (vor allem Gesetze und
Länderquellen, deren Fundstelle das Repository nicht verzeichnet); Vermerke „Sekundärquelle“, „Original nicht eingesehen“, „Link nicht
geprüft“, „maschinell gelesen“ im Verzeichnis. Autorennamen der zitierten Werke sind auf ausdrücklichen Wunsch aufgenommen (die Regel
„keine Personennamen aus Quellen“ betrifft Texte, nicht Literaturangaben).

**Befunde des Agenten (offen):** Tabellenangabe OECD Taxing Wages uneinheitlich (Tabelle 3.1 gegen Tab. 1.2/1.4/1.7); QUELLEN.md nennt
365,9 statt 365,8 Mio für „Sechs genügen“; Abrufdatum der deutschen Schuldenquote 2024 widersprüchlich (quellen.csv gegen eingangswerte.csv);
Jahresangaben einzelner Literatur (Melguizo/González-Páramo, Gechert/Heimberger 2022, Benzarti u. a. 2020 als Zeitschriftenfassung);
Frankreich nimmt die Schuldenquote 2025 von INSEE statt Eurostat (Standard 1.3, im toml vermerkt).
**Widerspruch Rechner der Webseite:** Der Rechner besteuert nur den Bruttolohn; Deckungsrechnung und Gesamtkonzept behandeln die
Dividende der Erwachsenen als steuerpflichtig. Zu entscheiden und anzugleichen.

**Geprüft:** RTF in PDF gewandelt und vollständig gelesen; `python3 modell/alles.py`. **Wodurch aufgefallen:** Auftrag der Initiative.

### v3.42 — Sozialschutz und Übergang: zwei Vorschläge geprüft und zusammengeführt; Korrektur 60

**Art der Änderung: MINOR (neue Prüfrechnung), keine Zahl der Gesamtrechnung bewegt.** 16. Oktober 2026.

**Auftrag der Initiative (16.10.2026):** Die Vorschläge „Generationenbaustein“ und „Hütte · Route · Seil“ (Projektraum) auf Anwendbarkeit und Sinn
prüfen, die drei Stränge zusammenführen, Recherchen ergänzen, eine Modellrechnung vorbereiten; Bedeutung für die Finanzierungsregel 28:28.

**Daten (Rechercheagent, WebFetch 16.10.2026, maschinell aus dem Abruf gelesen, an der Quelle zu prüfen):** Eurostat `gov_10a_exp` 2024, COFOG GF07,
GF10 und GF1001–GF1009 je Land (SDMX-TSV; Stichproben per JSON bestätigt); `nasa_10_pens1` (Tabelle 29, erworbene Rentenansprüche, 2021);
`demo_pjanind` (Anteil 65+, 2024); Ageing Report 2024, amtliche Länderberichte (2022, 2030–2070; 2028 nicht veröffentlicht). Ablage
`daten/aggregate/sozialschutz_2024.json`. Offen: Hauptbericht-Tabelle je Land nicht lesbar; Abweichung AT zwischen Länderbericht und Tabelle 5.
**Faktencheck** der Sekundärangaben (zweiter Agent): `projekt/faktencheck_vorschlaege_2026-10-16.json`; 8 bestätigt, 4 abweichend (Frankreich,
RAND-Quellen, Nichtinanspruchnahme, Kostenkonzentration nur bifg), Sozialbudget 2024 nur Sekundärquelle.

**Rechnung `modell/sozialschutz.py` (Schätzung, Setzungen in `sozialschutz.toml`):** Sozialschutz 2024 20,07 % BIP (zehn Staaten); Zuordnung nach dem
Hütte-Vorschlag: Hütte 13,26 · Route 4,10 · Seil 2,72 gegen Dividende 11,86. Zugesagtes Z (Ansprüche über der Dividende, vor dem Stichtag 2028
erworben, Kohortenschema, skaliert auf Tabelle 29): **2028 8,86 %, 2040 8,31 %, 2050 6,16 %, 2060 3,46 %, unter 0,1 ab 2074**; je Land 2028
von 0 (DK) bis 14,0 % (AT). Gegenprobe Barwert gegen Tabelle 29: DE 329/320, FR 413/397, AT 438/450 %. Dauerzustand nach Auslauf: 19,33 % gegen
20,07 % heute. Z über Steuern: Quote 2028 39,7 %, Lücke 9,3; über Schuld: +223 Punkte Schuldenquote bis 2069. Mit Z, Pflicht-Route, Seil und
Härtefall (Mitte 0,65) Gesamtlast 2028 rund 54 % gegen 40,76 % heute.

**Befunde:** (1) Bestandsgarantie und Härtefallfonds sind in keinem Rechenskript finanziert. (2) Die Hütte-Zuordnung für Ältere (7,0 % BIP)
übersteigt die Dividende der über 65-Jährigen (2,7 %) deutlich. (3) H2 (50 % Anrechnung) widerspricht der Aussage „mindestens 72 Cent je Euro“.
(4) Gesundheit über Steuern (65 %) hebt die Quote um 5,0 Punkte und ist mit 28:28 nicht zu decken. (5) Projektsteuerung „Geltende Fassung“
stand auf dem 7. Oktober (nachgeführt). (6) Der Hütte-Vorschlag nimmt Korrektur 59 als nächste Nummer an; richtig ist 60.

**Korrektur 60** (Abschnitt 4): Gesamtlast-Aussage ohne die Altansprüche.

**Ergebnis für 28:28:** Die Regel bleibt als Regel der Steuern haltbar, wenn Z über einen eigenen, sinkenden Übergangsbeitrag beim Ausgangsstaat
und Gesundheit und Seil über Prämien laufen; „keine Sozialabgaben“ gilt erst im Dauerzustand. Zusammenführung und Antwortbogen S1–S13:
`projekt/Zusammenfuehrung-Sozialschutz-2026-10-16.md`.

**Geprüft:** `python3 modell/alles.py` (neue Stufe „Sozialschutz und Übergang (Vorbereitung)“). **Wodurch aufgefallen:** Vorschläge zweier Agenten.

*Quellen: Eurostat gov_10a_exp, nasa_10_pens1, demo_pjanind (16.10.2026); European Commission/EPC, 2024 Ageing Report, Länderberichte und
Institutional Paper 279; Faktencheck-Datei (BMAS, DRV/WD 6, Destatis PM 455/2025, Pensionsmyndigheten, Folketing, Légifrance-Sekundärquellen,
bifg, Lohr u. a. 1986, Brook u. a. 1983, IZA DP 18420, JAMA Netw Open 2021, DIW, Diamond 2016, BVerfGE 53, 257).*

### v3.43 — Systemvarianten 25:25 (Viertellösung) und 33:33 (Drittellösung)

**Art der Änderung: MINOR (Prüfrechnung), keine Zahl der Gesamtrechnung bewegt.** 17. Oktober 2026.

**Auftrag der Initiative (17.10.2026, sinngemäß):** Das System soll klar, einfach und kommunizierbar bleiben, möglichst ohne Sonderfälle. Zwei
Wege prüfen, die die Finanzierung erleichtern: (1) 25:25 mit einer Dividende, die nur 25 % des höheren Existenzminimums einschließlich
Sozialabdeckung deckt, alle Steuerwerte auf 25 %; (2) 33:33, die Sozialabgaben eingeschlossen, Dividende wie gehabt, Einkommen, Kapital und
Mehrwertsteuer bis 33 %.

**Rechnung `modell/systemvarianten.py`** (Mindestquote mit den Funktionen der Gesamtrechnung; Deckung der Positionen auf deutscher Basis mit
skalierten Sätzen; Z mit der Dividende der Variante neu, `sozialschutz.py` dafür in Funktionen zerlegt, Ergebnis unverändert). Setzungen in
`systemvarianten.toml`; Sozialabdeckung = Gesundheit + Seil je Kopf (476 € im Monat, DE).

**Bewegte Zahlen (Prüfrechnung):** 25:25: Mindestniveau 387 €, Dividende DE 479 € (Erw., Monat, Preise 2028), Quote 27,3 (+ Härtefall 27,95),
Deckung 28,30, Saldo +0,35; Z 2028 9,54. 33:33: Quote mit Gesundheit, Seil und Z 2028 50,18, Deckung 33,96, Saldo −16,22, Dauerzustand −7,36;
nur mit Seil +0,39; Gesundheit und Seil dauerhaft aus Steuern erst bei Spitzensätzen um 45 %. 28:28 zum Vergleich mit Härtefall: −0,41.

**Hinweis:** Der Härtefall (0,65, Annahme) fehlt bisher in der Gesamtrechnung; mit ihm hat auch 28:28 einen Fehlbetrag von 0,41 (Befund v3.42).

**Geprüft:** `python3 modell/alles.py` (neue Stufe). **Wodurch aufgefallen:** Auftrag der Initiative.

*Quellen wie v3.42 (Eurostat gov_10a_exp, nasa_10_pens1, demo_pjanind, Ageing Report 2024); Kernmodell für die Einkommensteuer.*

### v3.44 — Drittellösung mit Dividende von einem Drittel; Altlasten außerhalb

**Art der Änderung: MINOR (Prüfrechnung), keine Zahl der Gesamtrechnung bewegt.** 17. Oktober 2026.

**Frage und Vorgabe der Initiative (17.10.2026):** Wurde 33:33 mit einer Dividende von einem Drittel des Existenzminimums gerechnet? (Nein: in v3.43
„wie gehabt“, Mindestniveau ½ Grundbedarf.) Altlasten aus Staatsschulden und Rentenansprüchen werden außerhalb finanziert; die Unterscheidung zwischen
echten Anlagen und Versprechen zulasten späterer Generationen ist diskutabel und muss nicht voll einkalkuliert sein. Lösung und Erzählung suchen.

**Rechnung `modell/systemvarianten.py`, erweitert:** Zinsdienst wahlweise außerhalb der Quote (Mindestquote mit Zins null; Zinsen aus dem Pfad der
Gesamtrechnung in den Altlastenbeitrag); Anteil der Gesundheit in den Steuern als Parameter; Prämien je Einwohner und Dividende nach Prämien;
Altlastenbeitrag mit Z voll und halb. Neue Systeme 28A, 25A, 33A, 33G, 33L in `systemvarianten.toml`.

**Bewegte Zahlen (Prüfrechnung, 2028):** 28:28 Altlasten außerhalb: Quote 28,5, Saldo +1,29, Dividende nach Prämien 67 € je Einwohner. 33:33 mit
Dividende ⅓ von Grundbedarf + Sozialabdeckung, Gesundheit und Seil in den Steuern: Saldo −5,26; mit ⅓ des Grundbedarfs: −2,06. **Lösung 33L:** Seil und
30 % der Gesundheit in den Steuern: Steuerbedarf 33,80, Deckung 33,96, Saldo +0,16; Dividende DE 618 € (Erw.); Gesundheitsprämie 245 € je Einwohner;
Altlastenbeitrag 10,73 (Z halb 6,27); Gesamtlast Dauerzustand 40,01. Ohne Prämie gleich teuer bei Dividende ¼ des Grundbedarfs (DE 351 €, Saldo −0,26).

**Grenzen:** wie v3.43; Hochkostenpool 30 % Setzung; Überschuss 0,16 klein. **Geprüft:** `python3 modell/alles.py`. **Wodurch aufgefallen:** Frage der Initiative.

*Quellen wie v3.42/v3.43; Kostenkonzentration: Wende/Schmitt, bifg 2021 (Faktencheck 16.10.2026).*

### v3.45 — Mehrwertsteuer-Sonderstufe, prämienfreie Drittellösung, Altlastenfonds mit Streckung

**Art der Änderung: MINOR (Prüfrechnungen), keine Zahl der Gesamtrechnung bewegt.** 17. Oktober 2026.

**Vorgaben der Initiative (17.10.2026):** Altlastenbeitrag nicht einseitig und nicht länderbezogen auf die Löhne; maximale Streckung, Tilgung bei
Einnahmenspitzen; prämienfreie Lösung prüfen; 33 % Mehrwertsteuer nur für die ganz schädlichen Produkte, kein Regelfall.

**Rechnungen:** `systemvarianten.py` erweitert (Sonderstufe je Produktgruppe; Lösen des Mindestniveaus auf einen Ziel-Saldo), neue Systeme 33M, 33N, 33P.
Neu `modell/altlasten.py` (+ `.toml`): Fonds mit Schuld 2028 (81,3 %) und Altrenten Z; gleichbleibender Beitrag; d(t+1) = d(t)(1+i)/(1+g) + Z − c;
Varianten Zieljahr/Zielquote, Zins 2,5/3,0, Z voll/halb, Deckel 100/120 %; Verteilung bei gemeinsamem Fonds je Staat.

**Bewegte Zahlen (Prüfrechnung):** Label 5–28 mit 33 nur für Alkohol/Tabak: effektiv 17,06 %, Deckung 32,85 (statt 33,96). 33M (Dividende ⅓, 618 €):
Saldo −0,95. **33N** (mit Prämie, ausgeglichen): Mindestniveau 30 % von Grundbedarf + Sozialabdeckung, Dividende DE 560 €, nach Prämien 227 € je Einwohner,
Saldo +0,15. **33P** (prämienfrei): Mindestniveau 18 % des Grundbedarfs, Dividende DE 265 €, nach Prämien 224 €, Saldo +0,23, Z 2028 10,46.
Fonds bis 2125 auf 60 %: Beitrag 1,06 bis 2,85 % BIP (3,2 bis 8,7 % Zuschlag auf alle Steuern), Schuldenspitze 149 bis 249 % um 2060–2065;
Deckel 120 % mit Z halb: 2,08 (33N) bzw. 2,75 (33P). Gemeinsamer Fonds: Altlast 2028 gegen Schnitt 12,2 %: AT +5,2 … DK −11,5 Punkte.

**Grenzen:** wie v3.43/v3.44; keine Rückwirkung der Schuldenquote auf den Zins; Tilgungsregel nicht beziffert. **Geprüft:** `python3 modell/alles.py`
(neue Stufe). **Wodurch aufgefallen:** Vorgaben der Initiative.

*Quellen wie v3.42–v3.44.*

### v3.46 — Beschlüsse: prämienfreies Drittel, Sonderstufe für Schädliches, Altlastenfonds bis 2098

**Art der Änderung: MINOR (Prüfrechnung der Beschlüsse), keine Zahl der Gesamtrechnung bewegt.** 17. Oktober 2026.

**Beschlüsse der Initiative (17.10.2026):** prämienfrei; 33 % Mehrwertsteuer für umwelt- und gesundheitsschädliche Produkte; Altrenten: anlagegedeckte voll,
der Rest zur Hälfte, die andere Hälfte der Verhandlung der Generationen unterworfen; Streckung höchstens 70 Jahre; gemeinsamer Fonds mit abschmelzender
Verrechnung je Staat; Quelle des Beitrags nach Empfehlung.

**Umsetzung:** System 33F in `systemvarianten.toml` (Sonderstufe 33 % für Alkohol/Tabak und Kraftstoffe, 32 % Mischsatz Fahrzeuge, Annahme 80 % Verbrenner;
Mindestniveau gelöst auf Saldo +0,2). `altlasten.py`/`.toml`: Abschnitt „beschluss“ (Z 50 %, da staatliche Systeme laut Tabelle 29 praktisch ungedeckt;
Zins 2,5 %; Tilgung bis 2098 auf 0 %); Verrechnung: Beitrag je Staat = c × (Anteil nach eigener Altlast 2028, linear in 30 Jahren auf 1).

**Bewegte Zahlen (Prüfrechnung):** 33F: Label effektiv 17,55 %, Deckung 33,04, Steuerbedarf 32,92, Dividende DE 281 € (Erw., Monat, Preise 2028),
Mindestniveau 201 €, Gesamtlast Dauerzustand 33,7 %. Fonds: Beitrag 3,15 % BIP (Zuschlag 9,6 % auf alle Steuern, 142 € je Einwohner), Schuldenspitze
109,4 % (2052), 2098 0 %; Zins 3 %: 3,53 %; Z 75 %: 4,24 %; Z 100 %: 5,33 %. Zuschlag 2028 je Staat von 0,9 (DK) bis 13,2 % (AT), ab 2058 einheitlich 9,6 %.

**Empfehlung:** Zuschlag auf alle Steuern statt Abzug von der Dividende (Tragfähigkeit, Leistungsfähigkeit, Breite, Sichtbarkeit).

**Offen gekennzeichnet:** Halbe Einrechnung der Altrenten bedeutet ohne weitere Verhandlung eine starke Kürzung bestehender Renten über der Dividende
(Beispiel 1.200 € → 741 €, Untergrenze Grundbedarf); Vertrauens- und Eigentumsschutz juristisch zu prüfen. Härtefall wird mit kleiner Dividende größer als
die Annahme 0,65 % BIP. **Geprüft:** `python3 modell/alles.py`. **Wodurch aufgefallen:** Beschlüsse der Initiative.

*Quellen wie v3.42–v3.45; Tabelle 29 (Eurostat nasa_10_pens1, 2021) für die Deckung der staatlichen Rentensysteme.*

### v3.47 — Drittel-System: Trends bis 2060, Haushalte gegen heute, Webseitenentwurf

**Art der Änderung: MINOR (Prüfrechnungen und Entwurf), keine Zahl der Gesamtrechnung bewegt.** 17. Oktober 2026.

**Auftrag der Initiative:** keine Halbierung der Altrenten, Altlasten Sache der Staaten; Allgemeingültigkeit des Bauplans; mit Prognosen belegbarer Trends rechnen;
Erzählung finden; Webseite zuerst auf Deutsch entwerfen.

**Neu:** `modell/projektion33.py` (+ `.toml`): Zeitpfad 33F 2028–2060 auf dem Grundpfad der Gesamtrechnung (Quote 21,8, Zinsen außerhalb), mit Trends für
Verbrenneranteil, Kraftstoffe (Projektionsbericht 2026, Verkehrsemissionen als Näherung), CO₂, Energie- und Tabaksteuer, Gesundheit und Pflege (Ageing Report 2024);
Variante Bürgerfonds. `modell/haushalte33.py` (+ `.toml`): Haushalte heute (Kernmodell, Recht 2026; 2035 mit IGES-Beitragssätzen) gegen 33F, Varianten Weitergabe
der Arbeitgeberbeiträge, Altlastenzuschlag, eigene Vorsorge; Rentnerfall; Raster für den Rechner. `seite/werkzeuge/entwurf33_bau.py`: deutscher Entwurf
`seite/entwurf/konzept33/de.html`, Quellen `seite/entwurf/QUELLEN-33.md`. Bericht `projekt/Drittel-Erzaehlung-Trends-2026-10-17.md`.

**Bewegte Zahlen (Prüfrechnung, Kaufkraft 2026):** Lenkungsanteil der Dividende 2028 59 % (3,09 % BIP). Dividende je Erwachsenem 270 € (2028), 175 € (2035),
98 € (2045), 48 € (2060); Mindestniveau 193 € ab 2034 unterschritten. Bürgerfonds (Hälfte angelegt): 191 € (2028), 69–79 € (2060). Haushalt alleinstehend
42.000 €: +588 €/Monat (Weitergabe, Vorsorge wie heute), +369 € mit Zuschlag 16,2 %, +96 € ohne Weitergabe; 2035 +567 €. Rentner 1.200 €: +114 €.
Grenzbelastung bei 55.000 €: 56 % → 34 %. Anteil mit mehr Geld: 100 % mit Weitergabe, 82 % ohne (67 % mit Zuschlag).

**Offen gekennzeichnet:** Die Dividende des Drittel-Systems ist unter den Trends nicht dauerhaft (Entscheidung F2). Die Weitergabe der Arbeitgeberbeiträge
entscheidet über das Ergebnis (Annahme). Kinderdividende (135 €) unter dem Kindergeld. Konsumquote des Kernmodells für die Haushaltsrechnung linear geglättet
(Sprünge der Grenzbelastung an den Stufengrenzen). Energiesteueranteil Kraftstoffe 85 % und Tabak/Alkoholsteuer 17,8 Mrd € Annahmen.
**Geprüft:** `python3 modell/alles.py` (32 Stufen); Seite im Browser (Desktop und 390 px, keine Skriptfehler). **Wodurch aufgefallen:** Auftrag der Initiative;
der Rückgang der Dividende zeigte sich erst mit den Trendpfaden.

*Quellen: Umweltbundesamt (Umweltbezogene Steuern 2024; Projektionsbericht 2026, Tabelle 2); Europäische Kommission, 2024 Ageing Report (IP 279, Tabellen 4 und 5,
maschinell gelesen); VO (EU) 2019/631 i. d. F. 2023/851, Ratsdokument ST 10065/1/26; ACEA (27.1.2026); Rat der EU (9.10.2026, ETS2); IGES für DAK (über Deutsches
Ärzteblatt 25.6.2024, eine Studie); Destatis (Zigaretten 2024). Abruf 16./17.10.2026.*

### v3.48 — Beschlüsse: Weitergabe ≥ 80 %, Rentenkürzung um eingesparte Beiträge, Mehrwertsteuer 25 %; Einwanderung

**Art der Änderung: MINOR (Prüfrechnungen und Entwurf), keine Zahl der Gesamtrechnung bewegt.** 17. Oktober 2026.

**Beschlüsse der Initiative (17.10.2026):** (1) Betriebe müssen mindestens 80 % der gesparten Arbeitgeberbeiträge in den Lohn geben. (2) Renten werden um die
eingesparten Sozialbeiträge gekürzt. (3) Die Mehrwertsteuerstufen 22 und 28 % werden zu 25 % zusammengefasst. **Frage:** Was bedeuten Einwanderungsziele?

**Umsetzung:** System 33R in `systemvarianten.toml` (Label 5/11/17/25, Sonderstufe 33 %, Fahrzeug-Mischsatz 31 %, Saldo +0,2). `sozialschutz.py`: Parameter
`KUERZUNG` (Anspruch × (1 − Satz)); `altlasten.toml`: Kürzung 12,35 % (Kranken- und Pflegebeitrag der Rentner in Deutschland 2026; **Annahme für alle zehn
Staaten**), Beschluss auf 33R mit vollen Altrenten (v3.47). `haushalte33.toml`: Weitergabe 0,8 (Pflicht) und 1,0; Zuschlag 13,7 %; Rente gekürzt.
`projektion33.toml`: System 33R. Neu `modell/einwanderung33.py` (+ `.toml`): zusätzliche Nettoeinwanderung 0,2 und 0,4 % der Bevölkerung je Jahr,
Erwerbsalter, Erwerbstätigkeit und Produktivität als Annahmen (kontrolliert / schwierige Integration). Webseitenentwurf auf 33R umgestellt.

**Bewegte Zahlen (Prüfrechnung, Kaufkraft 2026):** Label effektiv 18,82 % (33F: 17,55); Deckung 33,53; Dividende 2028 DE 308 € (Preise 2028) = 296 €,
2035 202 €, 2060 83 €; Mindestniveau 217 € ab 2034 unterschritten. Altrenten Z 2028 10,28 → 8,84 % BIP mit Kürzung. Fonds (Z voll, gekürzt): 4,59 % BIP =
Zuschlag 13,7 %, Spitze 153,6 % (2056). Haushalt alleinstehend 42.000 €, Weitergabe 80 %, Vorsorge wie heute: +474 € (mit Zuschlag +295 €); Paar mit einem
Einkommen, zwei Kinder, mit Zuschlag ab rund 55.000 € im Minus. Rentner: −18 € (900 €) bis −70 € (2.200 €), mit Zuschlag −35 bis −123 €. Grenzbelastung bei
55.000 €: 56,4 → 36,3 %. Einwanderung +0,4 %/Jahr (kontrolliert): Altenquotient 2060 0,52 → 0,42, BIP +20 %, je Kopf +4 %, Fondsbeitrag 4,59 → 3,95 % BIP,
Dividende 2060 83 → 148 €; schwierige Integration: BIP je Kopf −1,6 %, Dividende 2060 109 €.

**Offen gekennzeichnet:** Rentner verlieren leicht (Kürzung und höhere Mehrwertsteuer, volle Besteuerung). Kürzungssatz je Staat verschieden. Durchsetzung der
80-%-Pflicht offen. Demografische Ausgangswerte der Einwanderungsrechnung aus einer Aussage des Rats (ST 9160/24: heute drei, 2070 weniger als zwei Personen
im Erwerbsalter je Person über 65) interpoliert, keine Bevölkerungsprojektion gerechnet; keine Geburten, keine Rentner unter den Eingewanderten bis 2060.
**Geprüft:** `python3 modell/alles.py`; Seite im Browser. **Wodurch aufgefallen:** Beschlüsse und Frage der Initiative.

*Quellen: wie v3.47; Rat der EU ST 9160/24 (Altenquotient, Aussage); CaixaBank Research (Ageing Report 2024, Spanien: +33 % Zuwanderung senkt Rentenausgaben
um 1,4 Punkte; Sekundärquelle); Eurostat Erwerbstätigenquote 2024 (75,8 %, nicht eigens abgerufen).*

### v3.49 — Progression an den Stufen (Korrektur 61), Beschäftigung und Automatisierung, Leistungspaket und Namen

**Art der Änderung: MINOR (Korrektur einer Prüfrechnung, Szenarien, Entwurf), keine Zahl der Gesamtrechnung bewegt.** 17. Oktober 2026.

**Anlass:** Frage der Initiative, warum Automatisierung und billigere Arbeit keine stärkeren Gewinne bringen; Bitte, die Modellrechnung zu prüfen; Vorschlag,
das Leistungspaket gesamthaft sichtbar zu machen und Namen zu prüfen (Goldenes Drittel, Goldenes Netz, Zukunftsschatz, Transformationsdividende/TrafoDi).

**Prüfung:** (1) Beschäftigung, Automatisierung und Verschiebung zum Kapital waren in v3.47/v3.48 nicht enthalten (statische Anteile, Wachstum je Kopf 0,98 %).
(2) **Fehler (Korrektur 61):** `projektion33.py` hielt den Anteil der Einkommensteuer am BIP fest, obwohl die Stufen am Grundbedarf hängen, der nur zu 30 % den Löhnen
folgt (Mischindex § 28a SGB XII, an der Quelle zu prüfen). Mit realem Wachstum steigt der Anteil (Kernmodell: Einkommen × 1,366 bis 2060 → Anteil × 1,17 bei voller
Preisbindung). (3) Der Rückgang der Konsumquote mit dem Einkommen (Kernmodell) wird nicht auf die Zeit übertragen (Sparquoten ohne Trend; Annahme).

**Neu:** `projektion33.py`: Funktion `progression`, Parameter `stufen_lohnanteil = 0,3`, Mindestniveau mit 30 % Lohnbindung, Leistungspaket (Netz in € je Kopf).
`modell/dynamik33.py` (+ `.toml`): Szenarien Beschäftigung +2,8/+4,6 % (Nachfrage −0,25 auf −3,5 % Arbeitskosten; Angebot Elastizität 0,05/0,10), KI +0,07/0,3/0,6 Pp
Produktivität (Acemoglu 2024; OECD 2024), Verschiebung zum Kapital 3 Punkte (effektive Belastung 21 % Arbeit / 32 % Kapital im Drittel-System, Annahmen).
Webseitenentwurf: Abschnitt „Was Du vom System bekommst“, Namen als Vorschlag, Automatisierung und Arbeit im Zeitpfad.

**Bewegte Zahlen (Prüfrechnung, Kaufkraft 2026):** Progression 2060 +1,24 Punkte BIP. Dividende 296 € (2028), 217 € (2035), 170 € (2045), 170 € (2060) statt 83 €;
Mindestniveau ab 2035 knapp unterschritten. Bürgerfonds (Hälfte): 2060 191–201 €. Szenarien 2060: KI 176–233 €, Beschäftigung +4,6 %: 183 €, alles zusammen
(KI 0,3/0,6, Verschiebung 3 Punkte): 242–273 €. Heutiges System bei Verschiebung um 3 Punkte: −0,64 Punkte BIP. Leistungspaket: Netz 524 € je Einwohner und Monat
(2028) → 770 € (2060); mit Dividende 820 → 940 €.

**Offen gekennzeichnet:** Wachstum wirkt vor allem über Löhne; die Dividende ist ein kleiner Rest des BIP. Die Progression ist eine Wahl (Stufen an Löhnen gebunden: kein
Zuwachs). Beschäftigungs- und KI-Wirkungen unsicher; KI-Annahmen können sich mit den Produktivitätsannahmen des Ageing Report überschneiden.
**Geprüft:** `python3 modell/alles.py`; Seite im Browser. **Wodurch aufgefallen:** Nachfrage der Initiative zur Automatisierung.

*Quellen: Acemoglu (2024), NBER WP 32487; Filippucci, Gal, Schief (OECD AI Papers 29, VoxEU 8.12.2024); Keane (2011); Chetty u. a. (2011); Lichter, Peichl, Siegloch
(2015, Meta-Studie Arbeitsnachfrage, nicht am Abruftag geprüft); OECD Taxing Wages 2025.*

### v3.50 — Das starke Netz als Grundversorgung; Finanzierung und Begriffe

**Art der Änderung: MINOR (Prüfrechnung, Entwurf), keine Zahl der Gesamtrechnung bewegt.** 17. Oktober 2026.

**Vorgabe der Initiative:** Kranken-, Pflege- und Rentenversicherung bieten nur eine brauchbare Grundversorgung ohne Extras, stets Raum und Anreiz für eigenes
Engagement; Name „Das starke Netz“; Finanzierung darstellen und Begriffe zuordnen.

**Befund vorab:** In v3.46–v3.49 waren Teile des Netzes nicht finanziert: Absicherung im Alter über der Dividende für Menschen ohne Altansprüche (Härtefall 0,65 %
als Annahme reicht nicht), Pflege außerhalb von GF07, Invalidität über dem Seil-Anteil. Das „Seil“ (2,72 %) finanzierte dagegen Lohnersatz (Extras im Sinne der Vorgabe).

**Neu:** `modell/netz33.py` (+ `.toml`): Netz als Grundversorgung: Gesundheit GF07 mit Kürzung des Katalogs 0/5/10 % (Annahme), Pflege Teilkasko 1,7 % BIP (Ageing Report
2024), davon 50 % schon in GF07 (Annahme), Grundbedarf bei Invalidität (2,2 % der Bevölkerung) und Arbeitslosigkeit (2,9 %), Waisen 0,05, Härtefall 0,65; Grundrente
ab 67 in drei Varianten: Volksrente für alle (Niederlande), Volksrente 2/3, Mindestrente mit Pflichtvorsorge (Faktor 0,125, Annahme). Dividende als Rest.
Webseitenentwurf: „Das starke Netz“, „Deine eigene Route“, Paket mit Vorschlagswerten.

**Bewegte Zahlen (Prüfrechnung, Kaufkraft 2026, Katalog −5 %):** Netz 2028 9,62 % BIP (bisher finanziert 11,12). Dividende 2028 373 € (bisher 296 €). Volksrente:
2060 148 €, Dauerzustand −51 € (nicht tragfähig; Netz 15,1 %). Zwei Drittel: Dauerzustand 95 €. Mindestrente mit Pflichtvorsorge: 2060 264 €, Dauerzustand 248 €
(Netz 10,9 %). Netz je Einwohner 454 € (2028) → 684 € (2060).

**Offen gekennzeichnet:** Kürzung des Leistungskatalogs, Mengen (Erwerbsminderung, Arbeitslose) und Faktor der Mindestrente sind Annahmen ohne Mikrodaten.
Mindestrente mit Anrechnung der eigenen Rente zur Hälfte wirkt als Grenzbelastung von 50 % auf kleine eigene Renten. Pflichtvorsorge ist eine Pflicht auf den Lohn
(Eigentum, kein Beitrag) und mit „0 € Sozialbeiträge“ zu erklären. Lohnersatz bei Arbeitslosigkeit entfällt als Pflichtleistung. Rechner und Zeitpfad des Entwurfs
noch ohne die Grundversorgung. **Geprüft:** `python3 modell/alles.py`. **Wodurch aufgefallen:** Vorgabe der Initiative; Prüfung, welche Leistungen das Netz trägt.

*Quellen: Ageing Report 2024 (Langzeitpflege EU27 1,7 % BIP, maschinell gelesen); Sozialschutz COFOG GF10 (sozialschutz_2024.json); Vorbilder AOW Niederlande,
Superannuation Australien, Arbeitslosenkassen Dänemark (allgemein bekannt, nicht eigens geprüft).*

### v3.51 — Beschluss: Netz als Grundversorgung mit Mindestrente und Pflichtvorsorge 10 %; fehlende Werte recherchiert; Konzept als Word-Datei

**Art der Änderung: MINOR (Prüfrechnung, Entwurf, Dokument), keine Zahl der Gesamtrechnung bewegt.** 17. Oktober 2026.

**Beschluss der Initiative:** Allen Empfehlungen aus v3.47–v3.50 wird gefolgt: Namen (Goldenes Drittel, starkes Netz, Transformationsdividende, eigene Route,
Zukunftsschatz), Grundversorgung ohne Extras, Mindestrente mit Pflichtvorsorge, Katalog −5 %. Fehlende Werte recherchieren, rechnen, Konzept als Word-Datei.

**Recherchiert:** 1,8 Mio. Erwerbsminderungsrenten Ende 2024 (DRV über sozialpolitik-aktuell.de; Anteil 2,15 % statt 2,2 % angenommen); Arbeitslosenquote Euroraum
6,2 % (Eurostat, Dezember 2025; Anteil 3,0 %); GKV-Leistungsausgaben 2024 311,7 Mrd € mit Fahrkosten 9,6, Reha 4,7, Zahnersatz 4,2, Krankengeld 20,5 Mrd € (BMG;
Größenordnung für den schlankeren Katalog; Krankengeld ist Geldleistung und liegt nicht in GF07); Grundsicherung im Alter 739.000 Personen Ende 2024 (Destatis über
Deutsches Ärzteblatt). **Nicht gefunden mit vertretbarem Aufwand:** Verteilung der künftigen eigenen Renten (Mikrodaten); Anteil der Pflege in GF07.

**Änderung der Rechnung:** `netz33.py`: Faktor der Mindestrente nicht mehr gesetzt (0,125), sondern aus der Verteilung VERT des Kernmodells berechnet (Pflichtvorsorge
10 %, 40 Sparjahre, 2,5 % real, Lohnwachstum 1 %, Bezugsdauer 20 Jahre, eigene Rente zur Hälfte angerechnet, 10 % mit langen Lücken; Annahmen) → Faktor 0,37–0,42
statt 0,125 (die frühere Setzung war zu günstig). Jahresreihe des Beschlusses (`beschluss`) für Haushalte, Rechner und Zeitpfad. `haushalte33.py`: Dividende nach
Beschluss, Pflichtvorsorge 10 % (Vergleich 18,6 %). Webseitenentwurf auf den Beschluss umgestellt. Neu `dokumente/werkzeuge/konzept33-bau.js` →
`dokumente/entwurf/TAX-Drittel-Konzept.docx` (+ PDF), alle Zahlen aus den Ergebnisdateien.

**Bewegte Zahlen (Prüfrechnung, Kaufkraft 2026):** Netz 9,63 % BIP (2028), 11,05 (2060), 11,91 (Dauerzustand). Dividende 373 € (2028), 294 € (2035), 246 € (2045),
234 € (2060), 174 € (Dauerzustand; mit Faktor 0,125 waren es 247 €). Pflicht 12 %: Dauerzustand 193 €. Haushalt alleinstehend 42.000 €, Weitergabe 80 %, Pflichtvorsorge
10 %: +826 € im Monat, mit Altlastenzuschlag 13,7 % +642 €; Paar mit einem Einkommen und zwei Kindern +540 € (mit Zuschlag).

**Offen gekennzeichnet:** Das Mehr der Haushalte beruht auch auf der Streckung der Altlasten im Fonds (Schuldenspitze 154 %); Rentner leicht im Minus; Kinderdividende
(187 € 2028) unter dem Kindergeld; Einwanderungs- und Automatisierungsrechnung noch mit der Dividende ohne Netz-Beschluss (Differenzen gültig, Niveaus nicht).
Inhaltsverzeichnis der Word-Datei wird beim Öffnen in Word aktualisiert (in der PDF-Fassung leer). **Geprüft:** `python3 modell/alles.py`; Dokument als PDF gerendert
und gesichtet. **Wodurch aufgefallen:** Beschluss der Initiative; Nachrechnung des Faktors der Mindestrente.

*Quellen: BMG, Finanzentwicklung der GKV 1.–4. Quartal 2024; DRV über sozialpolitik-aktuell.de (Abb. VIII.22); Eurostat Euro-Indikatoren (Arbeitslosigkeit); Destatis über
Deutsches Ärzteblatt (28.3.2025); weitere wie v3.47–v3.50.*

### v3.52 — Das Drittel-System im Möglichkeitsraum (30 Staaten)

**Art der Änderung: MINOR (Prüfrechnung, Dokument), keine Zahl der Gesamtrechnung bewegt.** 17. Oktober 2026.

**Auftrag:** Rechnung auch für den Möglichkeitsraum.

**Daten (neu abgerufen, Eurostat SDMX-TSV über Web-Abruf, 17.10.2026):** gov_10a_exp (GF07, GF10, GF1001, GF1002, GF1003, GF1005; 2023, S13), demo_pjanind
(Anteil 65+, 2024), une_rt_a (Arbeitslosenquote 2024), nama_10_gdp (BIP 2024), gov_10a_taxag (Steuern und Sozialbeiträge 2024), prc_ppp_ind (BIP je Kopf in KKS 2024),
gov_10dd_edpt1 (Schuldenquote 2024, EU27). Norwegen, Island, Schweiz: Schuldenquote **Annahme** (44 / 61 / 37 %, Größenordnung IMF, nicht geprüft). Abgelegt als
Aggregat `daten/aggregate/moeglichkeitsraum_2024.json`. Vereinigtes Königreich und Kanada nicht gerechnet (keine harmonisierten Daten).

**Neu:** `modell/moeglichkeitsraum33.py` (+ `.toml`): je Staat Netz aus Landesdaten, Grundbedarf nach Preisniveau, Dividende als Rest, eigener Altlastenfonds
(Schuld 2024 + Altrenten über der Dividende, gekürzt um 12,35 %, Tilgung bis 2098). Kernannahme: gleicher BIP-Anteil des Aufkommens wie auf deutscher Basis.
Konzept (Word) um Abschnitt 6.4 ergänzt.

**Bewegte Zahlen (Prüfrechnung):** 30 Staaten, 465,6 Mio. Menschen, BIP 19.515 Mrd € (2024). Abgabenquote heute im Mittel 39,8 %. Netz 2028 im Mittel 9,1 % BIP.
Dividende je Erwachsenem in deutscher Kaufkraft: 2028 im Mittel 357 €, Dauerzustand 205 € (Spanne Dauer: Frankreich 71 €, Tschechien 91 € bis Norwegen 442 €,
Luxemburg 1.001 €). Altlasten: Zuschlag im Mittel 12,1 % (Irland 2,2 %, Niederlande 4,9 % bis Italien 18,3 %, Frankreich 17,5 %, Griechenland 17,4 %).
Last neu 2028 (Drittel + eigener Fonds) 34,2 bis 39,7 %; höher als heute in Irland, Schweiz, Rumänien, Bulgarien, Malta.

**Offen gekennzeichnet:** Aufkommen je Staat nicht nach eigener Steuerbasis gerechnet; Irland (BIP überzeichnet); Schweiz (Gesundheit privat, Annahme 7 %);
nordische Staaten (Pflegedienste in GF1002, Altlast überzeichnet); Altrenten ohne Altersprofil und ohne Tabelle 29; Mindestrentenfaktor aus deutscher Verteilung.
**Geprüft:** `python3 modell/alles.py`. **Wodurch aufgefallen:** Auftrag der Initiative.

*Quellen: Eurostat (Datensätze wie oben), abgerufen 17.10.2026.*

### v3.53 — Möglichkeitsraum: Aufkommen nach eigener Steuerbasis, Altrenten auf Tabelle 29 begrenzt

**Art der Änderung: MINOR (Prüfrechnung, Dokument), keine Zahl der Gesamtrechnung bewegt.** 17. Oktober 2026.

**Anlass:** Fortsetzung v3.52 (offene Punkte: Aufkommen je Staat, Altrenten je Staat).

**Daten (neu abgerufen, Eurostat, 17.10.2026):** nama_10_gdp PC_GDP 2023: Arbeitnehmerentgelt (D1), Bruttobetriebsüberschuss und Selbständigeneinkommen
(B2A3G), Konsum der privaten Haushalte (P31_S14); nasa_10_pens1 PC_GDP S13PU F63_LE 2021 (Tabelle 29) für alle 30 Staaten. Ergänzt in `moeglichkeitsraum_2024.json`.

**Änderung:** `moeglichkeitsraum33.py`: Aufkommen je Staat = deutsche Positionen × (Lohn-, Gewinn-, Konsumanteil relativ zu Deutschland), übrige Positionen wie DE
(Parameter `aufkommen = "eigen"`, Vergleich `"gleich"` = v3.52). Altrenten je Staat auf die ungedeckten Ansprüche der Tabelle 29 skaliert (wie sozialschutz.z_laender).
Konzept (Word) Abschnitt 6.4 mit Spalte „Steuern neu“.

**Bewegte Zahlen (Prüfrechnung, Dividende in deutscher Kaufkraft):** Steuern neu 2028 28,6 % (Irland) bis 34,4 % (Griechenland), Mittel 32,8 %. Dividende 2028 im Mittel
326 € (v3.52: 357 €), Dauerzustand 161 € (v3.52: 205 €). Dauerzustand niedrig oder negativ: Schweden −42 €, Dänemark 2 €, Tschechien 15 €, Frankreich 22 €. Altlasten:
Dänemark 1,2 % Zuschlag (Tabelle 29: kaum ungedeckte Ansprüche), Italien und Frankreich 18 %; Mittel 12,2 %.

**Offen gekennzeichnet:** Wo die Dividende im Dauerzustand verschwindet, trägt das Drittel das Netz nur knapp; diese Staaten brauchen eigene Lösungen. Irland:
Gewinne multinationaler Konzerne werden im Bauplan am Ort der Kunden besteuert, die irische Basis ist überzeichnet. Vereinigtes Königreich und Kanada weiter offen.
**Geprüft:** `python3 modell/alles.py`. **Wodurch aufgefallen:** offene Punkte aus v3.52.

*Quellen: Eurostat nama_10_gdp, nasa_10_pens1 (abgerufen 17.10.2026).*

### v3.54 — Neustartverfahren für überschuldete Staaten (Vorschlag), Griechenland als Fall

**Art der Änderung: MINOR (Vorschlag, Prüfrechnung, Dokument), keine Zahl der Gesamtrechnung bewegt.** 17. Oktober 2026.

**Frage der Initiative:** Quasi-Insolvenzverfahren für überschuldete Staaten; wie wurde Griechenland saniert; verzichten Gläubiger und Bürger auf garantierte Leistungen?

**Recherchiert:** ESM (Hilfen 288,7 Mrd €; PSI 2012: 197 Mrd €, Schnitt 53,5 %, Beteiligung 97 %, −107 Mrd €; Erleichterungen 2017/2018); griechischer Staatsrat
2015 und 2019 (Rentenkürzungen verfassungswidrig; Sekundärquellen To Vima, European Pensions); Lastenausgleich 1952 (WD 4-176/08); Detroit 2014 (−4,5 %,
Inflationsausgleich gestrichen; Fox News/AP, Sekundärquelle); Sachverständigenrat 2015.

**Neu:** `projekt/Neustartverfahren-2026-10-17.md`; `modell/neustart33.py` (+ `.toml`): Zuschlag des eigenen Fonds bei Schuldenschnitt 0/20/33 % und zusätzlicher
Kürzung der Altrenten 0/10 %. Konzept (Word) Abschnitt 3.8.

**Bewegte Zahlen (Prüfrechnung):** Zuschlag Griechenland 16,5 % → 14,7 % (Schnitt 33 %), 14,9 % (Altrenten −10 %), 13,2 % (beides); Italien 18,0 → 14,6 %;
Frankreich 18,0 → 15,0 %; Spanien 14,2 → 11,6 %.

**Offen gekennzeichnet:** Bei Zins unter Wachstum bringt ein Schnitt wenig; Rentenzusagen wiegen schwerer. Rechtsfragen (Eigentumsschutz, Art. 125 AEUV)
nicht geprüft. Angaben zu Rentenkürzungen in Griechenland aus Sekundärquellen. **Geprüft:** `python3 modell/alles.py`. **Wodurch aufgefallen:** Frage der Initiative.

*Quellen: ESM; WD 4-176/08; Sachverständigenrat 2015; To Vima 11.6.2015; European Pensions 15.7.2020; Euronews 6.5.2016; Fox News 16.4.2014.*

---

### v3.55 — Webseitenentwurf nach Vorbild der veröffentlichten Seite (Drittel-System), Neuseeland gestrichen

**Art der Änderung: MINOR (Darstellung), keine Zahl der Gesamtrechnung bewegt.** 17. Oktober 2026.

**Auftrag der Initiative:** Die Ergebnisse in den deutschen Webseitenentwurf übertragen, eng am Vorbild, nur geänderte Inhalte, Zahlen und Begriffe tauschen;
den Vergleich mit Neuseeland streichen (die Label sind eine Neuerung, die nicht dazu passt).

**Neu:** `seite/werkzeuge/entwurf_drittel_bau.py` → `seite/entwurf/drittel/de.html`. Baut auf `seite_bau.py` (Vorlage der veröffentlichten Seite) und ersetzt
nur Daten und Texte: Tarif 0/11/19/25/33 an 1/1,5/2/3 × Grundbedarf (12.348 €, 2026); Label 5/11/17/25 mit Sonderstufe S 33; Transformationsdividende
373 € (2028) → 234 € (2060) je Erwachsenem und Monat, Kaufkraft 2026; viertes Segment „Das starke Netz" im Geldfluss; Zeitpfad mit Grundpfad und zwei
Trendvarianten aus `dynamik33`; Sicherung 4 „Altlasten: Sache der Staaten" mit Fonds und Neustartverfahren; Schuldenkurve des Altlastenfonds
(Spitze 154 % im Jahr 2056 als Stützpunkt mitgeführt, sonst glättet die Interpolation sie auf 151 %); Klub-Text mit 30 Staaten (EU, Norwegen, Island,
Schweiz; 465,6 Mio Menschen). Kopfzeile vorläufig „TAX 33:33" (Namensentscheidung F1 offen). Roter Hinweis „Entwurf zur Prüfung – nicht veröffentlichen".
Stufe in `modell/alles.py`; Register B31 ergänzt.

**Gestrichen:** Neuseeland in `seite/werkzeuge/entwurf33_bau.py` (alter Entwurf, eigene Gliederung) und in Abschnitt 7 des Konzepts (Word, neu gebaut).

**Geprüft:** Desktop- und Mobilansicht ohne Skriptfehler; Bildschirmabzüge aller Abschnitte durchgesehen; `python3 modell/alles.py` (35 Stufen).
**Offen:** Vorbild-Karte Estland nennt weiter „22 % Einheitssatz" aus der veröffentlichten Seite (nicht neu geprüft); Kaufkraftbezug der Netzwerte im Rechner;
Obergrenze des Dachs (32 %) aus der veröffentlichten Seite übernommen, für das Drittel-System nicht neu gerechnet. **Wodurch aufgefallen:** Auftrag der Initiative.

*Quellen: wie v3.47–v3.54 (Eurostat, eigene Rechnungen `projektion33`, `netz33`, `dynamik33`, `altlasten`, `moeglichkeitsraum33`).*

---

### v3.56 — Webseitenentwurf: Wortmarke „Das Goldene Drittel", Einleitungssatz, Rechner „mehr im Geldbeutel" mit Zeitstrahl

**Art der Änderung: MINOR (Darstellung, Rechner), keine Zahl der Gesamtrechnung bewegt.** 17. Oktober 2026.

**Auftrag der Initiative:** „TAX 33:33" wird in gleich großen Buchstaben „Das Goldene Drittel" in drei Zeilen; nach „innovativ" der Satz „Alle Steuern
und Abgaben werden gerecht auf Arbeit, Kapital und Automation verteilt. Arbeiten lohnt sich. Ein starkes Netz und die Transformationsdividende
sorgen für sozialen Frieden."; im Rechner ein Zeitstrahl als Regler, statt der Einkommensteuer das Mehr im Geldbeutel (nach Steuern und
Sozialabgaben, mit Arbeitgeberanteil im Lohn).

**Geändert:** Wortmarke und Kopfzeile „Das Goldene Drittel" (drei Zeilen, Schriftgröße 116 in allen Zeilen). Rechner: Jahr als Regler 2028–2060;
angezeigt werden verfügbares Einkommen heute und im Goldenen Drittel (Monat), darin die Transformationsdividende, Mehr im Jahr und im Monat.
`modell/haushalte33.py` schreibt dafür einen Rechnerblock in `haushalte33_raster.json` (Netto heute je Beitragsregime 2028/2035, 1–3 Erwachsene,
0–3 Kinder; Dividende und effektiver Labelsatz je Jahr). Die Seite rechnet das Neue mit denselben Formeln wie `neu()`; Annahmen: Weitergabe 80 %,
Pflichtvorsorge 10 %, Altlastenzuschlag 13,7 % (Beispiel), weitere Erwachsene ohne eigenes Einkommen, heute ab 2035 IGES-Sätze und danach gleich gehalten.
Bruttoregler beginnt bei 10.000 € (Raster).

**Geprüft:** Seite gegen Modell: 42.000 € alleinstehend 2028 +642 €, alleinerziehend 1 Kind +549 €, Paar mit 2 Kindern 55.000 € 2035 +550 € –
identisch mit `haushalte33_raster.json`. Keine Skriptfehler, Desktop und Mobil. `python3 modell/alles.py`.
**Offen gekennzeichnet:** „Automation" ist im Modell keine eigene Steuerbasis; sie wird über Gewinne und Kapitalerträge (33 %) erfasst. Das Mehr steigt
mit dem Einkommen in Euro (100.000 € 2045: +1.136 € im Monat), weil Spitzensatz und Weitergabe hoch wirken; Verteilungswirkung zur Entscheidung.
Bürgergeld/Wohngeld nicht gerechnet. **Wodurch aufgefallen:** Auftrag der Initiative.

*Quellen: Kernmodell (Recht 2026), IGES für DAK-Gesundheit 2024 (Sekundärquelle), eigene Rechnungen `haushalte33`, `netz33`, `projektion33`.*

---

### v3.57 — Webseitenentwurf: Textänderungen der Initiative, neue Kontaktadresse, „Mio." in den Einwohnerzahlen

**Art der Änderung: PATCH (Texte), keine Zahl bewegt.** 18. Oktober 2026.

**Auftrag der Initiative (Anlage, 31 Stellen):** u. a. Hinweis zur Hero-Zahl („Prognose nach den Regeln des Projekts", Jahreseinkommen); Problemteil
(„Sozialbeiträge auf Maschinenarbeit"); Erbschaft („33 % Einkommensteuer auf Erbschaften über 100.000 €"); Konzepttext (weniger Verwaltungsebenen,
Anteil direkt vom Dach, Delegation an Verwaltungszusammenschlüsse); Mehrheit der Abgesandten der Gemeindezusammenschlüsse; Sicherungen
(„Warum das Dach Stabilität gibt", „Die Obergrenze"); Vorbilder („Viele Bausteine …", Estland ohne Satzangabe); Klub („Mio." durchgängig, „neues
Bündnis … zukunftsfähiger aufgestellt"); Altlastentext; Zeitleiste („In kleinen Verbünden beginnen", „Stetig erweitern"); „mach mit"; Methodik
(KI-Werkzeuge); Kontaktadresse tax.better@archicrowd.de in Links und Impressum (Betreff „Das Goldene Drittel"); als zweite Projektadresse in `projekt/pruefe_projekt.py` zugelassen.

**Wörtlich übernommen, Rechtschreibung angeglichen:** „ihren Anteil", „Das europäische Dach", „in dem Einzelne mit Veto", Komma vor „ihr Wissen
einzubringen". Klub-Kacheln zweizeilig (Name, Zahl mit „Mio."), damit die Einheit nicht umbricht.

**Offen gekennzeichnet (Wertungen der Initiative, im Modell nicht belegt):** „zukunftsfähiger aufgestellt" (kein Vergleich gerechnet); „viel günstiger
finanziert" (Zinsvorteil des gemeinsamen Fonds nicht beziffert); „moderater Zuschlag" (Beispiel 13,7 % auf alle Steuern, Schuldenquote des Fonds bis
154 % im Jahr 2056 – beide Zahlen stehen nicht mehr im Text, die Kurve zeigt den Anstieg); „Prognose" für eine Modellrechnung unter Annahmen.
Anrede uneinheitlich („mach mit" gegen „Rechnen Sie selbst nach", „Wählen Sie selbst"). **Geprüft:** Seite ohne Skriptfehler; `python3 modell/alles.py`.
**Wodurch aufgefallen:** Auftrag der Initiative.

*Quellen: keine neuen; Zahlen wie v3.55/v3.56.*

---

### v3.58 — Webseitenentwurf: durchgängig „Sie", Einleitung in drei Sätzen, „9 von 10 Beschäftigten haben mehr im Geldbeutel"

**Art der Änderung: PATCH (Texte) mit Gegenprobe, keine Zahl der Gesamtrechnung bewegt.** 18. Oktober 2026.

**Auftrag der Initiative:** durchgängig siezen; Einleitung auf drei klare Sätze; statt „+642 €" wieder eine Mehrheitsaussage („9 von 10 haben mehr
im Geldbeutel"?) – die frühere Aussage „über 95 %" war mit dem Systemwechsel entfallen.

**Gegenprobe (`modell/haushalte33.py`, neu: Anteile je Haushaltstyp unter den geltenden Regeln):** Beschäftigte mit mehr verfügbarem Einkommen
2028 und 2035: alleinstehend 100 %, alleinerziehend mit 1 Kind 100 %, Paar mit einem Einkommen und 2 Kindern 97,8 % (Verlust erst bei sehr hohen
Einkommen mit Splitting). **Für alle Erwachsenen gilt „9 von 10" nicht:** Rentnerinnen und Rentner haben nach den Regeln (Kürzung um 12,35 %,
höhere Mehrwertsteuer, Zuschlag) 35 bis 123 € im Monat weniger (Renten 900–2.200 €). Bei rund 46,0 Mio. Erwerbstätigen (Destatis, Jahresdurchschnitt
2025, Sekundärquelle Börsen-Zeitung) und rund 21 Mio. Rentenbeziehenden (Annahme; DRV meldet 19,1 Mio. gezahlte Renten Ende 2025, Renten ≠ Personen)
wären es unter den Erwachsenen eher zwei von drei. Deshalb auf der Seite: „9 von 10 **Beschäftigten**" (gerundet nach unten, Modell 97,8–100 %),
im Kleingedruckten das Beispiel +642 € und das Minus der Rentner. Der Baustein prüft die Aussage bei jedem Bau (≥ 90 %, sonst Abbruch).

**Grenzen:** Lohnverteilung des Kernmodells mit nur 7 Stützstellen; Beamte und Selbständige nicht gerechnet; Fälle ohne Einkommen nicht gerechnet.

**Weitere Änderungen:** „Du"/„Deine Gemeinde" in der Grafik → „Sie"/„Ihre Gemeinde"; „Offen entwickelt – machen Sie mit". Einleitung: „Alle Steuern
und Abgaben werden gerecht auf Arbeit, Kapital und Automation verteilt – höchstens ein Drittel auf jedes Einkommen. Arbeit lohnt sich, und das starke
Netz und die Transformationsdividende sorgen für sozialen Frieden. Die Gemeinden entscheiden selbst, ein gemeinsames europäisches Dach sichert die
gemeinsamen Interessen." **Geprüft:** `python3 modell/alles.py`; Seite ohne Skriptfehler. **Wodurch aufgefallen:** Frage der Initiative.

*Quellen: Destatis (über Börsen-Zeitung, Erwerbstätige 2025); DRV (über Joyn/newstime, 19,1 Mio. Renten Ende 2025); eigene Rechnung `haushalte33`.*

---

### v4.0 — Fassung 4.0 „Das Goldene Drittel": Webseite in sechs Sprachen, Konzept und Kurzfassung, Upload-Paket

**Art der Änderung: MAJOR (neue Fassung der Webseite und der Dokumente: Drittel-System statt 28:28).** 18. Oktober 2026. Benennung „4.0" durch die
Initiative. Keine Zahl der Rechnung bewegt; die Seite zeigt die Ergebnisse von v3.47–v3.58.

**Auftrag der Initiative:** zwei Texte kürzen (Fußnote zur Hero-Zahl ohne Rentnerangabe; Einleitung „… das starke soziale Netz … Die Gemeinden
entscheiden eigenständiger, ein europäisches Dach sichert die gemeinsamen Interessen mit Mehrheitsentscheid."); Länderseiten anpassen; ZIP für die
Aktualisierung der Webseite.

**Neu/geändert:**
- `seite/werkzeuge/drittel_bau.py` (vorher `entwurf_drittel_bau.py`) baut `seite/stand-c/{de,en,fr,it,es,pl}.html` ohne Entwurfsbanner; die
  geänderten Texte liegen in `seite/werkzeuge/drittel_texte.py` (sechs Sprachen, Zahlen sprachgerecht formatiert). Wortmarke je Sprache: The Golden
  Third, Le Tiers d'or, Il Terzo d'oro, El Tercio de Oro, Złota Trzecia (zweizeilig); Netz: The Strong Net, Le Filet solide, La Rete forte, La Red
  fuerte, Mocna Sieć. `seite/entwurf/drittel/` entfällt.
- Anrede: Deutsch „Sie", Französisch „vous" (Grafik „Toi/Ta commune" angeglichen); Italienisch, Spanisch, Polnisch duzen wie die bestehenden Fassungen.
- Dokumente: Konzept als Fassung 4.0 (Sie-Form, „Ihre eigene Route", Kennzahlen „Beschäftigte mit mehr" und Rentner), neu Kurzfassung (zwei Seiten,
  `konzept33-bau.js --kurz`). Die Seite verlinkt `dokumente/TAX-Drittel-Konzept.pdf` und `TAX-Drittel-Kurzfassung.pdf` (nur deutsch).
- `seite/werkzeuge/paket_bau.py` packt Fassung 4.0: sechs Seiten, zwei PDF, `index.html` (Sprachwahl), Weiterleitungen da/nl/sl/et; Schriftenprüfung
  bestanden (7 Dateien in `fonts/`, alle schon auf dem Server). Paket `Webseite-v4.0.zip` neben dem Zielordner, außerhalb des Repositorys bauen (Projektprüfung verbietet .zip).

**Geprüft:** alle sechs Seiten ohne Skriptfehler, mobil ohne Querscrollen (390 px); Rechner in allen Sprachen +642 € (42.000 €, 2028, allein);
Text auf deutsche Reste in den Übersetzungen durchsucht (keine); Kurzfassung zwei Seiten, Konzept elf Seiten; `python3 modell/alles.py`.

**Offen gekennzeichnet:** Übersetzungen maschinell, muttersprachlich gegenzulesen (B16), auch die Namen der Wortmarke (insbesondere Polnisch);
PDF nur deutsch; die Fußnote nennt das Minus der Rentner nicht mehr (steht im Konzept, Kurzfassung Tabelle 1); Wertungen aus v3.57 unverändert offen.
Alte PDF (TAX-2828-*.pdf) bleiben auf dem Server, werden aber nicht mehr verlinkt. **Wodurch aufgefallen:** Auftrag der Initiative.

*Quellen: keine neuen; Zahlen wie v3.55–v3.58.*

---

### v4.1 — Länderbezug der Sprachversionen: Referenzland Frankreich, Italien, Spanien, Polen; Englisch als Durchschnitt der 30 Staaten

**Art der Änderung: MINOR (neue Prüfrechnungen, Webseite), keine Zahl der Gesamtrechnung bewegt; Korrektur 62.** 18. Oktober 2026.

**Auftrag der Initiative:** Länderseiten auf die Werte der Länder beziehen, Bezug zu den Spezifika, Begriffen und Instrumenten der Länder; unten
„Referenzland dieser Sprachversion ist …“. Entscheidungen (18.10.2026): Englisch ohne Referenzland (Durchschnitt der 30 Staaten); Rechner „heute
gegen neu“ je Land.

**Neu:**
- `modell/laenderseiten.py` (+ `.toml`) → `laenderseiten.json`: je Staat Dividende 2028–2060 (deutscher Beschlusspfad × Verhältnis Land/DE aus
  dem Möglichkeitsraum-Modell, jahrweise; Mindestrente mit deutschem Anlaufgewicht, Annahme), Geldfluss (Netz und Dividende des Landes),
  Gemeindeformel nach BIP je Kopf, Grundbedarf und Tarifstufen, eigener Altlastenfonds ab der Schuldenquote 2028 (Fortschreibung: FR PLF/RESF 2027,
  IT DPFP 2026 über redigo.info – Sekundärquelle, ES Hacienda, PL Schuldenstrategie, Interpolation).
  Ergebnis 2028/2060 je Erwachsenem und Monat: DE 373/234 €, FR 200/52 €, IT 276/174 €, ES 226/136 €, PL 191/131 € (808/555 zł), EU30 267/147 €.
  Zuschlag des eigenen Fonds: FR 18,4 %, IT 18,1 %, ES 14,0 %, PL 10,5 %; Schuldenspitze FR 200 %, IT 214 %, ES 164 %, PL 128 %.
- `modell/heute_laender.py` (+ `.toml`, alle Parameter mit Quelle und Status) → `heute_laender.json`: vereinfachte Modelle „heute“ nach Recht 2026
  (FR: cotisations, CSG/CRDS, IR mit quotient familial und décote, prime d'activité, allocations familiales; IT: INPS, IRPEF mit detrazioni,
  cuneo fiscale, trattamento integrativo, addizionali, assegno unico; ES: Seguridad Social mit MEI, IRPF mit reducción, mínimos, conjunta; PL: ZUS,
  zdrowotna, PIT mit kwota wolna, wspólne rozliczenie, ulga na dzieci, 800+), Arbeitgeberbeiträge (FR mit RGDU 2026) und „neu“ wie haushalte33.
  **OECD-Abgleich** (Alleinstehend, Durchschnittslohn; Modell 2026 gegen OECD 2024, Abgabenkeil): FR 45,6/47,2, IT 43,7/47,1, ES 42,1/40,6,
  PL 40,0/34,7. PL weicht ab, weil die OECD den Gesundheitsbeitrag offenbar anders abgrenzt; das Modell entspricht polnischen Lohnrechnern (Netto
  rund 72 % des Bruttos); IT: Entlastungen 2025/2026 (cuneo) senken die Steuer gegenüber 2024.
  **Anteil der Beschäftigten mit mehr Geld** (deutsche Lohnverteilung auf den Durchschnittslohn des Landes skaliert, Annahme): IT 100 %, ES 100 %,
  PL 97,8 %, **FR 20–36 %**. Frankreich verliert bei Geringverdienern und Familien: prime d'activité, allocations familiales und quotient familial
  entfallen, Arbeitgeberbeiträge am SMIC wegen RGDU fast null, Dividende niedriger, Zuschlag höher. Sensitivität: Pflichtvorsorge nicht als Abzug
  → Alleinstehende 87 %; Zuschlag 13,7 % → Alleinstehende 62 %. Der Initiative mitgeteilt; Entscheidung offen (N24).
- `daten/aggregate/laender_zeitreihen.json`: Schuldenquoten 2010–2025 (Eurostat gov_10dd_edpt1, amtlich), Treibhausgase 2010–2024 und 1990
  (Eurostat env_air_gge, gesamt ohne LULUCF, amtlich, maschinell übernommen), Klimaziele (FR Code de l'énergie L100-4: −40 % 2030; ES Ley 7/2021
  art. 3: −23 % 2030; IT, PL nur EU-Ziel 2050; EU −55 % netto, hier auf die Bruttoreihe angewandt, Annahme).
- `seite/werkzeuge/laender_texte.py`: Ländertexte (Abgabenkeil und OECD-Rang, Kapitalertragsteuer: FR PFU 31,4 % seit 2026, IT 26 %, ES 19–30 %,
  PL 19 %; Verwaltungsebenen: FR sechs, „millefeuille territorial“; Begriffe cotisations/CSG, INPS, Seguridad Social, ZUS; Rechner-Erläuterung;
  Schulden- und Klimagrafik des Landes; Fußzeile „Referenzland dieser Sprachversion ist …“). Polen in Złoty (4,2397 zł/€, Eurostat 2025).
  Englisch: Durchschnitt der 30 Staaten, Klimagrafik EU-27, Schuldengrafik Klub der zehn, im Rechner Wahl des Landes.
- Hero-Aussage je Land: „9 von 10“ nur, wenn die Rechnung sie deckt (≥ 90 %); Frankreich zeigt stattdessen das Mehr beim Durchschnittslohn
  (+441 €) und im Kleingedruckten den gerechneten Anteil (2 bis 4 von 10).
- Skalen der Schulden- und Klimagrafik aus den Daten (vorher fest).

**Korrektur 62:** siehe Abschnitt 4.

**Geprüft:** alle sechs Seiten ohne Skriptfehler; Rechner gleich Modell (FR 30.000 € +190 €, IT 24.000 € +390 €, ES 21.000 € +355 €,
PL 64.000 zł +1.594 zł, EN-Wahl je Land identisch); `python3 modell/alles.py`.
**Offen:** Übersetzungen und Länderbegriffe muttersprachlich prüfen; feinere Lohnverteilungen je Land (z. B. Eurostat SES); Mindestsicherung
(RSA, ADI, IMV) und Wohnhilfen nicht modelliert; italienische Assegno-unico-Werte 2025; Polen OECD-Abgrenzung; Entscheidung zu Frankreich.
**Wodurch aufgefallen:** Auftrag der Initiative; Korrektur 62 bei der Übertragung auf Länder mit anderem Dividendenanteil.

*Quellen: OECD Taxing Wages 2025; Eurostat gov_10dd_edpt1, env_air_gge, ert_bil_eur_a; Parameterquellen in modell/heute_laender.toml und
modell/laenderseiten.toml (amtlich, Sekundärquellen und Annahmen gekennzeichnet).*

---

### v4.2 — Frankreich: Zerlegung „neu gegen heute“, Zinsempfindlichkeit, Neustartverfahren; Lücke Mindestsicherung und Wohnhilfen

**Art der Änderung: PATCH (Prüfrechnung), keine Zahl der Gesamtrechnung und der Seiten bewegt.** 18. Oktober 2026.

**Fragen der Initiative:** Fehlende Mindestsicherung und Wohnhilfen als Problem des Modells? Was ist aus dem Härtefallfonds geworden? Neustartverfahren
für Frankreich? Liegt das Ergebnis an Schulden und Rentenzusagen oder an allocations familiales und quotient familial?

**Neu:** `modell/zerlegung_laender.py` → `daten/aggregate/zerlegung_laender.json`. Monatsunterschied je Haushalt (Euro 2026), Einzeleffekte gegen den Gesamtfall:

| Frankreich | gesamt | Zuschlag (Altlasten) | Pflichtvorsorge | Dividende unter DE-Niveau | prime d'activité | Rest (Beiträge, Tarif, Weitergabe, MwSt.) |
|---|---|---|---|---|---|---|
| 20.000 €, allein | −131 | −70 | −167 | −107 | −276 | +489 |
| 20.000 €, allein + 1 Kind | −354 | −73 | −167 | −180 | −595 | +661 |
| 30.000 €, Paar + 2 Kinder | −192 | −159 | −250 | −382 | −657 | +1.256 |
| 45.000 €, allein | +441 | −286 | −375 | −89 | 0 | +1.191 |

allocations familiales und quotient familial wirken in diesen Fällen kaum einzeln (die prime d'activité gleicht den Wegfall der allocations
familiales aus; der quotient familial wirkt erst bei steuerpflichtigem Einkommen). Dividende Frankreich 200 € gegen 352 € bei deutschem Niveau
(kaufkraftgleich): Gesundheit 8,4 % BIP (DE 7,0 %), schwächere Steuerbasis. Italien zum Vergleich: alle Fälle positiv.

**Zins:** Zuschlag des eigenen Fonds bei 2,5 / 3,5 / 4,5 % Zins: FR 18,4 / 22,7 / 27,4 %, IT 18,1 / 22,6 / 27,6 %, DE 11,7 / 14,6 / 17,8 %.
Marktzins Frankreich 10 Jahre am 16.10.2026: 4,79 %, Abstand zu Deutschland 137 Basispunkte (ideal-investisseur.fr, Sekundärquelle); Fitch A+
stabil (28.08.2026, refrance.fr, Sekundärquelle). Das Modell rechnet mit 2,5 %, also unter dem heutigen Marktzins (r < g); für Frankreich
ist das optimistisch.

**Neustartverfahren (neustart33, Schnitt 33 %, Altrenten −10 %):** Zuschlag 18,4 → 15,3 %. Anteil mit mehr Geld unverändert (36 / 36 / 36 %,
grobe Verteilung); ohne Zuschlag 62 / 36 / 36 %; Pflichtvorsorge als Vermögen 87 / 36 / 36 %.

**Methodische Lücke (offen, gilt für alle Länder einschließlich Deutschland):** „Heute“ enthält keine bedarfsgeprüften Leistungen außer der
prime d'activité (FR): in Deutschland fehlen Wohngeld, Kinderzuschlag und aufstockendes Bürgergeld, in Frankreich APL und RSA, in Italien
assegno di inclusione, in Spanien ingreso mínimo vital, in Polen dodatek mieszkaniowy. Das überzeichnet den Vorteil des neuen Systems bei
Geringverdienern mit Kindern. Umgekehrt ist der Härtefallfonds (0,65 % BIP je Staat, Wohnkosten über dem Grundbedarf, besondere Lagen;
netz33.toml, Annahme) im neuen System finanziert, aber im Rechner keinem Haushalt zugeordnet. Eine Leistung für Erwerbstätige mit niedrigem
Lohn (wie prime d'activité, Kinderzuschlag) hat das Drittel-System nicht; die Dividende ersetzt sie nur teilweise. Die Aussage „9 von 10“
(DE, IT, ES, PL) ist bis zur Nachrechnung unter diesem Vorbehalt zu lesen. **Wodurch aufgefallen:** Frage der Initiative.

*Quellen: eigene Rechnungen heute_laender, laenderseiten, neustart33; Marktdaten Sekundärquellen wie oben.*

---

### v4.3 — Bedarfsgeprüfte Leistungen heute, Härtefall-Boden neu, Kinderanteil der Dividende, Mindestlohn je Land; Korrektur 63

**Art der Änderung: MINOR (Prüfrechnung), Korrektur 63; Seiten unverändert.** 18. Oktober 2026.

**Auftrag der Initiative:** (1) Lücke aus v4.2 schließen; (2) halbe Kinderdividende am Bedarf prüfen, Vorschläge machen – keine neuen Programme,
sondern Parameter und Regeln, die sich selbst justieren; (3) Wirkung eines Mindestlohns je Land und Erfahrungen.

**Neu:** `modell/sozial_laender.py` (+ `.toml`) → `daten/aggregate/sozial_laender.json`. Heute zusätzlich: DE Bürgergeld-Aufstockung (Regelbedarf
2026, KdU nach Haushaltsgröße – Annahme, Erwerbstätigenfreibetrag § 11b SGB II; Näherung auch für Wohngeld und Kinderzuschlag), FR APL (grob,
Annahme), ES CAPI (Annahme); IT (ADI) und PL greifen bei Vollzeitlöhnen nicht. Neu: Härtefall-Boden = Grundbedarf × (1 + 0,5 je weitere/n
Erwachsene/n + 0,45 je Kind), Skala aus dem deutschen Bürgergeld mit Unterkunft abgeleitet; Kinderanteil s der Dividende aus demselben Topf
(Erwachsenendividende × (1−K/2)/(1−K+sK), K = 16,67 %).

**Kinderbedarf (Verhältnis Kind zu Erwachsenem):** steuerliches Existenzminimum sächlich 0,55, mit BEA 0,79; Regelbedarf 0,63 / 0,69 / 0,84
(0–5 / 6–13 / 14–17 Jahre), Mittel 0,71; OECD-Skala gegen den Erwachsenenmittelwert 0,40 / 0,67; heutiges Kindergeld 259 € gegen
Dividende 373 € = 0,69. Die halbe Kinderdividende (186 €) liegt unter dem heutigen Kindergeld. Varianten 2028 je Erwachsenem / Kind:
s = 0,6: 366 / 220 €; **s = 0,7: 360 / 252 €**; s = 1,0: 342 / 342 € (DE; andere Länder in der Datei).

**Anteil der Beschäftigten mit mehr Geld** (Alleinstehend / Alleinerziehend 1 Kind / Paar mit einem Einkommen, 2 Kinder; grobe Verteilung):

| Stand | DE | FR | IT | ES | PL |
|---|---|---|---|---|---|
| v4.1 (ohne Bedarfsleistungen) | 100/100/98 | 36/36/20 | 100/100/100 | 100/100/100 | 100/98/100 |
| heute mit Bedarfsleistungen, neu mit Boden | 87/87/60 | 36/36/58 | 100 | 100 | 100/98/100 |
| + Kinderanteil 0,7 | 87/87/60 | 36/36/73 | 100 | 100 | 100/98/100 |
| + Pflichtvorsorge erst über dem Grundbedarf | 87/87/60 | 62/36/73 | 100 | 100 | 100 |

Paar mit 2 Kindern bei einem Drittel des Durchschnittslohns, Monat: DE −423 € (s 0,5) → −215 € (Paket); FR +83 €; IT +640 €; ES +944 €.

**Mindestlohn** (Eurostat earn_mw_cur, amtlich; Anteil am Durchschnittslohn 2026 mit Lohnwachstum als Annahme): DE 41,9 %, FR 45,9 %,
ES 50,9 %, PL 52,9 %, IT kein gesetzlicher Mindestlohn. Regel „mindestens 50 % des Durchschnitts“ (Referenzwert der Richtlinie (EU) 2022/2041):
DE +19 % – im neuen System sinken die Lohnkosten dennoch um 1,5 %, weil 21 % Arbeitgeberbeiträge entfallen; Vollzeit allein 2.511 € statt
2.284 € (neu) und 1.687 € (heute) je Monat. FR +9 % – Lohnkosten +8,9 %, weil am SMIC wegen RGDU kaum Beiträge entfallen; Vollzeit allein
1.648 € gegen 1.702 € heute. ES und PL erfüllen die Regel bereits.
**Erfahrungen:** DE 2015: Löhne gestiegen, keine Beschäftigungsverluste, Wechsel zu produktiveren Betrieben (Dustmann u. a. 2022, QJE,
amtlich veröffentlicht, Abstract über RePEc). ES 2019 (+22 %): Beschäftigung der Betroffenen 6–11 Punkte geringer, vor allem Junge, Befristete,
Landwirtschaft (Banco de España, berichtet von elderecho.com 08.06.2021, Sekundärquelle). FR: rund 75 Mrd. € Beitragsentlastungen mit begrenzter
Beschäftigungswirkung und Lohnstauchung am SMIC (Bericht Bozio/Wasmer 2024, Lesart der CFDT, Sekundärquelle).

**Korrektur 63:** siehe Abschnitt 4.
**Offen:** Kosten des Härtefall-Bodens gegen 0,65 % BIP; Inanspruchnahme heutiger Leistungen (volle Inanspruchnahme überzeichnet „heute“);
feinere Lohnverteilung; KdU und APL als Annahmen; Polen ohne Wohngeld.
**Wodurch aufgefallen:** Auftrag der Initiative; die Korrektur 63 folgt aus der Nachrechnung mit Bedarfsleistungen.

*Quellen: Eurostat earn_mw_cur; biallo.de (Familienleistungen 2026, Sekundärquelle); Dustmann u. a. (2022); Banco de España über elderecho.com;
Bozio/Wasmer (2024) über CFDT; Richtlinie (EU) 2022/2041.*

---

### v4.4 — Regeln R1–R4 in der Modellrechnung (Kinderanteil 0,8 geprüft; Pflichtvorsorge über dem Grundbedarf; Härtefall-Boden; Mindestlohn)

**Art der Änderung: MINOR (Prüfrechnung), keine Zahl der Gesamtrechnung und der Seiten bewegt.** 18. Oktober 2026.

**Beschluss der Initiative (18.10.2026):** R2–R4 nach Vorschlag; R1 mit Kinderanteil 0,8 prüfen.

**Neu:** `modell/regeln_r1_r4.py` → `daten/aggregate/regeln_r1_r4.json`.

**R1 Kinderanteil (Topf unverändert), 2028 je Monat Erwachsene / Kind:** DE 0,5: 373 / 186 €; 0,7: 360 / 252 €; **0,8: 354 / 283 €**;
FR 0,8: 190 / 152 €; IT 262 / 210 €; ES 214 / 171 €; PL 767 / 613 zł. 0,8 entspricht dem Verhältnis des steuerlichen Existenzminimums eines
Kindes mit Betreuungsbedarf zu dem eines Erwachsenen (9.756 / 12.348 = 0,79) und liegt über dem heutigen Kindergeld (259 €). Rückwirkung
über die Lücke Grundbedarf − Erwachsenendividende (Mindestrente, Invalidität, Arbeitslosigkeit): +0,02 % BIP 2060, Dividende −1 €.

**Anteil der Beschäftigten mit mehr Geld (Paket R1 0,8 + R2 + R3; heute mit Bedarfsleistungen):** DE 87 / 87 / 60 %, FR 62 / 36 / 73 %,
IT, ES, PL 100 %. Gegen 0,7 unverändert (grobe Verteilung). Beispielhaushalte (Monat): DE Paar + 2 Kinder bei 1/3 Durchschnittslohn −165 €
(0,5 ohne Regeln: −423 €), bei 2/3 +800 €; FR Alleinerziehend bei 1/2 −229 €.

**R2 Pflichtvorsorge erst über dem Grundbedarf:** Geringverdiener sparen weniger, die Mindestrente muss mehr aufstocken. DE: Faktor der
mittleren Aufstockung 0,433 → 0,585; Mindestrente 2060 0,60 → 0,81 % BIP, Dauerzustand 1,07 → 1,45 % BIP; Dividende 2060 −15 €,
Dauerzustand −26 € je Erwachsenem und Monat.

**R3 Härtefall-Boden:** wirkt bei Familien mit sehr niedrigem Lohn (FR Paar + 2 Kinder 58 → 73 %). Er zieht jeden zusätzlichen Euro voll an,
solange der Haushalt unter dem Boden liegt (kein Erwerbstätigenfreibetrag wie heute im Bürgergeld). Größenordnung DE: Fonds 31,9 Mrd. €
(0,65 % BIP); 809.815 erwerbstätige Leistungsberechtigte 2025 (BT-Drs. 21/6855, amtlich) kosteten bei 500 bzw. 1.000 € Aufstockung
4,9 bzw. 9,7 Mrd. € – im Rahmen, Wohnkosten über dem Grundbedarf kommen hinzu (nicht beziffert).

**R4 Mindestlohn ≥ 50 % des Durchschnitts (Vollzeit, Paket 0,8), Monat heute → neu:** DE (+19,3 %) allein 1.687 → 2.610 €, Paar + 2 Kinder
3.012 → 3.500 €; FR (+8,9 %) allein 1.702 → 1.742 €, Alleinerziehend 2.036 → 1.888 €, Paar + 2 Kinder 2.530 → 2.330 €; ES, PL ohne Änderung
der Regel, Haushalte deutlich im Plus. Lohnkosten DE −1,5 %, FR +8,9 % (v4.3).

**Offen:** feinere Lohnverteilung (die Anteile springen in groben Stufen); Erwerbsanreiz im Bodenbereich (Freibetrag wie § 11b SGB II als Regel
prüfen); R2 gegen höhere Mindestrente abwägen (z. B. Freibetrag halber Grundbedarf); Frankreich bleibt bei Alleinerziehenden und Geringverdienern
im Minus. **Wodurch aufgefallen:** Beschluss der Initiative.

*Quellen: eigene Rechnungen sozial_laender, netz33, moeglichkeitsraum33; BT-Drs. 21/6855 (02.07.2026).*

---

### v4.5 — Eine Regel für Boden, Erwerb und Vorsorge: „Der Grundbedarf ist der Boden, das eigene Einkommen zählt zur Hälfte“

**Art der Änderung: MINOR (Prüfrechnung), keine Zahl der Gesamtrechnung und der Seiten bewegt.** 18. Oktober 2026.

**Beschluss und Auftrag der Initiative:** R1 Kinderanteil 0,8 beschlossen. R2/R3 seien zu „gebastelt“; gesucht ist eine klare Regel nahe an der
Konzeptphilosophie: Das Netz trägt, wird aber keine Hängematte; enges Existenzminimum als Bezugspunkt, das schon ein Engagement zur eigenen
Vorsorge verlangt.

**Regel (ersetzt R2 und R3):** Boden = Grundbedarf des Landes × OECD-modifizierte Skala (1 / 0,5 / 0,3) – enges Existenzminimum, internationaler
Standard der Armutsmessung. Die Dividende zählt voll, das eigene Einkommen nach Steuern zur Hälfte (dieselbe Halbanrechnung wie bei der
Mindestrente). Pflichtvorsorge 10 % ab dem ersten Euro, auch am Boden nicht aufgestockt. Damit gibt es eine Zahl (½) für Erwerb und Alter und
einen Maßstab (Grundbedarf) für Steuerfreiheit, Boden und Mindestrente. R2 entfällt; die Rückwirkung auf die Mindestrente (v4.4: −26 € im
Dauerzustand) entfällt mit ihr.

**Neu:** `modell/regel_boden.py` (+ `.toml`) → `daten/aggregate/regel_boden.json`.

**Ergebnisse (2028, Monat; heute mit Bedarfsleistungen):**
- Boden allein / allein + 1 Kind / Paar + 2 Kinder: DE 1.029 / 1.338 / 2.161 €; FR 971 / 1.262 / 2.039 €; IT 862 / 1.121 / 1.810 €;
  ES 801 / 1.041 / 1.682 €; PL 2.819 / 3.665 / 5.921 zł. Zum Vergleich DE Bürgergeld mit Unterkunft (Annahmen sozial_laender.toml):
  1.083 / – / 2.634 €.
- Anteil der Beschäftigten mit mehr Geld: DE 100 / 87 / 60 %, FR 73 / 36 / 100 %, IT, ES, PL 100 %.
- Belastung eines zusätzlichen Euros bei halbem Vollzeit-Mindestlohn: neu 56–69 % in allen Ländern; heute DE 90–98 % (Bürgergeld), FR 52 %
  (prime d'activité), IT 4 %, ES 7 %, PL 21 % (keine Leistung in diesem Bereich).
- DE Paar + 2 Kinder ohne Erwerb: Boden 2.105 € gegen Bürgergeld 2.634 € (eng gewollt); bei ¼ Mindestlohn 2.403 € gegen 2.838 €, bei vollem
  Mindestlohn 3.169 € gegen 3.012 €. Alleinstehend Vollzeit-Mindestlohn 2.280 € gegen 1.687 €.
- IT, ES, PL: Der Boden liegt über der heutigen Absicherung von Geringverdienern (dort heute keine allgemeine Leistung für Beschäftigte).

**Kosten (DE, grob, offen):** Aufstockung für Beschäftigte, wenn alle 45 Mio. Beschäftigten den jeweiligen Haushaltstyp hätten: 22,8 / 25,1 /
52,0 Mrd. € gegen 31,9 Mrd. € Härtefallfonds. Die Schätzung überzeichnet stark, weil Teilzeit- und Minijob-Beschäftigte meist mit einem weiteren
Einkommen im Haushalt leben (Anrechnung je Haushalt). Belastbar nur mit Haushaltsdaten (EU-SILC, Datenvertrag nötig). Umrechnung: 1 Mrd. €
über dem Fonds kostet rund 1 € Dividende je Erwachsenem und Monat (0,1 % BIP ≈ 5,1 €).

**Offen:** Kosten mit Haushaltsverteilung; Grundbedarf je Land gegen nationale Armutsschwellen prüfen; feinere Lohnverteilung.
**Wodurch aufgefallen:** Auftrag der Initiative.

*Quellen: eigene Rechnungen sozial_laender, regeln_r1_r4, netz33; OECD-modifizierte Skala (Eurostat-Standard).*

---

### v4.6 — Regel Boden beschlossen; Kosten aus der Dezilverteilung (EU-SILC) je Land

**Art der Änderung: MINOR (Beschluss, Prüfrechnung), keine Zahl der Gesamtrechnung und der Seiten bewegt.** 18. Oktober 2026.

**Beschluss der Initiative (18.10.2026):** „Rechne das so“ – Regel aus v4.5 (Boden = Grundbedarf × OECD-Skala, eigenes Einkommen zur Hälfte,
Pflichtvorsorge 10 % ab dem ersten Euro) und Kinderanteil 0,8 gelten; Kosten aus veröffentlichten Verteilungstabellen schätzen.

**Neu:** `modell/boden_kosten.py` (+ `.toml`) → `daten/aggregate/boden_kosten.json`. Weil der Boden mit der OECD-Skala gebildet wird, ist er je
Äquivalenzerwachsenem der Grundbedarf; die Aufstockung lässt sich daher aus den Dezilen des äquivalenzgewichteten verfügbaren Einkommens schätzen
(Eurostat ilc_di01, EU-SILC 2025, amtlich). Band: heutiges Einkommen in D1–D2 voll bzw. zur Hälfte eigenes Einkommen (Rest Transfers).
Annahmen: 75 % der Bevölkerung in Haushalten im Erwerbsalter, 1,4 Personen je Äquivalenzerwachsenem, Fortschreibung 2024→2026.

| Land | Grundbedarf / Median | Kosten der Aufstockung, % BIP | Mrd. € | Netzbudget im Erwerbsalter (Härtefall + Arbeitslosigkeit + Invalidität), % BIP |
|---|---|---|---|---|
| DE | 40 % | 0,13–0,59 | 6,0–27,3 | 1,17 |
| FR | 42 % | 0,48–1,25 | 15,0–39,0 | 1,74 |
| IT | 44 % | 0,33–0,96 | 7,7–22,5 | 1,37 |
| ES | 45 % | 0,50–1,20 | 8,5–20,3 | 2,05 |
| PL | 48 % | 0,44–1,29 | 3,9–11,7 Mrd. € | 1,23 |

Die Regel ist in allen fünf Ländern im vorhandenen Netzbudget finanziert; nur Polen überschreitet es in der oberen Schätzung knapp (0,06 Punkte,
Dividende rund −6 zł). Der Grundbedarf liegt bei 40–48 % des Medianeinkommens – unter der Armutsgefährdungsschwelle (60 %), nahe der Schwelle
für strenge Armut (40 %): ein enges Existenzminimum, wie beschlossen.

**Offen:** Einbau in Rechner und Texte der Seiten; Aussage zu den Gewinnern je Land neu fassen (DE 100/87/60 %, FR 73/36/100 %); Annahmen zu
Haushaltsstruktur und Transfers durch Haushaltsdaten ersetzen, sobald verfügbar. **Wodurch aufgefallen:** Beschluss der Initiative.

*Quellen: Eurostat ilc_di01 (EU-SILC 2025); eigene Rechnungen regel_boden, moeglichkeitsraum33.*

---

### v4.7 — Vergleich mit Dänemark und Schweden; Vorschlag Härtefall (H1–H3) und Rolle der Gemeinden (G1–G5)

**Art der Änderung: MINOR (Prüfrechnung, Vorschlag), keine Zahl der Gesamtrechnung und der Seiten bewegt.** 18. Oktober 2026.

**Auftrag der Initiative (18.10.2026):** Konzept mit den Regeln in Dänemark und Schweden vergleichen; benachteiligte Gruppen; Reaktion der
Härtefallregel; Ausgabe durch die Gemeinden und deren Gestaltungsrecht.

**Neu:** `modell/vergleich_dk_se.py` (+ `.toml`) → `daten/aggregate/vergleich_dk_se.json`; `projekt/Vorschlag-Haertefall-Gemeinden-2026-10-18.md`.
Datenquellen: borger.dk (kontanthjælp 2026, amtlich), STAR (Reform L 13, amtlich), Socialstyrelsen (Riksnorm 2026, Meddelandeblad 4/2026,
amtlich), Prop. 2025/26:201 (amtlich), SCB (Kommunalsteuer 2026, amtlich), Eurostat ilc_di01 D5 DK 269.953 kr., SE 326.669 kr. (EU-SILC 2025,
amtlich); themis.dk (Steuersätze DK, Sekundärquelle); kommunale Richtlinie Falköping (jobbstimulans, an der Quelle zu prüfen).

| Kennzahl | DE Boden | DE heute | DK | SE |
|---|---|---|---|---|
| Niveau mit Wohnen, % des Medians | 40,3 | 42,4 | 44,5 (netto, Wohngeld zusätzlich) | Norm + tatsächliche Miete |
| Niveau ohne Wohnen, % des Medians | 22,5 | – | – | 18,1 / 26,4 (Paar + 2 Kinder) |
| Gewicht eines Kindes | 0,30 | 0,63–0,84 | Zuschlag je Versorger | 0,57–1,0 |
| Belastung eines Zusatzeuros im Bezug | 66 % | 98 % | 42 % / 80 % | 100 % / 80 % |

**Befund:** Das Niveau des Bodens entspricht DK und dem Bürgergeld. Unterschiede: Wohnkosten werden in DK/SE getrennt behandelt (Boden pauschal,
Wohnanteil DE ≈ 454 €), Kinder deutlich höher gewichtet. Benachteiligt im Konzept: Familien mit geringem Erwerb (DE Paar + 2 Kinder ohne Erwerb
−473 € gegen Bürgergeld), Haushalte mit hohen Mieten (700 € → Lücke 246 €), Mehrbedarfe, einmalige Notlagen; Rentner und französische
Geringverdiener aus anderen Gründen (Rentnerausgleich, N24).

**Vorschlag (nicht beschlossen):** Härtefall als Zuschlag zum Boden mit derselben Halbanrechnung – H1 Wohnkosten über dem Wohnanteil bis zur
örtlichen Angemessenheitsgrenze (Gemeinde im Korridor des Landes), H2 Mehrbedarfe landeseinheitlich, H3 Einmalbedarfe nach Ermessen der Gemeinde
aus einem Pauschalbudget. Kindergewicht als Parameter K1 (0,3 / 0,45 / 0,5 → DE Paar + 2 Kinder 2.161 / 2.470 / 2.572 €). Gemeinde zahlt
Aufstockung und Härtefall aus, Land setzt Höhe und erstattet den Rechtsanspruch voll (G1–G5); dänische Erstattungstreppe nicht empfohlen
(VIVE 2020: Bevorzugung arbeitsmarktnaher Fälle; eine Studie, erstes Reformjahr).

**Offen:** Entscheidung H1–H3, K1, G1–G5 (N27); Kosten von H1–H3 und K1 mit Mietdaten nach Haushaltstyp. **Wodurch aufgefallen:** Auftrag der
Initiative.

*Quellen: siehe `projekt/Vorschlag-Haertefall-Gemeinden-2026-10-18.md`, Abschnitt Quellen; eigene Rechnungen regel_boden, vergleich_dk_se.*

---

### v4.8 — Kindergewicht 0,55 (Vorschlag), Härtefall und Gemeinderolle eingerechnet, Gini je Land; Webseite und Konzept Fassung 4.8 zur Freigabe

**Art der Änderung: MINOR (Regelvorschlag, Prüfrechnungen, Webseite, Konzept).** 18. Oktober 2026. Bewegte Zahlen: Dividende auf der Seite
373 → 354 € je Erwachsenem, je Kind 186 → 283 € (R1 eingebaut, Topf 0,948); Beispiel 42.000 € +642 → +630 €; Rentner −35…−123 → −54…−142 €
im Monat; Paar + 2 Kinder ohne Erwerb (Boden) 2.105 → 2.620 €; DE Beschäftigte mit mehr 100/87/60 → 100/100/98 %.

**Auftrag der Initiative (18.10.2026):** Kindergewicht fair anpassen (auch 0,7–0,8), sonst den Empfehlungen v4.7 folgen, alles rechnen und
freigeben lassen; Webseite: Bildung/Gemeinden, Anreize, Sicherheit mit Freiheit, Gini-Grafik, Dividenden- und Schuldengrafik zurücknehmen,
andere Kontinente mit Vorbehalt.

**Neu:** `modell/kindergewicht.py` (Varianten 0,3–0,8), `modell/haertefall.py` (+ `.toml`, H1–H3 gegen Netzbudget), `modell/gini.py` (+ `.toml`,
Gini heute und neu je Land und Jahr); `boden_kosten.py` mit Kindergewicht (`kinder_je_aequivalent` 0,31, Annahme); `regel_boden.py` gibt Topf und
deutsche Beispiele aus; Seite: `seite/werkzeuge/v48_bau.py`, `v48_texte.py`, `drittel_bau.py` (VERSION v4.8); Konzept `konzept33-bau.js` Fassung 4.8;
Vorlage `projekt/Freigabe-v4.8-2026-10-18.md`.
Datenquellen: Eurostat ilc_di12 (Gini 2025: DE 30,1, FR 30,4, IT 31,0, ES 30,8, PL 24,9, DK 28,2, SE 28,6) und ilc_di01 (Anteile D1/D10),
amtlich, Abruf 18.10.2026; Kinderfreibetrag 2026 (Sekundärquelle); Destatis 10.500 € je Schüler 2024 (über Münster Aktuell, Sekundärquelle).

| Kindergewicht | DE Paar + 2 ohne Erwerb | Kosten DE / FR / IT / ES / PL (% BIP, obere Schätzung) |
|---|---|---|
| 0,3 | 2.105 € | 0,59 / 1,25 / 0,96 / 1,20 / 1,29 |
| **0,55 (Vorschlag)** | **2.620 €** | **0,77 / 1,47 / 1,18 / 1,43 / 1,56** |
| 0,8 | 3.134 € | 0,96 / 1,73 / 1,40 / 1,72 / 1,87 |

Begründung 0,55: sächliches Existenzminimum Kind / Grundbedarf; BEA als Sachleistung der Gemeinde. Mit H1–H3 (Annahmen) Reserve obere Schätzung:
DE +0,17, FR −0,01, IT −0,07, ES +0,32, PL −0,65 % BIP (PL Dividende −63 zł). Gini 2028: DE 30,1 → 26,5, FR 30,4 → 32,4, IT 31,0 → 28,8,
ES 30,8 → 25,3, PL 24,9 → 19,3 (statisch; Rekonstruktion trifft amtlich auf 0,1–0,3 Punkte). Rechner der Seite gegen Modell: 20 Stichproben,
Abweichung ≤ 1 €.

**Befunde, die offen geführt werden:** Frankreich – Gini steigt (N24). IT/ES/PL – Belastung des Zusatzeuros bei kleinem Lohn höher als heute
(Boden neu), heutige Bedarfsleistungen dort nicht gerechnet (Anteil mit mehr überzeichnet). R1 senkt die Erwachsenendividende auch für Rentner.
Korrektur 63 („9 von 10“ in DE nicht gedeckt) galt für Kindergewicht 0,3; mit 0,55 ist die Aussage gedeckt (98 %), vorbehaltlich Freigabe.

**Offen:** Freigabe (Kindergewicht, H1–H3/G1–G5, Upload Fassung 4.8); Übersetzungen gegenlesen; Mietdaten für H1; Rentnerausgleich.
**Wodurch aufgefallen:** Auftrag der Initiative.

*Quellen: siehe `projekt/Freigabe-v4.8-2026-10-18.md`.*

---

### v4.9 — Frankreich und Polen im Gini: Zerlegung und Gegenproben; Korrektur 64

**Art der Änderung: PATCH (Prüfrechnung, Korrektur der Erklärung), keine Zahl der Gesamtrechnung bewegt; Seite und Konzept: Erklärung und
Spannweite für Frankreich ergänzt.** 18. Oktober 2026.

**Frage der Initiative (18.10.2026):** Warum hat Frankreich eine solche Anomalie, gibt es Denk- oder Rechenfehler; warum wächst dort die
Ungleichheit über die Zeit und nähert sich wenig an; warum ist der Effekt in Polen so gut?

**Neu:** `modell/gini_frankreich.py` → `daten/aggregate/gini_frankreich.json`. Gegenproben zu `gini.py` (2028, untere Schätzung):

| | DE | FR | IT | ES | PL |
|---|---|---|---|---|---|
| amtlich 2025 | 30,1 | 30,4 | 31,0 | 30,8 | 24,9 |
| Rechnung v4.8 | 26,3 | 32,2 | 28,8 | 25,3 | 19,3 |
| Weitergabe gedeckelt beim Beitrag zum 1-fachen Durchschnittslohn | 25,7 | 27,6 | 25,8 | 23,5 | 17,8 |
| dito 1,5-fach | 26,2 | 29,8 | 26,8 | 24,6 | 18,5 |
| Abbildung über Familienhaushalt statt Einzelperson | 24,2 | 29,5 | 29,6 | 24,2 | 19,0 |
| Dividende je Erwachsenem / Median (%) | 13,9 | 8,1 | 13,4 | 11,9 | 13,1 |
| Boden / Median (%) | 40,3 | 41,5 | 44,2 | 44,5 | 48,3 |

Änderung des verfügbaren Einkommens je Dezil FR: +58 / +12 / +3 / +7 / +18 / +18 / +19 / +23 / +25 / +29 %; PL: +92 / +50 / +43 / +38 / +33 /
+29 / +26 / +22 / +20 / +19 %. Arbeitgeberbeiträge FR (Modell, Recht 2026): 0 % beim 0,3-fachen, 0,7 % beim 0,5-fachen, 33 % beim
1-fachen, 46 % beim 2-fachen Durchschnittslohn, ohne Deckel; DE höchstens 18.107 € (BBG).

**Befund Frankreich:** Kein Rechenfehler gefunden. Die Anomalie hat drei Ursachen.
1. **Weitergabe ungedeckelter Arbeitgeberbeiträge:** Hohe Löhne steigen um 24–41 %. Das ist die Folge der Regel „80 % Weitergabe“
   und keine Rechenpanne.
2. **Delle beim SMIC:** Dort fallen wegen der Beitragsentlastung (RGDU) kaum Beiträge an, die weitergegeben werden könnten, und die prime
   d'activité entfällt. Das trifft die Dezile 3–4 (+3 / +7 %).
3. **Kleinste Dividende:** Das Netz ist in Frankreich am teuersten (11,0 % BIP, Gesundheit 8,4). Die Dividende beträgt deshalb nur
   5,15 % BIP, 8 % des Medians gegenüber 12–14 % in den anderen Ländern.

**Denkfehler 1 (Abbildung):** Die Rechnung bildet jeden Punkt der Verteilung als alleinstehende Person ab. Damit landet die SMIC-Delle in den
mittleren Dezilen. Mit Familienhaushalten ergibt sich 29,5 statt 32,2. Die wahre Haushaltsmischung liegt dazwischen.

**Denkfehler 2 (Bewertung):** Weitergegebene Beiträge zählen als verfügbares Einkommen. Heute finanzieren sie in Frankreich Renten nach
Lohnhöhe (AGIRC-ARRCO) und Arbeitslosengeld. Der Gewinn hoher Löhne ist als Einkommen richtig, als Wohlfahrtsgewinn aber überzeichnet. Das
gilt für alle Länder ohne Bemessungsgrenze stärker (FR, IT).

**Über die Zeit:** Der Gini in Frankreich ist 2028–2060 praktisch konstant (32,4 → 32,3). Er springt beim Systemwechsel und wächst danach
nicht weiter. In DE, IT und PL steigt er leicht, weil die Dividende sinkt.

**Befund Polen:**
- Die Dividende ist der größte Anteil am BIP (8,96 %), weil das Netz am billigsten ist (7,54 %).
- Der Boden liegt am höchsten über dem Median (48 %): Der Grundbedarf folgt dem Preisniveau (65 % von DE), die Einkommen liegen
  relativ dazu niedriger.
- Abgaben heute sind fast proportional (ZUS und 9 % Gesundheitsbeitrag).

Vorbehalte:
- Heutige Sozialhilfe in Polen ist nicht gerechnet; der Gewinn unten ist dadurch zu hoch.
- Die Bodenkosten überschreiten in der oberen Schätzung das Budget (1,56 gegen 1,23 % BIP); der Effekt ist dort teilweise nicht finanziert.

**Korrektur 64:** Die Erklärung des französischen Gini-Anstiegs in v4.8 (Seite, Konzept, Freigabevorlage: „Lohnzuschüsse fallen weg und
hohe Einkommen zahlen weniger als heute“) war unvollständig und gewichtete falsch. Hauptursache ist die Weitergabe ungedeckelter
Arbeitgeberbeiträge, dazu kommt die Abbildung über Einzelpersonen. Die Texte sind in sechs Sprachen und im Konzept berichtigt, mit Spannweite
(Deckel 27,6–29,8; Familie 29,5). **Wodurch aufgefallen:** Nachfrage der Initiative.

**Offen:** Entscheidung über einen Deckel der Weitergabe. Ohne Bemessungsgrenze verbliebe der Rest beim Arbeitgeber; eine Alternative ist die
Zuführung an Netz und Dividende des Landes. Weitere offene Punkte:
- Haushaltsmischung aus EU-SILC statt zweier Grenzfälle;
- Abgleich FR mit OECD Taxing Wages auch beim 1,67-fachen Lohn;
- heutige Bedarfsleistungen PL, IT, ES;
- Gini mit dem Wert der Rentenansprüche.

*Quellen: Eurostat ilc_di01, ilc_di12; eigene Rechnungen gini, gini_frankreich, heute_laender (OECD-Abgleich beim Durchschnittslohn).*

---

### v4.10 — Rentnerausgleich, Altansprüche, Lebensarbeitszeit (Vorschlag); Korrektur 65

**Art der Änderung: MINOR (Prüfrechnung, Vorschlag, Korrektur).** 18. Oktober 2026. Bewegte Zahl: Rentner im Konzept −54…−142 € → wieder
−35…−123 € im Monat (Korrektur 65); sonst keine Zahl der Gesamtrechnung oder der Seiten.

**Frage der Initiative (18.10.2026):** Lösungen für den Rentnerausgleich; Lebensarbeitszeit mit Formel; Altansprüche ausreichend bedacht?

**Neu:** `modell/rentnerausgleich.py` (+ `.toml`) → `daten/aggregate/rentnerausgleich.json`; `projekt/Vorschlag-Rentnerausgleich-2026-10-18.md`.
Datenquellen: Destatis Sterbetafel 2023/2025 (Lebenserwartung mit 65: 18,0 / 21,1 Jahre, amtlich); Grundsicherung im Alter Dezember 2025
764.065 Empfänger, Ausgaben 2025 11,8 Mrd. € (Destatis/BMAS über Sekundärquelle); Dänemark 70 ab 2040 (lex.dk), Niederlande ⅔-Kopplung
(Sekundärquelle).

| Variante (DE 2028) | 900 € | 1.200 € | 1.600 € | 2.200 € | Mehrkosten |
|---|---|---|---|---|---|
| Beschluss | −35 | −49 | −92 | −123 | – |
| Kürzung 7,5 % statt 12,35 % | +7 | 0 | −27 | −43 | 0,26 % BIP |
| Pauschale 50 € | +13 | −1 | −44 | −75 | 0,21 % BIP |
| Besteuerungsanteil 83 % | −35 | −46 | −64 | −55 | 0,11 % BIP |

Lebensarbeitszeit (Rentenbeginn an Lebenserwartung gekoppelt, ab 2030): ⅔-Kopplung entlastet Fonds und Mindestrente um 0,18 (2040) bis 0,27 %
BIP (2050), Summe 2028–2098 8,6 % BIP-Jahre; 1:1-Kopplung 12,9. Kosten Kürzung 7,5 %: 7,9; Boden für kleine Bestandsrenten: 4,4.

**Befunde zu den Altansprüchen:** kein Boden für kleine Bestandsrenten (Mindestrente nur nach Stichtag; heute Grundsicherung im Alter);
Einzelregel für Übergangsjahrgänge fehlt (Teilanspruch wird voll mit der Dividende verrechnet); Rentenalter uneinheitlich (65 im
Kohortenschema, 67 bei der Mindestrente); Hinterbliebene und Beamtenpensionen zu bestätigen; Eigentumsschutz juristisch offen.

**Korrektur 65:** v4.8/v4.9 (Konzept, Freigabevorlage, Logbuch, Projektsteuerung) gaben das Rentnerminus mit −54 bis −142 € an, weil der
kleinere Erwachsenenanteil der Dividende (R1) vom Rentnernetto abgezogen wurde. Die Dividende ist aber Teil der Bestandsrente (Fonds zahlt den
Anspruch über der Dividende, sozialschutz.z_pfad); R1 verschiebt nur Kosten in den Fonds. Richtig: −35 bis −123 €. **Wodurch aufgefallen:**
Nachrechnung der Rentnerfälle für den Ausgleich.

**Offen:** Entscheidung A, B1, T1, L1; Rentenverteilung (DRV, Rentenbestand nach Zahlbetrag) statt vier Beispielrenten; Kosten von T1 rechnen;
Rentenalter im Kohortenschema vereinheitlichen; juristische Prüfung.

*Quellen: siehe `projekt/Vorschlag-Rentnerausgleich-2026-10-18.md`.*

---

### v4.11 — Rentnerpaket beschlossen und gerechnet (A, T1, B1, L1); „Boden“ heißt Grundauskommen

**Art der Änderung: MINOR (Beschluss, Rechnung), Zahlen der Seiten und des Konzepts bewegt.** 18. Oktober 2026.

**Beschluss der Initiative (18.10.2026):** „Folge deinen Empfehlungen und rechne ohne komplexe Sonderregeln. Vermeide den Begriff Boden, finde
einen besseren.“

**Umgesetzt:**
- **A:** Bestandsrenten werden um 7,5 % statt um 12,35 % gekürzt (`altlasten.toml`, `haushalte33.toml`).
- **T1:** Der Altanspruch verrechnet die Dividende nur im Verhältnis der Altjahre (`sozialschutz.toml [rentner]`).
- **B1:** Das Grundauskommen gilt auch für kleine Bestandsrenten, mit voller Anrechnung der Rente. Angesetzt sind 0,143 % BIP × Altanteil, so
  viel wie die heutige Grundsicherung im Alter (Sekundärquelle). Die Kosten trägt der Fonds.
- **L1:** Rentenbeginn 67 + ⅔ des Zuwachses der Lebenserwartung mit 65 ab 2030. Er wirkt auf den Fonds und auf die Mindestrente. Im
  Kohortenschema gilt jetzt einheitlich das Rentenalter 67 (vorher 65).
- **Nicht übernommen:** die Lebensarbeitsjahre als zweiter Weg zum Rentenbeginn (Sonderregel).
- **Weitere Anpassungen:**
  - Der Altlastenzuschlag wird jetzt in haushalte33, sozial_laender und rentnerausgleich aus `altlasten.json` gelesen; vorher stand der Wert
    13,7 % fest im Parameterfile.
  - Rentnerfälle: Heute wird mit Grundsicherung im Alter gerechnet (1.083 €), neu mit dem Grundauskommen (1.029 €).
- **Begriff:** „Boden“ heißt in allen Texten jetzt **Grundauskommen**:
  - Webseite in sechs Sprachen: Grundauskommen / basic livelihood / minimum vital / minimo vitale und die übrigen Entsprechungen;
  - Konzept, Freigabevorlage.

  Dateinamen der Skripte (`regel_boden.py`, `boden_kosten.py`) bleiben unverändert, damit die Versionsgeschichte lesbar bleibt.

Datenquellen: wie v4.10 (Destatis Sterbetafel 2023/2025; Grundsicherung im Alter 2025, Sekundärquelle); eigene Rechnungen.

**Bewegte Zahlen:**

| Größe | vorher (v4.10) | v4.11 |
|---|---|---|
| Beitrag gemeinsamer Altlastenfonds (% BIP) | 4,59 | 5,28 |
| Altlastenzuschlag auf alle Steuern | 13,7 % | 15,8 % |
| Schuldenquote des Fonds, Spitze | 153,6 % | 149,6 % (2056) |
| Zuschlag je Land DE / FR / IT / ES / PL | 11,7 / 18,4 / 18,1 / 14,0 / 10,5 % | 14,2 / 20,3 / 20,7 / 16,5 / 12,7 % |
| Dividende DE 2060 (Kaufkraft 2026) | 234 € | 239 € |
| Rentner 900 / 1.200 / 1.600 / 2.200 € (heute mit Grundsicherung) | −35 / −49 / −92 / −123 € | −54 / −35 / −33 / −52 € |
| Alleinstehend 42.000 €: mehr im Monat | +630 € | +602 € |
| DE Beschäftigte mit mehr (Haushaltstypen) | 100 / 100 / 98 % | 98 / 98 / 98 % |
| Gini 2028 DE / FR / IT / ES / PL | 26,5 / 32,4 / 28,8 / 25,3 / 19,3 | 26,4 / 32,2 / 28,5 / 25,1 / 19,1 |

**Zerlegung des Fondsbeitrags (% BIP):**
- Basis mit einheitlichem Rentenalter 67: 4,64;
- A: +0,26;
- **T1: +0,50**;
- B1: +0,07;
- L1: −0,18;
- Ergebnis 5,28.

T1 ist teurer als der Überschlag in v4.10 (0,3). Die Rentner 900 € verlieren gegenüber heute mit Grundsicherung 54 €, weil das Grundauskommen
(Grundbedarf 12.348 € im Jahr) unter dem heutigen Bedarf aus Regelbedarf und Unterkunft liegt (Annahme 1.083 €).

**Offen:**
- Entscheidung, ob T1 seinen Preis wert ist (ohne T1: Fonds ≈ 4,78 % BIP, Zuschlag ≈ 14,3 %, Überschlag);
- Rentenverteilung DRV statt Beispielrenten;
- Eigentumsschutz;
- Übersetzungen des neuen Begriffs gegenlesen.

**Wodurch aufgefallen:** Beschluss der Initiative.

*Quellen: `projekt/Vorschlag-Rentnerausgleich-2026-10-18.md`; eigene Rechnungen altlasten, sozialschutz, netz33, haushalte33, rentnerausgleich.*

---

### v4.12 — Externe Prüfung vom 19.10.2026: Stellungnahme, Empfindlichkeit der Weitergabe; Korrektur 66 (Einstiegsdokumente)

**Art der Änderung: PATCH (Dokumentation, Prüfrechnung), keine Zahl der Rechnung bewegt.** 20. Oktober 2026.

**Anlass:** Eine dritte Instanz prüfte Webseite und Repository am 19.10.2026 und reichte eine Analyse ein (volkswirtschaftlich, sozial,
politisch; Repo-Audit; Gegenentwurf „Regelwerk statt Dach“). Stellungnahme: `projekt/Stellungnahme-Pruefung-2026-10-20.md`.

**Neu:** `modell/weitergabe_sensitivitaet.py` (+ `.toml`) → `daten/aggregate/weitergabe_sensitivitaet.json`. DE 2028, mehr im Monat, alleinstehend
20.000 / 42.000 / 75.000 €:

| Weitergabe | 0 % | 50 % | 80 % (Beschluss) | 100 % |
|---|---|---|---|---|
| alleinstehend | +167/+250/+149 | +290/+470/+532 | +362/+602/+763 | +410/+691/+917 |
| DE Beschäftigte mit mehr (min. über Haushaltstypen) | 84 % | 84 % | 98 % | 98 % |
| FR / ES mit mehr (min.) | 38 / 53 % | 58 / 98 % | 73 / 100 % | 73 / 100 % |

Befund: In Deutschland hängt die Größe des Vorteils an der Weitergabe, nicht sein Vorzeichen (auch ohne Weitergabe +149 bis +433 €, weil die
eigenen Beiträge entfallen). In Frankreich und Spanien trägt das Ergebnis ohne Weitergabe nicht. Nicht gegengerechnet: höhere Gewinne bei
geringer Weitergabe erhöhen das Aufkommen (33 %).

**Korrektur 66:** README, INDEX, AGENTS, DATENZUGANG und CLAUDE.md nannten bis v4.11 die 28:28-Gesamtrechnung (Stand B, `gesamtrechnung.py`)
als geltend; das Drittel-System (Stand C, seit v3.43) war in den Einstiegsdokumenten nicht verzeichnet. Die externe Prüfung schloss daraus,
die Webseitenfassung sei im Repository nicht enthalten, und prüfte den Vorläufer. Einstiegsdokumente berichtigt: Abschnitt „Aktueller Stand“
im README mit Skriptkarte. **Wodurch aufgefallen:** externe Prüfung.

**Offen (aus der Prüfung übernommen):** Durchsetzung der Weitergabe (Tarifbindung, Übergangsregel, Nachweis); Niveau des starken Netzes auf
der Seite beziffern; Ausweichreaktionen bei Vermögen und Erbschaft; Preisniveauschub der Mehrwertsteuer; Handelsrecht der Besteuerung am
Kundenort (WTO, Doppelbesteuerungsabkommen); Label-Zuordnung gegen Lobbydruck; Verfassungs- und Vertragsrecht; Gegenentwurf
„Regelwerk statt Dach“ als Architekturvariante prüfen.

*Quellen: Prüfbericht vom 19.10.2026 (nicht im Repository; Literaturangaben dort, an der Quelle zu prüfen); eigene Rechnungen.*

---

### v4.13 — Beschlüsse zur Prüfung: Weitergabe per Gesetz bis zum Stichtag, Netzniveau auf der Seite, Variante „Regelwerk statt Dach“, Rückmeldung

**Art der Änderung: PATCH (Beschluss, Texte), keine Zahl der Rechnung bewegt.** 20. Oktober 2026.

**Beschluss der Initiative (20.10.2026):**
1. Die Weitergabe wird so durchgesetzt, dass eine gesetzliche Vorgabe die Anpassung der Arbeitsverträge bis zum Stichtag der Einführung
   festlegt.
2. Das Netzniveau kommt auf die Seite.
3. Der Gegenentwurf wird als Variante ausgearbeitet.
4. Rückmeldung an die prüfende Instanz.

**Umgesetzt:**
- **Seite (sechs Sprachen):**
  - Die Karte „Arbeit“ nennt die gesetzliche Vertragsanpassung bis zum Stichtag.
  - Die Karte „Das starke Netz“ nennt das Grundauskommen je Land, Alleinstehende / Paar mit zwei Kindern, und die Netzkosten in % BIP 2028:
    DE 1.029 / 2.675 €, 9,6 %; FR 971 / 2.525 €, 11,5 %; PL 2.819 / 7.330 zł, 8,1 %.
  - Englische Fassung: Beispiel Deutschland.
- **Konzept:** Die Weitergaberegel ist mit Durchsetzung und Empfindlichkeit beschrieben; in „Was noch offen ist“ stehen Nachweis, Sanktion,
  neue Verträge nach dem Stichtag und die Architekturvariante.
- **Neu:** `projekt/Variante-Regelwerk-statt-Dach-2026-10-20.md` (Text, keine Rechnung) und `projekt/Rueckmeldung-Pruefung-2026-10-20.md`
  (Entwurf, keine Personennamen).

**Hinweis zur Weitergabe:** Das Gesetz sichert die Weitergabe zum Stichtag (neuer Bruttolohn = bisheriger Bruttolohn + mindestens 80 % des
bisherigen Arbeitgeberbeitrags). Wie sich die Löhne danach entwickeln, entscheidet der Arbeitsmarkt. Die Inzidenzforschung ist uneinheitlich;
die Empfindlichkeitsrechnung (v4.12) bleibt deshalb maßgeblich für die Spannweite.

**Offen:** Nachweis und Sanktion, Behandlung neuer Verträge nach dem Stichtag; Entscheidung zur Architekturvariante; Versand der Rückmeldung
(durch die Initiative). **Wodurch aufgefallen:** Beschluss der Initiative zur externen Prüfung.

---

### v4.14 — Zweite externe Prüfung (Stand C): Glossar der Kennzahlen, vergleichbare Gesamtlast, Rentenkürzung auf der Seite; Korrektur 67

**Art der Änderung: PATCH (Dokumentation, Prüfrechnung, Texte), keine Zahl der geltenden Rechnung bewegt.** 20. Oktober 2026.

**Anlass:** Zweite Prüfung des Repositorys (Stand C, v4.13, Commit e3a7db8). Der Rechenkern ist unabhängig bestätigt: Haushaltsformeln auf
±14 € im Jahr, Fonds-Rekursion, Weitergabe-Empfindlichkeit, Grundauskommen, Netz, Polen. Der frühere Vorbehalt zum Altlastenfonds ist
zurückgenommen. Sechs neue Befunde B11–B16; Bewertung in `projekt/Stellungnahme-Pruefung2-2026-10-20.md`.

**Neu:**
- `KENNZAHLEN.md`: welche Zahl gilt (Dividendenpfade, Altlasten je Abgrenzung, Gesamtlast, Lohnbasis); im README verlinkt.
- `modell/gesamtlast33.py` (+ `.toml`) → `daten/aggregate/gesamtlast33.json`:

  | % BIP | 2028 | 2060 |
  |---|---|---|
  | Steuern + Fonds | 38,81 | 37,41 |
  | mit Pflichtvorsorge | 42,91 | 41,51 |
  | heute | 40,76 | |
  | ohne Fonds (Altlasten im selben Jahr) | 45,46 / 49,56 | |

- `projektion33.json` trägt einen Statusvermerk: Vorstufe, das Mindestniveau ist keine Zusage.
- Seite (sechs Sprachen), Abschnitt „Altlasten“: Rentenkürzung 7,5 % und Grundauskommen für kleine Renten benannt (B13).
- Konzept: Zeile „Pflichtzahlungen 2028“ in der Kurzfassung.
- Stellungnahme und Rückmeldung: Lohnbasis 63.288 € (OECD) ergänzt (B14).

**Korrektur 67:** Das Repository enthielt zwei Dividendenpfade (netz33: 373 €, projektion33: 296 € für 2028) und zwei Gesamtlasten
(systemvarianten: 45,46 % ohne Fonds), ohne zu kennzeichnen, welche gilt. Unsere Stellungnahme vom 20.10.2026 nannte Prozentwerte für
Vielfache des Durchschnittslohns ohne die Lohnbasis. Behoben durch `KENNZAHLEN.md`, den Statusvermerk und die ergänzten Texte.
**Wodurch aufgefallen:** zweite externe Prüfung (B12, B14, B15, B16).

**Bewertung B11:** Die Fondszahlen 6,65 / 20,3 / 196 % sind der eigene Fonds Frankreichs, auf der französischen Seite so benannt, also nicht
veraltet. Uneinheitlich ist aber, dass die deutsche Seite den gemeinsamen Fonds und die übrigen Länderseiten den eigenen Fonds zeigen.
Entscheidung offen.

**Offen:**
- B11-Entscheidung (eigener oder gemeinsamer Fonds auf allen Seiten);
- Rückfallregel und Monitoring der Weitergabe (Vorschlag der Prüfung);
- Rechnung zum Preisniveauschub (Überschlag 2,5 % auf mehrwertsteuerpflichtigen Konsum) und zu den Ausweichreaktionen;
- DBCFT-Literatur als Prüfrahmen;
- dritte Prüfung.

*Quellen: Prüfbericht vom 20.10.2026 (nicht im Repository); eigene Rechnungen gesamtlast33, regel_boden, netz33, altlasten.*

---

### v4.15 — Gemeinsame Aufgaben ohne eigene Steuer: Pflichtquote mit Kasse, Anrechnung und Rückfallregel

**Art der Änderung: MINOR (neue Prüfrechnung zur Architekturvariante), keine Zahl der geltenden Rechnung bewegt.** 20. Oktober 2026.

**Anlass:** Frage der Initiative, was in der Variante „Regelwerk statt Dach“ mit den übrigen gemeinsamen Aufgaben geschieht; Auftrag,
die Aufteilung zu rechnen. Beschluss: Der Verteidigungspfad bleibt bei 1,4 → 2,5 % BIP bis 2035.

**Neu:** `modell/dach_beitrag.py` (+ `.toml`) → `daten/aggregate/dach_beitrag.json`. Regel:
- Pflichtquote = Dach-Pfad (projektion33): 2028 6,19 %, ab 2035 7,29 % BIP;
- zwei Wege: gemeinsame Kasse oder angerechnete eigene Ausgabe;
- Rückfallregel: Wer weniger anrechenbar ausgibt, zahlt die Differenz in die Kasse;
- Obergrenze 32 % des Steueraufkommens.

| % BIP, Klub | 2028 | 2035 |
|---|---|---|
| Pflichtquote | 6,19 | 7,29 |
| gemeinsame Kasse | 2,65 | 3,09 |
| angerechnete eigene Ausgabe | 3,54 | 4,20 |
| Obergrenze (32 % der Steuern) | 10,73 | 10,57 |

**Datenquelle:**
- Aufgabenliste: `gesamtrechnung.json`, `tabelle_a`;
- Pfad: `projektion33.json`;
- BIP, Einwohner, COFOG GF02 2024: Eurostat über `modell/rechnungen/rahmen/daten.py`;
- EU-Eigenmittelobergrenze 1,40 % BNE: Europäische Kommission, Seite „Eigenmittelobergrenzen 2021–2027“, abgerufen am 20.10.2026.

**Kassenanteile je Aufgabe:** Annahmen der Initiative zur Größenordnung, keine abgeleiteten Werte.

**Bewegte Zahl:** keine der geltenden Rechnung. Neu ist die Kasse mit 2,65 % BIP 2028; für Deutschland sind das 130,2 Mrd € (nominal 2028), 130 € je Einwohner und Monat.

**Befunde:**
- **Größe der Kasse:** Sie ist 1,9- bis 2,2-mal so groß wie die EU-Obergrenze.
- **Irland:** Bei Bemessung am BIP zahlt Irland 261 € je Einwohner und Monat; Vorschlag ist die Bemessung am BNE.
- **Rückfallregel:** Bliebe die Verteidigung auf dem Stand von 2024, zahlten 2035 Irland 2,4 %, Österreich 1,8 % und Spanien 1,6 % BIP in die Kasse.

**Wodurch aufgefallen:** Rechnung zur Frage der Initiative.

**Offen:**
- Kassenanteile (Verhandlungsfrage);
- Bemessung am BNE;
- Anrechnung für neutrale Staaten;
- Entscheidung zur Architektur;
- Finanzverteilung innerhalb der Staaten (Länder, Regionen, Gemeinden; Art. 28 Abs. 2 und Art. 79 Abs. 3 GG), siehe N33.

*Quellen: eigene Rechnung dach_beitrag; Europäische Kommission (Eigenmittelobergrenzen); Eurostat gov_10a_exp 2024.*

---

### v4.16 — Kreisdaten Deutschland: Gemeindeformel je Kreis und Strukturzuschlag; Sicherheitskasse über einen Anteil der Mehrwertsteuer

**Art der Änderung: MINOR (neue Prüfrechnung, neue Daten), keine Zahl der geltenden Rechnung bewegt.** 20. Oktober 2026.

**Anlass:** Auftrag der Initiative, die Daten je Kreis einzusammeln. Dazu ihr Einwand, ein Beitragsmodell für Verteidigung und Souveränität
lasse Europa im Wettbewerb der Großmächte strukturell im Nachteil.

**Daten:** Eurostat, 400 Kreise (NUTS 2024):
- Einwohner, Menschen ab 65 und Kinder von 5 bis 19 Jahren (1.1.2024);
- Fläche (2023; Thüringen mit dem neuesten Jahr und den Codes nach NUTS 2024);
- BIP (2022, Mio. €).

Abgerufen am 20.10.2026 über das Web-Abrufwerkzeug (die Shell ist gesperrt) und maschinell aus der Abfrage gelesen; an der Quelle zu prüfen.
**Prüfung:** Die Summen je Bundesland stimmen bei allen sieben Dateien mit einem getrennten NUTS-1-Abruf überein (BIP auf ±0,6 Mio. €).
Rohdaten liegen in `daten/roh/kreise/` (nicht im Repository), die Abrufadressen in `modell/regionen_de.toml`.

**Nicht erreichbar:** heutige Gemeindeeinnahmen je Kreis. Regionalstatistik und INKAR verbieten den automatischen Abruf (robots.txt).

**Neu:**
- `modell/regionen_de.py` (+ `.toml`) → `daten/aggregate/regionen_de.json`:
  - Gemeindeformel (3.913 € je Einwohner, 13.729 € je Kind, Kaufkraft 2026) im Mittel 5.853 € je Einwohner und Jahr;
  - Spanne P90/P10 1,05 gegen 2,43 beim BIP je Einwohner;
  - Strukturzuschlag 10 % (Fläche, Menschen ab 65): dünn besiedelt 99,0 → 111,0; Ost 99,0 → 105,3; kreisfreie Städte 99,1 → 94,3 (Index).
- `modell/dach_beitrag.py` (v4.16): Wie viel der Mehrwertsteuer der gemeinsame Teil der Verteidigung braucht. 2035 sind das bei 40 / 50 / 60 / 100 % gemeinsam
  12,1 / 15,1 / 18,1 / 30,2 % der Mehrwertsteuer (8,28 % BIP).
- Architekturvariante, Abschnitt 7 (Sicherheitsunion mit eigener Einnahme, Vorschlag) und Abschnitt 8 (Regionen).

**Bewegte Zahl:** keine der geltenden Rechnung.

**Wodurch aufgefallen:** Einwand der Initiative (Verteidigung) und offener Punkt N33 (Regionen).

**Offen:**
- Gemeindeeinnahmen je Kreis heute (CSV-Datei der Initiative);
- Strukturzuschlag entscheiden;
- Anteil der Sicherheitskasse entscheiden;
- Rechtsprüfung (Art. 23, 24, 28, 79 GG; Art. 42 EUV);
- nukleare Abschreckung.

*Quellen: Eurostat demo_r_pjanaggr3, demo_r_pjangrp3, reg_area3, nama_10r_3gdp; Rat der EU, Seite zu SAFE (abgerufen 20.10.2026); Art. 28 GG (gesetze-im-internet.de).*

---

### v4.17 — B11 entschieden: gemeinsamer Altlastenfonds auf allen Länderseiten, eigener Fonds als Vergleich

**Art der Änderung: MINOR (Beschluss, geltende Länderrechnungen bewegt).** 20. Oktober 2026.

**Anlass:** Prüfbericht B11 (zusammengefasster Bericht vom 20.10.2026). Bis v4.16 zeigte die deutsche Seite den gemeinsamen Fonds, die Seiten
FR, IT, ES und PL den eigenen Fonds je Staat. **Beschluss der Initiative (20.10.2026): gemeinsamer Fonds überall.**

**Änderung:**
- `modell/laenderseiten.py`: `staaten.*.fonds` ist jetzt der gemeinsame Fonds (Beschluss: 5,28 % BIP, Zuschlag 15,8 %, Spitze 149,6 % 2056,
  getilgt 2098), dazu die Verrechnung 2028, wo der Staat zu den zehn gerechneten gehört.
- Der eigene Fonds je Staat steht als Vergleich unter `fonds_eigen`.
- Alle Haushaltsrechnungen der Länder nutzen damit den Zuschlag 15,8 %.
- `zerlegung_laender.py` rechnet die Zinsempfindlichkeit weiter am eigenen Fonds.
- Seite (FR, IT, ES, PL): Der Abschnitt zu den Altlasten nennt den gemeinsamen Fonds und „allein trüge …“. Italien und Polen tragen den Hinweis, dass sie nicht zu den zehn gerechneten Staaten gehören.

**Datenquelle:** `altlasten.json` (Beschluss v3.46/v4.11), `laenderseiten.json`.

**Bewegte Zahlen** (Zuschlag eigener Fonds → gemeinsamer Fonds; Beispiel brutto im Monat; Gini 2028, Mitte):

| | Zuschlag | Beispiel | zweites Beispiel | Gini |
|---|---|---|---|---|
| FR | 20,3 → 15,8 % | 30.000 €: +174 → +211 € | 45.000 €: +412 → +482 € | 32,2 → 32,6 |
| IT | 20,7 → 15,8 % | 24.000 €: +371 → +407 € | +447 → +508 € | 28,5 → 29,0 |
| ES | 16,5 → 15,8 % | 21.000 €: +340 → +344 € | +376 → +384 € | 25,1 (unverändert) |
| PL | 12,7 → 15,8 % | 64.000 zł: +1.557 → +1.506 zł | +1.525 → +1.437 zł | 19,1 → 18,9 |

- Die Anteile mit mehr bleiben nahezu gleich (FR 20–36 %). Mit dem Grundauskommen hat in Frankreich der Fall „alleinerziehend, 1 Kind“ jetzt 100 statt 73 %, in Polen der Fall „Paar, 2 Kinder“ 98 statt 100 %.
- Der Gini steigt in FR und IT leicht, weil der Zuschlag auf die Steuerschuld progressiv wirkt und kleiner wird.
- Deutschland ist unverändert.

**Vorbehalt:** Italien und Polen sind nicht unter den zehn Staaten, für die der gemeinsame Fonds gerechnet ist. Mit ihrem Beitritt änderte sich
der gemeinsame Satz; das ist nicht gerechnet, Italien würde ihn eher erhöhen (eigener Fonds 20,7 %).

**Wodurch aufgefallen:** Prüfbericht B11; Nahtstelle N31.

*Quellen: eigene Rechnung; Prüfbericht Kulturverein Ribbeck e.V., 20.10.2026 (nicht im Repository).*

---

### v4.18 — Prüfbericht (zusammengefasst): Rückfallregel der Weitergabe, Preisniveauschub, Ausweichreaktionen; Mikrosimulation bewertet

**Art der Änderung: MINOR (drei neue Prüfrechnungen, Texte), keine Zahl der geltenden Rechnung bewegt.** 20. Oktober 2026.

**Anlass:** Zusammengefasster Prüfbericht des Kulturvereins Ribbeck e.V. (zwei Prüfungen und Mikrosimulation, 20.10.2026). Bewertung in
`projekt/Stellungnahme-Pruefung3-2026-10-20.md`. Abgearbeitet wurde nach den Vorschlägen der Stellungnahme vom 20.10.2026.

**Neu:**
- `modell/weitergabe_rueckfall.py` (+ `.toml`): Arbeitgeberbeiträge DE 7,9 bis 9,4 % BIP (Eurostat nama_10_gdp D12 und D11, 2024). Bei
  tatsächlicher Weitergabe von 50 % fließen 2,4 bis 2,8 % BIP an den Fonds (45 bis 53 % des Fondsbeitrags).
- `modell/preisniveau33.py` (+ `.toml`): Preisniveauschub 2028 +1,2 bis +2,1 %, mechanisch +2,47 % bei einem effektiven Satz von 15,97 → 18,84 %.
  Annahmen: Überwälzung 0,73 bis 1,0; Anteil des Konsums mit Mehrwertsteuer 0,67 bis 0,84 (D211 / 15,97 % / P31_S14).
  Mit halber Weitergabe der Arbeitskostensenkung netto +0,3 bis +1,3 %; bis 2060 sinkt der Schub auf +0,8 bis +1,3 %.
- `modell/ausweichen33.py` (+ `.toml`): Erbschaft (1,16 % BIP) und große Vermögen (0,97 %). Im ungünstigen Fall fehlen 1,06 % BIP, die
  Dividende sinkt um 55 € (2028) und um 75 € (2060: 164 statt 239 €).
- Texte:
  - Seite (sechs Sprachen) und Konzept nennen Monitoring und Rückfallregel.
  - Das Konzept (Fassung 4.18, Abschnitt 8) nennt Preisniveauschub und Ausweichreaktionen.
  - `KENNZAHLEN.md` ist ergänzt.
- Mikrosimulation des Prüfers: Sie stützt die Aussage „9 von 10“ für Vollzeitbeschäftigte (99,7 %, ohne Weitergabe 91,6 %).
  - Grenzen: 373 € statt 354/283 €; nur Vollzeit; heute ohne Bedarfsleistungen und neu ohne Grundauskommen.
  - Die Ergebnisdatei im Schnittstellenformat ist erbeten.

**Datenquelle:**
- Eurostat nama_10_gdp (D11, D12, B1GQ, P31_S14) und gov_10a_taxag (D211), DE 2024, abgerufen am 20.10.2026 über das Web-Abrufwerkzeug;
- Carare und Danninger (2008, IMF WP 08/175);
- Benzarti, Carloni, Harju, Kosonen (2020, JPE);
- Fuest, Neumeier, Stöhlker (ifo 2020);
- Brülhart, Gruber, Krapf, Schmidheiny (2022, AEJ: Policy);
- Jakobsen, Jakobsen, Kleven, Zucman (2020, QJE);
- Goupille-Lebret und Infante (2018, JPubE).

Alle Literaturangaben sind nur aus den Abstracts gelesen.

**Bewegte Zahl:** keine der geltenden Rechnung.

**Wodurch aufgefallen:** Prüfbericht (dringendste offene Punkte: Preisniveau, Ausweichen), Befund B14 (Rückfallregel).

**Korrektur 68:** In v4.15 bis v4.17 blieb der Modellstand in `parameter.toml`, README, INDEX und Band III auf v4.14 stehen; das Upload-Paket trug deshalb den Namen v4.14. Behoben: alle auf v4.18, README-Karte um die neuen Skripte ergänzt. **Wodurch aufgefallen:** Paketname beim Bau, danach Projektprüfung (Modellstand uneinheitlich).

**Offen:**
- Zweitrundeneffekte und CO₂-Preispfad im Preisniveau;
- Ausweichen mit Verteilungsdaten statt Annahmen;
- DBCFT-Prüfrahmen;
- Ergebnisdatei der Mikrosimulation;
- dritte Prüfung.

---

### v4.19 — Prüfung offener Punkte: Fondszins gegen Marktrenditen, gemeinsamer Fonds mit Italien und Polen, Wertungen der Seite

**Art der Änderung: MINOR (zwei neue Prüfrechnungen, Texte), keine Zahl der geltenden Rechnung bewegt.** 21. Oktober 2026.

**Anlass:** Auftrag der Initiative, die offenen Punkte weiter zu prüfen (21.10.2026).

**1. Fondszins** (`modell/fondszins.py` + `.toml`):
- Der Beschluss rechnet mit 2,5 % („Setzung“, Garantiezins der Gesamtrechnung) bei 3 % nominalem Wachstum.
- Marktrenditen 10 Jahre im Oktober 2026: Bundesanleihen 3,46 % (Trading Economics), EU-Anleihen 3,95 % (bondScovery, geschätzte Kurve). Beides sind Sekundärquellen, an Bundesbank- oder EZB-Daten zu prüfen.
- Der Zins liegt damit über dem Wachstum, die Schuld schmilzt nicht von selbst.

| Fondszins | Beitrag % BIP | Zuschlag | Spitze | DE, alleinstehend, 42.000 € |
|---|---|---|---|---|
| 2,5 % (Beschluss) | 5,28 | 15,8 % | 149,6 % (2056) | +602 € |
| 3,0 % | 5,80 | 17,4 % | 151,9 % | +581 € |
| 3,5 % | 6,34 | 19,0 % | 153,8 % | +560 € |
| 4,0 % | 6,90 | 20,7 % | 155,3 % | +537 € |
| Übergang 2,22 → 3,5 % (7,5 Jahre) | 6,27 | 18,8 % | 151,0 % | +562 € |

- Der Anteil mit mehr bleibt bei 98 %.
- Gemeinsame Anleihen rentieren derzeit über Bundesanleihen. Billiger als heute ist der Fonds für Frankreich (4,79 %) und Italien, nicht für Deutschland.

**2. Gemeinsamer Fonds mit Italien und Polen** (`modell/fonds_klub.py`):
- Methode: Bei gleichem Zins und Wachstum ist die Rekursion linear; der gemeinsame Beitrag ist das BIP-gewichtete Mittel der eigenen Beiträge (Abgrenzung Möglichkeitsraum). Das Ergebnis ist auf den Beschluss skaliert (Annahme).
- Gemeinsamer Satz: mit Italien 16,8 %, mit Polen 15,6 %, mit beiden 16,6 %, mit allen 30 Staaten 15,5 % (Beschluss mit zehn Staaten: 15,8 %).
- Der auf den Seiten IT und PL genutzte Satz liegt damit innerhalb von einem Punkt.

**3. Wertungen der Seite** (sechs Sprachen):
- „kann viel günstiger finanziert werden … moderater Zuschlag“ ist ersetzt durch den Zuschlag mit Zinsannahme und den Wert bei Marktzinsen. Grund: Die eigenen Fonds sind schon mit 2,5 % gerechnet, und gemeinsame Anleihen sind derzeit nicht günstiger als Bundesanleihen.
- Gestrichen sind „zukunftsfähiger aufgestellt“ (unbelegt) und „macht den Klub stärker“ (jetzt: „vergrößert den Klub“; mit Italien steigt der gemeinsame Satz).
- Konzept (Fassung 4.19), Abschnitt 8: Zins und Abgrenzung ergänzt.

**Datenquelle:**
- Trading Economics und bondScovery (abgerufen 21.10.2026, Sekundärquellen);
- `altlasten.py` (gleiche Rekursion, Abgleich 5,28 % exakt);
- `moeglichkeitsraum33.json`.

**Bewegte Zahl:** keine der geltenden Rechnung.

**Wodurch aufgefallen:** Prüfung der Setzung „Garantiezins 2,5 %“ und der Wertungen (offen seit v3.57).

**Offen:**
- Zinsannahme entscheiden (N35);
- Abgrenzung des gemeinsamen Fonds (zehn, zwölf oder 30 Staaten);
- Marktzinsen an amtlicher Quelle prüfen.

---

### v4.20 — Beschlüsse: Fondszins = Mittel der vergangenen 20 Jahre (2,45 %), gemeinsamer Fonds der 30 Staaten

**Art der Änderung: MINOR (Beschluss, geltende Zahlen bewegt).** 21. Oktober 2026.

**Anlass:** Entscheidungen der Initiative zu den offenen Punkten aus v4.19 (N35 und Abgrenzung des Fonds):
1. Fondszins = Durchschnitt der vergangenen 20 Jahre;
2. der gemeinsame Fonds umfasst alle 30 Staaten.

**Umsetzung:**
- **Zins:** Mittel der Renditen zehnjähriger Staatsanleihen im Euroraum 2006–2025 nach dem Konvergenzkriterium (Eurostat irt_lt_mcby_a, geo EA) = **2,45 %**; Deutschland zum Vergleich 1,87 %.
  - Reihe in `altlasten.toml` (`zins_reihe_ea`, `zins_reihe_de`), maschinell aus der Abfrage gelesen.
  - `altlasten.py` prüft, dass der Beschlusszins dem Mittel entspricht.
  - `moeglichkeitsraum33.toml` hat denselben Zins.
- **30 Staaten:** `modell/fonds_klub.py` schreibt `daten/aggregate/fonds_geltend.json`. Methode: Beschluss der zehn (Rentnerpaket, Startschuld 2028) × Verhältnis 30/10 aus dem Möglichkeitsraum (lineare Rekursion, Annahme: Abgrenzung wirkt gleich).
  - Schuldenpfad der 30: Niveau skaliert.
  - Haushalte (DE und Länder), Rentner, Gesamtlast, Rückfallregel, Länderseiten, Seite und Konzept lesen jetzt `fonds_geltend.json`.
  - Die Verrechnung je Staat und die Einwanderungs- und Dynamikrechnungen bleiben bei den zehn.
  - Stufenfolge in `alles.py`: `fonds_klub` direkt nach dem Möglichkeitsraum, `haushalte33` danach.
- **Texte:**
  - Seite (sechs Sprachen) nennt den Fonds der 30 Staaten und den Zins „Mittel der vergangenen 20 Jahre“; die Hinweise „Italien/Polen nicht unter den zehn“ sind gestrichen.
  - Konzept Fassung 4.20 (Tabelle, Anmerkungen, Abschnitt 8); der Wert 42.000 € in der Weitergabe-Zeile wird jetzt aus der Rechnung gelesen.

**Bewegte Zahlen:**

| | vorher (zehn, 2,5 %) | jetzt (30, 2,45 %) |
|---|---|---|
| Fondsbeitrag | 5,28 % BIP | **5,14 % BIP** |
| Zuschlag auf alle Steuern | 15,8 % | **15,4 %** |
| Schuldenspitze | 149,6 % (2056) | **147,3 % (2055)** |
| Gesamtlast 2028 (mit Pflichtvorsorge) | 38,81 % (42,91 %) | **38,67 % (42,77 %)** |
| DE alleinstehend, 42.000 € | +602 € | **+608 €** |
| DE ohne Weitergabe, 42.000 € | +250 € | +254 € |
| Beispiele FR / IT / ES / PL | +211 € / +407 € / +344 € / +1.506 zł | +214 € / +410 € / +346 € / +1.513 zł |
| Bestandsrenten | −33 bis −54 € | −32 bis −54 € |
| Gini 2028 | FR 32,6, ES 25,1 | FR 32,7, ES 25,2 |

- Bei Marktzins 3,5 / 4 % (Risiko): Zuschlag 18,6 / 20,3 %, DE 42.000 € +565 / +542 €.
- Nur zehn Staaten bei 2,45 %: 5,23 % BIP / 15,7 %.
- Eigene Fonds je Land (Vergleich): DE 14,0 %, FR 20,1 %, IT 20,5 %, ES 16,3 %, PL 12,5 %.
- Anteile mit mehr unverändert.

**Datenquelle:** Eurostat irt_lt_mcby_a (EA, DE), 2006–2025, abgerufen 21.10.2026; `moeglichkeitsraum33.json`; `altlasten.py`.

**Wodurch aufgefallen:** Prüfung der Setzung 2,5 % (v4.19), Beschluss der Initiative.

**Offen:**
- Verrechnung je Staat für die 30 rechnen;
- Einwanderung und Dynamik auf den Fonds der 30 umstellen;
- 30-Staaten-Fonds direkt statt über das Verhältnis rechnen (Altrenten aller 30 im Sozialschutzmodell).

---

### v4.21 — Mikrosimulation des Prüfers übernommen (beitraege/kvribbeck-2028); Schnittstelle auf Stand C; Korrektur 69

**Art der Änderung: MINOR (externer Beitrag, Schnittstelle), Beispielhaushalte in haushalte33 bewegt.** 21. Oktober 2026.

**Anlass:** Der Kulturverein Ribbeck e.V. hat die erbetene Ergebnisdatei der Mikrosimulation geliefert, als Issue-Text, weil der Zugang nur Leserechte hat. Dazu kamen drei Hinweise zum Repository.

**Neu:**
- `beitraege/kvribbeck-2028/ergebnis.csv` (245 Zeilen, übernommen aus dem Issue-Text) und `LIESMICH.md` (Entwurf des Prüfers).
  - Formprüfung: in Ordnung.
  - Ergebnis, Anteil der Vollzeitbeschäftigten mit mehr: Beschluss 99,0 % (Monte-Carlo-Band 98,9–99,0), Vergleichsvorsorge 97,7 %, halbe Weitergabe 98,4 %, ohne Weitergabe 92,0 %.
  - Oberstes Dezil ohne Weitergabe: 47,1 % mit mehr, Median −0,2 %.
  - Haushalte mit Kindern: 98,4 %.
  - Gerechnet mit 354/283 €, Zuschlag 15,8 % (v4.18) und effektivem Satz 18,84 %.
  - Grenzen: nur Vollzeit; heute ohne Bedarfsleistungen, neu ohne Grundauskommen; Haushaltsstruktur angenommen.
  - Einordnung: externe Rechnung, eine Quelle; als zweite Stütze der Aussage „9 von 10“ im Konzept (Abschnitt 8) und in `KENNZAHLEN.md` genannt.
- Hinweis 1: `schnittstelle/pruefe_beitrag.py` akzeptiert „Stand C“ und die Ländercodes der 30 Staaten; das Schema ist angepasst.
- Hinweis 3: `schnittstelle/MIKROSIMULATION.md` ist neu gefasst für Stand C (Bausteine mit Quelle im Repository).

**Korrektur 69 (Hinweis 2):** `modell/haushalte33.py` rechnete seit v4.5 weiter mit 373 € je Erwachsenem und Kindern zur Hälfte statt mit
dem Kinderanteil 0,8 bei gleichem Topf (354 / 283 €).
- Betroffen waren die Beispielhaushalte in `haushalte33.json` und die Prüfung der Aussage „9 von 10“ auf der Seite.
- Nicht betroffen waren der Rechner der Seite (nutzt den Topf-Faktor) und die Haushaltszahlen aus `regel_boden`.

Bewegte Zahlen (DE, 2028, Weitergabe 80 %, Pflichtvorsorge, Zuschlag 15,4 %, im Monat):

| Haushalt | 42.000 € brutto |
|---|---|
| alleinstehend | +619 → +608 € |
| alleinerziehend, 1 Kind | +526 → +607 € |
| Paar, ein Einkommen, 2 Kinder | +516 → +673 € |

- Beim Paar mit 150.000 €: −192 → −35 €.
- Anteile mit mehr: alleinerziehend 97,8 → 100 %.
- `haushalte33` und `regel_boden` stimmen bei 42.000 € jetzt überein (608 €).

**Wodurch aufgefallen:** Prüfer (Hinweis 2 im Issue-Text vom 21.10.2026).

**Datenquelle:** Beitrag kvribbeck-2028 (Verdiensterhebung 2024 und Mikrozensus 2024 des Statistischen Bundesamts als Eichung, nach Angabe des Prüfers).

**Offen:**
- Rechenweg-Skript des Prüfers (angekündigt);
- Schreibrechte für den Prüfer (Entscheidung der Initiative);
- Mikrosimulation mit Teilzeit, Bedarfsleistungen und Grundauskommen.

### v4.22 — Eigene synthetische Mikrosimulation Deutschland, Stufe 1 (modell/mikro_de.py)

**Art der Änderung: MINOR (neue Prüfrechnung), keine geltende Zahl bewegt.** 21. Oktober 2026.

**Anlass:** Beschluss der Initiative vom 21.10.2026, dem Vorgehen des Prüfers zu folgen und eine eigene, auf veröffentlichte Eckwerte
geeichte Population zu rechnen, die über die Vollzeitbeschäftigten hinaus Teilzeit, Minijobs, Bürgergeld, Familien und Rentner umfasst.

**Methode:**
- 40.000 Haushalte erwerbsfähigen Alters und 8.000 Rentnerhaushalte je Ziehung, fünf Ziehungen mit festen Startwerten.
- Eichung (exponentielles Raking) auf: Haushalte je Typ, Bedarfsgemeinschaften ohne Erwerb, 24,02 Mio. Vollzeit- und 10,97 Mio.
  Teilzeitbeschäftigte (Destatis, 31.12.2025), 2,71 Mio. ausschließlich geringfügig Beschäftigte unter 65 (BA, 31.12.2025),
  14,02 Mio. minderjährige und 3,55 Mio. volljährige Kindergeldkinder (BA Familienkasse, Dez. 2025). Restfehler < 10⁻⁹.
- Löhne: Vollzeit nach den Perzentilen der PM 134 (Destatis, 2024), P90–P99 Pareto-Interpolation, Spitze über P99 auf das Mittel 62.235 €
  geeicht (Alpha 2,83); Teilzeit lognormal um 2.517 €/Monat (Verdiensterhebung April 2025; Streuung 0,55 Annahme); Minijob gleichverteilt (Annahme).
- Partnerlöhne mit Rangkorrelation 0 / 0,3 / 0,5 (Gauß-Copula); Renten lognormal auf Zahlbetrag 1.154 € und Anteil unter 1.000 € von 42 %
  (Sekundärquelle) geeicht.
- heute: Recht 2026 mit Splitting beider Partnereinkommen, Midijob-Bereich genähert, Bürgergeld nach `sozial_laender` (volle
  Inanspruchnahme); neu: `regel_boden` (33R, Dividende 354/283 €, Grundauskommen mit Halbanrechnung, Pflichtvorsorge), Rentner nach
  `rentnerausgleich`. Gegenprobe gegen `regel_boden.neu` und `sozial_laender.heute` für Einverdienerhaushalte: Abweichung 0,0 €.

**Validierung an nicht geeichten Aggregaten 2025:**

| Größe | Modell | amtlich | Abweichung |
|---|---|---|---|
| Bruttolöhne und -gehälter (mit Beamten und Nebenjob-Minijobs als Annahme) | 1.961 Mrd. € | 2.026,5 Mrd. € (Eurostat D11, vorläufig) | −3,2 % |
| Lohnsteuer (mit Beamten als Annahme) gegen kassenmäßige Lohnsteuer + Kindergeld | 302,6 Mrd. € | 262,7 + 55,3 = 318,0 Mrd. € | −4,8 % |
| Grundsicherung im Alter, Fälle | 10,5 Mio. | 0,76 Mio. (Sekundärquelle) | **nicht bestanden** |
| Bürgergeld-Anspruch, Haushalte (Näherung einschließlich Wohngeld/Kinderzuschlag) | 4,65 Mio. | rund 3,1 Mio. Bedarfsgemeinschaften (abgeleitet, Annahme) | zu hoch (volle Inanspruchnahme) |

- Die Lohnsteuer liegt unter dem Ziel, obwohl Pensionen und Betriebsrenten fehlen; Tarif 2026 statt 2025 erklärt einen Teil.
- Die Buchung des Kindergeldes als Abzug von der kassenmäßigen Lohnsteuer ist eine Annahme, an der Quelle zu prüfen.
- Rentner: Die Verteilung gilt je Rente, nicht je Haushalt; Partnereinkommen, Hinterbliebenen- und Betriebsrenten fehlen. Die Kosten der
  Böden für Rentner (heute 59,8 Mrd. €, neu 52,7 Mrd. €) sind deshalb nicht belastbar. Das Vorzeichen für Rentner hängt daran nicht:
  Über dem Boden wirkt die Kürzung um 7,5 %, unter dem Boden liegt das Grundauskommen (1.029 €) unter der Grundsicherung (1.083 €).

**Ergebnis (DE, 2028, Kaufkraft 2026, Weitergabe 80 %, Ziehung 1; Spanne der fünf Ziehungen in Klammern):**

| Gruppe | Haushalte mit mehr | Mittel im Monat |
|---|---|---|
| Hauptperson Vollzeit (16,5 Mio. Haushalte) | 99,3 % (99,3–99,4) | +1.018 € |
| Hauptperson Teilzeit (5,0 Mio.) | 99,8 % (99,8) | +744 € |
| Hauptperson Minijob (1,0 Mio.) | 47,6 % | +225 € (Median −5 €) |
| Bürgergeld ohne Erwerb (2,4 Mio.) | 14,7 % | −45 € |
| Rentnerhaushalte (12,2 Mio.) | 0 % | −96 € (allein −64 €, Paar −130 €) |
| alle Haushalte erwerbsfähigen Alters | 89,2 % | |
| alle Haushalte (37,1 Mio.) / Personen | 59,9 % / 70,7 % | +530 € |

- Weitergabe 0 / 50 / 100 %: Vollzeit 93,8 / 98,8 / 99,7 %; erwerbsfähige Haushalte 83,8 / 88,4 / 89,8 %.
- Vergleich mit dem Beitrag kvribbeck-2028 (nur Vollzeit, Personen): 92,0 / 98,4 / 99,0 % – die Rechnungen stützen sich gegenseitig, sind aber
  nicht unabhängig (gleiche Formeln des Repositorys, ähnliche Eichquellen).
- Dezile (Personen, heutiges Äquivalenzeinkommen): D1 0 %, D2 57 %, D3 48 %, D4 68 %, D5 79 %, D6–D10 86–94 %.
- Partnerkorrelation 0 / 0,3 / 0,5 und Haushaltsanteile ±15 %: Gesamtanteil 59,6–60,0 %, praktisch ohne Wirkung.
- Grundauskommen erwerbsfähige Haushalte: 32,3 Mrd. € (ohne Erwerb 24,2, mit Erwerb 8,1); liegt im oberen Bereich der Schätzung aus
  `boden_kosten` (9,7–35,8 Mrd. €). Rentner siehe oben.

**Bewertung:** Die Aussage „9 von 10 Beschäftigten haben mehr“ hält auch mit Teilzeit, Paaren mit zwei Einkommen und Bedarfsleistungen.
Für die Gesamtbevölkerung gilt sie nicht: Rentnerhaushalte und Bürgergeldhaushalte ohne Erwerb verlieren im Mittel 45 bis 130 € im Monat.
Die Seite spricht von Beschäftigten; eine Aussage über „die Haushalte“ wäre nicht gedeckt. Die Spanne der Ziehungen (unter 0,5 Punkten)
misst nur das Rauschen der Ziehung, nicht die Unsicherheit der Annahmen.

**Datenquellen:** Destatis PM 134 (08.04.2025), Verdiensterhebung April 2025, Strukturdaten Beschäftigte 31.12.2025, Haushalte und Familien
(Mikrozensus); BA Familienkasse Jahreszahlen 2025 (PDF, maschinell gelesen, an der Quelle zu prüfen) und Pressemitteilung 21.01.2026; BA
Geringfügige Beschäftigung 31.12.2025; BA Strukturen der Grundsicherung 2025 über sozialpolitik-aktuell.de (Sekundärquelle); DRV
Jahresbericht 2025; Eurostat nama_10_gdp (D11 2024/2025); BMF-Monatsbericht Dezember 2025 (Werte aus `modell/audit/a1_kalibrierung.py`).

**Wodurch aufgefallen:** Vorschlag des Prüfers (synthetische Population mit kleiner Fehlervarianz), Beschluss der Initiative.

**Offen (Stufe 2):** Haushaltseinkommen der Rentner (Alterssicherungsbericht/ASID oder EU-SILC-Aggregate) statt Rentenverteilung; Teilzeit-
Dezile; Selbständige und Beamte; Nicht-Inanspruchnahme; Rentner mit Minijob; amtliche Haushaltszahlen nach Erwerbsstatus (Mikrozensus).

### v4.23 — Mikrosimulation Stufe 2: Rentnerhaushalte mit Haushaltseinkommen (modell/mikro_rentner_de.py)

**Art der Änderung: MINOR (Prüfrechnung verbessert), keine geltende Zahl bewegt; Aussage zu Rentnern im Konzept präzisiert.** 21. Oktober 2026.

**Anlass:** v4.22 bestand die Prüfung an der Grundsicherung im Alter nicht (10,5 Mio. Fälle statt 0,76 Mio.), weil Renten je Rente gezogen
wurden. Auftrag der Initiative vom 21.10.2026: Rentner mit Haushaltseinkommen rechnen.

**Methode:**
- Äquivalenzgewichtetes Nettoeinkommen der Personen ab 65 aus EU-SILC 2025 (Einkommen 2024, Eurostat, amtlich):
  - Median 24.940 €, Mittel 28.780 € (ilc_di03);
  - Anteile unter 40 / 50 / 60 / 70 % des Gesamtmedians 28.891 €: 4,4 / 10,9 / 19,5 / 31,1 % (ilc_li02).
  - Zwischen den Stützstellen linear, über dem Median lognormal (Streuung 0,51, so dass das Mittel getroffen wird).
  - Allein Lebende und Paare verschoben auf die Armutsgefährdungsquoten 30,0 / 14,3 % (ilc_li03).
- Einkommensarten nach dem Alterssicherungsbericht 2024 (ASID 2023, Sekundärquelle sozialpolitik-aktuell):
  GRV 53 %, andere Systeme 17 %, Betriebsrente 7 %, privat 9 %, Erwerb 13 %.
  - Annahme: gleiche Anteile über alle Einkommen; Variante „nur GRV“ als Schranke.
  - Das Brutto wird aus dem Netto nach Recht 2026 zurückgerechnet (Krankenversicherung je Art als Annahme).
- neu: Renten aus GRV und anderen Systemen um 7,5 % gekürzt (Annahme: Beamtenversorgung gleich), keine Kassenbeiträge, alles nach 33R
  steuerpflichtig, Mehrwertsteuer und Zuschlag, keine zusätzliche Dividende, Grundauskommen je Haushalt (1 / 1,5) mit voller Anrechnung.
- heute: Variante „voll“ (Grundsicherung für alle Berechtigten) und „beobachtet“ (Einkommen wie in EU-SILC).

**Prüfwerte ohne Eichung:**

| Größe | Modell | Vergleich | Befund |
|---|---|---|---|
| Netto je Rentnerhaushalt 2023 | 2.888 € | ASID 2023: 2.769 € | +4 % (Abgrenzung abweichend) |
| GRV brutto je Person ab 65 | 1.311 € | DRV: Zahlbetrag 1.154 € / (1 − 12,35 %) ≈ 1.317 € (2024) | passt; der DRV-Wert ist eine Rente, nicht eine Person (Annahme) |
| Paare, Äquivalenzeinkommen Mittel / Median | 32.135 / 28.194 € | ilc_di04: 31.053 / 26.606 € | +3 / +6 % |
| Personen unter dem Grundsicherungsbedarf | 1,13 Mio. | 0,76 Mio. Empfänger (Sekundärquelle) | plausibel bei Nicht-Inanspruchnahme; **bestanden** in der Größenordnung |

**Ergebnis (2028, Kaufkraft 2026, Weitergabe 80 %):**

| Variante | Rentnerhaushalte mit mehr | Mittel je Haushalt im Monat | allein / Paar |
|---|---|---|---|
| ASID, Grundsicherung voll (Basis) | 5,4 % (Ziehungen 5,4–6,1) | −145 € (Median −88 €) | −114 / −179 € |
| ASID, Einkommen beobachtet | 12,6 % | −124 € | −89 / −162 € |
| nur GRV | 2,7 % | −147 € | −115 / −181 € |

- Alle Haushalte: 61,7 % mit mehr (v4.22: 59,9 %), Personen 72,3 %; erwerbsfähige Haushalte unverändert 89,2 %.
- Grundauskommen der Rentner 2,3 Mrd. € im Jahr (v4.22: 52,7 Mrd. €, nicht belastbar); Grundauskommen insgesamt 34,5 Mrd. €.
- Grundsicherung heute im Modell 3,1 Mrd. €: nur die Lücke der Nichtbezieher, weil das EU-SILC-Einkommen der Bezieher die Leistung schon enthält;
  mit den amtlichen Ausgaben nicht vergleichbar.

**Bewertung:**
- Die Beispielrenten des Konzepts (900–2.200 €, −33 bis −54 € je Person) sind richtig gerechnet, liegen aber unter dem Durchschnitt.
- Ein durchschnittlicher Rentnerhaushalt verliert mehr: 114 € (allein) bis 179 € (Paar) im Monat. Hauptursache ist die volle Besteuerung
  nach 33R gegenüber dem Besteuerungsanteil und den Freibeträgen heute; die Kürzung um 7,5 % ersetzt die entfallenden Kassenbeiträge annähernd.
- Das Konzept nennt seit Fassung 4.23 beide Zahlen. Die Frage eines weiteren Ausgleichs für Rentner bleibt der Initiative vorgelegt
  (Vorschlag Rentnerausgleich, Logbuch v4.10/v4.11).
- Keine Korrektur: Keine veröffentlichte Zahl war falsch. Die Aussage galt nur für den genannten Bereich.

**Datenquellen:** Eurostat ilc_di03, ilc_di04, ilc_li02, ilc_li03 (EU-SILC 2025, Abruf 21.10.2026); BMAS Alterssicherungsbericht 2024 über
sozialpolitik-aktuell.de (abbVIII69, Sekundärquelle); DRV Jahresbericht 2025; Rentenanpassung 2024 (4,57 %, Annahme ohne Abruf).

**Wodurch aufgefallen:** nicht bestandene Prüfung in v4.22.

**Offen:** Zusammensetzung der Alterseinkommen nach Einkommenshöhe (ASID-Tabellen); Rentner unter 65; Hinterbliebene in Erwerbshaushalten;
Ausgleich für durchschnittliche Rentnerhaushalte (Entscheidung).

### v4.24 — Vorschlag Rentner: Grundbedarf garantiert, Zusagen darüber gekürzt (modell/rentner_kombi.py)

**Art der Änderung: MINOR (Vorschlag mit Prüfrechnung), keine geltende Zahl bewegt.** 22. Oktober 2026.

**Anlass:** Vorgabe der Initiative (22.10.2026): Die finanzielle Last aller neuen Ansätze kommt aus den Rentenzusagen; Einbußen sollen die
Zusage treffen, nicht die eigene Vorsorge. Der Boden auf dem Niveau der heutigen Grundsicherung gilt als gangbar. Gesucht: eine einfache,
erklärbare Kombination.

**Regel (Vorschlag E):**
1. Kein Rentnerhaushalt fällt unter die heutige Grundsicherung: 1.083 € allein, 1.632 € Paar (statt 1.029 / 1.543 €).
2. Zusagen ohne eigene Deckung (gesetzliche Rente, Beamtenversorgung) werden auf den Teil über dem Grundbedarf (1.029 € je Person) um 15 % gekürzt.
3. Eigene Vorsorge (Betriebs- und Privatrenten) und Erwerb werden nicht gekürzt; alle Einkommen werden wie bei allen nach 33R besteuert.

Beispiel: Zusage 1.500 € → Kürzung 71 € (Beschluss: 113 €); 2.500 € → 221 € (Beschluss: 188 €). Gleichstand bei rund 2.060 €.

**Rechnung (Rentnerhaushalte aus `mikro_rentner_de`, 2028, Kaufkraft 2026, Ziehung 1):**

| Variante | mit mehr | Mittel | Fünftel 1 … 5 (€ im Monat) | gegen Beschluss |
|---|---|---|---|---|
| A Beschluss: 7,5 % auf alles, Boden 1.029 € | 5,8 % | −143 € | −37 / −44 / −87 / −159 / −390 | 0 |
| B wie A, Boden 1.083 € | 5,8 % | −138 € | −16 / −44 / −87 / −159 / −390 | −0,6 Mrd. € (−0,01 % BIP) |
| C Boden 1.083 €, 7,5 % über Grundbedarf | 43,0 % | −64 € | +24 / +21 / 0 / −68 / −299 | −16,0 Mrd. € (−0,32 % BIP) |
| D Boden 1.083 €, 10 % über Grundbedarf | 38,3 % | −83 € | +23 / +14 / −11 / −89 / −359 | −11,4 Mrd. € (−0,23 % BIP) |
| **E Boden 1.083 €, 15 % über Grundbedarf** | **30,9 %** | **−123 €** | **+21 / 0 / −32 / −133 / −477** | **−2,3 Mrd. € (−0,05 % BIP)** |

- In Prozent des Nettos (E): +1,7 / 0,0 / −1,2 / −3,5 / −7,0 % (Beschluss: −2,8 / −2,3 / −3,2 / −4,3 / −5,9 %).
- E kostet gegenüber dem Beschluss rund 0,05 % BIP (Größenordnung +0,15 Punkte Zuschlag, nicht gesondert gerechnet).

**Bewertung:** E folgt der Logik der Initiative, ist in drei Sätzen erklärbar, schützt das untere Fünftel und lässt die Last dort, wo hohe
Zusagen bestehen. Rechtlich bleibt die Kürzung ein Eingriff in eigentumsgeschützte Anwartschaften (Art. 14 GG, BVerfGE 53, 257); eine Kürzung
nur oberhalb des Existenzminimums dürfte leichter als verhältnismäßig zu begründen sein als eine gleichmäßige (Einschätzung, juristisch zu prüfen).
Die gesetzliche Rente beruht auf gezahlten Beiträgen; „ungedeckt“ heißt hier: nicht durch angespartes Vermögen gedeckt (Umlage).

**Annahmen:** Zusammensetzung der Alterseinkommen gleich über alle Einkommen (ASID); Beamtenversorgung als Zusage; Werte für 2028, der
Bestand sinkt mit der Zeit.

**Datenquelle:** wie v4.23. **Wodurch aufgefallen:** Vorgabe der Initiative. **Offen:** Entscheidung A/E; Einbau in Fonds und Seite nach Beschluss.

### v4.25 — Textentwurf der deutschen Seite zum Vorschlag Rentner E (seite/entwurf/rentner-e/)

**Art der Änderung: PATCH (Textentwurf), keine Zahl bewegt.** 22. Oktober 2026.

**Anlass:** Auftrag der Initiative (22.10.2026): deutsche Variante der Seite zum Vorschlag E, eng an der Vorlage, nur inhaltliche Abweichungen.

**Neu:** `seite/werkzeuge/rentner_e_entwurf.py` baut aus `seite/stand-c/de.html` den Entwurf `seite/entwurf/rentner-e/de.html` (Änderungen gelb
markiert, Hinweisleiste „Entwurf, nicht veröffentlichen“) und die Gegenüberstellung `AENDERUNGEN.md`. Fünf Stellen:
1. Hero-Fußnote zu „9 von 10“: Satz zu den Rentnerhaushalten (+21 / −32 / −477 € je Fünftel).
2. Chancen: neue Kachel „Im Alter – Der Grundbedarf ist sicher“.
3. Vergleichstabelle: Zeilen „Mindesteinkommen im Alter“ und „Rentnerhaushalte: Veränderung im Monat“.
4. Fußnote der Tabelle: Datengrundlage der Rentnerzahlen (EU-SILC 2025, ASID 2023; Grundsicherung als Annahme).
5. Kachel „Altlasten“: Regel für Bestandsrenten (Grundbedarf garantiert, 15 % auf Zusagen über 1.029 €, Beispiele 71 / 221 €).

Zahlen aus `rentner_kombi.json` (Variante E); alle übrigen Zahlen der Seite nach Beschluss. Nach einem Beschluss für E: Fonds, Zuschlag und
Beispiele neu rechnen, Übersetzungen nachziehen.

**Datenquelle:** wie v4.24. **Wodurch aufgefallen:** Auftrag der Initiative. **Offen:** Beschluss A/E; Formulierung „nicht angespart“ abstimmen.

### v4.26 — Beschluss Rentnerregel E eingerechnet; Korrektur 70 (doppelte Rundung im Übertrag auf den Fonds der 30)

**Art der Änderung: MINOR (Beschluss), geltende Zahlen bewegt.** 22. Oktober 2026.

**Anlass:** Beschluss der Initiative vom 22.10.2026: Vorschlag E (v4.24) gilt. Texte der Webseite folgen gesondert von der Initiative.

**Regel (geltend):** Der Grundbedarf ist garantiert: Grundauskommen der Rentnerhaushalte = heutige Grundsicherung (1.083 € allein,
1.632 € Paar). Zusagen ohne angespartes Vermögen (gesetzliche Rente, Beamtenversorgung) werden auf den Teil über dem Grundbedarf (1.029 € je
Person) um 15 % gekürzt. Eigene Vorsorge bleibt ungekürzt. Kranken- und Pflegebeiträge entfallen. Anteilige Verrechnung (T1) und gekoppelter
Rentenbeginn (L1) bleiben.

**Umsetzung:**
- `haushalte33.toml`: `rente_regel` (15 % über 1.029 €), Grundauskommen neu 1.083 €; `haushalte33.kuerze()` (flacher Satz nur noch als Vergleich).
- `rentnerausgleich.py`, `mikro_rentner_de.py`: Regel E; Boden der Rentnerhaushalte 1.083 / 1.632 €.
- Fonds (Makro): `altlasten.toml` `kuerzung` = effektiver Satz 6,95 % aller Zusagen (Kürzung 27,4 von 393,6 Mrd. €, DE-Verteilung, für alle
  Staaten übernommen: Annahme); `sozialschutz.toml` B1 0,143 → 0,1514 % BIP (× 1,0586 = Boden E / A). `rentner_kombi.py` prüft beide Übertragswerte.

**Korrektur 70:** `fonds_klub.py` übertrug den Beschluss der zehn auf den Fonds der 30 mit dem bereits auf eine Stelle gerundeten Zuschlag
(15,7 % × 0,9816). Ungerundet ergibt sich 15,5 statt 15,4 %; `fondszins.json` rechnete ungerundet und wich deshalb ab (15,5 % / +606 € gegen
15,4 % / +608 €). Seit v4.26 schreibt `altlasten.py` die ungerundeten Werte (`beschluss.ungerundet`), `fonds_klub.py` nutzt sie.
Vor v4.26 lag der ungerundete Wert unter 15,45 % (keine sichtbare Abweichung).

**Bewegte Zahlen (2028, Kaufkraft 2026):**

| Größe | vorher | jetzt | Ursache |
|---|---|---|---|
| Fondsbeitrag (30 Staaten) | 5,14 % BIP | 5,17 % BIP | Regel E (+0,03) |
| Zuschlag auf alle Steuern | 15,4 % | 15,5 % | Regel E und Korrektur 70 |
| Schuldenspitze des Fonds | 147,3 % (2055) | 148,1 % (2055) | Regel E |
| Beschluss der zehn | 5,23 / 15,7 / 149,4 | 5,26 / 15,7 / 150,2 | Regel E |
| Z 2028 (Klubschnitt) | 9,38 % BIP | 9,45 % BIP | Regel E |
| Gesamtlast A / B | 38,67 / 42,77 % | 38,70 / 42,80 % | Fondsbeitrag |
| 42.000 €: allein / alleinerziehend / Paar mit 2 Kindern | +608 / +607 / +673 € | +606 / +606 / +671 € | Zuschlag |
| Beispielrenten 900 / 1.200 / 1.600 / 2.200 € (mit Zuschlag) | −54 / −35 / −32 / −50 € | 0 / +19 / −3 / −59 € | Regel E |
| Rentnerhaushalte, Fünftel (rentner_kombi) | −37 / −45 / −87 / −160 / −392 € | +21 / −1 / −33 / −134 / −479 € | Regel E |
| Rentnerhaushalte mit mehr (mikro_de) | 5,4 % (−145 €) | 29,6 % (−129 €; allein −106, Paar −153) | Regel E |
| alle Haushalte / Personen mit mehr (mikro_de) | 61,7 / 72,3 % | 69,6 / 78,3 % | Regel E |
| Länderbeispiele FR / IT / ES / PL (Durchschnittslohn, allein) | +482 / +495 / +381 € / +1.421 zł | +480 / +494 / +380 € / +1.418 zł | Zuschlag |

Unverändert: Anteile mit mehr in den Beispielhaushalten, Gini (DE 26,4), Vollzeit 99,3 %.

**Offen:**
- Texte der Webseite (Initiative): `v48_texte.py` nennt noch „gekürzt um 7,5 %“ in allen sechs Sprachen; der Entwurf `seite/entwurf/rentner-e/`
  ist auf +608 € verankert und nach den Korrekturen der Initiative neu zu bauen.
- Effektiver Satz je Staat (bisher DE-Verteilung für alle), Eigentumsschutz (Art. 14 GG) juristisch prüfen.

**Datenquelle:** `rentner_kombi.json` (EU-SILC 2025, ASID 2023). **Wodurch aufgefallen:** Korrektur 70 beim Abgleich `fondszins.json` gegen
`fonds_geltend.json` nach dem Einrechnen.

### v4.27 — Offene Punkte bereinigt und nach Wirkung auf die Einkommen geordnet (Abschnitt 7)

**Art der Änderung: PATCH (Logbuch), keine Zahl bewegt.** 23. Oktober 2026.

**Anlass:** Auftrag der Initiative (23.10.2026): Liste bereinigen, danach Vorschläge nach Priorität; Priorität hat, was die Rechnung der
unterschiedlichen Einkommen am stärksten bewegen kann.

**Änderung:** Abschnitt 7 neu gegliedert: 7.1 Rechnung (R1–R11, geordnet), 7.2 Entscheidungen (E1–E8), 7.3 Prüfungen, Texte, Verwaltung
(P1–P8), 7.4 Erledigt mit Version, 7.5 Überholt, 7.6 frühere Prüfpunkte B1–B19. Doppelter Eintrag („Zusammensetzung der Alterseinkommen“) entfernt.
Nahtstellen: N21 und N22 geschlossen (Stand-C-Kette, Gesamtlast v4.14), N29 auf die Rechtsprüfung beschränkt.

**Begründung der Reihenfolge (Größenordnung, eigene Abschätzung):**
- R1 zuerst, weil eine ganze Beschäftigtengruppe fehlt, deren Vorzeichen offen ist: Beamte zahlen heute keine Renten- und Arbeitslosenbeiträge;
  sie gewinnen neu nicht aus wegfallenden Arbeitgeberbeiträgen, tragen aber den vollen Tarif und die höhere Mehrwertsteuer.
- R2: ein Punkt effektiver Mehrwertsteuersatz bewegt bei 42.000 € rund 20 € im Monat (Konsum rund 30.500 € im Jahr, Konsumquote 0,86);
  die Konsumquoten sind Annahmen.
- R3: Kapitaleinkommen fehlen in der Mikrosimulation; sie bestimmen die oberen Dezile.
- R4: die Dividende (354 € je Erwachsenem) ist für untere Einkommen und Familien der größte Posten; ungünstiges Ausweichen allein −55 €.
- R6: ein Punkt Zuschlag bewegt bei 42.000 € rund 13 € im Monat (fondszins.json: 15,5 → 17,1 % = −21 €).

**Datenquelle:** Logbuch, Register, `fondszins.json`, `regel_boden.json`. **Wodurch aufgefallen:** Auftrag der Initiative.

### v4.28 — R1: Beamte und Selbständige in der Mikrosimulation; Vorschlag Versicherungszulage (modell/mikro_bs_de.py)

**Art der Änderung: MINOR (Prüfrechnung erweitert), keine geltende Zahl des Konzepts bewegt; Mikrosimulation bewegt.** 23. Oktober 2026.

**Anlass:** Punkt R1 (Abschnitt 7.1). Beschluss der Initiative vom 23.10.2026: Ersparnisse des Dienstherrn werden an Beamte nicht nach der
80-%-Regel weitergegeben, weil Beamte heute keine Abzüge haben; eine Zulage soll die bisherige Absicherung wiederherstellen (Vorschlag erbeten).
Lesart: keine Weitergabe; die 20-%-Weitergabe der Beihilfe ist als Variante mitgerechnet.

**Vorschlag Versicherungszulage (gerechnet als Basis):** Der Dienstherr zahlt (1) die Pflichtvorsorge von 10 % der Bezüge als steuerpflichtige
Zulage, Ersatz für die Versorgung künftiger Dienstjahre, und (2) 50 € im Monat für eine Zusatzversicherung über der Grundversorgung (Annahme zur
Höhe). Kosten rund 12,7 Mrd. € im Jahr (Mikrosimulation, 2028, Kaufkraft 2026); dem stehen die Beihilfe der aktiven Beamten (rund 9,3 Mrd. €
2024, abgeleitet, Annahme 40 %) und die entfallenden Versorgungsanwartschaften künftiger Dienstjahre gegenüber (nicht beziffert).

**Methode:**
- Beamte, Richter, Soldaten 1,96 Mio. (30.06.2024, Destatis über Sekundärquelle); Bezüge lognormal, Mittel 58.000 € 2025 (Annahme);
  private Krankenversicherung zur Beihilfe 3.000 € je Person, 1.800 € für Partner ohne Einkommen, 600 € je Kind (Annahmen), zu 80 % abziehbar.
- Selbständige 3,9 Mio. (Größenordnung Mikrozensus, Annahme); Nettoeinkommen aus dem WSI-Erwerbspersonenpanel 2024 (Online-Panel,
  Sekundärquelle; lognormal über drei Klassengrenzen), Gewinn zurückgerechnet; Kranken- und Pflegeversicherung 19,5 %, Mindestbemessung 15.000 €.
- neu: Selbständige ohne Beiträge, 33R, Pflichtvorsorge 10 % des Gewinns (Annahme: gilt für alle Erwerbseinkommen).
- Eichung jetzt gemeinsam für alle erwerbsfähigen Haushalte: 28,95 Mio. (41,1 Mio. minus 12,15 Mio. Rentnerhaushalte; Typen 10,7 / 1,62 /
  9,83 / 6,8 Mio.), dazu Beamte und Selbständige als eigene Eckwerte. Restfehler < 10⁻¹¹.

**Ergebnis (2028, Kaufkraft 2026, Weitergabe 80 %):**

| Gruppe | mit mehr | Mittel im Monat |
|---|---|---|
| Hauptperson Beamte, Zulage Vorsorge + Gesundheit (Basis) | 83,1 % | +406 € |
| … nur Vorsorge 10 % | 77,9 % | +376 € |
| … ohne Zulage | 54,1 % | +82 € |
| … 20 % der Beihilfe weitergegeben, ohne Zulage | 57,1 % | +130 € |
| Hauptperson selbständig | 77,7 % | +332 € |
| Hauptperson Vollzeit / Teilzeit (unverändert) | 99,3 / 99,9 % | |
| erwerbsfähige Haushalte / alle Haushalte / Personen | 86,6 / 69,8 / 77,4 % | |

- Beispiel Beamter allein, 58.000 €: ohne Zulage −310 €, mit Zulage +10 € im Monat; Familie mit zwei Kindern, Partner ohne Einkommen: −176 / +144 €.
  Ohne Zulage verlieren vor allem allein lebende Beamte mit mittleren und hohen Bezügen (Pflichtvorsorge, voller Tarif, keine Weitergabe).
- Die Aussage „9 von 10 Beschäftigten“ gilt für Arbeitnehmer; Beamte erreichen sie nur mit Zulage annähernd (83 %).

**Validierung 2025 (ohne Eichung):** Bruttolohnsumme −2,8 % (v4.22: −3,2 %, Beamte bisher als Annahme addiert); Lohnsteuer −8,6 % (v4.22:
−4,8 %): Beamte jetzt mit abziehbarer Krankenversicherung, Lohnsteuer in Selbständigenhaushalten nicht gezählt; Pensionen und Betriebsrenten
fehlen weiter. Kindergeld 54,6 gegen 55,3 Mrd. €.

**Grenzen:** Bezüge, Krankenversicherungsbeiträge und Haushaltsform der Beamten und Selbständigen sind Annahmen; Selbständigeneinkommen aus
einem Online-Panel; Kosten der Zulage nicht in der Gesamtrechnung (offen: Gegenrechnung mit Beihilfe und Versorgung).

**Datenquelle:** wie oben; Beihilfe 23,2 Mrd. € 2024 (AOK G+G 02/2026, Sekundärquelle). **Wodurch aufgefallen:** Punkt R1, Beschluss der Initiative.

### v4.29 — R2: Mehrwertsteuer nach Einkommen (EVS 2023); Konsumquoten geprüft (modell/mwst_verteilung.py)

**Art der Änderung: MINOR (Methode der Haushaltsrechnung), Haushaltszahlen DE bewegt.** 23. Oktober 2026.

**Anlass:** Punkt R2 (Abschnitt 7.1).

**Befund:** Die Haushaltsrechnungen setzten den effektiven Satz (18,84 % neu, 15,97 % heute) auf den ganzen Konsum und für alle Einkommen gleich.
Beide Sätze sind aber auf den steuerpflichtigen Konsum bezogen (`systemvarianten.label_effektiv`); Miete, Gesundheit, Bildung und Versicherungen
sind steuerfrei (EVS 2023: 31 bis 38 % des Konsums je nach Einkommen). Nach der Güterstruktur der EVS 2023 beträgt die sichtbare Mehrbelastung im
Mittel 1,54 % des Konsums (bisher 2,48 %), die sichtbar gezahlte Steuer 10,76 % (bisher 15,85 %). Keine Korrektur im engeren Sinn: Auf der
Ebene des Aufkommens ist der Durchschnitt richtig, weil Vorsteuer in steuerfreien Bereichen (Wohnungsbau, Instandhaltung, Gesundheitswesen) über
die Preise ebenfalls bei den Haushalten ankommt; falsch war die gleiche Verteilung über alle Einkommen.

**Methode:** Konsum je Gütergruppe nach acht Einkommensklassen (EVS 2023, Destatis, amtlich), aufgeteilt auf die Gruppen der Nachfrageprüfung
(Aufteilung als Annahme wie in `nachfrage.toml`); Sätze heute aus `nachfrage.toml`, neu nach der steuernden Zuordnung auf 33R (Lebensmittel 5 %,
Gastronomie 11 %, Kommunikation 17 %, Kleidung/Energie/Freizeit/Sonstiges 25 %, Fahrzeuge 31 %, Kraftstoffe, Alkohol und Tabak 33 %).
Geltend („mit_vorsteuer“): sichtbare Belastung je Klasse plus Rest bis zum bisherigen Durchschnitt, gleichmäßig je Euro Konsum (Annahme).
Faktor auf Mehrbelastung / gezahlte Steuer: 0,87 / 0,92 unter 1.000 € Haushaltsnetto bis 1,07 / 1,05 über 5.000 €. Anwendung in allen
Haushaltsrechnungen für Deutschland; andere Staaten unverändert (R5).

**Konsumquoten:** EVS 2023 (Konsum / Klassenmitte, offene Klassen Annahme) 1,40 / 1,11 / 1,04 / 0,98 / 0,91 / 0,84 / 0,76 / 0,64 gegen
`kq` des Modells rund 0,95 / 0,95 / 0,93 / 0,92 / 0,89 / 0,85 / 0,80 / 0,64: in der Mitte und oben gestützt; unten liegt der Konsum über dem
Einkommen (Entsparen, Transfers), dort wirkt aber das Grundauskommen. `kq` bleibt.

**Bewegte Zahlen (DE, 2028, Kaufkraft 2026, im Monat):**

| Größe | vorher | jetzt |
|---|---|---|
| allein 20.000 / 42.000 / 75.000 € | +363 / +606 / +771 € | +365 / +604 / +762 € |
| alleinerziehend 42.000 € / Paar mit 2 Kindern 42.000 € | +606 / +671 € | +603 / +667 € |
| Anteil mit mehr, alleinstehend (regel_boden) | 100 % | 98 % |
| Beispielrenten 900 / 1.200 / 1.600 / 2.200 € | 0 / +19 / −3 / −59 € | 0 / +23 / +1 / −56 € |
| Mikrosimulation: Dezil 1 / 5 / 10 (Mittel) | +14 / +562 / +431 € | +16 / +556 / +410 € |
| Beamte (Zulage) / Selbständige mit mehr | 83,1 / 77,7 % | 82,1 / 77,3 % |
| Gini DE 2028 | 26,4 | 26,3 |

**Band:** Wird nur die sichtbare Steuer den Haushalten zugerechnet (untere Schranke), steigt das Mehr bei 42.000 € auf +656 €, bei 120.000 € von
+822 auf +909 €. Wie viel der Vorsteuer steuerfreier Bereiche bei den Haushalten ankommt, ist damit eine Unsicherheit von rund 50 € im Monat.

**Datenquelle:** Destatis, EVS 2023, Konsumausgaben nach Haushaltsnettoeinkommen und nach Dezilen (Stand 09.12.2025). **Wodurch aufgefallen:** Punkt R2.

### v4.30 — R3: Kapital- und Mieteinkünfte in der Mikrosimulation

**Art der Änderung: MINOR (Prüfrechnung erweitert), keine geltende Zahl des Konzepts bewegt.** 23. Oktober 2026.

**Anlass:** Punkt R3 (Abschnitt 7.1): Die oberen Dezile hatten keine Kapital- und Mieteinkünfte.

**Methode:** EU-SILC 2025 (Einkommen 2024; Destatis, „Einkommen nach Einkommensarten“, amtlich): Kapitaleinkünfte bei 10,70 Mio. Haushalten,
Mittel 195 €, Median 58 € im Monat; Vermietung bei 3,74 Mio. Haushalten, Mittel 895 €, Median 518 €. Lognormal aus Median und Mittel; das
dritte Quartil wird getroffen (166 € gegen 166 €; 1.049 € gegen 1.002 €). 72 % der Bezieherhaushalte im Erwerbsalter (Annahme), Besitz und
Höhe steigen mit dem Rang des Erwerbseinkommens (Annahmen). heute: Abgeltungsteuer 26,375 % über 1.000 € je Erwachsenem, Vermietung nach Tarif;
neu: beides nach 33R, bei Paaren je zur Hälfte (Annahme).

**Ergebnis (2028, Kaufkraft 2026, Weitergabe 80 %):** Summe im Erwerbsalter 20,7 Mrd. € Kapital und 34,1 Mrd. € Miete (2024). Wirkung klein:
alle Haushalte 69,9 → 70,2 % mit mehr; Dezil 10 im Mittel +410 → +414 € (höherer Satz auf Kapital, niedrigerer auf hohe Mieteinkünfte), Dezil 8
+709 → +666 €; Vollzeit unverändert 99,3 %; Beamte (Zulage) 81,4 % (+381 €), Selbständige 77,0 %.

**Untererfassung:** Umfragen erfassen rund 25 Mrd. € Kapitaleinkünfte, die Abgeltungsteuer 2025 (24,8 Mrd. €) entspricht rund 94 Mrd. € Erträgen
(einschließlich Nicht-Haushalte). Bei doppelter / vierfacher Höhe: oberstes Dezil 65,0 / 63,6 % mit mehr, im Mittel +391 / +323 € im Monat.
Die Mindeststeuer auf Vermögen über 2 Mio. € ist in der Mikrosimulation nicht abgebildet (zu wenige Fälle in Umfragen; Gesamtrechnung enthält sie).

**Validierung:** Lohnsteuer −5,4 % (Mieteinkünfte gehen in die Tarifsteuer ein), Bruttolohnsumme −2,8 %.

**Datenquelle:** Destatis, EU-SILC 2025, Einkommen nach Einkommensarten (Endergebnisse). **Wodurch aufgefallen:** Punkt R3.

### v4.31 — Beschluss Beamte: 20 % der Beihilfe-Ersparnis weitergegeben; B15: BIP 2024 neu abgerufen (Empfindlichkeit)

**Art der Änderung: MINOR (Beschluss, Empfindlichkeit), keine geltende Zahl des Konzepts bewegt; Mikrosimulation bewegt.** 23. Oktober 2026.

**Beschluss der Initiative (23.10.2026):** Der Dienstherr gibt 20 % der Beihilfe-Ersparnis an die Beamten weiter (rund 950 € im Jahr je aktivem
Beamten, abgeleitet aus 23,2 Mrd. € Beihilfe 2024, Anteil der Aktiven 40 % als Annahme). Keine Versicherungszulage; der Vorschlag aus v4.28 bleibt
als Variante. Begründung der Initiative: Beamte sind heute gut gestellt; mehr als die Hälfte erhält damit einen Fortschritt.

| Beamte als Hauptperson (2028, Kaufkraft 2026) | mit mehr | Mittel im Monat |
|---|---|---|
| **20 % weitergegeben (geltend)** | **56,0 %** | **+106 €** |
| ohne Weitergabe | 52,8 % | +59 € |
| Versicherungszulage (Vorschlag v4.28) | 81,4 % | +381 € |

Folgen in der Mikrosimulation: alle Haushalte 70,2 → 69,0 %, Personen 77,5 → 76,5 %; Haushalte mit Beschäftigten als Hauptverdiener
(Vollzeit, Teilzeit, Minijob, Beamte) 93,7 % mit mehr. Die Aussage „9 von 10 Beschäftigten“ hält.

**B15, Neuabruf BIP 2024 (Eurostat nama_10_gdp, B1GQ, Stand 09.10.2026, amtlich):** zehn Staaten zusammen 12.225,4 statt 12.157,3 Mrd. €
(+0,56 %); DE 4.386.940 statt 4.328.970 Mio. € (+1,34 %), ES +0,27 %, AT +1,19 %, SI +0,09 %, übrige gleich. Abgelegt als Spalte in
`laender_2024.csv`, Schalter `bip_2024_quelle` in `gesamtrechnung.toml`. Probelauf der ganzen Kette mit den neuen Werten: Dividende DE 2028
unverändert 373 € (vor dem Kinderanteil), Zuschlag 15,5 → 15,6 %, Fondsbeitrag 5,17 → 5,18 % BIP, 42.000 € allein +604 → +603 €, Paar mit zwei
Kindern +667 → +665 €; Dividende FR 200,0 → 199,2 €, ES 226,0 → 226,6 €. Die Rechnung von Stand B und sein Gesamtkonzept vom 12.10.2026
würden sich dagegen ändern (Klubdividende 2028); damit Stand B reproduzierbar bleibt, gilt weiter `basis`. Entscheidung: Übernahme mit der
nächsten Gesamtumstellung (Annahme der Initiative vorbehalten).

**Datenquelle:** Eurostat nama_10_gdp (Abruf 23.10.2026). **Wodurch aufgefallen:** Punkt R4 / B15; Beschluss der Initiative.

### v4.32 — R4: Basis der Positionen „Große Vermögen“ und „Erbschaften“ gegen Verteilungsdaten (modell/vermoegensbasis33.py)

**Art der Änderung: MINOR (Prüfrechnung), keine Zahl bewegt.** 23. Oktober 2026.

**Anlass:** Punkt R4 (Abschnitt 7.1): Die beiden Positionen der Deckung, die am stärksten an Annahmen hängen, waren nicht gegen Verteilungsdaten
geprüft (statisch 1,94 % BIP für die Mindeststeuer auf Vermögen über 2 Mio. €, 1,16 % BIP für Erbschaften).

**Große Vermögen:** Pareto-Verteilung über dem 90. Perzentil, Satz 1,5 % über 2 Mio. € je Haushalt (Annahme), fortgeschrieben 2021 → 2028 mit 3 %.

| Verteilung | Haushalte über 2 Mio. € | Vermögen darüber | statisch 2028 | % BIP DE |
|---|---|---|---|---|
| Bundesbank-Befragung 2021 (P90 725.900 €, obere 10 % halten 56 %) | 0,73 Mio. | 2,1 Bio. € | 39 Mrd. € | 0,79 |
| DIW 2020 mit Millionärsstichprobe (oberes 1 % 35 %, obere 10 % 67 %), VGR-Vermögen | 1,08 Mio. | 5,5 Bio. € | 101 Mrd. € | 2,06 |
| Deckung 33R (statisch, Klub-% BIP) | | | | 1,94 |

Die Deckung entspricht der Verteilung mit korrigierter Spitze. Die Befragung allein erfasst die Spitze nicht; mit ihr läge die Position bei rund 40 %.
Bei 50 % Ausweichen kostet das die Dividende 2028 bis zu rund 30 € je Erwachsenem und Monat (Kaufkraft 2026). Beide Quellen sind je eine Studie;
die DIW-Werte beziehen sich auf frühere Jahre (Wochenbericht 29/2020). Anrechnung auf die Einkommensteuer nicht abgezogen.

**Erbschaften:** Die Position setzt eine Basis über 100.000 € je Erwerb von rund 173 Mrd. € (2028) voraus. Steuerpflichtiger Erwerb 2025 nach
heutigem Recht 150,5 Mrd. € (Destatis, Rekordjahr, +32,9 %), fortgeschrieben rund 164 Mrd. €; ohne die heutigen Freibeträge bis 500.000 € und
ohne Verschonung ist die Basis größer. Die Position ist damit gedeckt, eher vorsichtig; sie schwankt stark und hängt an wenigen sehr großen
Erwerben (2025: Steuer auf Erwerbe ab 20 Mio. € +146,8 %).

**Bewertung:** Keine Änderung der Deckung. Die Unsicherheit der Dividende aus diesen Positionen bleibt die größte auf der Einnahmeseite:
Befragungsbasis −30 €, ungünstiges Ausweichen −55 € (v4.18); beide zusammen nicht addieren (überlappend).

**Datenquelle:** Bundesbank, Vermögensbefragung 2021 (Präsentation April 2023); DIW Wochenbericht 29/2020 (Pressemitteilung 15.07.2020);
Destatis PM 306/2026 (Erbschaft- und Schenkungsteuer 2025). **Wodurch aufgefallen:** Punkt R4.

### v4.33 — Beschluss E2: Deckel der Weitergabe in Frankreich (erste Ausnahme von den gleichen Regeln je Land)

**Art der Änderung: MINOR (Beschluss), Länderrechnung Frankreich bewegt.** 23. Oktober 2026.

**Beschluss der Initiative (23.10.2026):** Deckel der Weitergabe in Frankreich. Die Initiative hält fest, dass dies die erste Ausnahme von gleichen
Regeln je Land ist, die sie vermeiden wollte.

**Regel:** Arbeitgeberbeiträge zählen in Frankreich für die 80-%-Weitergabe nur bis zum Betrag beim 1,602-fachen Durchschnittslohn (OECD,
44.968 € → Deckel bei 72.039 €). Der Faktor ist das Verhältnis der deutschen Bemessungsgrenze der Rentenversicherung 2026 (101.400 €) zum
deutschen Durchschnittslohn (63.288 €): Frankreich erhält die Grenze, die in Deutschland durch die Bemessungsgrenzen schon besteht.
Umsetzung: `heute_laender.ag_weitergabe` (Parameter `[weitergabe_deckel]`), genutzt von `sozial_laender` und `heute_laender`.

**Geprüft und verworfen: dieselbe Regel für alle Staaten.** In Deutschland bindet sie nicht (dort endet der Beitrag ohnehin bei der Grenze), aber
in Italien, Spanien und Polen schon (Modelle ohne Grenzen): bei doppeltem Durchschnittslohn IT +1.060 → +877 €, ES +501 → +364 €,
PL +1.564 → +1.244 zł im Monat. Eine allgemeine Regel wäre also keine reine Formfrage; sie bleibt als Option für E2 offen.

**Bewegte Zahlen (FR, 2028, Kaufkraft 2026, allein, im Monat):** doppelter Durchschnittslohn +1.274 → +887 €, dreifacher +1.958 → +755 €;
bis zum Durchschnittslohn unverändert (+480 €; bei halbem Durchschnittslohn weiter −135 €). Gini Frankreich 2028 32,7 → 30,5 (amtlich 2025: 30,4).
Anteil mit mehr: Paar mit zwei Kindern 100 → 98 %, allein unverändert 73 %. Andere Staaten und Deutschland unverändert.

**Rest:** Rund 18,5 % der französischen Arbeitgeberbeiträge liegen über dem Deckel (Lohnverteilung wie DE skaliert, Annahme). Ihre Verwendung ist
nicht geregelt (N28): Vorschlag, wie die Rückfallregel in den Altlastenfonds; Entscheidung E10.

**Offen:** Der Deckel ändert nichts an den Verlusten kleiner Löhne in Frankreich (prime d'activité, R5). Der Text der Seite („In Frankreich steigt
er“) ist überholt; Korrektur über die Texte der Initiative. Das Konzept ist angepasst.

**Datenquelle:** OECD Durchschnittslöhne (heute_laender.toml), Kernmodell (Bemessungsgrenzen 2026). **Wodurch aufgefallen:** Beschluss der Initiative.

### v4.34 — E10: Rest über dem Deckel bleibt beim Betrieb; einheitlicher Deckel am Grundbedarf geprüft (modell/deckel_einheitlich.py)

**Art der Änderung: PATCH (Beschluss, Prüfrechnung), keine Zahl bewegt.** 24. Oktober 2026.

**Beschluss E10 (24.10.2026):** Der Teil der Arbeitgeberbeiträge über dem Deckel, für den keine Weitergabepflicht besteht, bleibt beim Betrieb
(wie die 20 %, die heute schon nicht weitergegeben werden müssen); als Gewinn oder Lohn trägt er höchstens ein Drittel Steuer. Verworfen:
Abführung an den Altlastenfonds – das wäre eine Abgabe auf hohe Löhne und widerspräche „0 % auf den Lohn“. Die Rückfallregel (v4.18) bleibt
eine Sanktion bei unterlassener Weitergabe, keine Einnahme. Die Deckung führt diese Ströme pauschal (Einkommen, Unternehmen); keine Neurechnung.

**Geprüft: Deckel als einheitliche Regel am Grundbedarf (Frage der Initiative, 24.10.2026).** Mehr im Monat, alleinstehend, 2028:

| Deckel | DE 1× / 2× / 3× Durchschnittslohn | FR | IT | ES | PL (zł) |
|---|---|---|---|---|---|
| geltend (nur FR, 1,6 × Durchschnittslohn) | +716 / +804 / +515 | +480 / +887 / +755 | +494 / +1.060 / +1.574 | +380 / +501 / +401 | +1.418 / +1.564 / +2.328 |
| 3 × Grundbedarf | +494 / +393 / +106 | +263 / −15 / −134 | +436 / +540 / +600 | +343 / +76 / −37 | +1.418 / +802 / +796 |
| 6 × Grundbedarf | +716 / +689 / +400 | +480 / +849 / +717 | +494 / +941 / +999 | +380 / +454 / +340 | +1.418 / +1.564 / +1.648 |

Der dreifache Grundbedarf liegt unter dem Durchschnittslohn (DE 0,59, FR 0,78, IT 0,87, ES 0,91, PL 1,05) und trifft die Mitte; nicht tragfähig.
Der sechsfache Grundbedarf (DE 74.088 €, nahe der Bemessungsgrenze der Krankenversicherung; FR 69.912 €, nahe dem beschlossenen Deckel) lässt alle
Einkommen bis zum Durchschnittslohn unverändert und kostet hohe Löhne in DE, IT, ES und PL. Option für eine einheitliche Regel statt der Ausnahme;
Entscheidung der Initiative offen (E2).

**Datenquelle:** wie v4.33. **Wodurch aufgefallen:** Frage der Initiative.

---

### v4.35 — R5: Mindestsicherung heute in Italien, Spanien und Polen (modell/sozial_laender.py)

**Art der Änderung: MINOR (Vergleichsbasis heute), Prüfrechnung.** 24. Oktober 2026.

**Anlass:** Punkt R5 der Liste 7.1. Bisher enthielt „heute“ in den Länderrechnungen nur DE Bürgergeld, FR APL und ES CAPI; die Mindestsicherung
in IT, ES und PL fehlte (Annahme v4.3: greift bei Vollzeitlöhnen nicht). Für niedrige Löhne (15 % des Durchschnittslohns) war der Vorteil damit
überzeichnet.

**Neu in `sozial_laender.heute` (Parameter und Quellen in `sozial_laender.toml`, Abschnitte `[it]`, `[es_imv]`, `[pl]`):**

- **IT Assegno di Inclusione (ADI):** Schwelle 6.500 € × Skala (erster Erwachsener 1, je Minderjähriger 0,15, ab dem dritten 0,1), Zahlung =
  Schwelle − Einkommen, dazu Mietzuschuss bis 3.640 €; ISEE höchstens 10.140 €; Erwerbseinkommen bis 3.000 € frei. Nur Haushalte mit
  Minderjährigen (Personen ab 60 und Behinderte kommen in den drei Modellhaushalten nicht vor). Quelle: altroconsumo.it 2026 (Sekundärquelle);
  Annahmen: Mietwohnung mit vollem Mietzuschuss, Freibetrag für alle Erwerbseinkommen, Assegno unico nicht angerechnet, ISEE aus dem Netto
  geschätzt (ohne Vermögen). Kein Anspruch, wenn das anrechenbare Einkommen die Schwelle erreicht (erster Lauf zahlte den Mietzuschuss auch
  darüber; vor dem Commit behoben).
- **ES Ingreso Mínimo Vital (IMV):** renta garantizada 7.250,60 € je Jahr, +0,3 je weitere Person (höchstens 2,2), Zahlung = Garantie − Einkommen;
  CAPI wie bisher. Annahme: kein Freibetrag für Erwerbseinkommen.
- **PL zasiłek okresowy:** 50 % der Lücke zum Einkommenskriterium (1.010 zł allein, 823 zł je Person; ab 1.1.2025, Dz.U. 2024 poz. 1044, über
  infor.pl, Sekundärquelle); Art. 38 nennt „mindestens 50 %“, Annahme genau 50 % und ohne Höchstbetrag; 800+ nicht angerechnet.
- Nicht aufgenommen: FR RSA (Annahme: im Arbeitsbereich weitgehend durch die prime d'activité abgedeckt; bleibt zu prüfen), PL dodatek
  mieszkaniowy, regionale Leistungen.

**Bewegte Zahlen (2028, mehr im Monat; PL in zł):**

| Land, Haushalt | 15 % Durchschnittslohn | 33 % | 50 % |
|---|---|---|---|
| IT alleinerziehend, 1 Kind | +932 → +180 | +601 (unverändert) | +431 |
| IT Paar, 2 Kinder | +1.631 → +798 | +1.259 (unverändert) | +1.074 |
| ES alleinstehend | +628 → +398 | +390 | +246 |
| ES alleinerziehend, 1 Kind | +986 → +575 | +749 | +494 |
| ES Paar, 2 Kinder | +1.743 → +969 | +1.505 → +1.175 | +1.251 |
| PL alleinerziehend, 1 Kind | +3.083 → +2.780 | +2.565 | +1.982 |
| PL Paar, 2 Kinder | +5.137 → +4.058 | +4.620 → +4.108 | +4.038 |

Anteil der Beschäftigten mit mehr (geltende Regel, `regel_boden.json`): unverändert (IT, ES 100 %; PL 100 / 98 / 98 %). In der Variante
Kindergewicht 0,3 ohne Regeln (`kindergewicht.json`, `regeln_r1_r4.json`) sinkt IT alleinerziehend von 100 auf 87 %: Das ADI liegt dort bei
niedrigen Löhnen über dem neuen Netto; die geltende Regel (Kindergewicht 0,55, Boden) ist nicht betroffen.

Gini 2028 (Mitte): ES 25,1 → 25,5; IT und PL unverändert. **Einschränkung:** `gini.py` rechnet beobachtete Nettoeinkommen über das heutige
Netto (monoton gemacht) auf Löhne zurück. Durch die IMV-Garantie wird das heutige Netto unten flach, die Rückrechnung dort mehrdeutig; die
Bewegung um 0,4 Punkte ist deshalb zum Teil ein Effekt der Methode, nicht des Systems. Gini Frankreich: Familienbild 29,78 → 29,69 (über
den Vergleich mit ES/IT in `gini_frankreich.py`).

**Datenquelle:** wie oben (zwei Sekundärquellen, Rechtsgrundlagen genannt, nicht am Gesetzestext geprüft). **Wodurch aufgefallen:** Liste 7.1, R5.

**Offen in R5:** Mehrwertsteuer nach Einkommen für FR, IT, ES, PL (Eurostat HBS), feinere Lohnverteilungen, FR RSA prüfen.

---

### v4.36 — E2: Deckel der Weitergabe einheitlich beim 6-fachen Grundbedarf in allen Staaten; Korrektur 71

**Art der Änderung: MINOR (Regel geltend), bewegt Zahlen über dem Deckel.** 24. Oktober 2026.

**Beschluss E2, einheitliche Regel:** Arbeitgeberbeiträge unterliegen der 80-%-Weitergabe in allen Staaten nur bis zum Betrag beim Lohn
von 6 × Grundbedarf des Landes (DE 6 × 12.348 = 74.088 €; FR 69.912 €). Damit entfällt die Ausnahme für Frankreich (v4.33, 1,602 ×
Durchschnittslohn). Der Rest bleibt beim Betrieb (E10). Im Logbuch v4.34 und im Bericht zu v4.35 war die Regel als Option mit offener
Entscheidung geführt; nach Angabe der Initiative (24.10.2026) war sie entschieden. Umgesetzt mit v4.36.

**Umsetzung:** `heute_laender.toml [weitergabe_deckel] grundbedarf_faktor = 6`; `heute_laender.deckel_lohn(c)` und `ag_weitergabe(c, b)` für
alle Staaten; `haushalte33.ag(b)` gedeckelt, neu `ag_roh(b)` für die Arbeitskosten (Grenzbelastung bezogen auf die heutigen Arbeitskosten);
damit auch Mikrosimulation DE, Rentner mit Erwerb und `sozial_laender` (DE). `deckel_einheitlich.py` weist „geltend“ jetzt mit k = 6 aus.

**Bewegte Zahlen (2028, mehr im Monat, alleinstehend):**

| | 1× Durchschnittslohn | 2× | 3× |
|---|---|---|---|
| DE | +716 (unverändert) | +804 → +689 | +515 → +400 |
| FR | +480 | +887 → +849 | +755 → +717 |
| IT | +494 | +1.060 → +941 | +1.574 → +999 |
| ES | +380 | +501 → +454 | +401 → +340 |
| PL (zł) | +1.418 | +1.564 | +2.328 → +1.648 |

Beispiel 42.000 € (+604 €) unverändert. Gini 2028: DE 26,3 → 26,1, FR 30,5 → 30,4 (amtlich 30,4), IT 29,0 → 27,4, ES 25,5 → 25,2,
PL 18,9 → 18,7. Mikrosimulation DE (Weitergabe 80 %): alle Haushalte mit mehr 69,0 → 68,9 %, Personen 76,5 → 76,3 %, Hauptperson Vollzeit
99,3 → 99,0 %, Beamte 56,0 → 55,9 % (+106 → +100 €), Selbständige 77,0 → 76,9 %; oberstes Dezil Mittel +394 → +325 €. Haushalte33: Grenzbelastung
über 74.088 € bezogen auf die heutigen Arbeitskosten 35 → 40 % (der Arbeitgeberbeitrag über dem Deckel erreicht den Lohn nicht mehr).

**Korrektur 71:** Der Rechner der Webseite bezog die Arbeitgeberbeiträge für FR seit v4.33 aus dem ungedeckelten Raster (`heute_laender.json`,
`raster.ag`); Rechnung und Texte waren gedeckelt, der Rechner nicht. Jetzt aus `ag_weitergabe`; das DE-Raster (`drittel_bau.rr_de`) erhält
`deckel_lohn` aus `haushalte33_raster.json`.

**Nebenbei berichtigt:** `projekt/Projektsteuerung.md` nannte als nächste freie Korrekturnummer 59; jetzt 72 mit Verweis auf CLAUDE.md.

**Datenquelle:** Grundbedarf je Land (`laenderseiten.json`), Beitragsmodelle wie v4.33. **Wodurch aufgefallen:** Hinweis der Initiative
(Entscheidung lag vor); Korrektur 71 bei der Suche aller Stellen der Weitergabe.

**Offen:** Webseitentexte zum Deckel (Frankreich-Abschnitt, Gini-Satz) – Texte der Initiative.

---

### v4.37 — R6: Kürzungssatz der Renten je Staat, Verrechnung je Staat im Fonds der 30, Preis von T1

**Art der Änderung: MINOR (Parameter je Staat), Prüfrechnung.** 24. Oktober 2026.

**1. Kürzungssatz der Zusagen je Staat (`modell/kuerzung_laender.py`, `altlasten.toml [kuerzung_staat]`).** Regel E kürzt 15 % auf den Teil der
Zusage über dem Grundbedarf. Wie viel das effektiv ist, hängt davon ab, wie hoch die Zusagen über dem Grundbedarf liegen. Bis v4.36 galt der
deutsche Wert 6,95 % für alle 30 Staaten (Annahme). Neu: r = Grundbedarf / mittlere Zusage je Person ab 65; Mittel aus COFOG GF1002 + GF1003
(% BIP 2024) / Anteil 65+ × BIP je Kopf; Grundbedarf nach Preisniveau (beides wie im Möglichkeitsraum). Verteilungsform der Zusagen je Person
aus der deutschen Mikrosimulation (200 Quantile, neu in `rentner_kombi.json`), für alle Staaten gleich (Annahme). Der Abstand zwischen COFOG-
Mittel und Mikrosimulation in Deutschland (2.357 gegen 1.822 € im Monat) wird überall gleich angenommen; Deutschland bleibt damit bei 6,95 %.

Ergebnis: von 1,9 % (Island) und 2,3 bis 2,8 % (LV, HU, BG, EE, LT, HR) über 6,8 % (ES), 7,7 % (IT), 7,9 % (FR) bis 9,4 % (AT) und 12,1 % (LU).
Hohe Zusagen über dem Grundbedarf werden stärker gekürzt; Staaten mit niedrigen Renten nahe am Grundbedarf kaum. Eigener Fonds: Zuschlag
LU 13,7 → 13,0 %, AT 19,8 → 19,4 %, FR 19,8 → 19,7 %, IT 20,5 → 20,4 %; LV 8,6 → 9,1 %, HU 10,2 → 10,7 %, PL 12,0 → 12,2 %.
**Gemeinsamer Fonds der 30 unverändert: 5,17 % BIP, Zuschlag 15,5 %, Spitze 148,1 % (2055)**; die Effekte gleichen sich im Klub aus.
Beschluss der zehn (Grundlage der Skalierung): 5,26 → 5,25 % BIP, Spitze 150,2 → 149,9 %.

**2. Verrechnung je Staat für die 30 (`fonds_klub.py`, `fonds_geltend.json` → `verrechnung`).** Beschlusslogik der zehn (v3.46) auf die 30
übertragen: Beitrag je Staat = gemeinsamer Beitrag × (m × eigene Altlast 2028 / Mittel + 1 − m), m schmilzt in 30 Jahren von 1 auf 0. Altlast
2028 in der Abgrenzung des Möglichkeitsraums (Z 2028 + Schuld 2024 × 2,45 %), Mittel 10,54 % BIP. Zuschlag 2028: IT 22,3, EL 22,0, FR 21,3,
AT 20,9, ES 18,3, DE 15,0, PL 13,5, NL 8,1, IE 4,8, DK 1,3 %; 2040 schon näher am gleichen Satz (IT 19,5, DK 7,0 %). Seiten-Daten:
`laenderseiten.json` → `fonds.verrechnung_30`.

Wirkung in den Haushalten, wenn man die Verrechnung 2028 statt des gleichen Satzes anwendet (`verrechnung_haushalte.py`, Empfindlichkeit;
alleinstehend, mehr im Monat bei 1× / 2× Durchschnittslohn): DE +716 / +689 → +726 / +710 €; FR +480 / +849 → +390 / +654 €;
IT +494 / +941 → +412 / +766 €; ES +380 / +454 → +350 / +389 €; PL +1.418 / +1.564 → +1.474 / +1.695 zł. Anteil mit mehr: FR alleinerziehend
100 → 73 %, sonst unverändert. **Geltend in Haushalten und auf den Seiten bleibt der gleiche Satz (bisherige Vereinfachung); Entscheidung E11.**

**3. Preis von T1 (anteilige Verrechnung der Dividende).** v4.11 rechnete +0,50 % BIP (Kürzung 7,5 %, ohne E). Unter den geltenden Regeln
(E, Satz je Staat, B1, L1): ohne T1 4,80 statt 5,25 % BIP im Beschluss der zehn, also **+0,46 % BIP**; Größenordnung bestätigt
(`rentnerausgleich.json` → `fonds_zerlegung`, neue Schritte „R6“ und „Prüfung T1“).

**Einschränkungen:** Rentner ab 65 als Bezieher (Frühverrentung erhöht das Mittel je Person scheinbar); Verteilungsform DE für alle Staaten;
Boden B1 (Grundauskommen im Bestand) weiter deutsch skaliert; Verrechnung in der Abgrenzung des Möglichkeitsraums, nicht des Beschlusses.

**Datenquelle:** Eurostat COFOG (gov_10a_exp, 2024, über `moeglichkeitsraum_2024.json`), Mikrosimulation DE (EU-SILC 2025, ASID 2023).
**Wodurch aufgefallen:** Liste 7.1, R6.

---

### v4.38 — E11: Verrechnung je Staat in Haushaltsrechnungen, Rechner und Seiten

**Art der Änderung: MINOR (Beschluss), bewegt die Haushaltszahlen aller Länder.** 24. Oktober 2026.

**Beschluss E11 (24.10.2026):** Die Haushalte tragen den Altlastenzuschlag ihres eigenen Staates nach der Verrechnung im Fonds der 30 (v4.37),
nicht den gemeinsamen Satz. Zuschlag 2028: DE 15,0, FR 21,3, IT 22,3, ES 18,3, PL 13,5 %; linear bis 2058 Angleichung an den gemeinsamen
Satz 15,5 %. Der Fonds selbst bleibt unverändert (5,17 % BIP, Spitze 148,1 %).

**Umsetzung:** Schalter `altlasten.toml [beschluss] verrechnung_haushalte = true`; `fonds_klub.py` schreibt `fonds_geltend.json →
zuschlag_haushalte` (je Staat und Jahr 2028–2100); `laenderseiten.json → fonds.zuschlag_pct` = Staat 2028, dazu `zuschlag_faktor_jahr` und
`zuschlag_gemeinsam_pct`; Zuschlag je Jahr in `heute_laender.neu`, `sozial_laender.neu`, `haushalte33.neu` und `rentner`; Mikrosimulation und
Rentner mit DE 2028; `fondszins.py` (Zinsvarianten) mit dem Anteil Deutschlands. Rechner der Seiten: Zuschlag je Jahr (`R.zu`). Texte: hinter
dem Zuschlag der Zusatz „(2028; bis 2058 Angleichung an den gemeinsamen Satz von 15,5 %)“ in sechs Sprachen (Platzhalter `«zu_verr»`);
EU-Seite (EN) weiter mit dem gemeinsamen Satz. Konzept: Zeile „Verrechnung je Staat 2028“ in der Fondstabelle und ein Satz zur Verrechnung.

**Bewegte Zahlen (2028, mehr im Monat):**
- Alleinstehend, 42.000 €, DE: +604 → **+611 €**; bei Fondszins 3,0 / 3,5 / 4,0 %: 590 / 570 / 548 € (vorher 583 / 562 / 539).
- Alleinstehend beim Durchschnittslohn: FR +480 → +390 €, IT +494 → +412 €, ES +380 → +350 €, PL +1.418 → +1.474 zł, DE +716 → +726 €.
- Beispiel der Länderseiten (Median): FR 30.000 € +214 → +166 €, IT 24.000 € +409 → +359 €, ES 21.000 € +346 → +329 €, PL 64.000 zł +1.511 → +1.544 zł.
- Anteil mit mehr (regel_boden): FR alleinerziehend 100 → 73 %; sonst unverändert.
- Mikrosimulation DE: alle Haushalte mit mehr 68,9 → 69,3 %, Personen 76,3 → 76,7 %; Beamte 55,9 → 56,4 % (+100 → +112 €); Rentnerhaushalte 32,2 % mit mehr, Mittel −121 €.
- Gini 2028: FR 30,4 → 29,8, IT 27,4 → 26,9, ES 25,2 → 25,0, PL 18,7 → 18,8, DE 26,1 unverändert (ein höherer Zuschlag auf die Steuern wirkt progressiv).

**Hinweis für die Texte:** In Frankreich liegt der Zuschlag mit Verrechnung 2028 (21,3 %) über dem eines eigenen Fonds (20,0 %, gleichbleibend
bis 2098); ab etwa 2033 liegt er darunter (2035: 19,9 %, 2040: 19,0 %). Der Vergleich auf der Seite ist damit nicht mehr einfach „gemeinsam billiger“.

**Datenquelle:** wie v4.37. **Wodurch aufgefallen:** Beschluss der Initiative.

---

### v4.39 — R7: Härtefall H1 aus Mietdaten (Wohnkosten im Bürgergeld nach Haushaltstyp)

**Art der Änderung: PATCH (Annahme durch Daten ersetzt), Prüfrechnung.** 24. Oktober 2026.

**Bisher:** H1 (Wohnkosten über dem Wohnanteil des Bodens bis zur örtlichen Grenze) = Hälfte der Aufstocker × 150 € je Äquivalenzerwachsenem
(beides Annahmen), also 75 € je aufstockendem Äquivalenzerwachsenem und Monat.

**Neu (`haertefall.py → h1_de`, `haertefall.toml [h1]`):** anerkannte laufende Kosten der Unterkunft und Heizung je Bedarfsgemeinschaft im
SGB II, März 2025 (BT-Drs. 21/1069, Anhang Tabelle 5, BA-Statistik; maschinell aus dem PDF gelesen, an der Quelle zu prüfen): Single 448,
Alleinerziehende 723, Partner ohne Kinder 630, Partner mit Kindern 925 €. „Anerkannt“ heißt bis zur örtlichen Angemessenheitsgrenze – genau
die Grenze von H1. Fortgeschrieben auf 2026 (+3 %, Annahme), lognormal je Typ (Streuung 0,30, Band 0,2–0,4, Annahme), gegen den Wohnanteil
des Bodens (44,1 % × Grundauskommen × Skala: allein 454, alleinerziehend mit 1,6 Kindern 853, Paar 681, Paar mit 2,1 Kindern 1.205 €).

Ergebnis: Überhang im Mittel 59 € (allein, 46 % betroffen), 51 € (alleinerziehend, 27 %), 64 € (Paar, 38 %), 40 € (Paar mit Kindern, 18 %);
**je Äquivalenzerwachsenem 38 € im Monat (Band 23–54 €) statt 75 €.** Familien liegen seltener über dem Wohnanteil, weil die Skala des
Bodens (Kind 0,55) schneller wächst als die Miete.

**Bewegte Zahlen (% BIP 2028, untere / obere Schätzung):** H1 DE 0,09 / 0,17 → **0,04 / 0,09**; FR 0,22 → 0,11; IT 0,18–0,20 → 0,09–0,10;
ES 0,24 → 0,12; PL 0,25 → 0,13. Reserve im Netzbudget, obere Schätzung: DE 0,17 → 0,26; FR −0,01 → +0,10; IT −0,07 → +0,03; ES 0,32 → 0,44;
PL −0,65 → −0,53 (Erwachsenendividende −63 → −51 zł im Monat). Haushaltszahlen unverändert (H1 läuft über das Netzbudget).

**Einschränkungen:** H1 nur für Haushalte mit Aufstockung (Näherung; wer knapp über dem Boden liegt und teuer wohnt, fehlt). Andere Länder
nach Grundbedarf übertragen, ohne eigene Mietdaten. Zum Vergleich, nicht verwendet: 2024 trugen 12,6 % der BG Wohnkosten über der Grenze
selbst, im Mittel 116 € (BT-Drs. 21/1005 über Sekundärquellen); diese Lücke deckt auch H1 nicht. H2 (0,03 % BIP) und H3 (15 € je Einwohner)
bleiben Annahmen; Gesamtausgaben für Mehrbedarfe im SGB II nicht gefunden.

**Datenquelle:** BT-Drs. 21/1069 (Antwort der Bundesregierung, 28.07.2025). **Wodurch aufgefallen:** Liste 7.1, R7.

---

### v4.40 — R8: Nicht-Inanspruchnahme in der Mikrosimulation; Korrektur 72

**Art der Änderung: MINOR (neue Variante), Prüfrechnung; geltende Zahlen unverändert.** 24. Oktober 2026.

**Anlass:** Liste 7.1, R8. Die Mikrosimulation rechnet „heute“ mit voller Inanspruchnahme der bedarfsgeprüften Leistungen (Bürgergeld als
Näherung, einschließlich Wohngeld und Kinderzuschlag). Wer heute keinen Antrag stellt, hat heute weniger; die Rechnung unterschätzt dann den
Vorteil unten. Das war bisher nur bei Rentnern als Variante gerechnet.

**Vergleichsgröße (Korrektur 72):** Beobachtet sind 2025 rund 3,1 Mio. Bedarfsgemeinschaften (Annahme wie bisher), 0,62 Mio. Wohngeldhaushalte
im Erwerbsalter (Destatis PM 339/2026: 1,3 Mio. Wohngeldhaushalte Ende 2025, davon 682.000 mit Rentnern als Haupteinkommen) und 0,56 Mio.
Familien mit Kinderzuschlag (BA Familienkasse, Jahresdurchschnitt 2025: 563.655), zur Hälfte auch mit Wohngeld (Annahme): zusammen 4,0 Mio.
Der Anspruch im Modell: 4,7 Mio., davon 2,42 Mio. ohne Erwerb (als Bezieher geeicht) und 2,28 Mio. mit Erwerb. **Quote der Haushalte mit Erwerb
und Anspruch: 69 %** (über alle Haushalte mit Anspruch 85 %). Einordnung: Simulationsstudien nennen für SGB II eine Nicht-Inanspruchnahme von
35–40 % (Bruckmeier u. a. 2020, PASS 2008–2013) bis 42–71 % (Harnisch 2019, SOEP); Übersicht in einem Vortrag des IAB (Nürnberg 2022,
Sekundärquelle). Die hier abgeleitete Quote liegt damit eher hoch; die Variante unterschätzt die Nicht-Inanspruchnahme eher.

**Rechnung (`mikro_de.rechne(nutzung=…)`, Ausgabe `mikro_de.json → inanspruchnahme`):** Jeder Haushalt mit Erwerb und Anspruch wird in zwei
gewichtete Fälle geteilt (69 % mit, 31 % ohne Leistung heute). Neu zwei Lesarten: Aufstockung ebenfalls zu 69 % (gleiche Hürde) oder voll
(Auszahlung durch die Gemeinde aus den Steuerdaten, ohne Antrag).

| 2028, Weitergabe 80 % | voll (geltend) | beobachtet, neu ebenso | beobachtet, neu voll |
|---|---|---|---|
| alle Haushalte mit mehr | 69,3 % | 69,6 % | 69,6 % |
| erwerbsfähige Haushalte | 85,1 % | 85,7 % | 85,7 % |
| Hauptperson Minijob | 49,1 % | 64,4 % | 64,4 % |
| unterstes Zehntel: mit mehr / Mittel | 39,8 % / +21 € | 42,6 % / +63 € | 42,6 % / +96 € |
| Grundauskommen neu / Leistung heute (Mrd. €) | 32,9 / 50,9 | 30,7 / 46,6 | 32,9 / 46,6 |

**Geltend bleibt die volle Inanspruchnahme** (vorsichtige Lesart: der Vorteil unten wird eher unterschätzt). Die Aussage für die unteren
Einkommen wird mit beobachteter Inanspruchnahme deutlich günstiger, vor allem, wenn das Grundauskommen ohne Antrag ausgezahlt wird.

**Datenquelle:** Destatis PM 339/2026 (Wohngeld), BA Familienkasse Jahreszahlen 2025 (Tabelle 1.4, Kinderzuschlag). **Wodurch aufgefallen:**
Liste 7.1, R8; dabei die Vergleichsgröße der Validierung v4.22 geprüft (Korrektur 72).

---

### v4.41 — R9: Einwanderung und Automatisierung auf Netz-Beschluss und Fonds der 30 umgestellt

**Art der Änderung: PATCH (Grundpfad der Szenarien berichtigt), Prüfrechnung.** 24. Oktober 2026.

**Anlass:** `einwanderung33.py` (v3.48) und `dynamik33.py` (v3.49) rechneten auf dem Dividendenpfad von `projektion33` (Vorstufe vor dem
Netz-Beschluss, 2060: 170 €) und mit dem Fonds der zehn. Geltend sind der Netz-Beschluss (`netz33.json → beschluss.reihe`, 2060: 239 €) und
der Fonds der 30 (`fonds_geltend.json`, 5,17 % BIP). Die Seite rechnete schon mit Differenzen auf den Netz-Pfad, das Konzept zeigte in der
Einwanderungstabelle den Fonds der zehn.

**Umsetzung:** Grundpfad Dividende, Gesundheit und Pflege aus `netz33`; Fondsbeitrag mit Wirtschaftszuwachs weiter für die zehn gelöst und mit
dem Verhältnis 30/10 (fonds_klub) übertragen, Spitze entsprechend skaliert (Annahme), neu auch als Zuschlag. Stufen in `alles.py` hinter
`fonds_klub.py` verlegt (lasen vorher den Stand des vorigen Laufs). Konzept 6.3: Zeile „Altlastenfonds, 30 Staaten“ und neue Zeile Dividende.

**Bewegte Zahlen (2060, Kaufkraft 2026, je Erwachsenem):**

| Szenario | Dividende vorher (Grundpfad 170 €) | jetzt (Grundpfad 239 €) | Fonds % BIP vorher (zehn) → jetzt (30) |
|---|---|---|---|
| Einwanderung +0,5 Mio./Jahr, gut integriert | 207 € | 280 € | 4,86 → 4,79 (Zuschlag 14,3 %) |
| Einwanderung +0,5 Mio./Jahr, schwierig | 183 € | 254 € | 4,98 → 4,90 |
| Einwanderung +1 Mio./Jahr, gut integriert | 238 € | 316 € | 4,52 → 4,45 (Zuschlag 13,3 %) |
| KI +0,3 Pp Produktivität | 198 € | 272 € | ≈ 5,08 → 5,00 |
| KI +0,6 Pp, Arbeitsvolumen +4,6 % | 249 € | 330 € | ≈ 4,83 → 4,75 |

Die Wirkungen gegen den Grundpfad bleiben in derselben Größe (Einwanderung +1 Mio.: +68 → +77 €; KI +0,6: +63 → +73 €), weil sie mit dem
höheren Grundpfad proportional wachsen. Seite: unverändert in der Methode (Differenzen), Zahlen der Szenarien leicht höher.

**Datenquelle:** wie die Grundpfade (`netz33.json`, `fonds_geltend.json`); Annahmen der Szenarien unverändert (`einwanderung33.toml`,
`dynamik33.toml`). **Wodurch aufgefallen:** Liste 7.1, R9.

**Offen in R9:** Altersprofil je Staat (Ageing Report), Preisniveau mit Zweitrundeneffekten, CO₂-Pfad.

---

### v4.42 — Prüfmappe für eine externe Prüfung (Stand C)

**Art der Änderung: PATCH (Dokumentation), keine Zahl bewegt.** 24. Oktober 2026.

Neu `projekt/Pruefmappe-Extern-2026-10-24.md`: was geprüft werden soll (Stand C, nicht Stand B – Lehre aus Korrektur 66), wie man nachrechnet,
die tragenden Zahlen, die Setzungen mit ihrer Empfindlichkeit (Weitergabe, Rentnerregel E, Fondszins, Skalierung 10 → 30, Tarif, Kinder,
Beamte, Ausweichen), Annahmen ohne amtlichen Beleg, bisherige Prüfungen gegen amtliche Werte, offene Punkte und sechs Prüffragen mit Form
der Rückmeldung. Alle Zahlen gegen die Ergebnisdateien geprüft (zwei Werte beim Schreiben berichtigt: Anteile nach Weitergabe aus
`basis.ergebnis` statt aus der Spanne der Ziehungen; Prüfskript der Schnittstelle heißt `schnittstelle/pruefe_beitrag.py`).

Dazu: README-Skriptkarte um die Skripte seit v4.20 ergänzt; Hinweis auf die Prüfmappe in README und DATENZUGANG (dessen Datenweg beschreibt
weiter überwiegend Stand B); Kopf von KENNZAHLEN berichtigt („Stand v4.21“ stand seit v4.22 unverändert, obwohl fortgeschrieben).

**Datenquelle:** Ergebnisdateien v4.41. **Wodurch aufgefallen:** Auftrag der Initiative (24.10.2026).

---

### v4.43 — Webseite DE: „Gemeinde(n)“ durchgängig „Kommunen und Regionen“ (Korrektur der Initiative)

**Art der Änderung: PATCH (Text), keine Zahl bewegt.** 24. Oktober 2026.

Auf Anweisung der Initiative (24.10.2026) auf der deutschen Seite (`seite/stand-c/de.html`) jedes „Gemeinde“, „Gemeinden“ und
„Gemeindehaushalt“ ersetzt; Verben, Pronomen und Artikel in die Mehrzahl gesetzt (z. B. „Kommunen und Regionen erhalten ihren Anteil direkt vom
Dach, entscheiden selbst …“). Texte in `seite/werkzeuge/drittel_texte.py` (DE, auch Schlüssel, die bisher aus `sprachen/de.json` kamen, damit
Stand B unverändert bleibt) und `v48_texte.py` (DE).

**Bewusst abweichend vom Wortlaut der Anweisung (zur Bestätigung):**
- „5 Ebenen … Gemeinde, Kreis, Land, Bund und EU“ (heutiger Staatsaufbau) → „Kommune, Kreis, …“ – mit „und Regionen“ stimmte die Zählung nicht.
- Bildungsausgaben „Bund, Länder und Gemeinden“ (Statistisches Bundesamt) → „Bund, Länder und Kommunen“ – Regionen sind dort keine Ebene.
- Dänemark und Schweiz (Abschnitt Erfahrungen) → „Kommunen“ – beschreibt die dortigen Gemeinden, nicht den Entwurf.
- Grafiken: Kasten „Kommunen“ mit Untertitel „und Regionen entscheiden selbst“ (mobil: „und Regionen“); Dach: „mindestens 68 % an Kommunen
  und Regionen“ – sonst überlaufen die Kästen (geprüft mit Bildschirmfotos 1280 und 390 Pixel breit).
- Navigation: „Kommunen und Regionen“.

Nicht geändert: die anderen fünf Sprachen, das Konzept (`konzept33-bau.js`), Stand B, Kommentare und Funktionsnamen im Code.

**Datenquelle:** keine. **Wodurch aufgefallen:** Textkorrektur der Initiative.

---

### v4.44 — Webseite: Korrekturen der Initiative (Gini-Grafik, Dividende, Mehrheitsentscheid, Staatsschulden, Methodik) und Regel E im Text

**Art der Änderung: PATCH (Seite), keine Zahl bewegt.** 24. Oktober 2026.

Auf Anweisung der Initiative (24.10.2026):
- **Gini-Grafik:** ein grüner Balken (2035) statt 2028 und 2060 (`v48_bau.GINI_JAHR`), Legende in sechs Sprachen. Die Tabelle „heute gegen
  neu“ zeigt weiter 2028 (DE 26,1 gegen 26,2 im Bild).
- **Dividende (DE):** „… was an Steuern auf schädliche Produkte und Verhaltensweisen zuvor eingezahlt wurde.“
- **Mehrheitsentscheid (DE):** Absatz erweitert: „Die EU ist zuletzt nicht mehr handlungsfähig. … Daher ein Wechsel für Handlungs- und
  Wettbewerbsfähigkeit durch den Mehrheitsentscheid.“ (Wertung der Initiative; Rechtschreibung angepasst.)
- **Staatsschulden-Grafik entfernt** (Reiter „Staatsschulden“; ohne Vergleich zum heutigen Schuldenpfad nicht aussagekräftig). Ihr Text zum
  gemeinsamen Fonds steht jetzt im Abschnitt „Altlasten: Sache der Staaten“; DE: Marktzinsvariante als „gemeinsamer Satz“ benannt.
- **Methodik (DE):** offene, nachrechenbare Rechnung, Quellen (Eurostat, OECD, Statistisches Bundesamt, Bundesagentur für Arbeit),
  Mikrosimulation, Logbuch mit nummerierten Fehlern, externe Prüfungen Oktober 2026 (zwei Prüfberichte, darin eine eigene Mikrosimulation).

Dazu berichtigt (Frage der Initiative „7,5 % und 15 %?“): Die Seite nannte im Abschnitt Altlasten noch die Rentenkürzung um 7,5 % auf die ganze
Rente (Beschluss v4.11), das Konzept seit v4.26 die geltende Regel E (15 % auf den Teil über dem Grundbedarf). Jetzt in sechs Sprachen Regel E
(Fassung des Projekts). Ebenso der Gini-Text: „In Frankreich steigt er … entschieden ist das nicht“ war seit v4.36/v4.38 überholt; jetzt:
sinkt in allen fünf Ländern, in Frankreich wenig, Deckel begrenzt den Effekt (sechs Sprachen).

**Wodurch aufgefallen:** Durchsicht der Initiative. **Offen:** übrige Sprachen für Dividende, Mehrheitsentscheid und Methodik; weitere
Länderbeispiele (Vorschlag an die Initiative).

---

### v4.45 — Webseite: Länderfassungen, Gini-Grafik ohne Vergleichsländer, Karten Australien und Schweden; Upload-Paket

**Art der Änderung: PATCH (Seite), keine Zahl bewegt.** 24. Oktober 2026.

Auf Anweisung der Initiative (24.10.2026):
- **Gini-Grafik:** Dänemark und Schweden (nur amtliche Werte, ohne Werte des Goldenen Drittels) entfernt; Fußnote ohne den Satz zu DK/SE;
  der Frankreich-Hinweis trägt das Jahr („Frankreich 2028: … 24,6 statt 29,8“), weil die Grafik 2035 zeigt.
- **Länderkarten:** neu Australien (Pflichtvorsorge, Superannuation seit 1992, 12 % des Lohns seit 1.7.2025; ATO) und Schweden (Prämienrente,
  2,5 von 18,5 % Rentenbeitrag auf eigenem Konto mit Fondswahl, Standardfonds; Pensionsmyndigheten, Faktenblatt 2025); „seit 2000“
  (erste Fondswahl) ohne eigenen Abruf, an der Quelle zu prüfen. Niederlande und Finnland nicht aufgenommen.
- **Übersetzung der Korrekturen v4.43/v4.44 in EN, FR, IT, ES, PL** (`seite/werkzeuge/kommunen_texte.py`, angewandt in `drittel_bau.texte`):
  „Kommunen und Regionen“ (municipalities and regions / communes et régions / comuni e regioni / municipios y regiones / gminy i regiony; Ausnahmen
  wie im Deutschen: heutiger Staatsaufbau, Dänemark, Schweiz, Fachleute der kommunalen Praxis), Grafiken mit eigenem Untertitel; Mehrheitsentscheid;
  Methodik mit externen Prüfungen; Dividende „zuvor eingezahlt“. Übersetzungen des Projekts, muttersprachlich gegenzulesen (P3).
- **Upload-Paket** mit `seite/werkzeuge/paket_bau.py` gebaut (sechs Sprachen, Konzept und Kurzfassung als PDF, Weiterleitungen).

Geprüft mit Bildschirmfotos (Gini-Grafik, Karten, Dach-Grafik DE/FR 1280 px, EN/PL 390 px): keine überlaufenden Beschriftungen, keine
offenen Platzhalter.

**Wodurch aufgefallen:** Durchsicht der Initiative.

---

### v4.46 — Dritte Prüfung (Issue #2, Modellstand v4.42) beantwortet: Korrekturen 73 bis 76, Zins × Wachstum, Deckungspositionen

**Art der Änderung: PATCH (Ausweis und Empfindlichkeit), keine geltende Haushalts- oder Fondszahl bewegt.** 24. Oktober 2026.

Prüfbericht und Übergabepaket des Kulturverein Ribbeck e.V. (Issue #2, 24.10.2026) zum Stand v4.42: Rechenkern in vier Reproduktionsfamilien
bestätigt, acht Befunde B17–B24. Beilagen unter `beitraege/kvribbeck-2028/pruefung3/`, Antwort `projekt/Stellungnahme-Pruefung4-2026-10-24.md`.

- **B17 → Korrektur 73:** Gesamtlast ohne Fonds 2028 jetzt 45,58 / 49,68 % BIP (Deckung + Altlasten [+ Pflichtvorsorge]); vorher 45,47/49,57
  (Datei, mit Steuerbedarf) und 45,46/49,56 (KENNZAHLEN).
- **B18 → Korrektur 74:** Z 2028 = 9,42 % BIP (seit v4.37).
- **B19:** `deckung_quote.csv` als Stand B (archiviert) in `KENNZAHLEN.md` benannt. **B20:** Hinweistext `gesamtlast33.json` auf den Fonds der 30.
- **B21:** `fondszins.py`/`.toml`: Raster Zins 2,45–4,0 % × Wachstum 3,0 / 2,5 / 2,0 %. Bei 2,45 % und 2,0 %: Beitrag 6,22 statt 5,17 % BIP,
  Zuschlag 18,6 statt 15,5 %; bei festem Beitrag Restschuld 2098 rund 87 % BIP (zehn), Spitze 191 % (2064). Annahme: Z in % BIP unabhängig vom
  Wachstum.
- **B22/B23:** Definitionstabelle der zehn Deckungspositionen in `KENNZAHLEN.md`; Unternehmen (4,42 % BIP, implizite Basis rund 580 Mrd. € aus dem
  Stand-A-Modell) als „Basis nicht belegt“ markiert; Erbschaft mit der Datenprüfung aus v4.32. Offene Punkte in R4.
- **B24 → Korrektur 75:** Zinsband der Mappe mit gemeinsamem und deutschem Satz.
- **Korrektur 76 (eigene):** Repository nicht privat, sondern öffentlich (GitHub, 24.10.2026).
- Nebenbei: Das Upload-Paket v4.45 (`seite/Webseite-v4.45.zip`, `seite/paket/`) lag nach dem Bau im Arbeitsbaum; die Projektprüfung meldet
  es als verwaist. Paket nach dem Bau aus dem Arbeitsbaum nehmen (nicht im Repository, siehe `.gitignore`).

**Datenquelle:** Prüfbericht vom 24.10.2026; eigene Nachrechnung. **Wodurch aufgefallen:** dritte Prüfung (Issue #2).

---

### v4.47 — Grenzbelastung bereinigt um Gegenwerte; Prüfungen „im Auftrag der Initiative“

**Art der Änderung: MINOR (neue Rechnung), Prüfrechnung; keine geltende Zahl bewegt.** 24. Oktober 2026.

**Anlass:** Die dritte Prüfung (M1) las den Spitzen-Grenzsatz neu mit rund 50 % über dem heutigen (44,3 %). Frage der Initiative: Ist das nicht
bereinigt zu denken, weil Sozialleistungen neu aus Steuern bezahlt werden?

**Rechnung (`modell/grenzbelastung33.py`, `.toml`, Ausgabe `grenzbelastung33.json`):** Grenzbelastung je zusätzlichem Euro Bruttolohn,
alleinstehend ohne Kinder. Heute: Einkommensteuer, Soli und Beiträge der Beschäftigten (Kernmodell, Recht 2026); bereinigt um den Teil des
Rentenbeitrags, der einen eigenen Anspruch begründet (Äquivalenz als Band 0 / 0,5 / 1, Annahme). Kranken- und Pflegebeiträge sind am Rand reine
Abgabe (Leistung unabhängig von der Beitragshöhe). Neu: Einkommensteuer 33R, Zuschlag (DE 2028 15,0 %; nach Tilgung 0), Mehrbelastung aus der
Mehrwertsteuer; die Pflichtvorsorge (10 %, eigenes Konto) zählt als Ersparnis, nicht als Abgabe (zum Vergleich mit ihr ausgewiesen).

| Bruttolohn | heute | heute bereinigt (Äquivalenz 0,5 / 1) | neu 2028 | neu nach Tilgung | neu 2028 mit Pflichtvorsorge |
|---|---|---|---|---|---|
| 20.000 € | 35,8 | 31,1 / 26,5 | 32,0 | 26,7 | 40,5 |
| 42.000 € | 43,8 | 39,1 / 34,5 | 40,3 | 34,2 | 48,9 |
| 60.000 € | 48,8 | 44,1 / 39,5 | 40,0 | 34,1 | 48,5 |
| 100.000 € | 53,1 | 48,5 / 43,8 | 39,1 | 33,6 | 49,1 |
| 150.000 € | 44,3 | 44,3 | 40,0 | 34,1 | 50,0 |
| 500.000 € | 47,5 | 47,5 | 40,0 | 34,1 | 50,0 |

**Ergebnis:** Die „rund 50 %“ der Prüfung enthalten die Pflichtvorsorge. Als Abgabe gezählt liegt die Spitze neu bei 40,0 % (2028) bzw. 34,1 %
(nach Tilgung), also unter heute (44,3 / 47,5 %). Im Bereich der Bemessungsgrenzen ist heute höher, auch bereinigt; bei voller Äquivalenz des
Rentenbeitrags liegen heute und neu um 40.000–60.000 € nahe beieinander. Unten (15.000 €) ist neu etwas höher (25,5 gegen 21,8 %), weil die
Grundsicherungsleistungen hier nicht gerechnet sind. Nicht enthalten: Arbeitgeberseite, Bedarfsleistungen und Aufstockung (Halbanrechnung).

**Bezeichnung der Prüfungen (Entscheidung der Initiative, 24.10.2026):** Die Prüfungen vom 19., 20. und 24.10.2026 (Kulturverein Ribbeck e.V.)
heißen „Prüfungen im Auftrag der Initiative“, nicht „extern“: Methodik der Seite (sechs Sprachen), Konzept, `KENNZAHLEN.md`.

**Datenquelle:** Kernmodell (Recht 2026), haushalte33. **Wodurch aufgefallen:** Frage der Initiative zur dritten Prüfung (M1).

---

### v4.48 — Verhaltenswirkungen: qualitative Voruntersuchung

**Art der Änderung: PATCH (Dokumentation), keine Zahl bewegt.** 24. Oktober 2026.

**Anlass:** Auftrag der Initiative (24.10.2026): „Abschätzung der Verhaltenseinflüsse – zunächst als qualitative Voruntersuchung. Was gelingt
durch die neuen Anreize – psychologische Einschätzungen, Studien usw.“; Übertragbarkeit in die Länder.

**Neu `projekt/Verhaltenswirkungen-Voruntersuchung-2026-10-24.md`:** je Baustein erwartete Richtung, Belegstufe (A/B/C) und Übertragbarkeit
auf DE, FR, IT, ES, PL; 27 Quellen, Zahlen am Abstract oder Volltext abgelesen (24.10.2026). Vorläufiges Urteil: gut belegt sind Leistung ohne
Antrag (Nicht-Inanspruchnahme Grundsicherung im Alter ~60 %, DIW 2019; RSA 34 %, DREES 2022), Pflichtvorsorge (85 % passive Sparer, Chetty u. a.
2014) und kein nennenswerter Rückzug aus der Arbeit durch die Dividende (Alaska: Beschäftigung unverändert, Teilzeit +1,8 Pp.; OpenResearch:
Erwerbsbeteiligung −4,2 Pp. bei 1.000 $ im Monat). Risiken, die die Konstruktion begrenzen muss: Weitergabe ohne Pflicht (Schweden: Nettolöhne
der Begünstigten unverändert, Saez u. a. 2019), asymmetrische Überwälzung der Mehrwertsteuer (Erhöhungen drei- bis viermal stärker als
Senkungen, Benzarti u. a. 2020), Unterschätzung der CO₂-Rückgabe (Mildenberger u. a. 2022; FR: Douenne/Fabre 2022), Ausweichen an der
Vermögensspitze (Dänemark ~30 % nach acht Jahren, Jakobsen u. a. 2020), Verlustaversion der Rentner. Länderbefund: PL mit geringem Vertrauen in
kapitalgedeckte Pflichtvorsorge (OFE 2014, 51,5 % des Vermögens an ZUS; Sekundärquelle), FR mit belegtem Akzeptanzrisiko beim CO₂-Preis.

**Für die Rechnung:** Arbeitsangebot, Sparen, Wanderung und Steuerehrlichkeit reagieren in der Kette nicht. Stufe 2 als neuer offener Punkt R12
(V1 Grenzbelastung 0–30.000 € mit Aufstockung, V2 Arbeitsangebot als Band, V3 asymmetrische Überwälzung, V4 Ausweichband Vermögen gegen
Dänemark, V5 Länderwerte zu Nicht-Inanspruchnahme, nicht erklärter Arbeit und Vertrauen, V6 Akzeptanzbefragung). V5 ergänzt R5.

**Gestaltungsfragen, die das Konzept offen lässt (aus der Untersuchung):** Aufstockung von Amts wegen oder auf Antrag; Eigentumsschutz der
Pflichtvorsorge; Behandlung von Rentenbeginnen vor dem Stichtag (Vorzieheffekt); Sichtbarkeit der Dividende als Rückgabe des CO₂-Preises.

**Grenzen:** Literaturauswahl nicht systematisch; Befunde meist aus Einzelreformen; mehrere Zahlen nur aus Abstracts; Rechtsstand § 11b SGB II
2025, an der Quelle zu prüfen.

**Datenquelle:** Studien wie im Dokument, Abschnitt 7. **Wodurch aufgefallen:** Auftrag der Initiative.

---

### v4.49 — Gestaltungsfragen aus der Verhaltensuntersuchung: Antworten der Initiative (E12–E15); Konzepttexte

**Art der Änderung: PATCH (Entscheidungen und Texte), keine Zahl bewegt.** 24. Oktober 2026.

**Anlass:** Antworten der Initiative (24.10.2026) auf die vier Gestaltungsfragen aus v4.48.

| Nr. | Frage | Antwort der Initiative | Folge |
|---|---|---|---|
| E12 | Aufstockung von Amts wegen oder auf Antrag | „Die Kommune zahlt die Aufstockung auf Antrag?“ (als Frage gestellt) | Vorschlag des Projekts: Antrag mit Hinweisschreiben und Vorausfüllung von Amts wegen aus Steuer- und Lohndaten, Weiterbewilligung ohne neuen Antrag. Rechnung unverändert (volle Inanspruchnahme auf beiden Seiten); mit Antrag Wirkung unten und Kosten kleiner als ausgewiesen. **Offen** |
| E13 | Eigentum am Vorsorgekonto | Sperrkonto mit Altersgrenze, Wahloptionen für die Anlage | entschieden. Ergänzungsvorschlag: wenige Optionen und ein Standardfonds (Schweden: Wahl bei Berufsanfängern 8–18 %, Standardfonds 2003 rund 90 % der Beiträge; SSA 2004); Schutz gegen Zugriff des Gesetzgebers zur Rechtsprüfung P1 (Polen 2014) |
| E14 | Rentenkürzung und Stichtag | pauschal auf Rentenzahlungen | entschieden; entspricht Regel E in der Rechnung. Ein Vorzieheffekt aus der Kürzung entfällt |
| E15 | Dividende und Label | Dividende nicht nur Rückgabe des CO₂-Preises, auch Digitalisierungsgewinne (Plattformbesteuerung); Label: Wettbewerb um Nachhaltigkeit über Zertifizierung bei zugelassenen, staatlich überwachten Stellen gegen stumme Weitergabe von Mehrkosten | entschieden. Konzept angepasst; Anteil der Plattformbesteuerung nicht beziffert (Basis Unternehmensposition, B23/R4). Europarecht: Neutralitätsgrundsatz (EuGH C-515/20; Sekundärquelle) bei anbieterbezogenen Sätzen zu P1; Unabhängigkeit der Zertifizierer (Dranove/Jin 2010) |

**Konzept (`konzept33-bau.js`, Fassung 4.49):** Pflichtvorsorge „gesperrt bis zur Altersgrenze; die Anlage ist wählbar“; Dividende „beteiligt alle an
dem, was Lenkungssteuern und die Besteuerung von Unternehmen und digitalen Plattformen am Ort der Kunden einbringen“, mit Satz zum nicht
bezifferten Plattformanteil; Label mit Zertifizierung. Webseite (sechs Sprachen) noch nicht angepasst.

**Untersuchung:** Abschnitt 8 in `projekt/Verhaltenswirkungen-Voruntersuchung-2026-10-24.md` (vier neue Quellen). V3 (asymmetrische Überwälzung)
mit zwei Fällen: allgemeine Satzänderung und zertifizierungsgetriebene Senkung.

**Datenquelle:** Antworten der Initiative; SSA Social Security Bulletin 65(4); EuGH C-515/20 (über PwC, Sekundärquelle); Dranove/Jin 2010.
**Wodurch aufgefallen:** Gestaltungsfragen aus v4.48.

---

### v4.50 — E12 entschieden (Aufstockung auf Antrag), Empfehlungen übernommen

**Art der Änderung: PATCH (Entscheidung und Text), keine Zahl bewegt.** 24. Oktober 2026.

**Entscheidung der Initiative (24.10.2026):** „Die Kommune zahlt die Aufstockung auf Antrag“; den Empfehlungen aus v4.49 wird gefolgt: Hinweisschreiben
mit vorausgefülltem Antrag von Amts wegen aus Steuer- und Lohndaten, Weiterbewilligung ohne neuen Antrag, solange die Daten passen (E12);
Pflichtvorsorge mit wenigen Anlageoptionen und einem Standardfonds (E13). Webseite vorerst nicht aktualisieren.

**Konzept (Fassung 4.50):** Abschnitt 3.2 (Auszahlung auf Antrag mit Hinweis und Vorausfüllung), Begriff Pflichtvorsorge (Standardfonds).

**Rechnung:** unverändert volle Inanspruchnahme auf beiden Seiten (vorsichtig für die Kosten). Mit Antrag ist neu eine Restquote der
Nicht-Inanspruchnahme zu erwarten; als Variante zu R12 (V1/V2) vorzumerken.

**Datenquelle:** Entscheidung der Initiative. **Wodurch aufgefallen:** Gestaltungsfrage E12 aus v4.48/v4.49.

---

### v4.51 — Validierung international: Ländermodelle gegen OECD Taxing Wages 2026; prime d'activité berichtigt (Korrekturen 77 bis 79)

**Art der Änderung: MINOR (neue Prüfrechnung, Annahme durch amtliche Quelle ersetzt); bewegt Zahlen für Frankreich.** 24. Oktober 2026.

**Anlass:** Auftrag der Initiative (24.10.2026): „Fortsetzung der Validierung international“ (R5). Bisher waren die Ländermodelle „heute“ nur an
einem Punkt (Alleinstehende, 100 % des Durchschnittslohns, OECD-Daten 2024) geprüft.

**Rechnung (`modell/validierung_laender.py`, `.toml`, Ausgabe `validierung_laender.json`, Stufe 63 von 66):** Steuer- und Abgabenkeil der Modelle
(Recht 2026) gegen OECD Taxing Wages 2026 (Daten 2025, Tab. 1.1, 1.2, 1.4, 1.7; amtlich, maschinell aus der OECD-Seite gelesen) für
Alleinstehende bei 100 % und Paare mit einem Einkommen und zwei Kindern; Toleranz ±2 Prozentpunkte (Setzung).

| Staat | allein: Modell / OECD (Abw.) | ESt / SV-AN / SV-AG Modell gegen OECD (% Arbeitskosten) | Paar, 2 Kinder: Modell / OECD (Abw.) |
|---|---|---|---|
| DE | 48,9 / 49,3 (−0,4) | 13,5/14,2 · 18,0/17,8 · 17,5/17,3 | 34,7 / 34,9 (−0,2) |
| FR | 46,0 / 47,2 (−1,2) | 12,5/12,2 · 8,5/8,3 · 25,0/26,7 | 33,5 / 39,1 (**−5,6**) |
| IT | 44,4 / 45,8 (−1,4) | 13,4/14,5 · 7,0/7,2 · 24,0/24,0 | 33,0 / 34,3 (−1,3) |
| ES | 42,4 / 41,4 (+1,0) | 13,1/13,1 · 4,9/5,0 · 24,3/23,4 | 37,8 / 36,8 (+1,0) |
| PL | 40,3 / 35,0 (**+5,3**) | 5,5/5,7 · 17,8/15,3 · 17,0/14,0 | 20,7 / 14,2 (**+6,5**) |

7 von 10 Haushaltstypen innerhalb ±2 Pp. Gini heute (Rekonstruktion gegen Eurostat 2025, aus `gini.json`): Abweichung +0,1 bis +0,3 Punkte.

**Polen:** Die Arbeitgeberseite der OECD entspricht genau Renten- und Invaliditätsbeitrag (9,76 + 6,5 % = 16,26 % des Bruttos = 14,0 % der
Arbeitskosten); Unfallversicherung, Arbeitsfonds und Garantiefonds (zusammen 4,22 %) zählt sie nicht. Auf der Beschäftigtenseite rechnet die
OECD 17,8 % des Bruttos, das Modell 21,5 % (ZUS 13,71 % + Gesundheitsbeitrag 9 % auf das Brutto nach ZUS); die Abgrenzung des
Gesundheitsbeitrags bei der OECD ist nicht geklärt (offen; das Modell folgt polnischen Lohnrechnern, Logbuch v4.2). **Wirkung auf die Aussagen:
keine** – ohne die 4,22 % in Rechnung und Weitergabe bleiben die Anteile mit mehr Geld bei 100 / 97,8 / 97,8 %. Offen bleibt, welche
Arbeitgeberabgaben im neuen System entfallen und damit der Weitergabe unterliegen (Unfallversicherung, Fonds, Ausbildungs- und Wohnungsabgaben
in FR); die Länder sind hier nicht einheitlich abgegrenzt (DE nur KV, PV, RV, AV; IT an der OECD geeicht; FR und PL mit allen Abgaben). Neuer
offener Punkt R13.

**Frankreich, prime d'activité:** Prüfung gegen die Beispielfälle des Arbeitsministeriums zur Reform vom 1.4.2026 (Dossier de presse, Februar
2026; Wiedergabe über lemediasocial.fr, maschinell gelesen, an der Quelle zu prüfen) und die DREES (Minima sociaux 2025, Fiche 30, amtlich):

- **Korrektur 77:** Satz auf die Erwerbseinkommen 61 % (Annahme seit v4.2) statt amtlich **59,85 %** (seit 1.4.2025, DREES). Danach trifft das
  Modell die Fälle des Ministeriums für Alleinstehende (1,15 / 1,2 / 1,4 SMIC: 211 / 182 / 66 € gegen 212 / 184 / 70 €).
- **Korrektur 78:** Der *forfait logement* (ab 1.4.2026 76,59 / 153,19 / 189,57 € nach Haushaltsgröße; moneyvox.fr, Sekundärquelle; im Dossier
  75,99 / 151,97 / 188,06 € für 2025) mindert die prime d'activité, wenn der Haushalt Wohnbeihilfe (APL) erhält, Eigentum ohne Kredit hat oder
  kostenfrei wohnt. Das Modell rechnete APL (`sozial_laender`) und prime d'activité nebeneinander ohne diese Anrechnung; die Haushalte mit APL
  waren heute zu reich gerechnet. Jetzt: bei APL-Bezug mit forfait (`sozial_laender.toml: forfait_bei_apl`). Mit forfait trifft das Modell das
  Paar mit zwei Kindern bei 1,15 / 1,2 SMIC (572 / 543 € gegen 568 / 539 €).
- Nicht erklärt: Alleinerziehende mit zwei Kindern liegen im Modell 200 bis 400 € über den Fällen des Ministeriums (vermutlich Unterhalt oder
  allocation de soutien familial als Ressource im Beispiel; Annahme). Die Abweichung des Paares bei 100 % gegen die OECD (−5,6 Pp) entspricht
  der prime d'activité, die das Modell nach den Fällen des Ministeriums dort noch zahlt (2,0 SMIC: 270 € gegen 271 €); die OECD rechnet sie
  offenbar nicht (Behandlung im Länderkapitel Frankreich zu prüfen).

**Bewegte Zahlen (Frankreich, 2028):** verfügbares Einkommen heute bei halbem SMIC, Vollzeit, allein 1.219 → 1.136 € im Monat (neu
unverändert 1.299 €), Vorteil −162 → −145 € (`verrechnung_haushalte`); Anteile mit mehr (Verrechnung je Staat) alleinerziehend 73 → 100 %
(allein 73 %, Paar 98 % unverändert); Paket mit Boden: Paar mit zwei Kindern 56 → 71 %, alleinerziehend 36 → 49 %; Gini FR 2028 29,8 → 29,5
(Spanne 29,3–29,6). Andere Staaten unverändert. Webseite (FR) und Konzept bauen aus diesen Dateien; die Webseite wird auf Wunsch der Initiative
vorerst nicht hochgeladen.

**Korrektur 79:** `KENNZAHLEN.md` nannte den Gini 2028 für FR mit 30,4 und IT mit 27,4 (Stand v4.36); seit v4.38 (Verrechnung je Staat)
galten 29,8 und 26,9. Nachgezogen (FR jetzt 29,5).

**Datenquelle:** OECD Taxing Wages 2026; DREES Minima sociaux 2025 (Fiche 30); Ministère du Travail et des Solidarités, Dossier de presse prime
d'activité (Februar 2026); moneyvox.fr (forfait logement 2026, Sekundärquelle). **Wodurch aufgefallen:** Validierung gegen OECD (Paar FR
−6,3 Pp vor der Berichtigung) und Gegenprobe mit den Fällen des Ministeriums.

---

### v4.52 — R13: Weitergabe nur aus den entfallenden Beiträgen zur sozialen Sicherung, in allen Staaten wie in Deutschland (E16)

**Art der Änderung: MAJOR für die Länderrechnungen (Position: Abgrenzung der Weitergabe), Beschluss der Initiative; bewegt Zahlen für FR, ES, PL.**
24. Oktober 2026.

**Beschluss (24.10.2026, E16):** Der Weitergabe unterliegen nur die Arbeitgeberbeiträge, die im neuen System entfallen: Beiträge zur sozialen
Sicherung (Krankheit, Pflege/Autonomie, Rente einschließlich Zusatzrente, Arbeitslosigkeit, Familie, Invalidität). Unfallversicherung,
Insolvenz- und Garantiefonds, Ausbildungs-, Wohnungs- und Verkehrsabgaben bleiben beim Betrieb. So rechnete Deutschland schon bisher
(`haushalte33.ag_roh`: KV, PV, RV, AV).

**Umsetzung (`heute_laender.ag_entfaellt`, `heute_laender.toml [ag_bleibt]`):**
- **FR:** entfallend maladie, vieillesse, AGIRC-ARRCO, allocations familiales, CSA, chômage; bleibend accidents du travail (2,2 %), FNAL, AGS
  (0,20 %, Annahme), formation (1,0), apprentissage (0,68), versement mobilité (1,75, Annahme), PEEC (0,45). Die RGDU mindert die Beiträge in
  ihrer Bemessung anteilig (Annahme proportional). Beim Durchschnittslohn entfallen 12.118 von 14.825 € (82 %).
- **ES:** bleibend FOGASA 0,20, Formación profesional 0,60, AT/EP 1,50 % (Annahme); entfallend 29,85 % (Contingencias comunes, Desempleo, MEI).
- **PL:** bleibend wypadkowe 1,67 und FGŚP 0,10 %; Fundusz Pracy (2,45 %) entfällt mit der Arbeitslosenversicherung.
- **IT:** unverändert (Satz an der OECD geeicht, INPS; Annahme: ohne INAIL).
- Die Arbeitskosten „heute“ (Validierung, Keil) zählen weiter alle Abgaben. `deckel_einheitlich` rechnet ebenfalls mit den entfallenden Beiträgen.

**Bewegte Zahlen (2028, Verrechnung je Staat, allein, im Monat):**

| Staat | ½ Durchschnittslohn | 1× | 2× | 3× | Anteil mit mehr (allein / alleinerziehend / Paar 2 K) |
|---|---|---|---|---|---|
| FR | −145 → −152 € | +390 → +286 € | +654 → +480 € | +440 → +269 € | 73 / 100 → 73 / 98 % (alleinerziehend 100 → 73 %) |
| ES | +233 → +217 € | +350 → +321 € | +389 → +336 € | +249 → +196 € | 100 → 98 / 100 / 100 % |
| PL | +1.450 → +1.406 zł | +1.474 → +1.404 zł | +1.695 → +1.554 zł | +1.838 → +1.689 zł | unverändert 100 / 98 / 98 % |
| IT, DE | unverändert | | | | |

Gini 2028: FR 29,5 → 29,0, PL 18,8 → 18,7; DE, IT, ES unverändert. Anteile im Paket mit Grundauskommen (FR 62 / 49 / 71 %) unverändert.

**Korrektur 80:** `KENNZAHLEN.md`, Zeile „Deckel der Weitergabe“: Beispiele bei 2× / 3× Durchschnittslohn standen seit v4.36 (DE +689 / +400,
FR +849 / +717, IT +941 / +999 €); seit v4.38 galten DE +710 / +431, FR +654 / +440, IT +766 / +749 €. Nachgezogen (jetzt FR +480 / +269 €).
Zweiter Fall nach Korrektur 79: Die Kennzahlen wurden bei Rechenänderungen nicht vollständig gegengeprüft. Vorkehrung: offener Punkt, die
Werte in `KENNZAHLEN.md` maschinell aus den Ergebnisdateien zu prüfen (R14).

**Datenquelle:** Sätze wie in `heute_laender.toml` (Quellen dort); Beschluss der Initiative. **Wodurch aufgefallen:** Validierung v4.51 (Polen:
OECD ohne Unfallversicherung und Fonds), offener Punkt R13.

---

### v4.53 — R14: Kennzahlen maschinell gegen die Ergebnisdateien geprüft; Korrektur 81

**Art der Änderung: MINOR (neue Prüfstufe), keine Rechnung bewegt; berichtigt veraltete Angaben.** 24. Oktober 2026.

**Anlass:** Korrekturen 74, 79 und 80 – Werte in `KENNZAHLEN.md` wurden bei Rechenänderungen nicht nachgezogen. Offener Punkt R14 (v4.52).

**Neu `modell/pruefe_kennzahlen.py` (+ `.toml`, Ausgabe `pruefe_kennzahlen.json`, Stufe 67):** 40 tragende Werte (Dividende, Fonds, Z, Gesamtlast,
Grenzbelastung, Fondszins, Mikrosimulation, Rentnerregel E, Deckel und Gini, Verrechnung, Validierung) werden aus den Ergebnisdateien in
deutscher Schreibweise formatiert und in der benannten Zeile von `KENNZAHLEN.md` gesucht; fehlt einer, schlägt die Kette fehl. Erster Lauf:
**28 von 40** gefunden, 12 veraltet.

**Korrektur 81:** veraltete Werte in `KENNZAHLEN.md` (Status „Prüfrechnung“, Rentnerregel E „geltend“):

| Zeile | stand (Stand) | gilt (seit) |
|---|---|---|
| Haushalte mit mehr: Vollzeit / Teilzeit / Minijob | 99,3 / 99,8 / 47,6 % (v4.22) | 99,1 / 99,9 / 49,1 % (v4.38; Zwischenstand v4.30) |
| Bürgergeld ohne Erwerb / Rentnerhaushalte | 14,7 % (−45 €) / 29,6 % (−129 €) (v4.26) | 18,0 % (−34 €) / 31,5 % (−127 €) (v4.38) |
| Validierung Bruttolohnsumme / Lohnsteuer | −3,2 / −4,8 % (v4.22) | −2,8 / −5,4 % (v4.30) |
| Rentnerregel E: mit mehr / Mittel / oberes Fünftel | 30,7 % / −124 € / −479 € (v4.26) | 32,2 % / −121 € / −478 € (v4.38) |

Die Rentnerwerte stehen auch in der Verhaltensuntersuchung (Abschnitt 2.10, v4.48); dort berichtigt. Seite und Konzept bauen aus den Dateien und
waren nicht betroffen. Nach der Berichtigung: 40 von 40.

**Datenquelle:** Ergebnisdateien v4.52. **Wodurch aufgefallen:** neue Prüfstufe (R14).

---

### v4.54 — R5: Mehrwertsteuer nach Einkommen für Frankreich (Eurostat HBS 2020)

**Art der Änderung: MINOR (Annahme durch amtliche Quelle ersetzt), bewegt Zahlen für Frankreich.** 24. Oktober 2026.

**Anlass:** R5. Die Länderrechnungen setzten die Mehrbelastung aus der Mehrwertsteuer für alle Einkommen gleich (Faktor 1); Deutschland rechnet
seit v4.29 mit der Güterstruktur nach Einkommen (EVS 2023).

**Daten:** Eurostat `hbs_str_t223` (Household Budget Survey 2020, Struktur der Konsumausgaben nach Einkommensfünfteln und COICOP, ‰; von
Eurostat als geschätzt gekennzeichnet), über die API abgerufen am 24.10.2026 (Link von der Initiative freigegeben). Die Abfrage für fünf Staaten
lieferte nur Frankreich; Folgeabfragen für IT und PL lieferten ebenfalls die Werte Frankreichs (Ursache offen: Zwischenspeicher des Abrufwerkzeugs
oder fehlende Daten). **Verwendet nur FR**; IT, ES, PL bleiben bei Faktor 1, bis die Daten sicher vorliegen.

**Rechnung (`modell/mwst_laender.py`, `.toml`, Ausgabe `mwst_laender.json`):** wie `mwst_verteilung.py` (DE): Sätze heute je COICOP-Position
(FR: 20 / 10 / 5,5 %, Miete und Versicherungen steuerfrei, Gesundheit und Bildung wie DE als steuerfrei, Annahme), neu nach 33R; Rest bis zur
bisherigen Durchschnittsrechnung gleichmäßig je Euro Konsum (Annahme wie DE). Lage der Fünftel auf dem äquivalenzgewichteten Einkommen
(EU-SILC-Dezile: Q1 = D1 … Q5 = 1,25 × D9, Annahme); Haushalte über die OECD-modifizierte Skala zugeordnet (`heute_laender.skala`).

| FR, Fünftel | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|---|---|---|---|---|
| steuerpflichtiger Anteil des Konsums | 65,1 % | 65,1 % | 66,2 % | 68,1 % | 70,1 % |
| sichtbare Mehrbelastung neu (% des Konsums) | 1,42 | 1,43 | 1,64 | 1,76 | 1,89 |
| Faktor Mehrbelastung / gezahlte Steuer | 0,90 / 0,96 | 0,91 / 0,96 | 1,00 / 0,99 | 1,06 / 1,02 | 1,12 / 1,06 |

Prüfwert: sichtbar gezahlte Mehrwertsteuer heute im Mittel 8,6 % des Konsums (einschließlich unterstellter Mieten). Die Rechnung „heute“ setzt
16,34 % auf den steuerpflichtigen Konsum; der Abstand entspricht dem steuerfreien Anteil (rund ein Drittel) und ist kein Widerspruch.

**Bewegte Zahlen (FR 2028, allein, Verrechnung je Staat, im Monat):** ½ Durchschnittslohn −152 → −148 €, 1× +286 → +276 €, 2× +480 → +459 €,
3× +269 → +243 €; Anteile mit mehr und Gini FR (29,0) unverändert. Die neue Kennzahlenprüfung (v4.53) zeigte die veraltete Zeile in
`KENNZAHLEN.md` sofort an; nachgezogen.

**Datenquelle:** Eurostat hbs_str_t223 (2020). **Wodurch aufgefallen:** R5.

---

### v4.55 — Webseite nach Projektstand: maßgebliche Textänderungen in sechs Sprachen; Upload-Paket

**Art der Änderung: PATCH (Texte), keine Zahl bewegt.** 30. Oktober 2026.

**Auftrag der Initiative (30.10.2026):** Webseite nach dem Stand des Projekts überarbeiten, beschränkt auf maßgebliche Änderungen. Letztes
hochgeladenes Paket: v4.45. Zahlen (FR nach Korrekturen 77/78, E16, Mehrwertsteuer nach Einkommen; Kennzahlen) kommen aus den Ergebnisdateien
und waren in den gebauten Seiten seit v4.51–v4.54 bereits enthalten; geändert werden die Texte, die Beschlüssen seit v4.46 widersprachen oder
sie nicht nannten.

**Neu `seite/werkzeuge/stand_texte.py`** (angewandt am Ende von `drittel_bau.texte()`, jede Stelle muss genau einmal vorkommen):

| Schlüssel | Änderung | Grundlage |
|---|---|---|
| `b2_p` | Weitergabe: nur die wegfallenden Beiträge (Krankheit, Pflege, Rente, Arbeitslosigkeit, Familie); Unfallversicherung, Ausbildungs-, Wohnungs- und Verkehrsabgaben bleiben beim Betrieb (ES/PL mit den Landesbegriffen) | E16, v4.52 |
| `b8_p` | Label: günstigere Stufe über Zertifizierung bei zugelassenen, staatlich überwachten Stellen | E15, v4.49 |
| `b10_p`, `div_p1` | Dividende beteiligt an Lenkung und Digitalisierungsgewinnen (Plattformen am Ort der Kundschaft) statt „gibt vor allem zurück“ | E15, v4.49 |
| `b11_p` | Pflichtvorsorge gesperrt bis zur Altersgrenze, wenige Anlageoptionen, Standardfonds | E13, v4.49/v4.50 |
| `eff2_p`, `bess_r4b` | Aufstockung auf Antrag, Hinweis und vorausgefüllter Antrag von Amts wegen (EN, FR, IT, ES: Satz neu, fehlte bisher) | E12, v4.50 |
| `sich4_p` | Kürzung der Altzusagen ab dem Stichtag, gleich wann die Rente begann | E14, v4.49 |
| `fuss_meth_p` | Methodik: Ländermodelle gegen OECD Taxing Wages 2026 geprüft, Abweichungen im Logbuch | v4.51 |

Übersetzungen maschinell; muttersprachlich gegenzulesen (P3). Prüfung: Darstellung DE auf Desktop und Mobil (390 px) ohne waagrechten Überlauf.
Nicht geändert (keine maßgebliche Änderung): Rechner, Grafiken, Länderkarten, Gini-Text, Kommunen. Die Grenzbelastungstabelle (v4.47) ist weiter
nicht auf der Seite (Entscheidung der Initiative offen).

**Paket:** `Webseite-v4.55.zip` (außerhalb des Repositorys). **Datenquelle:** Beschlüsse E12–E16. **Wodurch aufgefallen:** Auftrag der Initiative.

---

### v4.56 — Forschungsseite für GitHub Pages (docs/), Prüfprotokolle und Forschungs-Kit; Korrektur 82

**Art der Änderung: MINOR (neue Ausgabe der Kette), keine Zahl bewegt.** 1. November 2026.

**Anlass:** Empfehlung an die Initiative für die wissenschaftliche Diskussion (01.11.2026): Landing-Page aus dem Repository über GitHub Pages;
je eine Seite zu den Kernthemen (42.000-€-Fälle, Fonds, Mehrwertsteuer-Faktoren, Grenzbelastung), die Prüfprotokolle als Download, ein Presse-
und Forschungs-Kit (PDF und Zahlen zum Zitieren), Kontakt; später ein Working Paper mit DOI.

**Neu `seite/werkzeuge/forschung_bau.py` → `docs/`** (Stufe der Kette nach der Webseite):
- Sieben Seiten (Übersicht, vier Themen, Prüfungen, Forschungs-Kit), deutsch, ohne externe Abhängigkeiten, hell und dunkel, mobil geprüft
  (390 px ohne waagrechten Überlauf). Alle Zahlen aus den Ergebnisdateien; Kopien der zehn verwendeten Ergebnisdateien in `docs/daten/`.
- `docs/daten/zahlen-zum-zitieren.csv/.json`: 19 Zahlen (Z01–Z19) mit Einheit, Bezug, Datei und Pfad, Status (geltend / Prüfrechnung), Modellstand.
- `docs/downloads/`: Forschungs-Kit (2 Seiten) und neun Protokolle als PDF (Stellungnahmen zu allen drei Prüfungen, Rückmeldung, Beitrag
  Mikrosimulation, Prüfbericht der dritten Prüfung, Prüfmappe, Verhaltensuntersuchung), mit Chromium aus dem Markdown gesetzt.
- Prüfung in der Kette: Ändern sich Zahlen oder Protokolle, schlägt die Stufe fehl, bis die PDFs mit `--pdf` neu gebaut sind
  (`docs/downloads/quellen.sha256`). Bauablauf damit: alles → Seite → Konzept → `forschung_bau.py --pdf` → alles.
- `CITATION.cff` auf Stand C umgestellt (stand noch auf v4.6, 28 %, Stand B), mit Zitierhinweis auf die Nummern des Kits.
- Nicht übernommen: Personennamen (Impressum über archicrowd.de), Prüfberichte der ersten und zweiten Prüfung (liegen nicht im Repository;
  Veröffentlichung nach Zustimmung der Prüfenden), englische Fassung (offen).

**Korrektur 82:** `DATENZUGANG.md` und Prüfmappe nannten das Repository „öffentlich“ (Stand 24.10.2026, Korrektur 76). Laut GitHub-Schnittstelle
ist es am 01.11.2026 privat. Text berichtigt („Zugang für Prüfende auf Anfrage“).

**Für die Veröffentlichung (Initiative):** GitHub Pages lässt sich aus der Sitzung nicht einschalten (Schnittstelle über den Proxy gesperrt).
Für ein privates Repository verlangt GitHub Pages einen kostenpflichtigen Plan; die Seite selbst ist dann trotzdem öffentlich. Wege: Repository
öffentlich stellen oder `docs/` in ein eigenes öffentliches Repository übernehmen; Einstellung „Pages → Deploy from a branch → main, /docs“.
Ein DOI über Zenodo setzt ein öffentliches Repository oder ein hochgeladenes Paket voraus.

**Datenquelle:** Ergebnisdateien v4.55. **Wodurch aufgefallen:** Auftrag der Initiative; Korrektur 82 bei der Abfrage der Repository-Einstellungen.

---

### v4.57 — Forschungsseite englisch und international (Hauptfassung), Haushaltstypen je Land

**Art der Änderung: MINOR (neue Ausgabe, neue Spalten in einer Ergebnisdatei), keine geltende Zahl bewegt.** 1. November 2026.

**Anlass:** Auftrag der Initiative (01.11.2026): Das öffentliche Repository `archicrowd/goldenes-drittel` trägt die Forschungsseite; die englische,
inhaltlich internationale Fassung ist die wichtigste. Entwurf der Startseite am 01.11.2026 freigegeben (Titel „The Golden Third“, Abschnitt „Which states?“).

**`modell/verrechnung_haushalte.py`:** zusätzlich `mehr_monat_typen` (alleinstehend, alleinerziehend mit einem Kind, Paar mit einem Einkommen und
zwei Kindern; je 0,5 / 1 / 2 × Durchschnittslohn, OECD Taxing Wages 2024) und `durchschnittslohn` je Land. Die bisherigen Werte bleiben unverändert.
Neue Werte (€ bzw. zł je Monat, 2028, Kaufkraft 2026), Durchschnittslohn: DE 726, FR 276, IT 412, ES 321, PL 1.404 zł (alleinstehend).
Auffällig und geprüft: FR Paar mit einem Einkommen bei 2 × Durchschnittslohn 0 € (Schnittpunkt; 1,9 × +81,5 €, 2,1 × −86,3 €), Ursache Wegfall
des quotient familial; DE Paar bei 2 × +78 € (Ehegattensplitting); FR alleinstehend bei 0,5 × −148 € (prime d'activité, RGDU).

**Forschungsseite neu gegliedert:** englische Hauptfassung im Wurzelverzeichnis von `docs/` (`seite/werkzeuge/forschung_en.py`: Übersicht, Households,
Legacy fund, VAT label, Marginal burden, Reviews, Research kit), deutsche Fassung unter `docs/de/`, gemeinsame Ordner `data/` (vorher `daten/`) und
`downloads/`. Englisches Kit als PDF (`Research-Kit-Golden-Third.pdf`), `data/figures-to-cite.csv/.json` mit 34 Zahlen (Z01–Z19 wie deutsch, Z20–Z34
je Referenzland: Gewinn Alleinstehende beim Durchschnittslohn, Zuschlag 2028, Gini). Prüfsumme der Quellen umfasst beide Kits. Prüfprotokolle bleiben
deutsch; englische Kurzfassungen je Prüfung auf der Seite (eigene Zusammenfassung, an den Protokollen zu prüfen). Geprüft: 1280 und 390 px ohne
waagrechten Überlauf, keine toten internen Verweise.

**Einschränkung (offen geführt):** Der Anteil „better off“ je Land überträgt die deutsche Lohnverteilung auf den Durchschnittslohn des Landes (Annahme,
wie seit v4.38). Die Länderrechnungen kennen je Haushalt ein Einkommen; Paare mit zwei Einkommen sind nicht gerechnet.

**Veröffentlichung:** Push in `archicrowd/goldenes-drittel` aus der Sitzung abgelehnt (keine Berechtigung der GitHub-App für dieses Repository).
Inhalt von `docs/` als Paket für das Hochladen durch die Initiative.

**Datenquelle:** Ergebnisdateien v4.56; OECD Taxing Wages 2024 (Durchschnittslöhne, schon in `heute_laender`). **Wodurch aufgefallen:** Auftrag der Initiative.

---

### v4.58 — Prüfstand auf der Forschungsseite, Prüfprogramm für die Nachprüfung v4.42 → v4.58; Korrektur 83

**Art der Änderung: PATCH (Ausweis), keine Zahl bewegt.** 1. November 2026.

**Anlass:** Rückmeldung einer von der Initiative veranlassten Durchsicht der Forschungsseite (01.11.2026). Geprüft wurde jede Aussage gegen
Repository und Seite:

| Aussage der Rückmeldung | Befund | Umsetzung |
|---|---|---|
| Die Prüfungen erfassen v4.42, die Seite zeigt v4.57 | trifft zu | Prüfstand auf Übersicht, Prüfungsseite und Kit (deutsch und englisch); Liste der Änderungen seit v4.42 mit bewegter Zahl; Prüfprogramm `projekt/Pruefprogramm-Delta-v4.42-v4.58.md` |
| Das Korrekturlog steht bei 81 | die Seite nannte 81, vergeben sind 82 | Korrektur 83; Zahl der Korrekturen und der Stufen (68 → 69) wird jetzt gelesen, nicht geschrieben |
| Die Fondsspitze sei 148,1 % (2055) statt 149,6 % (2056), also geändert | trifft nicht zu: 149,6 % war der Fonds der zehn Staaten bis v4.19; `fonds_geltend.json` ist seit v4.42 unverändert (`git diff --quiet`) | im Prüfprogramm als „nicht nachzuprüfen“ ausgewiesen; ebenso Netz 9,63 %, `haushalte33`, Rentnerregel E |
| Staaten außerhalb Europas seien neu im Modell | trifft nicht zu: sie stehen nur als Beispiel im Text „Which states?“ | Satz ergänzt: nicht gerechnet, Index nur als möglicher Maßstab |
| Meta-Descriptions fehlen | trifft nicht zu (jede Seite hat eine) | – |
| Sitemap, Tags, Zitationsdatei fehlen | trifft zu | `sitemap.xml`, `robots.txt`, `CITATION.cff`, `.zenodo.json` im Wurzelverzeichnis der Seite; Tags im öffentlichen Repository |
| Repository-Beschreibung und Topics leer, Search Console | trifft zu; aus der Sitzung nicht einstellbar (Schnittstelle gesperrt) | Aufgabe der Initiative (P9) |
| Commits des öffentlichen Repositorys mit Autor „Claude“ | trifft zu | ab v4.58 Autor „Initiative 28:28“ (Projektregel Autorschaft); bestehender Commit bleibt (keine Umschreibung der Geschichte) |
| Die Seite nenne nur die Antworten, nie die Kritik | teilweise: der Prüfbericht der dritten Prüfung liegt als PDF vor; die Berichte 1 und 2 fehlen | unverändert offen (Zustimmung der Prüfenden) |
| „Drei unabhängige Prüfungen“ im Prüfprotokoll gegen „im Auftrag der Initiative“ auf der Seite | die Seite und die Repository-Texte nennen die Prüfungen nirgends „unabhängig“; das Wort stammt aus Unterlagen außerhalb des Repositorys | Prüfprogramm Abschnitt 5: „unabhängig in der Ausführung“ nur nach Klärung personeller und organisatorischer Verbindungen |

**Neu:** In `seite/werkzeuge/forschung_bau.py` stehen `GEPRUEFT` (v4.42), `SEIT_PRUEFUNG` (deutsch; englisch `SINCE_REVIEW` in `forschung_en.py`,
gleiche Länge geprüft), `KORREKTUREN` und `STUFEN`.

**Korrektur 83:** siehe Tabelle.

**Tags nicht übertragen (offen):** Der Push von Tags wird über den Proxy der Sitzung abgebrochen („remote end hung up“), in beiden Repositorys. `git ls-remote` zeigt auf GitHub nur wenige alte Tags; die Tags der Versionen dieser Sitzungen liegen nur lokal. Die frühere Annahme, Tags würden „still“ übertragen, war falsch. Die Initiative legt die Tags bzw. Releases über die Weboberfläche an (mindestens v4.58 im öffentlichen Repository, Voraussetzung für Zenodo).

**Datenquelle:** Logbuch Band II und III, `git diff 43f7888 HEAD`. **Wodurch aufgefallen:** Rückmeldung vom 01.11.2026, Gegenprobe.

---

### v4.59 — Archiv auf Zenodo: DOI der Forschungsseite

**Art der Änderung: PATCH (Ausweis), keine Zahl bewegt.** 1. November 2026.

**Anlass:** Die Initiative hat am 01.11.2026 Zenodo mit `archicrowd/goldenes-drittel` verbunden und das Release `v4.58.1` angelegt (Inhalt wie
Release `4.58`, Commit `2ef3b79`, Modellstand v4.58). Zenodo vergab den Concept-DOI **10.5281/zenodo.23855733** (zeigt immer auf die neueste
Fassung) und den DOI der Fassung **10.5281/zenodo.23855734**. Quelle: Badge-Seite von Zenodo (Bildschirmfoto der Initiative); aus der Sitzung
nicht abrufbar (zenodo.org über den Proxy gesperrt). Die Zuordnung „…734 = Fassung v4.58“ folgt aus der Anzeige „DOI“ neben dem Ziel des
Badges „…733“ (Annahme nach dem üblichen Aufbau von Zenodo; an der Quelle zu prüfen).

**Geändert:** `DOI_KONZEPT` und `DOI_ARCHIV` in `forschung_bau.py`; Zitiervorschlag (deutsch, englisch) mit DOI und dem Titel des Zenodo-Eintrags;
Kit und Kontaktabschnitt nennen das Archiv; `CITATION.cff` der Seite mit `doi`; Badge im README des öffentlichen Repositorys.

**Datenquelle:** Zenodo (Bildschirmfoto). **Wodurch aufgefallen:** Schritt der Veröffentlichung (P9).

---

### v4.60 — Working Paper (Entwurf, englisch) aus den Ergebnisdateien

**Art der Änderung: MINOR (neue Ausgabe der Kette), keine Zahl bewegt.** 1. November 2026.

**Anlass:** Auftrag der Initiative (01.11.2026): Working Paper als Anker für Zitate, nach dem Archiv des Forschungs-Kits auf Zenodo (v4.59).

**Neu `dokumente/werkzeuge/working_paper_bau.py` → `dokumente/working-paper/Golden-Third-Working-Paper.html/.pdf`** (10 Seiten A4, Stufe der
Kette nach der Forschungsseite; PDF-Stand über `quellen.sha256` wie bei der Seite). Gliederung: Abstract; 1 Einleitung; 2 Vorschlag; 3 Modell und
Daten; 4 Ergebnisse (Haushalte in fünf Ländern, Gini, OECD-Abgleich, Mikrosimulation DE und Rentner, Netz und Dividende, Fonds, Mehrwertsteuer,
Grenzbelastung); 5 Empfindlichkeit (Weitergabe, Fondszins, Zins × Wachstum, Ausweichen, Inanspruchnahme); 6 Verhaltenswirkungen (qualitativ);
7 Grenzen; 8 Prüfungen und Korrekturen; 20 Quellen; Anhang Z01–Z34. Alle Zahlen aus den Ergebnisdateien über `forschung_bau`/`forschung_en`.
Literatur nur aus der Quellenliste der Verhaltensuntersuchung (am 24.10.2026 an Zusammenfassung oder Volltext geprüft) und amtlichen Datenquellen.

**Beim Gegenlesen berichtigt (vor dem Commit, keine Korrektur im Sinne des Logbuchs):** „Dividende 354 € nach Finanzierung des Bodens“ war falsch –
der Faktor `topf` (0,948) verteilt denselben Betrag neu, weil Kinder 80 % statt 50 % erhalten; „re-implemented the core independently“ ersetzt
durch „in their own code“ (Bezeichnung der Prüfungen, v4.58); Aussage zur Sichtbarkeit von Steuern (Chetty, Looney, Kroft 2009) auf den Befund
begrenzt, Übertragung auf das Label als ungeprüft gekennzeichnet.

**Status:** Entwurf zur Durchsicht durch die Initiative; nicht auf der Seite und nicht auf Zenodo. JEL-Codes und Schlüsselwörter sind Vorschlag.

**Datenquelle:** Ergebnisdateien v4.59. **Wodurch aufgefallen:** Auftrag der Initiative.

---

### v4.61 — Working Paper: Ziele des Projekts und Bewertung an den Zielen

**Art der Änderung: MINOR (Text der Ausgabe), keine Zahl bewegt.** 2. November 2026.

**Anlass:** Rückfrage der Initiative (02.11.2026): „Warum schreibst du kaum über die Intentionen des Projekts: Steuergerechtigkeit,
Generationengerechtigkeit, Meisterung des Klimawandels und der digitalen Transformation der Arbeitswelt?“ Befund: Der Entwurf v4.60 beschränkte
sich auf die Kostenrechnung; die Ziele fehlten, und damit die Prüfung, ob die Regeln sie erreichen. Für eine wissenschaftliche Arbeit falsch herum.

**Neu im Working Paper (jetzt 12 Seiten):** Abschnitt 2 „Objectives“ (vier Ziele als normative Setzung der Initiative, in ihrer eigenen
Begründung nach der Webseite); Abschnitt 7 „Assessment against the objectives“ mit Tabelle 11 (Ziel, Regeln, Kennzahl, nicht abgedeckt) und
Tabelle 12 (Dividende 2060 in Beschäftigungs- und Automatisierungsszenarien, `dynamik33.json`). Benannte Zielkonflikte: Erfolg beim Klima verkleinert
die Dividende späterer Jahrgänge; Tilgung der Altlasten belastet heutige Rentner über dem Grundbedarf; Gleichbehandlung der Einkommensarten senkt
die Grenzbelastung hoher Löhne (100.000 €: 53,1 → 39,1 %; 250.000 €: 44,3 → 40,0 %). Quantitativer Kernbefund zur Digitalisierung: Verschiebung von
3 BIP-Punkten von Arbeit zu Kapital bis 2060 kostet heute 0,64 % BIP Aufkommen, im neuen System +0,33 % (Annahmen aus `dynamik33.toml`).
Nicht abgedeckt und so ausgewiesen: Emissionswirkung der Regeln, Generationenbilanz nach Jahrgängen, Plattformaufkommen. Abstract, Einleitung
und Gliederung angepasst; Quellen Acemoglu (2024) und Filippucci, Gal, Schief (2024) aus `dynamik33.toml` ergänzt.

**Beim Gegenlesen berichtigt:** „marginal burden falls most at the top“ (falsch: bei 250.000 € nur 44,3 → 40,0 %); „removes the legacy from cohorts
born after the late 2060s“ (unbelegt) ersetzt durch „taxpayers after 2098“.

**Datenquelle:** Ergebnisdateien v4.60; Webseite Stand C (Begründung der Ziele). **Wodurch aufgefallen:** Rückfrage der Initiative.

---

### v4.62 — Working Paper: Klima und Mehrwertsteuer-Label als wirtschaftlicher Anreiz statt Kontrolle

**Art der Änderung: MINOR (Text der Ausgabe), keine Zahl bewegt.** 2. November 2026.

**Anlass:** Auftrag der Initiative (02.11.2026): „Kein 5. Thema, aber etwas mehr zum Climate Change und dem Labelsystem als Steuerungsinstrument
in die Nachhaltigkeit. Wirtschaftlicher Anreiz statt Kontrolle.“

**Neu im Working Paper:** Ziel „Climate change“ (Abschnitt 2) mit dem Grundsatz Anreiz statt Kontrolle (Aufsicht über die Zertifizierer, nicht
über jedes Produkt). Abschnitt 7 „Climate: incentive instead of control“: CO₂-Preis (ETS2 als Aufkommenspfad), Sonderstufe 33 % (im Modell
Verbrenner-Fahrzeuge, Tabak, Alkohol; Verbreneranteil 80 % → 10 % 2035, Annahme aus `projektion33.toml`), Tabelle 13 mit dem rein mechanischen
Preissignal der Sätze (gleicher Nettopreis: A gegen B −5,1 %, Sonderstufe +13,7 %; gleicher Endpreis: Erlös des Anbieters B → A +5,4 %). Belege mit
Einordnung der Stärke: Chetty/Looney/Kroft 2009; Potter u. a. 2021 (60 von 76 Vergleichen zugunsten des Labels, viele Studien mit unklarem oder hohem
Verzerrungsrisiko; Zitat am Repositorium der Universität Nottingham geprüft); Dranove/Jin 2010; Benzarti u. a. 2020; Mildenberger u. a. 2022.
Rechtsrahmen offen benannt: Richtlinie (EU) 2022/542 erlaubt höchstens zwei ermäßigte Sätze ab 5 % und einen niedrigeren (Inhalt nach BDO,
Zusammenfassung der Ratseinigung vom 7.12.2021, Sekundärquelle), das Label hat drei Sätze unter der Standardklasse; anbieterbezogene Sätze und
Neutralitätsgrundsatz (EuGH C-515/20, Sekundärquelle); dieselbe Richtlinie erlaubt ermäßigte Sätze für Solaranlagen und beendet ermäßigte Sätze für
fossile Brennstoffe ab 2030. Nicht gerechnet und so ausgewiesen: Nachfragewirkung des Labels für die geltenden Sätze (die Nachfrageprüfung
`nachfrage.toml` stammt aus Stand B, v3.32, mit anderen Sätzen) und die Emissionswirkung.

**Beim Gegenlesen berichtigt:** „fossile Brennstoffe in der Sonderstufe“ war nicht belegt (das Modell führt dort Verbrenner-Fahrzeuge, Tabak,
Alkohol).

**Datenquelle:** Ergebnisdateien v4.61; `projektion33.toml`; Quellen wie genannt. **Wodurch aufgefallen:** Auftrag der Initiative.

---

### v4.63 — Working Paper veröffentlicht (Forschungsseite, Kit, Archiv)

**Art der Änderung: PATCH (Ausgabe), keine Zahl bewegt.** 2. November 2026.

**Anlass:** Freigabe der Initiative (02.11.2026): „Du kannst das Working Paper so veröffentlichen.“

**Geändert:** Kennzeichnung „draft“ im Working Paper entfernt („Working paper · for discussion“). `forschung_bau.py` kopiert
`dokumente/working-paper/Golden-Third-Working-Paper.pdf` nach `docs/downloads/`; Prüfsumme der Seite enthält die Text-Prüfsumme des Papiers (ändert
sich das Papier, schlägt die Stufe der Seite fehl). Verweise auf Übersicht, Forschungs-Kit und Kontaktabschnitt (englisch und deutsch); `.zenodo.json`
nennt das Papier. Bauablauf damit: alles → Seite → Konzept → `working_paper_bau.py --pdf` → `forschung_bau.py --pdf` → alles.

**Archiv:** Das Papier gelangt mit dem nächsten Release des öffentlichen Repositorys in das Zenodo-Archiv (neuer DOI der Fassung unter dem
Concept-DOI). Ein eigener DOI als „Publication / Working paper“ setzt einen eigenen Zenodo-Eintrag voraus (Hochladen durch die Initiative).

**Datenquelle:** Ergebnisdateien v4.62. **Wodurch aufgefallen:** Freigabe der Initiative.

---

### v4.64 — Prüfprogramm der Nachprüfung auf v4.63 erweitert; Release v4.63 geprüft

**Art der Änderung: PATCH (Dokument), keine Zahl bewegt.** 2. November 2026.

**Anlass:** Auftrag der Initiative (02.11.2026): „Prüfe und mach weiter.“

**Geprüft:** Release `v4.63` im öffentlichen Repository auf dem richtigen Stand (Commit `6d6d4cc` der Seite, mit Working Paper); der DOI der neuen
Fassung ist aus der Sitzung nicht abrufbar (zenodo.org gesperrt) und wird bei der Initiative erfragt. Die Seite selbst ist aus der Sitzung nicht
erreichbar (github.io über den Proxy gesperrt).

**Prüfprogramm** umbenannt in `projekt/Pruefprogramm-Delta-v4.42-v4.63.md` (Register nachgezogen): Vergleichsbasis `43f7888` → `f8fc0f3`; Liste
der unveränderten Ergebnisdateien neu maschinell geprüft und erweitert (`dynamik33`, `ausweichen33`, `preisniveau33`, `mwst_verteilung` unverändert);
D4 um `weitergabe_sensitivitaet.json` ergänzt (geändert in v4.46/v4.51/v4.52/v4.54, im Working Paper Tabelle 8 verwendet); neuer Prüfpunkt D9
Working Paper (Aussagen über die Zahlen hinaus: Bewertung an den Zielen, Label und EU-Recht, Literatur, Vergleich der effektiven Belastung);
Hinweis auf fehlende Tags auf GitHub (Commit-Kennungen maßgeblich); Zahlen während der Prüfung eingefroren.

**Datenquelle:** `git diff 43f7888 f8fc0f3`. **Wodurch aufgefallen:** Auftrag der Initiative.

---

### v4.65 — Nachprüfung: Zwischenstand beantwortet (B25–B29); Webseite (Wortmarke, Working Paper, Prüfstand); Korrektur 84

**Art der Änderung: PATCH (Ausweis), keine Zahl bewegt.** 2. November 2026.

**Anlass:** Prüfbericht des Kulturvereins Ribbeck e.V., Abschnitt 10 „Nachprüfung der Änderungen v4.42 → v4.63“, Zwischenstand vom 2.11.2026
(übermittelt durch die Initiative; abgelegt als `beitraege/kvribbeck-2028/pruefung4/PRUEFBERICHT-2026-11-02.md`, E-Mail-Adresse und Kontoname
entfernt). Bestanden: D1 (Raster Zins × Wachstum 84/84, Zinsvarianten 30/30, Beschlussbeitrag Abweichung 0) und D2 (Grenzbelastung 77/77). Offen:
D3–D7, D9. Freigabe der Initiative für das Webseitenpaket nach der Vorschau vom 2.11.2026.

**Antworten auf B25–B29** (`projekt/Stellungnahme-Nachpruefung-2026-11-02.md`):
- B25: `altlasten.json`, `gesamtlast33.json`, `netz33.json`, `regel_boden.json` im Datenordner der Forschungsseite (Quellen von Z01/Z02, Z13–Z16).
- B26: `fondszins.json` je Variante Feld `haushalt_de.zuschlag_de_pct` (15,0 / 16,5 / 18,1 / 19,7; Übergänge 17,9 / 19,4 %); alle übrigen Werte der
  Datei unverändert (maschinell verglichen).
- B27: Versionsfelder auf den Stand der letzten inhaltlichen Änderung (per `git log`): `verrechnung_haushalte` v4.57, `laenderseiten` v4.38,
  `haushalte33` v4.38, `gesamtlast33` v4.46.
- B28/B29: siehe Korrektur 84; keine Releases bis zum Abschluss der Nachprüfung.

**Korrektur 84:** `DATENZUGANG.md`, Prüfmappe, Forschungsseite und Working Paper nannten das Repository „privat, Zugang für Prüfende auf Anfrage“
(Stand 01.11.2026, Korrektur 82). Laut GitHub ist es am 02.11.2026 öffentlich (Seite abgerufen, Kennzeichnung „Public“). Texte berichtigt; der Verweis
steht jetzt als `REPO` an einer Stelle in `forschung_bau.py`.

**Webseite Stand C (`drittel_bau.py`), sechs Sprachen:**
- **Wortmarke als Umriss:** Die Überschrift wurde teilweise beschädigt dargestellt. Ursache nach Nachstellung mit der Originalschrift: Space Grotesk
  enthält eine Ligatur `t_t.liga`, die in „Drittel“ die Querstriche der beiden t verbindet. Die Schriften liegen auf dem Server (`paket_bau.py`), daher
  tritt die Ligatur auf. Die Wortmarke wird jetzt beim Bau aus `seite/werkzeuge/schrift/SpaceGrotesk-Bold.ttf` (SIL OFL 1.1, Lizenz beigelegt) in
  Pfade umgerechnet; seitenweit `font-variant-ligatures:no-common-ligatures` (auch Kopfzeile). Am Fehlerbild der Initiative nicht bestätigt (kein
  Bildschirmfoto); Annahme.
- **Verweise:** zwei Kacheln „Working Paper“ und „Forschung und Prüfung“ im Abschnitt „Offen entwickelt“; im Methodik-Absatz Forschungsseite, DOI und
  Prüfstand (bis v4.42 geprüft, Nachprüfung läuft). Texte FR, IT, ES, PL, EN maschinell übersetzt (gegenzulesen, P3).
- **Datum des Modellstands** aus dem Logbuch statt fest „18. Oktober 2026“ (Teil der Korrektur 84: Datum blieb seit v4.8 stehen).
- Nicht geändert: Sperre für Suchmaschinen (Entscheidung der Initiative offen).

**Nicht veröffentlicht:** der Prüfbericht selbst (Überschrift „Drei unabhängige Prüfungen“; Bezeichnung der Prüfungen offen, Prüfprogramm Abschnitt 5).

**Datenquelle:** Prüfbericht vom 2.11.2026; GitHub (Sichtbarkeit); Space Grotesk (github.com/floriankarsten/space-grotesk). **Wodurch aufgefallen:**
Prüfbericht; Hinweis der Initiative auf die beschädigte Überschrift.

---

### v4.66 — Prüfungen durchgängig als interne Prüfungen bezeichnet; Prüfbericht der Nachprüfung veröffentlicht

**Art der Änderung: PATCH (Ausweis), keine Zahl bewegt.** 3. November 2026.

**Anlass:** Festlegung der Initiative (3.11.2026): „Es sind keine unabhängigen, sondern intern veranlasste Prüfungen. Hierfür wird ein anderes LLM
eingesetzt. Der Kulturverein ist dabei irrelevant, da er nicht selbst handelt. Für die Berichtsführung sollten wir also am besten von internen
Prüfungen sprechen, auch wenn die Prüfberichte diesen benennen.“ Die Initiative hatte die Prüfungen schon vorher als intern veranlasst bezeichnet;
die Rückfrage nach einer Verbindung zwischen Prüfenden und Initiative (v4.58, v4.65) war damit überflüssig.

**Geändert (ein Begriff überall):** „interne Prüfung, von der Initiative veranlasst und mit einem anderen KI-Modell durchgeführt als dem, mit dem
die Rechnung entwickelt wurde“ statt „im Auftrag der Initiative“:
- Webseite, sechs Sprachen (Methodik-Absatz, Prüfstand; Ersatz im fertigen Text, `drittel_bau.PRUEF_ALT_NEU`; FR, IT, ES, PL, EN maschinell übersetzt).
- Forschungsseite deutsch und englisch (Übersicht, Prüfungsseite mit Einordnung „Prüfberichte tragen teils andere Bezeichnungen, etwa ‚unabhängig‘;
  maßgeblich ist diese Einordnung“, Kit, Zenodo-Beschreibung).
- Working Paper (Abschnitte 1 und 10: „internal reviews … not independent reviews“).
- Konzept (Abschnitt 8, Mikrosimulation: „interne Prüfrechnung“, ohne Vereinsnamen), `KENNZAHLEN.md`, Prüfprogramm Abschnitt 5, Stellungnahme zur
  Nachprüfung Abschnitt 3.
- Anschreiben an den Beirat (außerhalb des Repositorys) neu erzeugt.

**Veröffentlicht:** Prüfbericht der Nachprüfung (Zwischenstand 2.11.2026) als PDF auf der Prüfungsseite; er enthält auch die erste bis dritte Prüfung.
Damit ist der offene Punkt „Prüfberichte 1 und 2 nach Zustimmung“ erledigt.

**Datenquelle:** Festlegung der Initiative. **Wodurch aufgefallen:** Rückmeldung der Initiative zu v4.65.

---

### v4.67 — Nachhaltigkeitsziele: Armutsquote (SDG 1.2) und untere 40 % (SDG 10.1) gerechnet; Pestizide und Dünger in der Sonderstufe; Korrektur 85

**Art der Änderung: MINOR (neue Prüfrechnung, Beschluss zur Sonderstufe ohne Rechenwirkung), keine geltende Zahl bewegt.** 4. November 2026.

**Anlass:** Auftrag der Initiative (4.11.2026) nach der Durchsicht der 17 UN-Ziele: Pestizide und Kunstdünger ausdrücklich in die Sonderstufe 33 %;
weg von Europa hin zu einem internationalen Modell für Staaten, die Standards sichern; Armutsquote nach Indikator 1.2 und globale Teilziele
(10.c, 17.2) betrachten. Arbeitspapier: `projekt/Nachhaltigkeitsziele-und-internationales-Modell-2026-11-04.md`.

**Neu `modell/sdg_kennzahlen.py` (+ `.toml`) → `daten/aggregate/sdg_kennzahlen.json`** (Stufe nach `gini.py`): Verfahren wie `gini.py`; Ausweis
amtliche Quote 2025 × Verhältnis neu/heute der Rekonstruktion. Ergebnis 2028, Rentnerhaushalte unverändert (Hauptvariante): Armutsquote relativ
DE 16,1 → 16,7 %, FR 16,3 → 14,7, IT 18,6 → 14,3, ES 19,5 → 13,4, PL 13,2 → 8,0 %; verankert an der heutigen Grenze überall niedriger
(DE 10,5–13,1 %). Untere 40 % gegen alle: DE +27/+28 gegen +18 %, FR +10/+11 gegen +10 %, IT +32 gegen +20, ES +30/+31 gegen +15, PL +36 gegen
+20 %. Amtliche Quoten 2025 aus Eurostat ilc_li02 über eupublicdata.eu (Sekundärquelle; Eurostat aus der Sitzung nicht erreichbar).
Befund: In Deutschland steigt die relative Armutsquote, weil unveränderte (tatsächlich verlierende) Rentnerhaushalte unter den steigenden Median
fallen – Schwachstelle der Rentnerregel E für SDG 1.

**Sonderstufe:** Konzept und Working Paper nennen chemische Pflanzenschutzmittel und mineralische Dünger ausdrücklich. Wirkung nur beim
privaten Kauf und bei Betrieben ohne Vorsteuerabzug; für die Landwirtschaft eine Lenkungsabgabe nach dänischem Vorbild als offener Vorschlag.
Keine Rechnung bewegt (Anteil am Konsum der Haushalte klein, nicht beziffert).

**Korrektur 85:** Working Paper (v4.62 bis v4.66), Abschnitt 7: „Sonderstufe im Modell: Verbrenner-Fahrzeuge, Tabak, Alkohol“; beim Gegenlesen in
v4.62 als „Kraftstoffe nicht belegt“ eingeordnet. Richtig: `projektion33.py` führt Kraftstoffe in der Sonderstufe (Konzept ebenso). Text berichtigt.
Ebenso berichtigt (nur Gesprächsstand, nicht im Repository): Teilziel 10.c betrifft Kosten von Rücküberweisungen, nicht die Ungleichheit zwischen
Staaten.

**Datenquelle:** EU-SILC-Dezile wie `gini.py`; Eurostat ilc_li02 (Sekundärquelle); IVA Pflanzenschutzmarkt 2024 (Verbandsangabe);
TemaNord 2025:523; UN, Ziel 17; OECD (April 2026). **Wodurch aufgefallen:** Auftrag der Initiative; Korrektur 85 beim Nachsehen der Sonderstufe.

---

### v4.68 — Rentner: Varianten zur Regel E im Entwicklungsmodus (Kürzung in Stufen des Grundbedarfs)

**Art der Änderung: MINOR (neue vorläufige Prüfrechnung), keine geltende Zahl bewegt.** 4. November 2026.

**Anlass:** Auftrag der Initiative (4.11.2026), Entwicklungsmodus: Verbesserungen nur vorläufig; Mechanismus optimieren, keine neuen Abgaben oder
Sonderregeln; Rentner mit hohen ungedeckten Erwartungen sollen eher zurücktreten, Rentner mit langen Beitragszeiten und niedrigen Erwartungen
sicher ins Plus kommen; internationale Übertragbarkeit vor nationalen Regeln. Arbeitspapier: `projekt/Rentner-Varianten-2026-11-04.md`.

**Neu `modell/rentner_varianten.py` (+ `.toml`) → `daten/aggregate/rentner_varianten.json`:** Haushaltsmodell von `rentner_kombi.py`, nur die
Kürzungsfunktion geändert: Stufen in Vielfachen des Grundbedarfs G wie der Tarif; aufkommensneutrale Varianten durch Bisektion auf die Entlastung
des Fonds unter E (25,1 Mrd. €, Deutschland 2028). Ergebnisse (Anteil der Rentnerhaushalte mit mehr): E 32 %; ohne Kürzung 67 % (Mittel −3 €);
T (0/15/25/33 % ab 1,5/2/3 G) 52 %, Fonds −1,1 Mrd. €; N1,5/3 neutral 51 %; **N2/3 neutral (0 % bis 2 G, 27,7 % bis 3 G, 55,4 % darüber) 65 %**,
alle Zusagen bis 2 G im Plus, Zusagen über 3 G im Mittel −1.042 € im Monat.

**Nicht gerechnet:** Nominalschutz statt Kürzung (Zeitpfad), Kürzung nach Zusage je Beitragsjahr (Daten fehlen), Boden nach der allgemeinen Regel
statt Grundsicherung, Wirkung auf SDG 1.2 und auf den Kürzungssatz je Staat.

**Datenquelle:** wie `rentner_kombi.py` (EU-SILC 2025, ASID 2023). **Wodurch aufgefallen:** Auftrag der Initiative; Befund v4.67 (Armutsquote DE
steigt wegen Rentnern).

---

### v4.69 — Rentner: Kürzung nach Zusage je Versicherungsjahr (Entwicklungsmodus)

**Art der Änderung: MINOR (neue vorläufige Prüfrechnung), keine geltende Zahl bewegt.** 4. November 2026.

**Anlass:** Auftrag der Initiative (4.11.2026): Variante „Kürzung nach Zusage je Beitragsjahr“ vertiefen, Narrativ und Rechnung.

**Neu `modell/rentner_beitragsjahre.py` (+ `.toml`) → `daten/aggregate/rentner_beitragsjahre.json`:** Regel B: Freibetrag
F = min(Jahre, V)/V × f × G, Kürzung auf den Teil über F (ein Satz oder s/2 s), Satz neutral zur Entlastung des Fonds unter E (25,1 Mrd. €).
Versicherungsjahre zugeschätzt (Annahme), kalibriert an Rentenversicherungsbericht 2025 (BT-Drs. 21/3080, Übersichten A 3.1/A 3.2, Bestand
31.12.2024; maschinell aus dem PDF gelesen, an der Quelle zu prüfen): Anteile unter 40 / 40–45 / ab 45 Jahren 41,2 / 19,2 / 39,6 %, im Modell
42,0 / 20,4 / 37,6 %; Mittel gegen Gesamtmittel 0,57 / 1,13 / 1,39, im Modell 0,68 / 0,94 / 1,40 (mäßige Anpassung). `rentner_varianten.neu`
um den Parameter `kfun` erweitert (Ergebnis von v4.68 unverändert).

**Bewegte Zahl (vorläufig):** Anteil der Rentnerhaushalte mit mehr: N2/3 65 %; B2/1 V = 45 60 %, V = 40 63 %, V = 35 64 %; B1,5 44 %; B2 59 %;
B2,5 66 % (Satz 58 %). Lange Laufbahn (≥ 40 J.) bis 2 G im Plus: N2/3 98 %, B2/1 96–98 %. **Befund:** In Deutschland gehen lange Jahre und hohe
Renten zusammen; Zusagen über 2 G mit weniger als 35 Jahren betreffen 1 % der Rentner. Das Kriterium Jahre bringt gegenüber N2/3 keinen
Vorteil und kürzt bei gleichen Beiträgen die kürzere Laufbahn (Einzelfall 30 J./45 EP: 120 € unter B2/1 V = 45, 0 unter N2/3). Narrativ-
Vorschlag „Ein Arbeitsleben schützt den doppelten Grundbedarf“ mit Rechnung N2/3; Jahresschutz ab 35 Jahren als Option für Systeme mit
hohen Zusagen je Jahr. Arbeitspapier `projekt/Rentner-Varianten-2026-11-04.md`, Abschnitt „Vertiefung“.

**Datenquelle:** wie v4.68; Rentenversicherungsbericht 2025; WD 6 - 3000 - 045/26; Antwort der Bundesregierung (Juni 2026, Arbeitsnummer 240,
Sekundärfundort). **Wodurch aufgefallen:** Auftrag der Initiative.

---

### v4.70 — Rentner: Beispielrechner zur Variante N2/3 und Erzählungen im Vergleich (Entwurf)

**Art der Änderung: PATCH (Darstellung), keine Zahl bewegt.** 5. November 2026.

**Neu `seite/entwurf/rentner-n23/rechner.html`:** Beispielrechner „Ein Arbeitsleben schützt den doppelten Grundbedarf“: Kürzung der Zusage unter
N2/3 (0 % bis 2 G, 27,7 % bis 3 G, 55,4 % darüber) mit Vergleich zu E und Jahresschutz ab 35 Jahren (B2/1, 27,5 / 55,1 %); G frei wählbar
(Deutschland 1.029 € im Monat, Kaufkraft 2026); Beispielfälle wie v4.69; Modellmittel je Zusagegruppe aus `rentner_varianten.json`. Zeigt nur
die Kürzung, nicht das Haushaltsnetto (im Text vermerkt). Daneben die vier Erzählungen E, N2/3, B, T mit Rechnung, Anteil im Plus und Schwäche.
Veröffentlicht als privates Artifact (Entwurf).

**Datenquelle:** `daten/aggregate/rentner_varianten.json`, `rentner_beitragsjahre.json`. **Wodurch aufgefallen:** Auftrag der Initiative.

---

### v4.71 — Rentner: Option ab 35 mit Sockel (BS35), Rechner nachgeführt (Entwicklungsmodus)

**Art der Änderung: MINOR (Prüfrechnung erweitert), keine geltende Zahl bewegt.** 5. November 2026.

**Anlass:** Frage der Initiative nach der international besten Lösung. Befund der Durchsicht: Ohne Sockel kürzt die Option ab 35 niedrige Renten
nach kurzer Laufbahn (10 J., 1 G: 121 € im Monat).

**Änderung `modell/rentner_beitragsjahre.py` (+ `.toml`):** Parameter `sockel` (F = max(Sockel × G; Jahresfreibetrag)); Varianten BS35 und BS40;
Kennzahl „kurze Laufbahn bis 1,5 G“; Einzelfall 10 J./1 G. **Bewegte Zahl (vorläufig):** BS35 64,5 % mit mehr (gleich B2/1-35), Satz 27,5 /
55,1 %; Einzelfall 10 J./1 G: 0 statt 121 €. Der Sockel ändert die Summen in Deutschland nicht (Zuschätzung der Jahre aus der Höhe, Annahme).
Rechner `seite/entwurf/rentner-n23/rechner.html`: Vergleichszeile und Erzählkarte auf BS35, Beispielfall 10 J. ergänzt.

**Datenquelle:** wie v4.69. **Wodurch aufgefallen:** eigene Durchsicht bei der Antwort auf die Frage der Initiative.

---

### v4.72 — Rentnerregel BS35 als internationale Grundversion beschlossen (ersetzt Regel E); alles durchgerechnet; Armutsquote aus der Mikrosimulation

**Art der Änderung: MINOR (Beschluss, geltende Zahlen bewegt).** 5. November 2026.

**Beschluss der Initiative (5.11.2026):** Die Option ab 35 mit Sockel (BS35, v4.71) wird Grundversion und ersetzt Regel E (v4.26). Regel: Freibetrag
F = max(1 G; min(Versicherungsjahre, 35)/35 × 2 G), G = Grundbedarf des Staates (DE 1.029 € je Person und Monat, Kaufkraft 2026); Kürzung 27,5 %
von F bis F + 1 G, 55,1 % darüber; eigene Vorsorge ungekürzt; Boden heutige Grundsicherung (1.083 / 1.632 €) wie bisher. Die Sätze sind die
neutralen aus v4.71 (gleiche Entlastung des Fonds in Deutschland wie E); eine Obergrenze des oberen Satzes ist nicht beschlossen (offen, R15).

**Umsetzung:**
- `haushalte33.toml`: `rente_regel` = BS35, `rente_regel_e` zum Vergleich, `rente_jahre` (Zuschätzung der Versicherungsjahre, Annahme, v4.69:
  J = 44 + 11,5 · ln(Zusage/21.865 €) + 7 · ε, begrenzt 0–50). `haushalte33.py`: `kuerzung_bs35`, `jahre_zu`; Fallrechnungen mit 45 Jahren.
- `mikro_rentner_de.py`: eigener Zufallsstrom ε je Rentnerhaushalt (Seed 7; Ziehung sonst unverändert), Kürzung mit zugeschätzten Jahren.
- `rentner_kombi.py`: Variante BS35 als geltende (letzte) Variante; Übertrag in den Fonds geprüft (effektiver Satz 6,95 % wie E, Boden unverändert);
  neu 400 Paare (Zusage relativ, Jahre) für die Staaten. `rentner_beitragsjahre.py` prüft, dass Sätze und Kalibrierung in `haushalte33.toml` stimmen.
- `kuerzung_laender.py`: Kürzungssatz je Staat mit BS35 aus den 400 Paaren (Annahme: Verteilung von Zusagen und Jahren wie DE);
  `altlasten.toml [kuerzung_staat]` übertragen.
- `mikro_de.py`: neu Block `armut` (SDG 1.2 relativ und verankert, getrennt nach Rentnern und Erwerbsfähigen; SDG 10.1).
- Texte: KENNZAHLEN.md, Konzept (`konzept33-bau.js`, neu gebaut, `pruefe_konzept.py` 0 Fehler), Webseite in sechs Sprachen (`v48_texte.py`,
  `stand_texte.py`), Forschungsseite DE/EN, Working Paper, Beispielrechner (BS35 als Grundversion).

**Bewegte Zahlen (2028, Kaufkraft 2026):**

| Größe | bis v4.71 (E) | v4.72 (BS35) |
|---|---|---|
| Rentnerhaushalte mit mehr (`rentner_kombi`) | 32,2 % | **64,5 %** |
| Rentnerhaushalte, Mittel; Fünftel | −121 €; +24 / +3 / −30 / −131 / −478 | −116 €; +30 / +46 / +14 / −76 / −599 |
| Mikrosimulation: alle Haushalte / Personen mit mehr | 69,3 / 76,7 % | **78,6 / 83,6 %** |
| Mikrosimulation: Rentnerhaushalte mit mehr (Mittel) | 31,5 % (−127 €) | 62,9 % (−125 €) |
| Kürzungssatz je Staat (Auswahl) | DE 6,95 · FR 7,93 · IT 7,71 · ES 6,76 · PL 5,38 · AT 9,39 · LU 12,06 · BG 2,64 % | DE 6,95 · FR 9,35 · IT 8,76 · ES 6,54 · PL 4,00 · AT 14,23 · LU 29,60 · BG 0,96 % |
| Fonds der 30: Beitrag / Zuschlag / Spitze | 5,17 % BIP / 15,5 % / 148,1 % | 5,15 % / 15,4 % / 147,5 % |
| Z 2028 (Klubschnitt) | 9,42 % BIP | 9,35 % BIP |
| Zuschlag 2028 nach Verrechnung DE / FR / IT / ES / PL | 15,0 / 21,3 / 22,3 / 18,3 / 13,5 % | 15,0 / 21,0 / 22,0 / 18,4 / 13,7 % |
| Gesamtlast A / B | 38,70 / 42,80 % BIP | 38,68 / 42,78 % BIP |
| Armutsquote DE (Mikrosimulation, Modell heute 18,3 %) relativ / verankert | 18,1 / 12,6 % | 18,1 / 12,5 % |
| davon Rentner (heute 22,3 %) relativ / verankert | 30,8 / 20,8 % | 30,3 / 20,3 % |
| untere 40 % gegen alle (Äquivalenzeinkommen) | +13,2 / +10,8 % | +13,6 / +10,8 % |

Die Spalte E der Armutsquote ist mit dem Fonds von v4.72 gerechnet (Lauf mit `rente_regel_e`, nicht abgelegt).

**Befunde:**
1. In Deutschland wechselt die Last innerhalb der Rentner nach oben (oberes Fünftel −599 statt −478 €); der Fonds erhält gleich viel.
2. Zwischen den Staaten verschiebt BS35 die Last zu Staaten mit hohen Zusagen gegenüber ihrem Grundbedarf (LU, AT, FR, IT, FI, NO) und entlastet
   Staaten mit niedrigen (BG, LV, HU, RO, PL). Mit der Verrechnung steigt deshalb der Zuschlag in ES und PL leicht. LU 29,6 % aller Zusagen ist ein
   Grenzfall (mittlere Zusage fast fünffacher Grundbedarf; COFOG-Mittel, Annahme); die Annahme gleicher Verteilung wie DE trägt dort nicht.
3. **SDG 1.2:** Die relative Armutsquote der Rentner steigt auch unter BS35 (22,3 → 30,3 %), weil der Median mit den Erwerbseinkommen steigt und der
   Boden der Rentner (Grundsicherung) unter der neuen Schwelle liegt. Die Kürzungsregel trifft die Mitte und die Spitze, nicht die Schwelle; der
   Hebel für SDG 1.2 ist der Boden (offen, Variante „Boden nach der allgemeinen Regel“). Verankert sinkt die Quote.
4. Die Rentner anderer Staaten sind nicht als Haushalte gerechnet; ihre Wirkung ist nur über den Kürzungssatz je Staat erfasst.

**Datenquelle:** wie v4.69 (EU-SILC 2025, ASID 2023, Rentenversicherungsbericht 2025, Zuschätzung Annahme); COFOG wie v4.37.
**Wodurch aufgefallen:** Beschluss der Initiative.

---

### v4.73 — Staatenauswahl nach Rechtsstaatlichkeit und UN-Grundlagen: erste Durchsicht und Entscheidungsvorlagen (Vorbereitung)

**Art der Änderung: MINOR (neue Prüfrechnung), keine geltende Zahl bewegt.** 7. November 2026.

**Anlass:** Auftrag der Initiative (7.11.2026): Umstrukturierung der Staatenauswahl anhand von Rechtsstaatlichkeit, Ausrichtung an den
UN-Übereinkommen, der UN-Charta und den Nachhaltigkeitszielen; Vorbereitungen und Entscheidungsvorlagen.

**Neu `modell/staatenauswahl.py` (+ `.toml`) → `daten/aggregate/staatenauswahl.json`:** 44 Staaten (30 des Fonds, 14 außerhalb Europas) mit WJP
Rule of Law Index 2025, SDG Index 2026, UN-Mi 2026 (SDSN) und Zahl der ratifizierten sieben Kernabkommen (ICESCR an der UN Treaty Collection
geprüft, übrige eigene Kenntnis); alles maschinell gelesen, an der Quelle zu prüfen. Stufen nach Vorschlagsschwellen 0,75 / 0,66 / 0,55; Fonds
für Auswahlen aus den 30 nach dem Verfahren von `fonds_klub.py` (Kontrolle: alle 30 = geltender Fonds).

**Bewegte Zahl (vorläufig, kein Beschluss):** Kern 17 (12 des Fonds, dazu AU, CA, JP, NZ, UK), Teilnahme 15, Partner 6, unter Partnerschwelle 1 (HU),
ohne WJP-Wert CH, IS, Kernabkommen nicht erfüllt BW, SG, US. Fonds ohne die sechs Staaten unter 0,66 (5,7 % des BIP der 30): 5,19 % BIP /
Zuschlag 15,5 % (geltend 5,15 / 15,4); nur Kern mit CH, IS (14 Staaten): 4,09 % / 12,3 %. Befund: Eine Fondsauswahl nach Rechtsstaat wäre
zugleich eine nach Schulden (Fehlanreiz). Entscheidungsvorlagen EV1–EV9 in `projekt/Entscheidungsvorlage-Staatenauswahl-2026-11-07.md`.

**Datenquelle:** World Justice Project, Rule of Law Index 2025; SDSN, Sustainable Development Report 2026 (Teile 2 und 3); UN Treaty Collection
MTDSG IV-3, IV-13, IV-16. WGI (Weltbank) nicht erreichbar, offen. **Wodurch aufgefallen:** Auftrag der Initiative.

---

### v4.74 — Spielregeln für Staaten und Fonds: länderweise Regeln, Teilnahme nach UN-Grundlagen und Rechtsstaat, Fonds 50/50 (Entwicklungsmodus)

**Art der Änderung: MINOR (neue vorläufige Prüfrechnung), keine geltende Zahl bewegt.** 7. November 2026.

**Anlass:** Auftrag der Initiative (7.11.2026): sehr einfache Spielregeln, klare Absicht, erkennbare Mechanismen; Kontrollen jetzt nicht regeln;
Themen des Dachs verlassen, länderweise Betrachtung; Fonds mit geteilter Verantwortung 50/50.

**Änderungen:**
- `staatenauswahl.py/.toml`: Regel 1 vereinfacht: Grundlagen (beide Menschenrechtspakte, Pariser Abkommen) und WJP ≥ 0,66 = Teilnahme, sonst
  Partner. Neue Spalten `pakte`, `paris`. ICCPR an der UN Treaty Collection geprüft (MTDSG IV-4, maschinell gelesen; alle außer SG); Austritt der
  USA aus dem Pariser Abkommen mit Wirkung 27.1.2026 (C.N.71.2025).
- Neu `modell/fonds_5050.py` (+ `.toml`) → `daten/aggregate/fonds_5050.json`: Beitrag = ½ eigener Satz + ½ gemeinsamer Satz der Teilnehmer,
  dauerhaft; Partner tragen ganz selbst; Summenkontrolle (Mittel = gemeinsamer Satz).
- Arbeitspapier `projekt/Spielregeln-Staaten-und-Fonds-2026-11-07.md` (fünf Spielregeln, Wegfall des Dachs, Fonds, Entscheidungen).

**Bewegte Zahl (vorläufig):** Teilnahme 34 Staaten einschließlich CH und IS, Partner 7, Grundlagen nicht erfüllt 3 (US, SG, BW). Gemeinsamer
Satz der 24 Teilnehmer des Fonds 5,19 % BIP / Zuschlag 15,5 %. Zuschlag 50/50: IT 18,7, FR 18,3, ES 16,8, DE 15,1, PL 14,5, NL 12,0, DK 8,5 %;
Partner eigen: EL 21,5, HU 11,8, BG 7,3 %. Bisher 2028: IT 22,0, FR 21,0, DE 15,0, DK 1,3 %, ab 2058 alle 15,4 %.

**Datenquelle:** UN Treaty Collection (MTDSG IV-3, IV-4; C.N.71.2025); WJP 2025; Möglichkeitsraum und Fonds wie v4.37. WGI weiter nicht
abrufbar. **Wodurch aufgefallen:** Auftrag der Initiative.

---

### v4.75 — Spielregeln beschlossen; Entwurf der deutschen Webseite (Kontrollfassung); Herleitung aus den Verträgen der Vereinten Nationen

**Art der Änderung: PATCH (Darstellung, Quellenprüfung), keine Zahl bewegt.** 7. November 2026.

**Beschluss der Initiative (7.11.2026):** Sie folgt den Empfehlungen in `projekt/Spielregeln-Staaten-und-Fonds-2026-11-07.md` (E19): fünf
Spielregeln, Schwelle 0,66, Fonds 50/50, Wegfall des Dachs. Eigene Entwicklungen bleiben zentral: gleiche Sätze für Kapital und Arbeit,
Mehrwertsteuer als Label. Zur Bestätigung offen: Partner tragen ganz selbst; Obergrenze 32 % je Staat.

**Neu:**
- `seite/entwurf/spielregeln/bau.py` → `de.html` (Entwurf) und `de-kontrolle.html` (Ergänzungen grün, Streichungen rot) aus der geltenden
  Seite: Staat statt Dach (Ebenen, Gemeinde, Forschung, Fluss), fünf Spielregeln statt „Warum das Dach Stabilität gibt“, offene Gemeinschaft
  mit Staatenliste und Herleitung aus den UN-Verträgen statt „Ein Klub“, CO₂-Preis nach dem Pariser Abkommen. Fondszahlen aus `fonds_5050.json`
  (vorläufig). Die geltende Seite bleibt unverändert.
- `projekt/Logik-UN-Grundlagen-2026-11-07.md`: Logik in drei Sätzen, Herleitung je Regel, Recherchebedarf R1–R8.
- `staatenauswahl.toml`: Pariser Abkommen an MTDSG XXVII-7-d geprüft (alle 30 des Fonds und 12 Staaten außerhalb Europas Vertragsstaaten; US
  ausgetreten).

**Datenquelle:** UN Treaty Collection MTDSG XXVII-7-d; EY Tax News 28.08.2026 zur UN-Steuerkonvention (Sekundärquelle).
**Wodurch aufgefallen:** Auftrag der Initiative.

---

### v4.76 — Gemeinschaft der Staaten statt Auflösung des Dachs; sechs Spielregeln; Kasse G1–G3; Webseitenentwurf überarbeitet

**Art der Änderung: MINOR (neue vorläufige Prüfrechnung), keine geltende Zahl bewegt.** 7. November 2026.

**Anlass:** Einwand der Initiative (7.11.2026): Die Auflösung des Dachs (v4.74/v4.75) geht zu weit. Synergien der Teilnehmerstaaten nutzen,
Bezeichnung „Gemeinschaft der Staaten“, Pflichten zur Zusammenarbeit (Forschung, Freizügigkeit, übergeordnete Gerichtsbarkeit, Marktfreiheiten).

**Neu `modell/gemeinschaft_kasse.py` (+ `.toml`) → `daten/aggregate/gemeinschaft_kasse.json`:** Kasse aus der Aufgabenliste von
`dach_beitrag.py` (Kassenanteile Annahmen, Ziel 2035): G1 (Forschung 50 %, Standards, Gericht/Polizei) 0,97 % BIP, DE rund 48 € je Einwohner und
Monat; G2 (dazu Netze 25 %, Außenbeziehungen, Umwelt) 2,09 %; G3 (dazu Verteidigung 40 %, bisheriges Dach) 3,09 %. Keine Änderung der Gesamtlast.

**Überarbeitet:** sechs Spielregeln (neu Regel 3 „Was nur gemeinsam geht“); Obergrenze 32 % für Staat und Gemeinschaft zusammen; Webseitenentwurf
`seite/entwurf/spielregeln/` (Gemeinschaft der Staaten in Ebenen, Grafiken, Forschung, Klima; Block „Was die Gemeinschaft verbindet“;
Herleitung um UN-Charta Art. 1, 33, 55, 56 und Sozialpakt Art. 15 ergänzt). Arbeitspapier `projekt/Gemeinschaft-der-Staaten-2026-11-07.md`
(Alternativen A–C, Empfehlung B mit G1).

**Bewegte Zahl (vorläufig):** Kasse G1 0,97 % BIP. **Datenquelle:** `dach_beitrag.json` (v4.16); EU-Eigenmittelobergrenze 1,40 % BNE (v4.15).
**Wodurch aufgefallen:** Einwand der Initiative.

---

### v4.77 — Webseitenentwurf: Änderungen der Initiative vom 8.11.2026 eingearbeitet; Rechenspiel „Bauen Sie die Gemeinschaft“ (nachgetragen, Korrektur 86)

**Art der Änderung: PATCH (Darstellung), keine Zahl bewegt.** 8. November 2026. Commit `d176729`.

**Änderungen in `seite/entwurf/spielregeln/bau.py`** (Vorgaben der Initiative, Wortlaut übernommen, Tippfehler berichtigt):
1. Einleitung „Steuern können die Welt verändern …“ (zwei Absätze) statt des bisherigen Untertitels.
2. Ebenen: feste Formel, freiere Entscheidung über lokale Aufgaben; Staat und Gemeinschaft behalten höchstens ein Drittel.
3. „Warum eine Transformationsdividende?“ neu gefasst.
4. „Der Gemeinschaft der Staaten wird zugetraut“: Mehrheiten wie Regel 3 (einfache Mehrheit in den Aufgaben, Zweidrittelmehrheit für die
   Spielregeln); die Vorgabe nannte allgemein die Zweidrittelmehrheit.
5. Gini-Text: Vorgabe gleich dem bestehenden Text, keine Änderung.
6. Dividendengrafik geöffnet, mittlerer Pfad vorgewählt; Text um den Wert 2060 dieses Pfads (271 €) ergänzt.
7. Sechs Spielregeln im Wortlaut der Initiative (Regel 5 ohne 0,7 %; Herleitung ohne Ziel 17.2).
8. Rechenspiel „Bauen Sie die Gemeinschaft“: 41 Staaten, Voreinstellungen, Menschen, Staaten, Anteil an der Weltbevölkerung, Marken USA und EU.
   Einwohner außerhalb Europas: UN World Population Prospects 2024, Stand 2023 (Kopie der Wikipedia-Liste, Sekundärquelle).

**Datenquelle:** UN WPP 2024 (Sekundärquelle), `moeglichkeitsraum.csv`. **Wodurch aufgefallen:** Vorgaben der Initiative.

---

### v4.78 — Webseitenentwurf: Obergrenze ein Drittel, Klage Einzelner, „Wohin die Reise geht“ mit drei Karten bis 2040

**Art der Änderung: PATCH (Darstellung), keine Zahl der Haushalte bewegt.** 8. November 2026.

**Entscheidungen der Initiative (8.11.2026):**
1. Obergrenze nach Empfehlung: Staat und Gemeinschaft behalten höchstens **ein Drittel** des Aufkommens (Setzung). Bisher 32 % als aufgerundeter
   Höchstbedarf (Gesamtrechnung, `obergrenze_regel_rundung`); der Höchstbedarf bleibt Rechengrundlage, die Regel setzt die Grenze darüber. Im
   Entwurf: Fluss-Grafik mit 33,3 % (erlaubt 2033: 32 € von 100 €), Ebenen-Grafik „mindestens zwei Drittel an Kommunen und Regionen“.
2. Gericht: Klage Einzelner bleibt; in Regel 3 wieder aufgenommen.
3. „Wohin die Reise geht“: Karten Ungleichheit (Gini DE, amtlich 2025 und Modell bis 2040, `gini.json`), CO₂-Emissionen (bis 2040), verfügbares
   Einkommen (42.000 € brutto, alleinstehend, heutiges System gegen Goldenes Drittel 2028–2040, aus den Rechnerdaten der Seite). Zeitleiste
   2026–2029 entfällt.

**Korrektur 86:** Der Eintrag v4.77 fehlte im Commit und ist nachgetragen (Abschnitt 4).

**Hinweis:** Der Rechner ergibt bei 42.000 € für 2028 +613 €, die Einleitung nennt +611 € (`haushalte33.json`); Abweichung aus zwei Rechenwegen,
zu klären vor der Übernahme. **Datenquelle:** `gini.json`, Zeitreihen und Rechnerdaten der Seite. **Wodurch aufgefallen:** Vorgaben der Initiative.

---

### v4.79 — Webseitenentwurf: Rechenspiel als animierte Weltkarte; Rubrik „Wohin die Reise geht“ entfällt

**Art der Änderung: PATCH (Darstellung), keine Zahl bewegt.** 8. November 2026.

**Vorgaben der Initiative (8.11.2026):**
- „Bauen Sie die Gemeinschaft“ als Weltkarte statt Kacheln: erfüllt Regel 1 tiefgrün, Partner grün, „Euroländer“ halbgrün, übrige Staaten
  schwachgrün. „Euroländer“ ist gelesen als **übrige Mitgliedstaaten des Europarats** (15 Staaten, nicht geprüft, nicht wählbar; Mitgliederliste
  eigene Kenntnis, zu prüfen), weil alle 30 Staaten Europas schon Teilnahme oder Partner sind. Abgewählte Staaten werden schwachgrün.
  Animation: Einfärben als Welle von West nach Ost; Voreinstellungen „Nur Europa“ und „Die 30 gerechneten“ zoomen auf Europa; ohne Bewegung
  bei `prefers-reduced-motion`. Kleinstaaten als Kreise (BB, MU, MT, LU; AD, LI, MC, SM).
- Rubrik „Wohin die Reise geht“ samt Grafiken (v4.78) und Zeitleiste entfällt.

**Neu:** `seite/entwurf/spielregeln/karte_bau.js` → `karte.json` (177 Länder, Natural Earth 1, 119 kB). Quelle: world.geo.json (Unlicense,
abgeleitet aus Natural Earth, gemeinfrei; Sekundärquelle, Herkunft im Datensatz nicht vollständig belegt); Rohdatei nicht im Repository.

**Datenquelle:** wie v4.77; Kartengeometrie wie oben. **Wodurch aufgefallen:** Vorgaben der Initiative.

### v4.80 — Webseite nach den Spielregeln in sechs Sprachen; Rechenspiel hinter die Spielregeln

**Art der Änderung: MINOR (Webseite, sechs Sprachen), keine Rechnung bewegt.** 8. November 2026.

**Vorgaben der Initiative (8.11.2026):** Die Weltkarte („alles top“) steht hinter den Spielregeln. Zwei Ansichten: „Staaten, die heute bereits
die Regeln erfüllen“ und „Partner auf dem richtigen Weg“; „Nur Europa“ und „Die 30 gerechneten“ entfallen (damit auch der Zoom auf Europa).
Überschrift „Sechs Spielregeln für die Teilnahme“. Durchkonstruieren und das Paket übersetzen.

**Umsetzung:**
- Neu `seite/werkzeuge/gemeinschaft_bau.py` (Stufe in `modell/alles.py` direkt nach `drittel_bau.py`): formt `seite/stand-c/{de,en,fr,it,es,pl}.html`
  an 29 Stellen um. Fundstellen nach dem Aufbau der Vorlage, nicht nach dem Wortlaut; jede muss genau einmal vorkommen, sonst Abbruch. Läuft das
  Skript erneut, baut es zuerst `drittel_bau.py` neu (Marke im Kopf der Seiten).
- Texte `seite/werkzeuge/gemeinschaft_texte.py`. Deutsch: Wortlaut der Initiative und Entwurf v4.75–v4.79. Englisch, Französisch, Italienisch,
  Spanisch, Polnisch: **Übersetzung durch KI, gegenzulesen.**
- Umfang wie im deutschen Entwurf: Kopf, Ebenen (Gemeinschaft der Staaten statt Dach, „höchstens ein Drittel“, Obergrenze im Flussbild 33,3 statt
  32), Formel, Forschungsraum, Preispfad nach dem Pariser Abkommen, Dividendenkasten, Zeitpfad, sechs Spielregeln mit Weltkarte, offene
  Gemeinschaft, „Was die Gemeinschaft verbindet“, Herleitung aus den Verträgen der Vereinten Nationen; „Wohin die Reise geht“ entfällt. Dazu
  Seitenbeschreibung (meta), Bildbeschreibungen der Ebenengrafiken und der Text der entfallenen CO₂-Grafik.
- Zeitpfad je Sprachfassung mit dem Betrag des Referenzlands, gelesen aus den Daten der Seite (Dividende 2060 im mittleren Pfad „mehr Arbeit,
  KI mittel“, je Erwachsenem und Monat, Kaufkraft heute): DE 271 €, Schnitt der 30 (en) 172 €, FR 65 €, IT 202 €, ES 159 €, PL 643 zł.
  Der Wert stand bisher nur im deutschen Entwurf; die Sprachfassungen nannten Grund- und Endwert des Grundpfads.
- Weltkarte: Dateien von `seite/entwurf/spielregeln/` nach `seite/werkzeuge/karte/` verschoben. Ländernamen je Sprache neu aus Unicode CLDR
  (`karte/namen_bau.js` → `namen.json`, ICU 78.3 in Node 22); dadurch heißt „Republik Korea“ jetzt „Südkorea“. Legende nur noch mit den zwei
  Ansichten; Europarat (halbgrün) und übrige Welt erklären die Kurztexte an der Karte. Regelnummern setzt das Stylesheet (doppelte Nummer
  „1 · …“ des Entwurfs entfernt). Start in der Ansicht mit Partnern: 41 Staaten, 814,5 Mio. Menschen; nur Teilnahme: 34 Staaten, 758,4 Mio.
- Entwurfsordner `seite/entwurf/spielregeln/` aufgelöst (`bau.py` setzte die alte Seite voraus). Kontrollfassung jetzt
  `seite/entwurf/gemeinschaft/de-kontrolle.html` (gegen die Ausgabe von `drittel_bau.py`, v4.79).
- Geprüft im Browser (Chromium, 1280 und 375 px): keine Skriptfehler, kein seitliches Scrollen, Karte hinter den Regeln in allen sechs Sprachen.

**Bleibt offen:** Die Schuldengrafik nennt weiter den „Klub der zehn“ (Altlasten der zehn Gründungsstaaten, eigene Rechnung, nicht Teil dieses
Auftrags). Abweichung Rechner +613 € gegen Kopf +611 € (42.000 €, 2028) weiter offen.

**Datenquelle:** `daten/aggregate/staatenauswahl.json`, `fonds_5050.json`, `moeglichkeitsraum.csv`; Einwohner außerhalb Europas UN WPP 2024
(Sekundärquelle, zu prüfen); Kartengeometrie Natural Earth über world.geo.json (Sekundärquelle). **Bewegte Zahl:** keine Rechnung; neu auf der
Seite die Dividende 2060 im mittleren Pfad je Sprachfassung. **Wodurch aufgefallen:** Vorgaben der Initiative.

### v4.81 — Weltkarte: Mitgliedstaaten der Vereinten Nationen hellgrün

**Art der Änderung: PATCH (Darstellung), keine Zahl bewegt.** 8. November 2026.

**Vorgabe der Initiative (8.11.2026):** Mitgliedstaaten der Vereinten Nationen in der Grafik ganz hellgrün, nach dem Vorschlag: als Legende und
Hintergrund, nicht als eigene Ansicht (eine Ansicht „alle 193“ hätte fast die ganze Karte und knapp 100 % der Weltbevölkerung gezeigt; Einwohner
liegen nur für 45 Staaten vor).

**Umsetzung (`gemeinschaft_bau.py`, `gemeinschaft_texte.py`, sechs Sprachen):**
- Alle Flächen ohne andere Einstufung sind Mitgliedstaaten (hellgrün, bisher „übrige Welt“). Legende: „Mitglieder der Vereinten Nationen: können
  beitreten, wenn sie die erste Regel erfüllen“. Auch die Vereinigten Staaten, China und Russland sind hellgrün; das folgt aus Regel 1.
- Grau („kein Mitglied der Vereinten Nationen“): Kosovo, Palästina (Beobachterstaat), Taiwan, Westsahara. Der Heilige Stuhl (Beobachterstaat) ist
  auf der Karte nicht darstellbar. Mitgliederliste aus eigener Kenntnis, **an der Mitgliederliste der Vereinten Nationen zu prüfen**.
- Abhängige Gebiete hellgrün mit Hinweis auf ihren Staat: Grönland (DK), Puerto Rico (US), Neukaledonien und Französische Süd- und
  Antarktisgebiete (FR), Falklandinseln und Bermuda (GB). Französisch-Guayana ist Teil Frankreichs und wird jetzt mit Frankreich eingefärbt und
  gewählt (bisher „übrige Welt“); die Zählung ändert sich nicht (je Staat einmal).
- Namen nach Unicode CLDR (`karte/namen.json` um zehn Gebiete ergänzt); für Palästina der Kurzname nach der Benennung der Vereinten Nationen statt
  „Palästinensische Autonomiegebiete“.
- Geprüft im Browser (sechs Sprachen): keine Skriptfehler; Zahlen unverändert (41 Staaten, 814,5 Mio. mit Partnern).

**Datenquelle:** wie v4.80; Mitgliedschaft eigene Kenntnis (Stand 2026). **Bewegte Zahl:** keine. **Wodurch aufgefallen:** Vorgabe der Initiative.

### v4.82 — Dokumentenprüfung vom 14.11.2026: Präzisierungen in den ausführlichen Papieren; Korrekturen 87 und 88

**Art der Änderung: PATCH (Dokumentation, Bezeichnung), keine Zahl der Rechnung bewegt.** 14. November 2026.

**Anlass:** Prüfbericht `Pruefbericht-Dokumentenpruefung-2026-11-14.md` (KI-Prüfung im Projektraum, Gegenstand v4.72, interne Prüfung).
Stellungnahme: `projekt/Stellungnahme-Pruefung5-2026-11-14.md`.

**Entscheidungen der Initiative (14.11.2026):** Der Fondszins bleibt 2,45 % (Mittel 2006–2025), der Marktzins wird nicht Grundpfad (Empfehlung 2
nicht übernommen). Präzisierungen gehören in die ausführlichen Papiere; die Webseite bleibt Erstinformation und unverändert.

**Umsetzung:**
- `KENNZAHLEN.md`: Zitierregel zur Gesamtlast (38,68 % ist Kassenvergleich; Fonds nimmt 2028 6,90 % BIP neu auf; ohne Streckung 45,58 %);
  Fondszins-Grundpfad mit Begründung; Herleitung der Deckungspositionen in zwei Schritten (Korrektur 87); Erbschaftsbasis richtig bezeichnet und
  „offen“ (Korrektur 88); übrige Steuern und CO₂-Preis „Beleg offen“; neue Tabelle „Geltungsbereich der Kernaussagen“ (ein Drittel, 9 von 10, Armut).
- `modell/vermoegensbasis33.py/.toml`: Bezeichnung „steuerlich berücksichtigtes Vermögen“, dazu 2024 (113,2 Mrd. €, rechnerisch aus +32,9 %),
  fortgeschrieben 2028 aus 2024: 127 Mrd. € (aus 2025: 164; nötig 173). Status offen. Quelle an Destatis PM 306 vom 26.08.2026 nachgelesen.
- Konzept (`konzept33-bau.js`): Geltungsbereich unter der Kennzahlentabelle der Kurzfassung; in Abschnitt 8 Armut der Rentner und Eingangswerte
  der Deckung. Working Paper: Kassenvergleich und Grenzbelastung (5.3), Armutsquote (5.2), Erbschaftsbasis und Befund B-1 (6).
- Webseite: unverändert.

**Datenquelle:** Destatis, Pressemitteilung Nr. 306 vom 26.08.2026 (amtlich); `mikro_de.json`, `grenzbelastung33.json`, `gesamtlast33.json`.
**Bewegte Zahl:** keine Rechnung; neu ausgewiesen die Erbschaftsbasis 2028 aus 2024 (127 Mrd. €). **Wodurch aufgefallen:** Prüfbericht vom 14.11.2026
(B-2, B-3).

### v4.83 — Wirtschaftliche Dynamik: sechs Kanäle als Thesen mit Werten (Prüfrechnung)

**Art der Änderung: MINOR (neue Prüfrechnung), geltende Zahlen unverändert.** 14. November 2026.

**Frage der Initiative (14.11.2026):** Dynamik aus höherem verfügbarem Einkommen, Deregulierung, Markterleichterung, Entbürokratisierung und
größerer Zuversicht; nachvollziehbare Thesen und Werte.

**Rechnung:** `modell/wirtschaftsdynamik.py` (+ `.toml`) → `daten/aggregate/wirtschaftsdynamik.json`; Dokument
`projekt/Wirtschaftsdynamik-Thesen-2026-11-14.md`. Kanäle N1 Nachfrage (vorübergehend), A1 Beschäftigung, B1 Bürokratie, M1 Markt ohne Grenzen,
I1 Investitionen (Gegenrichtung), Z1 Zuversicht; drei Fälle, kanalweise addiert; Dividende nach der Methode von `dynamik33.py`.

**Ergebnis (BIP-Niveau gegen Grundpfad):** 2030 +0,8 / +2,4 / +4,5 %; ab 2045 −0,3 / +2,5 / +5,9 %; Dividende 2045 −1 / +12 / +29 € je
Erwachsenem und Monat (Kaufkraft 2026). Mehr der Haushalte 2028 rund 218 Mrd. € = 5,1 % BIP, in der Größenordnung der Neuaufnahme des Fonds
(6,9 % BIP): Der Nachfrageschub ist zu einem großen Teil über die Streckung finanziert.

**Kritisch:** Bürokratie und Binnenmarkt beruhen auf je einer Schätzung (ifo „bis zu“ 146 Mrd. €, Auftraggeber IHK; IWF über F&D, Sekundärquelle) und
auf Annahmen zum Anteil, den das Konzept abbaut (Belegstufe C). Zuversicht ohne eigenen Kanal (Barsky/Sims 2012). Keine Rückwirkung auf Preise,
Zinsen und Löhne; Tilgungsphase als Nachfrageentzug nicht gerechnet. Allgemeine Deregulierung regelt das Konzept nicht; dafür kein Wert.

**Datenquelle:** wie im Dokument, Abschnitt 4 (abgerufen 14.11.2026). **Bewegte Zahl:** keine geltende; neu die Spanne der Dynamik.
**Wodurch aufgefallen:** Frage der Initiative.

### v4.84 — Erwartete Dynamik (mittlerer Fall) ausgewiesen; Kanal Fachkräfte aus dem Ausland

**Art der Änderung: MINOR (Prüfrechnung erweitert, Ausweis in den Papieren), geltende Zahlen unverändert.** 14. November 2026.

**Beschluss der Initiative (14.11.2026):** Die mittlere Dynamik wird gerechnet und als erwartete Wirkung ausgewiesen. Neuer Kanal: Die Zone wird
für Fachkräfte aus dem Ausland attraktiv; sie bringen Leistung ein und entlasten die Alterssicherung.

**Umsetzung:**
- `wirtschaftsdynamik.py/.toml`: Kanal F1 (Bestand 1,3 Mio. ausländische Beschäftigte in Engpassberufen, Juni 2025, BA nach hib 641/2026; Netto
  bei 75.000 € +20 %; Elastizität 0,1 / 0,25 / 0,5, Annahme; Erwerb 0,88, Produktivität 1,2; Rechenweg wie `einwanderung33.szenario`). Dividende
  folgt jetzt dem BIP je Einwohner. Beitrag des Fonds je Fall gelöst mit `einwanderung33.fonds`.
- Ausweis: Kennzahlen (neuer Abschnitt), Konzept 6.5 (Tabelle der sieben Kanäle), Working Paper (Abschnitt 6), Thesenpapier (T7, Beschluss).
  Webseite unverändert.

**Ergebnis (mittel):** BIP +2,5 % (2035), +2,7 % (2045); Arbeitsvolumen +2,5 %; Dividende 2045 259 statt 247 € je Erwachsenem (ohne
Kinderanteil, Kaufkraft 2026); Fondsbeitrag 5,04 statt 5,15 % BIP. Fachkräfte: 60.000 in DE, 333.000 in den 30 Staaten; BIP +0,18 %; Entlastung des
Fonds allein daraus < 0,01 % BIP. Der Hebel für mehr Fachkräfte liegt bei Visa, Anerkennung und Sprache (OECD Talent Attractiveness 2023, DE
Rang 15 von 38); ein gemeinsames Fachkräftevisum der Gemeinschaft ist als Vorschlag notiert.

**Datenquelle:** Bundestag hib 641/2026 (Antwort der Bundesregierung, amtlich über BA); Akcigit u. a. 2016 (Zusammenfassung); Bertelsmann Stiftung 2023
(Sekundärquelle für OECD); `regel_boden.json`, `einwanderung33`. **Bewegte Zahl:** keine geltende; ausgewiesen die erwartete Dynamik.
**Wodurch aufgefallen:** Beschluss und Vorschlag der Initiative.

### v4.85 — Erwartete Dynamik in der geltenden Rechnung; Variante Fachkräftevisum; Webseite deutsch als Word mit Änderungsverfolgung

**Art der Änderung: MINOR (geltende Zahlen bewegt).** 14. November 2026.

**Beschlüsse der Initiative (14.11.2026):** Der mittlere Fall aller sieben Kanäle einschließlich der Nachfrage geht in die geltende Rechnung. Das
gemeinsame Fachkräftevisum wird als Variante gerechnet. Die Webseite wird angepasst, zunächst deutsch als Word-Fließtext mit nachverfolgten
Änderungen zur Korrektur.

**Umsetzung:**
- Neu `modell/dynamik_geltend.py` (Stufe nach `altlasten.py`): BIP- und Bevölkerungspfad 2028–2098 (mittlerer Fall), Verhältnis des
  Fondsbeitrags mit und ohne Dynamik (0,9785, Spitze 0,9795). Eingangswerte Impuls (5,08 % BIP) und Netto-Anreiz der Fachkräfte (0,184) fest aus
  der statischen Rechnung v4.84, damit die Kette nicht zirkulär wird.
- `projektion33.py`: Wachstum je Kopf × Faktor BIP je Einwohner (Dividende in Euro, Progression, Grundbedarf, Netz je Kopf folgen);
  `reihe_statisch` ohne. `netz33.py`: `beschluss.reihe` mit, `reihe_statisch` ohne Dynamik. `fonds_klub.py`: Beitrag, Zuschlag und Schuldenpfad ×
  Verhältnis; `ohne_dynamik` daneben. Ebenso in `staatenauswahl.py`, `fonds_5050.py`, `fondszins.py` (Näherung: gleiches Verhältnis für alle
  Zinsfälle). `gesamtlast33.py`: Vergleich ohne Streckung mit Dynamik (`c_ohne_fonds_2028_dynamisch`).
- Prüfrechnungen `dynamik33.py`, `einwanderung33.py`, `wirtschaftsdynamik.py` rechnen auf dem statischen Pfad (keine Doppelzählung).
- Dieselbe Dynamik für alle 30 Staaten (Annahme; Länderseiten übernehmen das Verhältnis zum deutschen Pfad).
- Regel BS35: Beschlossene Sätze 27,5 / 55,1 % bleiben. Fondsneutral wären mit Dynamik 27,7 / 55,4 %; die Prüfung in `rentner_beitragsjahre.py`
  hat jetzt eine Toleranz von 0,5 Punkten. `altlasten.toml [kuerzung_staat]`: AT 0,1428, LU 0,2984 (Grundbedarf 2028 mit Dynamik).
- Webseite: Zeitpfad mit drei Registerkarten „Mit erwarteter Dynamik“ (geltend, Rechner), „Ohne Dynamik“, „Dynamik und KI“ (KI mittel aus
  `dynamik33` auf dem statischen Pfad, zum geltenden addiert); vorher „Grundpfad“, „Mehr Arbeit, KI mittel“, „Kräftig“ (die mittlere Karte
  enthielt mehr Arbeit und hätte jetzt doppelt gezählt). Deutsche Einleitung des Zeitpfads um die Dynamik ergänzt. Registerkarten in sechs
  Sprachen übersetzt (KI, gegenzulesen); die übrigen Texte der fünf anderen Sprachen folgen nach der Korrektur.
- Word: `seite/werkzeuge/word_korrektur.py` (Absatz- und Satzvergleich, w:ins/w:del, Überarbeitung eingeschaltet) →
  `seite/entwurf/korrektur/Webseite-de-v4.85-Korrektur.docx` (gegen v4.84; ohne Navigation und Impressum).
- Variante Fachkräftevisum (`wirtschaftsdynamik.toml [visum]`): mittel 70.000 je Jahr in DE, Fondsbeitrag 4,81 % BIP.

**Bewegte Zahlen (v4.84 → v4.85):**

| Größe | v4.84 | v4.85 |
|---|---|---|
| Dividende 2028 je Erwachsenem (mit Kinderanteil) | 354 € | 364 € |
| Dividende 2060 | 227 € | 243 € |
| Fondsbeitrag | 5,15 % BIP | 5,04 % BIP |
| Zuschlag | 15,4 % | 15,1 % |
| Spitze | 147,5 % | 144,4 % |
| Alleinstehend 42.000 € | +611 € | +627 € |
| Gesamtlast | 38,68 % | 38,64 % |
| Haushalte mit mehr | 78,6 % | 79,5 % |
| Rentner relative Armut | 30,3 % | 30,6 % |

**Datenquelle:** wie v4.83/v4.84; Visum: AZR nach Bertelsmann Stiftung (2024), ZDF 4.11.2026 (Sekundärquelle).
**Wodurch aufgefallen:** Beschluss der Initiative.

### v4.86 — Plattformen am Ort der Nutzung: Regel mit Untergrenze, Aufkommen als Variante

**Art der Änderung: MINOR (Regel präzisiert, neue Variante), geltende Zahlen unverändert.** 15. November 2026.

**Anlass und Beschluss (15.11.2026):** Frage der Initiative, wie die 33 % am Ort der Nutzung für Plattformen und die Vermeidung der
Gewinnverschiebung gerechnet sind, auch über die Mehrwertsteuer. Befund: Die Position „Unternehmen und Plattformen“ (4,42 % BIP) stammt aus dem
Kernmodell, eine Plattformrechnung gab es nicht; der Kundenort war nur über R6 (OECD-Länderberichte, Umsatz am Buchungsort) geprüft. Die
Mehrwertsteuer gilt für elektronische Leistungen schon am Kundenort, trifft aber die Nutzer und läuft bei Werbung ins Leere. Die Initiative folgt
den Empfehlungen: Gewinnweg am Nutzungsort für alle Unternehmen, Untergrenze 33 % × 10 % des Umsatzes mit Anrechnung, Mehrwertsteuer unverändert.

**Rechnung:** `modell/plattformen33.py` (+ `.toml`) → `daten/aggregate/plattformen33.json`; Dokument
`projekt/Plattformen-am-Nutzungsort-2026-11-15.md`. Grundlage aus dem Aufkommen der Digitalsteuern zurückgerechnet (UK 1,42 %, FR 0,91 %,
IT 0,69 % BIP; AT nur Werbung 0,42 %). Ergebnis: Mehraufkommen 0,025 / 0,059 / 0,144 % BIP, Deutschland 2028 1,2 / 2,9 / 7,1 Mrd. € (nominal),
Dividende 1 / 3 / 8 € je Erwachsenem; wirksam 4,5 / 7,3 / 10,7 % des Umsatzes; Aufstockung durch die Untergrenze rund 0,004 % BIP.

**Konzept:** Regel unter „Unternehmen und Plattformen“ ausgeschrieben; Satz zum Plattformanteil der Dividende beziffert (Variante). Webseite
unverändert (deutsche Korrekturfassung v4.85 liegt bei der Initiative).

**Kritisch:** FR (Erwartung) und IT (Unimpresa) sind Sekundärquellen; UK-BIP und IT-BIP eigene Kenntnis. Margen und Anteile sind Annahmen. Nur
große Konzerne erfasst. Teil-Doppelzählung mit R6 möglich. Nicht in der Deckung, bis die Unternehmensposition belegt ist (Prüfbefund B-1).

**Datenquelle:** HM Treasury/HMRC DST Review 2025 (amtlich), BMF Österreich 2024 (amtlich), Club Patrimoine 2023, Corriere Comunicazioni 2026,
UN-Musterartikel 12B. **Bewegte Zahl:** keine geltende; neu der Plattformanteil als Variante. **Wodurch aufgefallen:** Frage der Initiative.

### v4.87 — Beleg der vier Einnahmepositionen (Prüfbefund B-1): Lücke rund 2 Punkte des BIP

**Art der Änderung: MINOR (neue Prüfrechnung), geltende Zahlen unverändert.** 15. November 2026.

**Auftrag der Initiative (15.11.2026):** Befund B-1 und die vier Positionen weiter recherchieren; Freigabe für Downloads. Aus der Arbeitsumgebung
sind Statistikportale weiter nicht erreichbar; gelesen wurde über den Abrufweg der Webseiten (Eurostat-API, UBA, Destatis, Sekundärquellen).

**Rechnung:** `modell/einnahmen_belege.py` (+ `.toml`) → `daten/aggregate/einnahmen_belege.json`; Entscheidungsvorlage
`projekt/Einnahmen-Belege-2026-11-15.md`. Quellen Q24–Q28 in `daten/quellen.csv`, Eurostat-Werte in `eingangswerte.csv`.

**Ergebnis (% BIP, mittel; Spanne):**
- Unternehmen 3,41 statt 4,42 (−1,01).
- Übrige 3,39 statt 3,93 (−0,54).
- CO₂ 2028 1,07 statt 1,38 (−0,31).
- Erbschaft 0,97 statt 1,16 (−0,19).
- Zusammen −2,06 (−1,48 bis −2,48) = −108 € je Erwachsenem und Monat 2028; Dividende mit Kinderanteil rund 262 statt 364 €.

**Befunde:**
- Die Position Übrige entspricht der VGR-Summe D212+D214+D29+D59 und enthält damit die Erlöse aus dem Emissionshandel (D29F, 0,42 % BIP);
  der CO₂-Preis zählt sie ein zweites Mal. Das ist eine wahrscheinliche Doppelzählung, als Korrektur vorgemerkt bei Übernahme.
- Die Unternehmensbasis des Modells (rund 563 Mrd. €) liegt gut ein Drittel über dem heute besteuerten Gewinnaufkommen der
  Kapitalgesellschaften (rund 417 Mrd. €). Die Definition fehlt (B23).
- Der Kassenvergleich des Prüfers für die übrigen Steuern war zu eng; die VGR deckt die 3,93 % fast.

**Zur Ablage der Downloads:** Rohdateien bleiben nach `CLAUDE.md` außerhalb des Repositorys (`daten/roh/`, nicht versioniert); Werte mit Abruf-URL und
Datum stehen in `eingangswerte.csv` und `quellen.csv`, Drittdateien mit Prüfsumme in `daten/herkunft/uploads-manifest.csv`.

**Datenquelle:** Eurostat gov_10a_taxag 2024; UBA/DEHSt 2026; Destatis PM 306/2026; Sekundärquellen gekennzeichnet. **Bewegte Zahl:** keine
geltende. **Wodurch aufgefallen:** Prüfbefund B-1 vom 14.11.2026.

### v4.88 — Unternehmensbasis für Option C (intern); Korrektur 89

**Art der Änderung: MINOR (neue interne Prüfrechnung), geltende Zahlen unverändert.** 15. November 2026.

**Beschluss der Initiative (15.11.2026):** Weg C (Unternehmensbasis per Regel verbreitern und belegen). Die Rechnungen bleiben bis zur
Entscheidung intern: nicht auf Webseite, Forschungsseite, im Konzept oder im Working Paper. Die Zahl „−2,06 % BIP“ aus v4.87 ist aus der
Forschungsseite und aus `KENNZAHLEN.md` wieder entfernt.

**Rechnung:** `modell/unternehmensbasis.py` (+ `.toml`) → `daten/aggregate/unternehmensbasis.json`; `einnahmen_belege.py` liest die
Unternehmenszeile von dort. Entscheidungsvorlage `projekt/Unternehmensbasis-Entscheidungen-2026-11-15.md`.

**Ergebnis (2025):**
- Die heutige Basis der Kapitalgesellschaften beträgt 260 Mrd. € (aus KSt) bis 283 Mrd. € (aus dem Gewerbesteuer-Anteil) = 6,0 % BIP.
  Die Modellbasis beträgt 607 Mrd. € = 13,4 % BIP.
- Mit den Hebeln H1 bis H3 ergibt sich eine Unternehmensposition von 2,37 % BIP (2,08 bis 2,80) statt 4,42 %.
- Personengesellschaften: Umbuchung von +0,98 aus der Position Einkommen (H4).
- Einmalbesteuerung der Dividenden: Kapitalerträge −0,39 bis −0,78 (H5).
- Die Regel „kein Euro mehr als ein Drittel“ und die Deckung (33 % + 33 % = 55 % auf ausgeschüttete Gewinne) widersprechen sich (E3).

**Korrektur 89 (eigener Fehler, v4.87):** Das VGR-Aufkommen der Kapitalgesellschaften (D51B, 125,1 Mrd. € 2024) war als Aufkommen nur der
Kapitalgesellschaften gelesen und durch 30 % geteilt worden (Basis 417 Mrd. €). Es enthält aber die ganze Gewerbesteuer, auch die der
Personengesellschaften (Quasi-Kapitalgesellschaften in S.11; eigene Kenntnis, an der Quelle zu prüfen). Gegenprobe 2023: KSt 45,9 + Soli
rund 2,5 + Gewerbesteuer 75,7 Mrd. € gegen VGR S.11 + S.12 128,4 Mrd. €.
- Unternehmen belegt: 3,41 → 2,37 % BIP.
- Lücke der vier Positionen: −2,06 → −3,10 % BIP (−108 → −162 € je Erwachsenem und Monat 2028).
- Dividende 2028 mit Kinderanteil: rund 262 → 211 €.
- Aufgefallen beim Abgleich mit der Gewerbesteuerstatistik (Anteil der Kapitalgesellschaften am Messbetrag 57 %).

**Datenquelle:**
- Destatis: Körperschaftsteuerstatistik 2017, Gewerbesteuerstatistik 2018, VGR Fachserie 18 Reihe 1.4.
- Eurostat nasa_10_nf_tr 2024.
- BMF nach sozialpolitik-aktuell (Sekundärquelle).
- ifo 2021; WD 4 - 3000 - 085/24.

**Bewegte Zahl:** keine geltende; intern −1,04 Punkte in der Unternehmenszeile. **Wodurch aufgefallen:** Arbeit an Option C.

### v4.89 — Befristung der Verlustvorträge beim Systemwechsel (E4, intern)

**Art der Änderung: PATCH (interne Prüfrechnung erweitert), geltende Zahlen unverändert.** 15. November 2026.

**Beschluss der Initiative (15.11.2026):** schrittweise nach Empfehlung vorgehen (E3, dann E2, dann E1); Verlustvorträge beim Systemwechsel
sinnvoll befristen.

**Regel (Vorschlag):** Altverluste (Bestand Ende 2027) sind 2028–2032 unter der heutigen Mindestbesteuerung nutzbar und verfallen danach.
Neue Verluste sind unbefristet vortragbar, mit derselben Mindestbesteuerung.

**Rechnung:** Abschnitt `[verluste]` in `modell/unternehmensbasis.toml` erzeugt den Jahrespfad `e4_befristung_altverluste_pct_bip` in
`unternehmensbasis.json`. Annahmen: Vorzieheffekt in der Frist 30/15/0 %, Aufbau der neuen Verlustvorträge 6/9/12 Jahre.

**Ergebnis (mittel):** −0,04 % BIP je Jahr 2028–2032, +0,10 (2033), 0 ab 2038; Summe 2028–2045 rund 0 (−0,42 bis +0,53 Punkt-Jahre).
Die Befristung ist ein Schnitt für das neue System, keine Deckung.

**Zugleich:** Hebel H3 (dauerhaft strengere Mindestbesteuerung, 10/20/30 % des genutzten Verlustvortrags) auf 0 gesetzt, weil nicht
beschlossen. Unternehmen intern 2,37 → 2,32 % BIP (2,05 bis 2,71); Lücke B-1 −3,10 → −3,15 % BIP.

**Datenquelle:**
- Destatis, KSt-Statistik 2017 (Tab. 2.4.1/2.4.2): Bestand 267 Mrd. € bei Gewinnfällen, 400 Mrd. € bei Verlustfällen.
- Tax Foundation 2024 (Fristen in Europa).
- BVerfG 2 BvL 19/14 (23.7.2025).
- EuGH C-319/02 für E3.

**Bewegte Zahl:** keine geltende; intern Unternehmen −0,05. **Wodurch aufgefallen:** Beschluss der Initiative zu E4.

### v4.89.1 — Beschluss E3: höchstens ein Drittel je Einkommensart (intern)

**Art der Änderung: PATCH (Beschluss in der Entscheidungsvorlage), keine neue Rechnung, keine Zahl bewegt.** 15. November 2026.

**Beschluss der Initiative (15.11.2026):** Die Regel gilt je Einkommensart („maximal ein Drittel je Einkommensart“).
- Unternehmensgewinn und Dividende sind je für sich mit höchstens 33 % belastet; zusammen trägt ein ausgeschütteter Gewinn 55 % (heute rund 48 %).
- Die Kapitalerträge bleiben in der Deckung (H5 = 0); die geltende Rechnung entsprach schon dieser Lesart.
- Der Regeltext „Kein Euro …“ in Konzept und Webseite ist bei der nächsten Veröffentlichung anzupassen (Vorschlag in der Vorlage).
- Kursgewinne aus Aktien: Klärung zurückgestellt.
- Nächster Schritt E2 mit Empfehlung: Personengesellschaften bleiben in der Position Einkommen.

**Datenquelle:** keine neue. **Bewegte Zahl:** keine. **Wodurch aufgefallen:** Rückfrage der Initiative zu E3.

### v4.90 — Regeltext je Einkommensart, Verlustregel und Rechtsformen (E2 bis E4); Vergleich mit dem Gewinn aus dem Abschluss (E1)

**Art der Änderung: MINOR (Regeltexte in Konzept, Forschungsseite und Working Paper; interne Prüfrechnung erweitert), geltende Zahlen unverändert.** 15. November 2026.

**Beschlüsse der Initiative (15.11.2026):**
- **Regeltext umsetzen:** „Kein Satz liegt über einem Drittel: Einkommen, Kapitalerträge, Unternehmensgewinne und Erbschaften werden je
  für sich mit höchstens einem Drittel besteuert.“ Ein gesonderter Hinweis auf die Gesamtbelastung ausgeschütteter Gewinne entfällt.
- **Verlustverrechnung:** Die dauerhaft strengere Verrechnung gilt als beschlossen und ist in den ausführlichen Texten klar zu beschreiben.
- **Personengesellschaften:** Sie bleiben in der Position Einkommen.
- **Weiter mit E1.**

**Texte:**
- `konzept33-bau.js`: Einnahmeregel, Untertitel („kein Steuersatz über einem Drittel“), neue Regeln „Verluste“ und „Personengesellschaften“.
- `forschung_bau.py` / `forschung_en.py`: Einnahmeregel je Einkommensart.
- `working_paper_bau.py`: Regel je Einkommensart, Personengesellschaften, Verluste.
- Webseite (`drittel_texte.py`, „höchstens ein Drittel auf jedes Einkommen“) passt bereits; ältere Entwürfe (Stand B, v4.8) bleiben unverändert.

**Rechnung:**
- **H3:** wieder 10/20/30 % weniger genutzter Verlustvortrag (Annahme). Neu als Regel: bis 1 Mio. € voll, darüber 50 % des Gewinns.
- **E4-Pfad:** misst jetzt gegen die Nutzung nach H3.
- **E1 (Abschnitt `[buchgewinn_2023]`):** Gewinn der Kapitalgesellschaften aus dem Abschluss 2023, ohne Beteiligungserträge, mit Banken,
  rund 270 Mrd. € gegen eine steuerliche Basis von rund 306 Mrd. € (0,88). Der Abschlussgewinn verbreitert die Basis nicht.
- **Ergebnis:** Unternehmen intern 2,32 → 2,37 % BIP (2,08 bis 2,80); B-1-Lücke −3,10 % BIP. Weg C kann die Lücke nicht schließen; offen ist E5.

**Datenquelle:**
- Deutsche Bundesbank: Jahresabschlussstatistik (hochgerechnet; Tab. III/2 maschinell gelesen, an der Quelle zu prüfen),
  Monatsberichte Dezember und September 2025.
- Destatis: länderbezogene Berichte 2023.
- Tax Foundation 2024.

**Bewegte Zahl:** keine geltende; intern Unternehmen +0,05. **Wodurch aufgefallen:** Beschlüsse der Initiative, Arbeit an E1.

### v4.91 — Brücke für Partner: Solidaritätspfad 25 / 33 / 50 % (Entwicklungsmodus)

**Art der Änderung: MINOR (neue Prüfrechnung), geltende Zahlen unverändert.** 15. November 2026.

**Frage der Initiative (15.11.2026):** Die Brücke ist als Solidaritätspfad vorgesehen; wie stark, 25 % oder 33 % gemeinsame Last?

**Rechnung:** `modell/bruecke.py` (+ `.toml`) → `daten/aggregate/bruecke.json`; Vorlage `projekt/Bruecke-Partner-2026-11-15.md`.
Der gemeinsame Satz ist das BIP-gewichtete Mittel aller Anteile im Topf; im Skript läuft eine Summenkontrolle.

**Ergebnis:**
- **Brücke für alle Partner:** Sie belastet fünf von sechs Partnern (z. B. Bulgarien 2,42 → 3,08 % BIP), weil deren eigener Satz unter dem
  gemeinsamen liegt.
- **Brücke wahlweise:** Sie wirkt nur für Griechenland (7,37 → 6,80 bei 25 %, 6,62 bei 33 %); Entlastung 1,35 bzw. 1,77 Mrd. € je Jahr.
  Die Teilnehmer tragen +0,007 bzw. +0,010 % BIP.
- **Empfehlung:** wahlweise, als Pfad 25 % → 33 % bei belegtem Fortschritt → 50 % ab Schwelle.

**Datenquelle:** wie `fonds_5050` (Möglichkeitsraum, WJP Rule of Law Index 2025). Weltbank-Indikatoren (WGI) als zweite Quelle angefragt.

**Bewegte Zahl:** keine geltende. **Wodurch aufgefallen:** Frage der Initiative.

### v4.92 — Brücke festgelegt; zweite Quelle für die Rechtsstaatsschwelle

**Art der Änderung: MINOR (Regeltext Webseite, neue Prüfrechnung), geltende Zahlen unverändert.** 15. November 2026.

**Auftrag der Initiative (15.11.2026):** Die Brücke entfällt, wenn sie nichts Wichtiges bringt, sonst gilt die Empfehlung. Dazu Dateien zur
Rechtsstaatlichkeit (Weltbank Data360).

**Festlegung:** Die Brücke bleibt, wahlweise, als Pfad 25 % → 33 % bei nachgewiesenem Fortschritt → 50 % mit Erreichen der Standards.
- Sie bringt Griechenland 0,57 bis 0,75 % seines BIP je Jahr.
- Die Teilnehmer kostet sie höchstens 0,01 %.
- Webseite „Gemeinschaft der Staaten“, Regel 4: in sechs Sprachen (`gemeinschaft_texte.py`), Seite neu gebaut.
- Das Fortschrittskriterium ist offen.

**Zweite Quelle:**
- Die Dateien sind Indikatoren des WEF Travel & Tourism Development Index 2024, nicht die WGI.
- Verwendet wird nur „Rule of law, 0–100“ (WEF_TTDI_RULELAWIEF; nach dem Kürzel vermutlich Heritage Foundation, Index of Economic Freedom,
  zu prüfen).
- `modell/rechtsstaat_zweitquelle.py` (+ `.toml`) → `rechtsstaat_zweitquelle.json`: Spearman mit WJP 0,93 (27 Staaten).
- Schweiz 94,8 und Island 91,6 stützen deren Teilnahme (bisher Annahme).
- Polen liegt im WJP-Index auf der Schwelle, in der zweiten Quelle unter vier Partnern.
- Rohdateien unter `daten/roh/data360_ttdi/` (nicht im Repository), Prüfsummen in `daten/herkunft/uploads-manifest.csv`, Quelle Q29.

**Bewegte Zahl:** keine. **Wodurch aufgefallen:** Auftrag und Dateien der Initiative.

### v4.93 — Entscheidungsvorlage E5 mit Rechnung durch die Kette; Weltbank-WGI als amtliche zweite Quelle; Korrektur 90

**Art der Änderung: MINOR (neue Variantenrechnung, Prüfrechnung erweitert), geltende Zahlen unverändert.** 15. November 2026.

**Auftrag der Initiative (15.11.2026):** Entscheidungsvorlage zu E5; dazu Dateien „Rule of Law“ der Weltbank.

**E5:** `modell/e5_varianten.py` (+ `.toml`) → `e5_varianten.json`; Vorlage `projekt/Entscheidungsvorlage-E5-Luecke-2026-11-15.md`.
- Die belegten Werte laufen in einer Arbeitskopie durch die Kette (systemvarianten bis fonds_klub). Haken: `systemvarianten.deckung` liest
  `modell/deckung_varianten.toml`, falls vorhanden; die Datei liegt nie im Repository (`.gitignore`).
- Der Lösungsbereich ist in der Kopie erweitert (Mindestniveau ab 0, Quote Kern ab 5 %); sonst endet die Lösung am Rand, und die Varianten
  zeigen ein Defizit statt einer kleineren Dividende.
- **Ergebnis (mittel):** Dividende 212 / 126 / 50 / 19 € (2028/2035/2045/2060) statt 384 / 309 / 261 / 256 €; Fondsbeitrag 5,04 → 5,38 % BIP.
  Im vorsichtigen Fall 2060 negativ.
- Ein Punkt Deckung kostet rund 1,08 Punkte Dividende, weil die alten Rentenzusagen über der Dividende steigen.
- **Empfehlung A+:** belegte Werte und rund 1,2 Punkte Ergänzung aus Tarif und Label (Ziel ≥ 100 € im Jahr 2060).

**Rechtsstaat:** Weltbank WGI „Rule of Law: Estimate“ 2025 (WDI über Data360) in `rechtsstaat_zweitquelle`.
- Spearman mit WJP 0,98 (28 Staaten); trennt Teilnehmer und Partner sauber (Polen 0,57 > Slowakei 0,45); Schweiz 1,74, Island 1,61.
- Die ESG-Datei (älterer Stand bis 2023) ist nicht verwendet. Quelle Q30; Rohdateien `daten/roh/data360_wgi/`, Prüfsummen im Manifest.

**Korrektur 90:** siehe Tabelle; Bodenwertabgabe und Subventionsabbau waren als zusätzliche Einnahmen genannt, stehen aber schon in der Deckung.

**Datenquelle:** eigene Kette; Weltbank WGI 2025. **Bewegte Zahl:** keine geltende. **Wodurch aufgefallen:** Auftrag E5; Korrektur 90 beim
Abgleich mit `KENNZAHLEN.md`.

### v4.94 — Haushaltsplan Deutschland vorher – nachher; Korrektur 91

**Art der Änderung: MINOR (neue Prüfrechnung und Darstellung), geltende Zahlen unverändert.** 15. November 2026.

**Auftrag der Initiative (15.11.2026):** Wohin verschwinden die Budgets? Eine verschwindende Dividende ist nicht Ziel des Projekts; Gewinne aus
Automatisierung und Erbe sollen einfließen. Haushaltsplan vorher – nachher für Deutschland mit Spalte für den Einfluss der Regeln, Einnahmen nach
Steuer- und Abgabenart, Ausgaben nach Arten, Grafik mit Flusspfeilen.

**Rechnung:** `modell/haushaltsplan_de.py` (+ `.toml`) → `haushaltsplan_de.json`; Seite `dokumente/werkzeuge/haushaltsplan_seite.py` (Artefakt,
privat, mit interner Spalte); Vorlage `projekt/Haushaltsplan-Deutschland-2026-11-15.md`.
- **Heute:** Eurostat 2024 (gov_10a_taxag, gov_10a_exp, gov_10a_main; neu abgerufen). Ausgaben 48,8 % BIP, Einnahmen 46,1 % + Defizit 2,6 %.
- **Nachher 2028:** Steuern 33,6 % BIP und Fonds 10,19 % (Deutschland), zusammen 43,7 %; Sozialbeiträge (17,3 %) entfallen.
- **Dividendenpfad (geltend) 7,34 → 3,55 % BIP 2028–2060:** Verteidigung −1,10; CO₂ −1,42; Verbrauchsteuern −0,81; Label −0,42;
  Netz/Alterung −1,31; Progression +1,26.
- **Automatisierung und Erbe:** stehen im Modell als feste Anteile am BIP. Erste Abschätzung rund +1 Punkt um 2045 (Annahmen, nicht durch die
  Kette gerechnet).

**Korrektur 91:** siehe Tabelle (Zölle in „Übrige“).
- `e5_varianten` liest die Lücken jetzt aus `einnahmen_belege.json` und hält nicht tragfähige Varianten fest, statt abzubrechen.
- `netz33.py`: Euro je Punkt Dividende ohne Division durch einen gerundeten Wert nahe null (`eur_je_punkt`); die geltenden Werte sind unverändert
  (geprüft: `netz33.json` ohne Änderung).
- Neu belegt (mittel): Dividende 195 / 108 / 43 / −7 € (2028 / 2035 / 2045 / 2060).

**Prüfpunkt:** Grundsteuer möglicherweise zugleich in „Übrige“ (Kernmodell) und in der Grundstücksabgabe (bis 0,37 % BIP).

**Datenquelle:** Eurostat 2024 (vorläufig); Böckler Impuls 12/2017 (DIW/WSI, Erbschaften); eigene Kette. **Bewegte Zahl:** keine geltende; intern
Lücke B-1 −3,09 → −3,22 % BIP. **Wodurch aufgefallen:** neuer Eurostat-Stand beim Haushaltsplan (D2121 = 0).

### v4.95 — Haushaltsplan: Aufkommen, Ausgaben und Finanzierung getrennt; Korrekturen 92 und 93

**Art der Änderung: PATCH (Prüfrechnung berichtigt), geltende Zahlen unverändert.** 16. November 2026.

**Rückfrage der Initiative (16.11.2026):** Warum sind Schuldendienst und Fondsbeiträge Einnahmen? Jede Position nach Aufkommen und Ausgabe prüfen.

**Befund:** Die Rückfrage trifft zu (Korrektur 93). Neu gegliedert in drei Konten:
- **Heute, Gesamtstaat:** Aufkommen 46,15, Ausgaben 48,77, Finanzierungssaldo −2,63 über Kredite.
- **Nachher, Landeshaushalt Deutschland 2028:** Aufkommen 38,51 = Steuern 33,61 + Altlastenzuschlag 4,90; Ausgaben 38,39 einschließlich Beitrag
  an den Fonds 4,90; Saldo +0,12.
- **Nachher, Gemeinschaftsfonds (Anteil Deutschland):** Beitrag 4,90; Ausgaben 10,19 (Altrenten 9,15, Zinsen 1,04); Fondskredite 5,29.
- Konsolidiert: Ausgaben 43,68 % BIP.
- Die Prüftabelle je Position steht in `haushaltsplan_de.json → pruefung` und in der Vorlage.

**Dabei gefunden (Korrektur 92):** Die Grundsteuer steckt in „Übrige“ (165 Modell-Mrd. ≈ heutige Summe mit Grundsteuer und Emissionshandel) und
geht zugleich in der Grundstücksabgabe auf.
- `einnahmen_belege` zieht sie ab: Lücke B-1 −3,59 % BIP (mittel).
- e5_varianten (mittel): Dividende 185 / 97 / 29 / −24 €; Fonds 5,44 % BIP.

**Prüfpunkt offen:** Der Subventionsabbau (0,48) überschneidet sich möglicherweise mit „Einkommen ohne Abzüge“ (Entfernungspauschale, Dienstwagen).

**Datenquelle:** wie v4.94. **Bewegte Zahl:** keine geltende; intern Lücke B-1 −3,22 → −3,59 % BIP. **Wodurch aufgefallen:** Rückfrage der Initiative.

### v4.96 — Hebel zu E5 nach den Vorgaben der Initiative; Dividende A+ dauerhaft über 100 €

**Art der Änderung: MINOR (neue Prüfrechnung), geltende Zahlen unverändert.** 16. November 2026.

**Vorgaben der Initiative (16.11.2026):**
- Label höchstens +2 Punkte, Produkte wandern mit dem Klimapfad in höhere Stufen.
- Grundbedarf hinterfragen, ggf. knapper (Begründung: mehr Grundvorsorge durch den Staat).
- Erbschaftsfreibetrag 2 × jährlicher Grundbedarf.
- Fonds, Netz und Gemeinden bleiben.
- Satz 33,33 %.

**Rechnung:** `modell/e5_hebel.py` (+ `.toml`) → `e5_hebel.json`; `e5_varianten` mit Varianten `Aplus_*`.
- `projektion33.py` liest in der Arbeitskopie `[label]` aus `deckung_varianten.toml` (plus_punkte, halten); `projektion33.json` ist unverändert
  (geprüft).

**Ergebnis (2028, % BIP):**
- Hebel: Label +2 = +0,75; Grundbedarf ohne Gesundheitspflege und Bildung (−2,2 %) = +0,14; Erbschaftsfreibetrag 25.694 € = +0,47; 33⅓ % = +0,10.
  Zusammen +1,46.
- Dazu die Stufenwanderung im Label: Untergrenze des effektiven Satzes.
- **Dividende A+ (mittel):** 262 / 194 / 150 / 131 € (2028/2035/2045/2060); vorsichtig 81 €, hoch 179 € im Jahr 2060. Fondsbeitrag 5,29 % BIP.

**Datenquelle:**
- 15. Existenzminimumbericht (BT-Drs. 20/13550).
- Regelsatz-Aufteilung nach EVS (buerger-geld.org, Sekundärquelle).
- SOEP-Verteilung der Erbschaften (DIW Wochenbericht 5/2021).

**Bewegte Zahl:** keine geltende. **Wodurch aufgefallen:** Vorgaben der Initiative zu den Hebeln.

---

### v4.97 — Umstellung auf belegte Einnahmen und die Regeln vom 16.11.2026; Stundung für das Elternhaus; Geldfluss auf der Startseite

**Art der Änderung: MAJOR in der Sache (geltende Zahlen bewegt), als v4.97 geführt.** 16. November 2026.

**Beschlüsse der Initiative (16.11.2026):**
- Die neuen Regeln gelten (Punkte 1 und 2 der Hebelvorlage v4.96):
  - Satz ein Drittel (33⅓ %) als höchster Satz je Einkommensart.
  - Grundbedarf im Tarif knapper gefasst (12.072 € 2026 statt 12.348 €, ohne Gesundheitspflege und Bildung; Begründung: mehr Grundvorsorge durch den Staat).
  - Label 7/13/19/27 % (+2 Punkte) und Sonderstufe ein Drittel; Produkte wandern mit dem Klimapfad in höhere Stufen.
  - Erbschaftsfreibetrag 2 × jährlicher Grundbedarf.
  - Fonds, Netz und Gemeinden bleiben.
- Für das selbst bewohnte Elternhaus gibt es einen Stundungskredit zu 1 % fest, bis 20 Jahre (Antwort der Initiative).
- Umstellung jetzt, nicht erst nach C (Antwort der Initiative).

**Rechnung:**
- Neue Stufe `modell/deckung_belegt.py` (+ `.toml`) → `deckung_belegt.json`. Sie läuft vor `systemvarianten`; die Positionen kommen aus `einnahmen_belege.positionen()`, ohne Werte aus späteren Stufen.
  - Unternehmen 2,39 % BIP (belegt, Fall mittel; bis v4.96 Modellwert 4,42).
  - Übrige 2,89 % BIP, CO₂-Abzug 2028 −0,31 % BIP.
  - Erbschaften 1,31 % BIP. Herleitung: belegt beim Freibetrag 100.000 € 0,97; Faktor für den Freibetrag 25.119 € (2028) 1,489 aus der SOEP-Lognormalverteilung (DIW Wochenbericht 5/2021; Sekundärquelle, Annahme der Form); Stundung als Kassenausfall −0,145 (Anteil Elternhaus 10 %, Annahme); Zinsvorteil gegen den Fondszins 2,45 % −0,021.
- `systemvarianten.toml` 33R:
  - `belegt = true`, Einkommen mit `grundbedarf_tarif` 12.072 €.
  - Satz 33,333333, Label 7/13/19/27, effektiver Labelsatz 20,56 %.
  - Lösungsintervalle erweitert (systemvarianten 0, gesamtrechnung 5), weil die Lösung an der alten Untergrenze lag.
- Tarif zentral: `TARIF_C` und `TARIF_GB_FAKTOR` aus systemvarianten.toml. Angepasst in heute_laender, rentner_kombi, rentner_varianten, sozial_laender, laenderseiten, haushalte33, mikro_de, mikro_rentner_de, projektion33, drittel_bau und konzept33-bau.js.
  - In mikro_de lag das Lesen der Datei zunächst in einer oft gerufenen Funktion; der Lauf dauerte über 30 Minuten. Jetzt liest das Modul die Datei einmal.
- `projektion33`: Stufenwanderung des Labels (effektiver Satz nie unter dem Prüfwert).
- Kette:
  - `unternehmensbasis` und `deckung_belegt` laufen vor `systemvarianten`.
  - `e5_hebel` und `e5_varianten` sind aus der Kette genommen; ihre Ergebnisse bleiben als Stand v4.96 eingefroren, weil sie Varianten gegen die alte Rechnung sind.
- `haushaltsplan_de`: ohne E5-Spalte; neu = geltend.

**Ergebnis (geltend, 2028, Kaufkraft 2026):**
- Dividende je Erwachsenem (dynamisch) 245 / 175 / 112 / 104 € (2028/2035/2050/2060); bis v4.96 384 / 309 / 249 / 256 €. Statisch 237 / 165 / 100 / 90 €. Mit Kinderanteil 232 € je Erwachsenem, 186 € je Kind (bis v4.96: 364 / 291 €).
- Fondsbeitrag 5,32 % BIP (5,04), Zuschlag 17,3 % (15,1), Spitze 151,3 % (144,4), Z 2028 9,93 % BIP (9,35).
- Gesamtlast A 36,54 (38,64), B 40,64 (42,74).
- Vorteil alleinstehend, 42.000 €: +449 € (627).
- **Verteilung (Mikrosimulation DE, Weitergabe 80 %):**
  - Haushalte mit mehr: alle 63,1 % (79,5), erwerbsfähige 79,9 % (86,1).
  - **Rentnerhaushalte mit mehr 23,1 %, Mittel −197 € (bis v4.96: 63,7 %, −118 €).** Rentnerregel BS35 24,0 %, Mittel −187 €, oberstes Fünftel −739 €.
  - Ursache: die Dividende sinkt um rund 140 € je Erwachsenem, während die Kürzung der Altrenten unverändert bleibt. Die Rentnerregel ist auf eine Dividende von rund 380 € geeicht. Offen als R16.
- **Zur Einordnung der Dividende:** Die Lücke kommt nicht aus den neuen Regeln (sie bringen +1,46 % BIP, v4.96), sondern aus dem Ersatz der Modellwerte durch belegte Werte (B-1, v4.87–v4.93; vor allem Unternehmen −2,0 % BIP). Die Rechnung war bis v4.96 an dieser Stelle zu hoch.

**Webseite:**
- Neuer Abschnitt „Wohin das Geld fließt“ (`seite/werkzeuge/geldfluss_bau.py`, nach `gemeinschaft_bau`) in sechs Sprachen.
  - Flussdiagramm heute (2024, Eurostat Staatsfinanzen, vorläufig) gegen Goldenes Drittel (2028, `haushaltsplan_de.json`).
  - Umschalter und Wechsel alle 6 s; aus bei reduzierter Bewegung.
- Übersetzungen maschinell erstellt (Gegenlesen offen, P3).
- Texte zu Satz, Label, Freibetrag und Stundung in Seite, Konzept, Kurzfassung, Working Paper und Forschungsseite nachgezogen. Die PDFs sind neu gebaut.

**Datenquelle:**
- Eurostat gov_10a_main/gov_10a_exp 2024 (vorläufig).
- `einnahmen_belege.toml` (VGR 2024, Destatis).
- `unternehmensbasis.json`.
- SOEP-Erbschaften (DIW 5/2021, Sekundärquelle).
- Beschlüsse der Initiative 16.11.2026.

**Bewegte Zahl:** Dividende 2028 384 → 245 € je Erwachsenem; Fondsbeitrag 5,04 → 5,32 % BIP; Rentnerhaushalte mit mehr 63,7 → 23,1 %.

**Wodurch aufgefallen:** Prüfbefund B-1 (14.11.2026) und Beschluss der Initiative zur Umstellung.

**Keine neue Korrektur.** Bis v4.96 standen die Modellwerte als Annahme, offen gekennzeichnet (B23, B-1).

---

### v4.97.1 — Haushaltsplan-Papier als überholt gekennzeichnet

**Art der Änderung: PATCH (Text).** 16. November 2026. `projekt/Haushaltsplan-Deutschland-2026-11-15.md` steht auf Stand v4.95; Hinweis am Anfang
auf die geltenden Zahlen v4.97 (`haushaltsplan_de.json`, Webseite). Das private Artefakt der Haushaltsplanseite zeigt weiter Stand v4.96.
Webseite: Hinweis „Grafik seitlich verschieben“ unter 760 px Breite im Abschnitt Geldfluss (sechs Sprachen), weil das Diagramm auf dem Telefon seitlich rollt.
**Datenquelle:** keine neue. **Bewegte Zahl:** keine. **Wodurch aufgefallen:** Abgleich des Projektraums nach v4.97.

---

### v4.98 — Kurzdarstellung Rentner, Unternehmen, Plattformen, Importe und CO₂; Korrektur 94; zwei CO₂-Befunde

**Art der Änderung: MINOR (neue Prüfrechnungen), geltende Zahlen unverändert.** 16. November 2026.

**Auftrag der Initiative (16.11.2026):** Kurzdarstellung zur Rentnerregel mit Empfehlungen in Varianten; Unternehmenssteuern unplausibel gering;
Fundort der Plattformsteuern; Behandlung der Importe; strengere CO₂-Besteuerung und heutige Abbildung.

**Rechnung:**
- `modell/rentner_eichung.py` (+ `.toml`) → `rentner_eichung.json`:
  - Zerlegung v4.96 → v4.97 unter BS35: Tarif −13 €, Satz −2 €, Label −44 €, Zuschlag −11 € (Mittel der Rentnerhaushalte).
  - Varianten R0–R4, geeicht auf das Mittel v4.96 (−109 €): R1 Sätze 8,1 / 16,1 % und R2 Freibetrag 1.739 bis 3.478 € kosten je 0,39 % BIP, der Anteil mit mehr bleibt bei 24,0 %. R3 (oberer Satz 40 %) kostet 0,09 %. R4 Altersausgleich 55 € je Person kostet 0,23 % BIP, Anteil mit mehr 64,5 %.
- `modell/co2_varianten.py` (+ `.toml`) → `co2_varianten.json`: Varianten K0–K5.
  - K1 (nur bezahlte Mengen) 0,69 % BIP gegen geltend 1,07 % (−0,38, −20 € Dividende).
  - K2 (nationale Abgabe auf frei zugeteilte Mengen) 0,98 %.
  - K3 (150 €/t) 1,30 %, K4 (200 €/t) 1,59 %.
- Unternehmen: Abgleich heute gegen neu. Gewinnbezogene Steuern ohne Einkommensteuer 3,76 % BIP (2025: KSt, GewSt, nicht veranlagte Steuern vom Ertrag, Abgeltungsteuer) gegen 3,77 % BIP (2028: Unternehmen, Kapitalerträge).
- Beide Stufen sind in `alles.py` aufgenommen.

**Korrektur 94:** In v4.97 (Logbuch, Entscheidungsvorlage E5 Abschnitt 10, Antwort an die Initiative) stand als Ursache der Rentnerverluste „die
Dividende sinkt, die Rentnerregel ist auf eine Dividende von rund 380 € geeicht“. Das ist falsch. Rentner erhalten keine Dividende zusätzlich, denn sie ist in der
Bestandsrente enthalten (Korrektur 65). Die Ursache sind Label, Tarif und Zuschlag (Zerlegung oben). Aufgefallen beim Rechnen der Varianten.

**Befunde (offen, nicht eingerechnet):**
- **B-3 CO₂, freie Zuteilung:** Die belegte CO₂-Position setzt alle bepreisten Mengen an (528 Mt × 100 €/t). Im EU-ETS 1 erhielt Deutschland 2025 Erlöse für nur rund 26 % der Mengen (5,4 Mrd. € bei 73,86 €/t). Die Position ist um 0,38 % BIP zu hoch, wenn keine nationale Abgabe auf frei zugeteilte Mengen beschlossen wird (K2). Die Entscheidung liegt bei der Initiative (R17).
- **B-4 CO₂ in den Haushalten:** Die Haushaltsrechnungen (haushalte33, mikro_de, Rentner) enthalten keine CO₂-Kosten. Die Mehrlast gegenüber 2025 beträgt 0,6 % BIP; grob −41 € je Rentnerhaushalt (Ableitung). Offen als R18.

**Datenquelle:**
- BMF-Datensammlung 2026 (Sekundärquelle).
- OECD Revenue Statistics (Länderblatt DE, Anteile 2022).
- ZfK nach UBA/DEHSt (Erlöse 2025).
- UBA Methodenkonvention 3.2 (Klimakosten 300 €/t).
- Labandeira u. a. 2017 (Elastizität, Annahme).

**Bewegte Zahl:** keine geltende. **Wodurch aufgefallen:** Auftrag der Initiative; Korrektur 94 und B-3 beim Rechnen der Varianten.

---

### v4.99 — Strukturanalyse: Einnahmen nach Quelle, Ausgaben nach Zweck, heute gegen Goldenes Drittel

**Art der Änderung: MINOR (neue Prüfrechnung), geltende Zahlen unverändert.** 18. November 2026.

**Auftrag der Initiative (18.11.2026):** Die immer neuen Lücken deuten auf ein strukturelles Problem. Einnahmen grob nach Arbeit, Kapital (mit
Vermietung) und Konsum, Ausgaben nach Gemeinwesen, Unterstützung und Verwaltung; Anteile im Bestand und im Goldenen Drittel für das Durchschnittsland.

**Rechnung:** `modell/struktur_vergleich.py` (+ `.toml`) → `struktur_vergleich.json`. Spalten: EU-27 (Kommission 2024, Eurostat COFOG 2023),
Deutschland 2024 (Eurostat, eigene Zuordnung) und Modellland 33R 2028/2040/2050.
- **Einnahmen** (% BIP):
  - Arbeit: EU-27 20,3; DE 24,0; neu 9,0 (Steuern), 10,6 mit Fondszuschlag, 14,7 mit Pflichtvorsorge.
  - Kapital: EU-27 8,5; DE 6,1; neu 8,5 bzw. 10,0.
  - Konsum: EU-27 10,6; DE 9,5; neu 12,8 bzw. 15,0.
  - Anteile Arbeit / Kapital / Konsum: DE 60 / 15 / 24 %, neu 37 / 25 / 37 %.
- **Ausgaben** (% BIP):
  - Gemeinwesen: EU-27 16,7; DE 14,8; neu 13,6 (2028) bzw. 14,7 (ab 2035).
  - Unterstützung: EU-27 26,5; DE 27,6; neu 25,3, davon Altrenten 10,8 und Dividende 3,3.
  - Verwaltung: EU-27 4,2; DE 5,2; neu 3,0.
  - Zinsen: EU-27 1,7; DE 1,1; neu 1,8.
- **Abdeckung:** Allgemeine Verwaltung −2,22, Justiz −0,27 und Fernverkehrswege sind nicht eigens abgebildet (offen). Übrige Geldleistungen −3,69 (Seil, Härtefall und Dividende statt Familie, Grundsicherung, Wohngeld, Lohnersatz).
- **Gleichgewicht 2028:** Ausgaben 43,62 gegen Steuern 31,15 + Fondsbeitrag 5,32. Der Fonds nimmt 7,15 % BIP Kredit auf (gesamtlast33 dynamisch 7,09).
- **Dividende 2028 → 2060:** 3,33 → 0,67 % BIP. Zerlegung: Verteidigung −1,10, Lenkungsabgaben −1,96, Gesundheit −0,84, kalte Progression +1,25.

**Befunde (offen, R19–R21):**
- Die Dividende ist die einzige Ausgleichsgröße.
- Lenkungsabgaben (2,8 % BIP) tragen Daueraufgaben.
- Kapital ist ohne Trend gerechnet.
- Die Verwaltung der Staatsebene fehlt.
- Das Modellland mischt die Ausgaben der zehn Staaten mit Einnahmen auf deutscher Basis.

Die Empfehlungen S1–S7 stehen in `projekt/Strukturanalyse-Einnahmen-Ausgaben-2026-11-18.md`.

**Datenquelle:**
- GD TAXUD, Annual Report on Taxation 2026 (Pressemitteilung 10.07.2026).
- Eurostat Statistics Explained COFOG (EU-27 2023; maschinell gelesen, an der Quelle zu prüfen).
- Eurostat gov_10a_* DE 2024.
- BMF 2025 (Sekundärquelle).
- EU-SILC 2025.

**Zuordnungen** (Einkommensteuer auf Gewinn- und Mieteinkünfte 13,3 %, Grunderwerbsteuer zu Kapital, nicht zuordenbare Abgaben 0,36–0,70 % BIP) sind Annahmen.

**Bewegte Zahl:** keine geltende. **Wodurch aufgefallen:** Auftrag der Initiative.

---

### v4.100 — Satz und Puffer für eine auf Dauer leicht steigende Dividende; Wirkungslogik nach UNDG

**Art der Änderung: MINOR (neue Prüfrechnung), geltende Zahlen unverändert.** 18. November 2026.

**Auftrag der Initiative (18.11.2026):** Die Ausgabenteilung ist im guten Verhältnis, das Aufkommen zu gering; das stellt die 33 % in Frage. Wo läge
die Quote mit Puffer und auf Dauer leicht steigender Dividende? Was bedeutet die beigefügte UNDG-Handreichung „Theory of Change“ (2017)?

**Rechnung:** `modell/quote_optimum.py` (+ `.toml`) → `quote_optimum.json`.
- Varianten:
  - Satz 33⅓, 35, 36, 37, 38, 40 % für Einkommensspitze, Kapital, Unternehmen und Erbschaft.
  - Label fest oder mit dem Satz skaliert.
  - Regel 0 (Dividende als Rest) oder L (Lenkungsabgaben an den Fonds, die Dividende erhält die barwertgleiche Konstante 1,24 % BIP aus dem Zuschlag; Barwert bei Fondszins 2,45 % und Wachstum 3 % bis 2098).
- Weitere Setzungen:
  - Puffer 0,5 % BIP je Jahr.
  - Glättung mit realem Wachstum von 0,5 bzw. 1 % je Jahr und einer Rücklage ohne Zins.
  - Verhalten über die Elastizitäten des Kernmodells (Robust).
  - Empfindlichkeit Staatsebene +1,2 % BIP.
- Gegenprobe: geltend 174 / 102 / 81 / 47 / 48 € (projektion33: 174 / 102 / 81 / 47 / 49 €).

**Ergebnis:**
- Ohne Regel fällt die Dividende bei jedem Satz um rund 2,6 Punkte BIP bis 2060.
- Mit Regel L ist das Kriterium (ab 2035 nicht fallend, 2060 ≥ 2028) ab 37 % bei festem Label erfüllt. Mit Glättung von 1 % beginnt die Dividende bei 100 € und erreicht 137 € im Jahr 2060. Steuern 32,4 % BIP, mit Fonds 37,7 %, wirksamer Spitzensatz 43,1 %.
- Mit Staatsebene sind 40 % nötig (86 → 118 €).
- Bei ein Drittel mit Regel L und Puffer: 34 → 47 €.
- Je Punkt Satz rund 0,3 % BIP oder 17 €.

**Wirkungslogik (UNDG 2017):** Empfohlen werden:
- ein Register der Annahmen und Risiken (`projekt/annahmen.csv`, prüfbar in alles.py);
- die Wirkungslogik auf einer Seite;
- die Wirkung nach Geschlecht (Lücke);
- Beteiligung Betroffener vor der Veröffentlichung.

Der Puffer entspricht dem Prüfpunkt „Widerstandskraft“, der Altersausgleich R4 dem Prüfpunkt „niemanden zurücklassen“.

**Datenquelle:**
- Projektrechnungen (systemvarianten 33R, projektion33, gesamtlast33, fonds_geltend, struktur_vergleich).
- UNDG, Theory of Change – UNDAF Companion Guidance (2017), von der Initiative bereitgestellt.

**Bewegte Zahl:** keine geltende. **Wodurch aufgefallen:** Auftrag der Initiative.

---

### v4.101 — Szenario 38: neue Regeln mit einheitlichem Satz von 38 % durchgespielt; Korrektur 95

**Art der Änderung: MINOR (neue Prüfrechnung, berichtigte Prüfrechnung v4.100), geltende Zahlen unverändert.** 18. November 2026.

**Auftrag der Initiative (18.11.2026):** Die vorgeschlagenen neuen Regeln mit einem einheitlichen Satz von 38 % durchspielen.

**Rechnung:** `modell/szenario38.py` (+ `.toml`) → `szenario38.json`.
- Regeln:
  - Satz 38 % mit Label fest.
  - Regel L, Puffer 0,5 % BIP, Glättung 1 %.
  - Altersausgleich R4, bei 38 % neu geeicht: 103 € je Person, 0,45 % BIP.
  - CO₂ K2 (−0,09 % BIP).
- Rückwirkung der Dividende auf das Netz über netz33 je Jahr mit der gezahlten Dividende.
- Haushalte 2028:
  - mikro_de (eine Ziehung, Weitergabe 80 %) und regel_boden, mit Tarif × 38/33⅓, Dividende D0 und Zuschlag × 16,3/17,0.
  - Rentner aus rentner_eichung (BS35 mit R4).
- Gegenprobe der geltenden Regeln über denselben Weg: 246 / 175 / 112 / 103 € gegen netz33 245 / 175 / 112 / 104 €.

**Ergebnis:**
- **Dividende:** 150 € (2028), 161 € (2035), 187 € (2050), 207 € (2060), geglättet; geltend 245 → 104 €. Ab 2038 liegt sie über der geltenden.
- Rücklage höchstens 2,9 % BIP (2035), 2060 aufgebraucht.
- **Last:** Steuern 32,7 % BIP, mit Fonds 38,0 %, mit Pflichtvorsorge 42,1 % (geltend 40,6). Spitzensatz mit Zuschlag 44,2 %.
- **Haushalte 2028, mit mehr:**
  - alle 52 % (geltend 63), Erwerbsalter 66 % (80), Vollzeit 81 % (97);
  - Selbständige 33 %, −493 €; Beamte 6 %, −585 €; oberstes Dezil −959 €;
  - Rentner mit R4 64 %, −110 € (geltend 24 %, −187 €);
  - alleinstehend 42.000 € +281 € (449).
  - Relative Armutsquote 13,7 % (16,5).
- **Mit Staatsebene** (+1,2 % BIP): 81 → 112 €.

**Korrektur 95:** `quote_optimum.py` (v4.100) hat die Rückwirkung der Dividende auf das Netz nicht gerechnet (Aufstockung bis zum Grundbedarf, netz33). Die ausgewiesenen Dividenden waren zu niedrig. Berichtigt (Regel L, Label fest, Glättung 1 %):

| Satz | v4.100 | berichtigt |
|---|---|---|
| 33⅓ % | 34 → 47 € | 90 → 124 € |
| 37 % | 100 → 137 € | 163 → 224 € |
| 40 % | 149 → 204 € | 217 → 298 € |
| 37 % mit Staatsebene | – | 94 → 129 € |
| 40 % mit Staatsebene | 86 → 118 € | 148 → 204 € |

Die Schwelle des Kriteriums (37 % bzw. 40 % mit Staatsebene) bleibt. Die Aussage, ein Drittel trage keine nennenswerte Dividende, war zu scharf. Mit der Korrektur rechnet `quote_optimum.py` jetzt mit der Netz-Rückwirkung (netz_korrektur, fixpunkt); `szenario38.py` nutzt dieselben Funktionen. Die Gegenprobe geltend trifft jetzt 246 € statt 174 €. **Aufgefallen** bei der Gegenprobe des Szenarios gegen die geltende Dividende.

**Datenquelle:** Projektrechnungen (systemvarianten 33R, projektion33, netz33, gesamtlast33, rentner_eichung, co2_varianten, mikro_de mit EU-SILC 2025 und ASID 2023).

**Bewegte Zahl:** keine geltende. Berichtigt wurde die Prüfrechnung v4.100. **Wodurch aufgefallen:** Auftrag der Initiative; Korrektur 95 bei der Gegenprobe.

---

### v4.102 — Dynamik je Regelstand neu bestimmt; Szenario 38 mit eigener Dynamik; Korrektur 96

**Art der Änderung: MINOR (neue Prüfrechnung), geltende Zahlen unverändert.** 21. November 2026.

**Frage der Initiative (21.11.2026):** Der höhere Satz führt vermutlich nicht zu mehr Dynamik – war die Dynamik aus wirtschaftlicher Belebung
zuletzt angemessen eingerechnet?

**Rechnung:** `modell/dynamik_satz.py` (+ `.toml`) → `dynamik_satz.json`. Die vier vom Regelstand abhängigen Eingangswerte der Dynamik werden je Fall bestimmt:
- Nachfrageimpuls aus dem Mittel der Haushalte (mikro_de);
- Arbeitsvolumen = 0,9 + 0,05 × ln(Nettoanteil neu/heute) bei 55.000 € (grenzbelastung33; Elastizität wie im geltenden mittleren Fall);
- Investition linear im Abstand der Sätze (Annahme);
- Netto-Anreiz Fachkräfte bei 75.000 € (regel_boden).

Bürokratie, Markt und Zuversicht bleiben. Die Dividende wird mit fallbezogener Dynamik über quote_optimum/netz33 gerechnet, der Fondsbeitrag mit dynamik_geltend.fonds. Szenario 38 ist iteriert (Mittel der Haushalte ↔ Dividende).

**Ergebnis:**

| Fall | Impuls | Arbeitsvolumen | Investition | ln Netto | BIP 2028 | BIP 2060 | Dividende |
|---|---|---|---|---|---|---|---|
| geltend (Eingaben v4.84) | 5,08 | +2,8 | −0,5 | 0,184 | +1,8 % | +2,7 % | 246 / 175 / 153 / 112 / 103 € |
| geltend, Stand v4.97 (Grenzbelastung 41,9 % gegen heute 46,8 %) | 2,46 | +1,3 | −0,5 | 0,135 | +0,9 % | +1,7 % | 241 / 170 / 149 / 108 / 98 €; Fonds 5,36 % |
| Satz 38 (Grenzbelastung 47,0 %) | −0,77 | +0,9 | −0,95 | 0,054 | −0,3 % | +0,9 % | 142 → 196 € geglättet (statt 150 → 207 €); Fonds 5,39 %, Zuschlag 16,5 % |

Szenario 38 mit eigener Dynamik: 51 % der Haushalte mit mehr (52), Mittel −67 €, oberstes Dezil −980 €.

**Korrektur 96:**
- Szenario 38 (v4.101) und die Quotenrechnung (v4.100) haben die Dynamik des geltenden Stands übernommen, obwohl drei Kanäle (Beschäftigung, Investition, Fachkräfte) und der Nachfrageimpuls vom Satz abhängen.
- Die geltende Dynamik selbst (dynamik_geltend, v4.85) beruht auf festen Eingangswerten v4.84 und wurde nach der Umstellung v4.97 nicht nachgeführt.
- Folge: Die Belebung ist überzeichnet (geltend +2,7 statt +1,7 % BIP auf Dauer; Szenario 38 +2,7 statt +0,9 %). Die Dividende ist geltend um 4–6 € zu hoch, in Szenario 38 um 8–11 €.
- Die geltenden Werte sind nicht berichtigt. Die Umstellung der Eingaben in `wirtschaftsdynamik.toml [geltend]` braucht einen Beschluss, weil sie Kennzahlen und Webseite bewegt (R25).
- Aufgefallen durch die Frage der Initiative.

**Grenzen:**
- Mehr Beschäftigung senkt im Modell die Kosten der Arbeitslosigkeit im Netz nicht (fester Anteil).
- Die Grenzbelastung ist aus Sicht der Beschäftigten gerechnet, die Arbeitgeberseite steckt im Nachfragekanal.
- Belegstufen B/C.

**Datenquelle:** Projektrechnungen (wirtschaftsdynamik.toml, dynamik33.toml, dynamik_geltend, grenzbelastung33, mikro_de, regel_boden, szenario38, quote_optimum, netz33).

**Bewegte Zahl:** keine geltende. **Wodurch aufgefallen:** Frage der Initiative.

---

### v4.103 — Stabile Dividende als Maxime (½ Grundbedarf): Bedarf, Stellschrauben, Pakete

**Art der Änderung: MINOR (neue Prüfrechnung), geltende Zahlen unverändert.** 21. November 2026.

**Auftrag der Initiative (21.11.2026):**
- Die stabile Dividende (ursprünglicher Ansatz: halber Grundbedarf) als Maxime formulieren und anderweitig für Stabilität sorgen.
- Arbeit bleibt bei ein Drittel.
- Änderungsbedarf der übrigen Stellschrauben untersuchen, mit Blick auf Digitalisierung und Vereinfachung der Arbeitswelt.

**Rechnung:** `modell/stellschrauben.py` (+ `.toml`) → `stellschrauben.json`.
- Grundlage:
  - geltende Regeln mit Regel L und Puffer 0,5 % BIP;
  - Dynamik auf Stand v4.97 (dynamik_satz);
  - Netz-Rückwirkung (netz33);
  - Fonds mit von der Dividende abhängigen Altrenten Z (sozialschutz.z_klub, Lösung wie dynamik_geltend.fonds).
- Stellschrauben:
  - Boden 1/1,5/2 % des Bodenwerts, mit Kapitalisierung bei r = 3 %;
  - Kapital 38/40 % mit Investitionskanal;
  - Subventionen;
  - CO₂ K3;
  - Gesundheit digital;
  - Staatsebene 1,2 bzw. 0,6;
  - Bürokratie 40 %;
  - Trends KI und Erbschaftswelle;
  - Fonds bis 2125.
- Pakete A–E; Kennzahlen „stabil“ (fester Anteil mit Rücklage ohne Zins) und „erreichbar“ (je Jahr).

**Ergebnis:**
- ½ Grundbedarf = 516 € (2028) bis 568 € (2060).
- Lücke 6,1 / 6,7 / 6,0 / 5,1 % BIP (2028/2035/2045/2060), nach Netz-Entlastung (0,4–0,8) und Fonds-Entlastung (0,69).
- Ohne Stellschrauben stabil: 8,3 % des Grundbedarfs (86 → 94 €).
- Stärkste Hebel:
  - Fonds bis 2125: +1,77 (Schuld 206 % statt 154 % BIP);
  - Boden 2 %: +1,25;
  - Boden 1,5 %: +0,93;
  - KI-Trend: +0,69 bis 2060;
  - Kapital 40 %: +0,60, Wachstum −0,69 %;
  - Gesundheit digital: +0,31;
  - Subventionen: +0,30.
- Risiko: Staatsebene −0,6 bis −1,2.

| Paket | stabil | Dividende | 2060 erreichbar |
|---|---|---|---|
| A | 16,0 % | 165 → 182 € | 17,1 % |
| B | 18,8 % | 194 → 214 € | – |
| C | 17,8 % | – | 24,2 % |
| D | 22,5 % | 233 → 256 € | 30,9 % |
| E | 33,7 % | 348 → 383 € | 46,6 % |

**Befund zur Maxime:**
- Der halbe Grundbedarf des ursprünglichen Ansatzes (535 €, v3.43) war brutto. Davon gingen die Prämien für Gesundheit und Seil ab (472 € je Einwohner, v3.44).
- Heute sind Netz und Gesundheit steuerfinanziert (468 € je Einwohner, netz33 2028).
- Ein halber Grundbedarf in bar ist damit ein neues, höheres Ziel.
- Vorschlag: Die Dividende ist ein fester Anteil des Grundbedarfs, sinkt nie und steigt mit der Rücklage bis ½ (Fortschrittsregel).

**Datenquelle:**
- Bundesbank, Vermögensbilanzen (Bodenwert 2024 ohne Staat 6.777,6 Mrd. €; maschinell gelesen, an der Quelle zu prüfen).
- UBA, umweltschädliche Subventionen (65,4 Mrd. €, 2018).
- Destatis PM 395/2026 (Grundsteuerwerte).
- Projektrechnungen.

Wirkungen der Stellschrauben überwiegend Annahmen (toml).

**Bewegte Zahl:** keine geltende. **Wodurch aufgefallen:** Auftrag der Initiative.

---

### v4.104 — Dividendenpaket (Netz + Baranteil); Modell E mit eigener Dynamik, Fortschrittsregel und Stresstests

**Art der Änderung: MINOR (Beschluss zur Form der Dividende, neue Prüfrechnung), geltende Zahlen unverändert.** 21. November 2026.

**Beschluss der Initiative (21.11.2026):**
- Die Dividende darf ein Paket aus den steuerfinanzierten Sozialleistungen und einem Baranteil sein.
- Der Baranteil beträgt bei Erwachsenen und Kindern mindestens 100 €.
- Kommuniziert wird der Gesamtwert, von dem die Summe X für das Netz abgezogen wird.
- Auftrag: Modell E auf Dynamik und Stabilität prüfen.

**Rechnung:** `modell/modell_e.py` (+ `.toml`) → `modell_e.json`.
- **Dynamik E** (Kanäle wie dynamik_geltend, mittlerer Fall):
  - Arbeitsvolumen 1,22 % (Arbeit ein Drittel, Einkommenseffekt proportional zum Baranteil);
  - Investition −0,95;
  - Bürokratie 40 %;
  - KI +0,3 Pp/Jahr bis 2040, halb bis 2060;
  - Fachkräfte ln 0,146;
  - Nachfrage 1,82 % BIP (Mikrosimulation mit Baranteil E, abzüglich 1,64 % BIP nicht enthaltener Lasten).
  - Fixpunkt Baranteil ↔ Impuls.
- **Fonds** bis 2125 mit der Dividende von E (Z kleiner): eigener Beitrag 3,11 % BIP, 2,21 % an die Dividende, Schuld bis 181 % BIP.
- **Fortschrittsregel:** Rücklage drei Jahre über 2 % BIP → +1 Punkt je Jahr, höchstens ½.
- **Paket:** Netz X je Einwohner (netz33 mit der Dividende E, Gesundheit −4 %).

**Ergebnis:**
- Fester Anteil 34,5 % des Grundbedarfs.
- Bar 337 € je Erwachsenem / 270 € je Kind (2028), Gesamtwert 781 / 714 €.
- Mit Fortschrittsregel 2060 ½ Grundbedarf (bar 549 / 439 €, Gesamtwert 1.254 / 1.144 €). Die Rücklage bleibt nie negativ und liegt höchstens bei 7,9 % BIP.
- Dynamik: BIP 2045 +6,4 % (ohne KI +1,9 %).
- Gesamtlast 42,9 % BIP mit Vorsorge (geltend 40,6).

**Stresstests (fester Anteil, bar Erw./Kind 2028, Fondsschuld höchstens):**

| Test | fester Anteil | bar Erw./Kind 2028 | Fondsschuld höchstens |
|---|---|---|---|
| Zins 3,0 % | 30,7 % | 300/240 € | 189 % |
| Zins 3,5 % | 26,8 % | 262/209 € | 196 % |
| ohne KI | 32,4 % | 317/253 € | 193 % |
| Rezession 2032 | 34,1 % | – | – |
| Boden r = 2 % | 32,7 % | – | – |
| Kapital halb | 33,2 % | – | – |
| alles zusammen | 25,2 % | 246/197 € | 204 % |

**Befund geltend:** Der Gesamtwert ist ähnlich (700 € je Erwachsenem 2028), aber der Baranteil fällt unter 100 € (je Kind ab 2045: 97 €; je Erwachsenem 2060: 99 €). Die neue Mindestregel wäre verletzt.

**Datenquelle:** Projektrechnungen (stellschrauben, dynamik_satz, dynamik_geltend, netz33, mikro_de, regel_boden, altlasten). Wirkungen überwiegend Annahmen.

**Bewegte Zahl:** keine geltende. **Wodurch aufgefallen:** Auftrag der Initiative.

---

### v4.105 — Beschluss fester Anteil 30 %; Hintergrundrechnung CO₂ und Bodenabgabe in den Haushalten; Korrekturen 97 und 98

**Art der Änderung: MINOR (Beschluss, neue Prüfrechnung, zwei Korrekturen an Prüfrechnungen), geltende Zahlen unverändert.** 21. November 2026.

**Beschluss der Initiative (21.11.2026), E23:**
- Fester Baranteil 30 % des Grundbedarfs (293 € je Erwachsenem, 235 € je Kind, Gesamtwert 739 / 680 €, 2028).
- Die Empfehlungen aus v4.104 werden übernommen: Modell E als Arbeitsgrundlage, Zinsregel, Obergrenze der Rücklage, Bodenabgabe durchrechnen.
- Ausgestaltung der Zinsregel und der Obergrenze: Vorschlag in v4.105 (Abschnitt 5 des Papiers), Beschluss offen.

**Rechnung:** `modell/co2_boden_haushalte.py` (+ `.toml`) → `co2_boden_haushalte.json`. Dazu in `modell/modell_e.py` neue Schalter: `anteil_fest`, `boden_einschleifen_bis`, `ausgaben`; Ausgabe `anteil_tragbar_pct`.
- **CO₂ (K3):**
  - direkt 141,6 Mt (2028) nach Quintilprofil (Ariadne 2023), Aufschlag 85 €/t mit 19 % Label;
  - indirekt 27 Mrd. € Mehraufkommen, davon 60 % bei Haushalten nach Konsum (Annahme).
- **Boden 2 %:**
  - Eigentümerquote 51,3 % (65+) und 37,8 % (unter 65), logistisch im Einkommensrang (Annahme);
  - 60 % des Bodens der Haushalte selbst genutzt (Annahme), Bodenwert je Eigentümer ∝ Äquivalenzeinkommen^0,5 (Annahme);
  - Vermieter 70 % des vermieteten Bodens (Annahme);
  - Stundung ab 65 zu 1 %, 12 Jahre (Annahme); R4 für Rentner.
- **Fiskalisch:** `modell_e.rechne` mit festem Anteil 30 %, R4 (0,23 % BIP), Stundung (Zufluss 12 Jahre, ohne Rückflüsse), Einschleifen 2030/2032/2037, Zinsfall 3,0 % mit nötigem Mehraufkommen.

**Ergebnis:**
- **CO₂:** 62 € je Haushalt und Monat (Dezil 1: 32 €, 2,2 % des Nettos; Dezil 10: 98 €, 1,0 %); zusammen 30,6 Mrd. €.
- **Boden:**
  - Eigentümer +166 € im Monat; Mieter −21 € ohne Umlage, +112 € mit Umlage; Vermieter 15,9 Mrd. €.
  - Wertverlust 37 % (72.000 € je Eigentümer, 2.063 Mrd. € bei Haushalten).
- **Haushalte, alles zusammen** (Stundung, keine Umlage, R4):
  - 70 % mit mehr, Mittel +182 €; Erwerbsalter 76 % / +321 €; Rentner 57 % / −147 €.
  - Ohne Stundung: Rentner mit Eigentum 5 %. Mit Umlage: alle 59 %, Rentner zur Miete 13 %. Ohne R4: Rentner 15 %.
- **Fester Anteil 30 %:**
  - Mit R4 und Stundung tragbar bis 30,7 %, Rücklage mindestens +0,25 % BIP.
  - Einschleifen bis 2030: Brücke −0,66 % BIP; bis 2037: −4,09 % BIP.
  - Zinsfall 3,0 %: es fehlen 0,52 % BIP (Boden allein 3,15 %).

**Datenquelle:**
- DIW Wochenbericht 42/2024; Ariadne/PIK-MCC (November 2023, an der Quelle zu prüfen).
- Bundesbank Vermögensbilanzen (maschinell gelesen).
- Mikrozensus 2022 (Destatis; Altersverteilung über Haus & Grund, Sekundärquelle).
- Grundsteuer D29A; Projektrechnungen.

**Bewegte Zahl (Prüfrechnungen, nicht geltend):**
- Boden 2 %: +1,25 → +1,13 % BIP.
- Modell E: fester Anteil 34,5 → 33,7 %, bar 337 → 329 €.
- Stellschrauben-Paket A: 16,0 → 15,2 %; Paket D: 22,5 → 21,7 %.

**Wodurch aufgefallen:** Beim Aufbau der Haushaltsrechnung (Grundsteuer je € Bodenwert gegen τ₀ der Kapitalisierung).

---

### v4.106 — Baranteil ein Drittel des Grundbedarfs; Nicht-Arbeit einheitlich, Vermögensteuer geprüft, Übergang über den Fonds; Korrektur 99

**Art der Änderung: MINOR (Beschluss, neue Prüfrechnung), geltende Zahlen unverändert.** 21. November 2026.

**Beschluss der Initiative (21.11.2026), E24 (ersetzt den Anteil aus E23):**
- Fester Baranteil ein Drittel des Grundbedarfs statt 30 %.
- Keine Bodenabgabe über 2 % hinaus.
- Mehrbedarf und Zinsregel über eine gleichmäßige Belastung aller Einkommensarten außer Arbeit; Vermögensteuer prüfen.
- Übergang über den Fonds.

**Rechnung:** `modell/anteil_drittel.py` (+ `.toml`) → `anteil_drittel.json`. In `modell_e.py` neuer Schalter `kapital_satz` (Mehraufkommen über `stellschrauben.kapital`, Investitionskanal und Lasten außerhalb der Mikrosimulation mit dem Satz).
- Kosten wie v4.105: R4 und Stundung.
- Boden in Schritten bis 2030 bzw. 2032; der Fehlbetrag ist ein Fondskredit, zurückgezahlt als Annuität über 15 Jahre zu 2,45 %.
- Suche des kleinsten Satzes (38 bis 48 %), bei dem ein Drittel tragbar ist.
- Vermögensteuer-Varianten (Pareto wie vermoegensbasis33, PHF und DIW, 50 % Ausweichen).
- Zinsfall 3,0 %.

**Ergebnis:**
- Paket 2028: 325 / 260 € bar, Gesamtwert 769 / 704 €.
- Übergang bis 2030: Kredit 1,17 % BIP, Rückzahlung 0,094 % BIP 2031–2045.
- V1: nur Nicht-Arbeit 44 % (BIP 2045 +5,8 statt +6,4 %, Rücklage min. +0,37).
- V2: 40 % und Vermögensteuer 1,5 % ab 1 Mio. € (Rücklage min. +0,04, knapp).
- V3: 38 % und 2 % ab 1 Mio. € (+0,46 bis +0,77 % BIP).
- Zinsfall 3,0 %: über Nicht-Arbeit allein nicht erreichbar (48 %: 31,0 %); mit Vermögensteuer 2 % ab 1 Mio. € und 42 % erreichbar.
- Befund: Die Fortschrittsregel kann die Rücklage ins Negative führen (Übergang bis 2032: −0,78 % BIP). Vorschlag einer Zehnjahresvorschau (R30).

**Datenquelle:** Projektrechnungen; PHF 2021 (Bundesbank), DIW WB 29/2020 (eine Studie); Literatur zur Vermögensteuer (BVerfG 2 BvL 37/91, OECD 2018, Jakobsen u. a. 2020, Brülhart u. a. 2022; nicht erneut an der Quelle geprüft).

**Bewegte Zahl:** keine geltende. Prüfrechnung: Baranteil 293 → 325 € je Erwachsenem (2028).

**Wodurch aufgefallen:** Auftrag der Initiative. Korrektur 99: beim Rechnen der Kapitalseite.

---

### v4.107 — Neustart: Grundsystem und zumutbarer Altlastendienst getrennt; Beteiligung der Kreditgeber; Ausrichtung an den Nachhaltigkeitszielen

**Art der Änderung: MINOR (neue Prüfrechnung, Überarbeitungsvorschläge), geltende Zahlen unverändert.** 16. Dezember 2026.

**Auftrag der Initiative (16.12.2026):**
- Allgemeingültigkeit erhöhen; das Altlastenthema ins Abseits stellen.
- Die Grundverhältnisse nach einem gedanklichen Neustart perfektionieren.
- Einen zumutbaren Altlastendienst definieren. Erdrückt die Schuldenlast künftige Generationen, verzichten Kreditgeber gegebenenfalls auf Gewinne und Rückzahlungen.
- Konsequente Ausrichtung an den Nachhaltigkeitszielen; auf zwei Seiten, einfach, logisch, kommunizierbar.

**Rechnung:** `modell/neustart_altlastendienst.py` (+ `.toml`) → `neustart_altlastendienst.json`. Grundlage Modell E, ein Drittel, V2 (v4.106).
1. **Grundsystem ohne Altlasten:** ohne den Teil des Zuschlags, der über die kleineren Altrenten an die Dividende geht (fonds_entlastung, 2,38 % BIP), ohne R4, Stundung und Übergang. Dazu mit allen Hebeln an ihrer Grenze: Nicht-Arbeit 44 %, Label +2 (+0,62 % BIP statisch, `quote_optimum.deckung`), Vermögensteuer 2 % ab 1 Mio. €.
2. **Altlastendienst:** Fondspfad wie `stellschrauben.fonds_c` mit festem oder zeitabhängigem Beitrag.
   - Deckel ein Zehntel der Steuern (3,35 % BIP), im weiten Sinn einschließlich R4, Stundung und Übergangskredit.
   - Jahr unter 60 % BIP; nötiger Zinsverzicht oder Schnitt der Staatsschuld 2028 für 60 % bis 2098; Fondszins 2,45 / 2,0 / 3,0 %.

**Ergebnis:**
- **Grundsystem allein:** 21,8 % des Grundbedarfs (214 €). Mit allen Hebeln 28,5 bis 29,9 % (280 bis 293 €); ein Drittel über die Fortschrittsregel zwischen 2045 und 2050. Für ein Drittel ab Start fehlen 0,9 bis 1,1 % BIP.
  - Näherung: Der Abzug des Zuschlagsanteils ist konstant mit 2,38 % BIP angesetzt; bei kleinerer Dividende wären es 2,17 bis 2,29. Der Anteil liegt deshalb um 0,5 bis 1 Punkt zu niedrig.
- **Zusammensetzung der Altlast:** 80 % Renten. Für 2098 entfallen 3,6 der nötigen 4,49 % BIP auf die Altrenten über der Dividende und 0,89 auf die Staatsschuld.
- **Deckel ein Zehntel (weit):**
  - Bei 2,45 %: unter 60 % im Jahr 2106, Spitze 172 %; für 2098 ist ein Zins von höchstens 2,11 % oder ein Schnitt von 47 % der Staatsschuld nötig.
  - Bei 2,0 % (Regel Wachstum − 1 Punkt): 2097, Spitze 156 %.
  - Bei 3,0 %: 2123, Spitze 200 %; ein Schnitt der Staatsschuld allein reicht nicht.

**Vorschläge (Papier, zwei Seiten):**
- Zwei Ebenen: Grundsystem (allgemeingültig) und Altlastendienst (national, befristet, höchstens ein Zehntel, bis unter 60 % BIP, spätestens 2098).
- Beteiligung der Kreditgeber in zwei Stufen: Zinsdeckel Wachstum − 1 Punkt, dann Schnitt per Mehrheitsklausel.
- Jede Regel mit einem UN-Indikator.

**Datenquelle:** Projektrechnungen; UN Statistics Division, SDG-Metadaten 10.4.2 und 17.1.2, Extended Report 2025 Ziel 17 (Websuche 16.12.2026); AEUV Protokoll Nr. 12; ESM-Vertrag Art. 12 Abs. 3.

**Bewegte Zahl:** keine geltende. Neu: Grundsystem ohne Altlasten 21,8 % des Grundbedarfs.

**Wodurch aufgefallen:** Auftrag der Initiative. Befund beim Rechnen: Die Dividende von einem Drittel stützt sich mit 2,4 % BIP auf den Altlastenzuschlag.

---

### v4.108 — Rentner als Kreditgeber: Beitragsanspruch und politische Zusage getrennt; zumutbare Rückgabe

**Art der Änderung: MINOR (neue Prüfrechnung, Vorschlag), geltende Zahlen unverändert.** 16. Dezember 2026.

**Auftrag der Initiative (16.12.2026):**
- Rentner sind gedanklich Kreditgeber.
- Der Anspruch aus eingezahlter oder eingebrachter Leistung wird von politischen Zuwendungsversprechen getrennt; diese müssen beim Neustart nicht übernommen werden.
- Eingebrachte Leistung wird konkret erfasst und als zumutbarer Anteil am BIP zurückgegeben; Zumutbarkeit für kommende Generationen.

**Rechnung:** `modell/rentenanspruch_neustart.py` (+ `.toml`) → `rentenanspruch_neustart.json`.
- Altrenten über der Dividende wie `sozialschutz.z_pfad` (anteilige Verrechnung T1).
- Regeln: geltend (BS35); B1 nur Beitragsanspruch, Dividende angerechnet; B2 nur Beitragsanspruch, Dividende ersetzt die politische Zusage (ohne Anrechnung).
- Politischer Anteil p = 31 % (Spanne 25–35 %), für alle Staaten und Beamte.
- Altlastendienst weit wie v4.107: nötiger Dienst für 60 % bis 2098; mit Deckel ein Zehntel Jahr unter 60 %, Spitze; zumutbare Rückgabequote q.

**Ergebnis (Fondszins 2,45 %):**
- Geltend: Dienst 3,77 % BIP (11,3 % der Steuern), unter 60 % im Jahr 2106, Spitze 172 %.
- B1: 2,64 (7,9 %), 2086, Spitze 115 %, q = 100 %.
- B2: 3,61 (10,8 %), 2103, Spitze 164 %, q = 92 %; mit Zinsregel (2,0 %) 3,07 % BIP, q = 100 %.
- Die Ersparnis von B1 (1,1 % BIP) entspricht der Lücke des Grundsystems für ein Drittel ab Start (v4.107).

**Datenquelle:**
- DRV Bund, nicht beitragsgedeckte Leistungen 2023: 124,1 Mrd. € (erweiterte Abgrenzung; über Ihre-Vorsorge und Berliner Zeitung, Sekundärquellen).
- Ausgaben 2024: 397,4 Mrd. €, Beiträge 305,3 Mrd. € (Ihre-Vorsorge nach DRV).
- BT-Drs. 20/14454 (2020: 112 Mrd. €). Websuche 16.12.2026.

**Bewegte Zahl:** keine geltende. Neu: nötiger Altlastendienst 3,77 → 2,64 % BIP (B1).

**Wodurch aufgefallen:** Auftrag der Initiative.
- Beim Rechnen zuerst die Dividende ohne die anteilige Verrechnung (T1) angerechnet. Der geltende Fall wich deshalb von v4.107 ab (unter 60 % im Jahr 2095 statt 2106); auf T1 umgestellt, vor der Veröffentlichung, keine Korrektur.

---

### v4.109 — Beschlüsse B2 und Zehntel; Herleitung des Zehntels; Mindestrente nach B2 (R32); Vorschlag zur Webseite

**Art der Änderung: MINOR (Beschlüsse, neue Prüfrechnung, Vorschlag), geltende Zahlen unverändert.** 17. Dezember 2026.

**Beschlüsse der Initiative (17.12.2026):**
- E26: Rückgabe nach B2.
- E27: höchstens 10 % der Steuern für Altaufgaben, mit nachvollziehbarer Herleitung.
- Auftrag: alles rechnen, Vorschlag zur Überarbeitung der Webseite.

**Rechnung:** `modell/zehntel_herleitung.py` (+ `.toml`) → `zehntel_herleitung.json`.
- **A:** nötiger fester Anteil der Steuern nach B2 für 60 % BIP zur Frist (2078/2098/2125) × Fondszins (2,0/2,45/3,0) × politischer Anteil (25/31/35 %); Barwert der Altlast 2028.
- **B:** Spielraum unter dem Zehntel für eine Brücke (E25).
- **C:** R32, Aufstockung der Rentnerhaushalte bis zum Grundauskommen in `mikro_rentner_de`, geltend (BS35) gegen B2 (69 % der Zusage + Dividende 325 € je Person).
- **D:** äußere Anker.

**Ergebnis:**
- Barwert der Altlast 422 % BIP (Staatsschuld 81, Altrenten B2 312, Übergang 29) = 12,6 Jahressteuern.
- Gleichmäßig über 70 Jahre: 10,8 % der Steuern bei 2,45 %, 9,2 % bei 2,0 %, 12,8 % bei 3,0 %; 50 Jahre 14 bis 17 %, 97 Jahre 5 bis 9 %.
- Anker:
  - Stabilitätsrat: Schwelle der Zins-Steuer-Quote des Bundes 9,4 % (2022).
  - Zins-Steuer-Quote des Bundes 1,5 bis 21,3 % (1990–2025).
  - LIC-DSF 14/18/23 %.
  - London 1953: 3–5 % der Exporterlöse.
  - Bundesmittel an die Rente 11,5 % aller Steuern (2024).
- Spielraum unter dem Zehntel: +0,27 % BIP (2,0 %), −0,27 (2,45 %) ⇒ E25 (a) empfohlen.
- **R32:** Aufstockung 2,2 → 0,9 Mrd. € (−0,03 % BIP); Rentnerhaushalte im Mittel −312 € gegen heute (geltend −197 €); mit mehr 20 % statt 23 %.

**Vorschlag Webseite:** `projekt/Webseite-Ueberarbeitung-Vorschlag-2026-12-17.md`.
- Drei Zahlen; Abschnitte „Kapital und Arbeit gleich behandelt“ und „Transformationsdividende“ ersetzen.
- Neue Bausteine „Ein Zehntel für das Alte“ und „Was Sie eingezahlt haben, bekommen Sie zurück“; Geldfluss mit zwei Bändern.
- Voraussetzung: Umstellung der geltenden Rechnung (Stand D).

**Datenquelle:**
- Stabilitätsrat (BMF-Monatsbericht 1/2023); bpb; IMK Policy Brief 219 (2026); IWF LIC-DSF (2026).
- NBER w22557; Guinnane (Yale EGC 880); CADTM (Sekundärquelle); IG Metall nach DRV (Sekundärquelle). Websuche 17.12.2026.

**Bewegte Zahl:** keine geltende. Neu: Herleitung 10,8 % / 9,2 % der Steuern.

**Wodurch aufgefallen:** Auftrag der Initiative. Befund: B2 senkt die Aufstockung; die vermutete Lücke (R32) entsteht nicht.

---

### v5.0.0 — Stand D wird geltend: Grundsystem und Altlastendienst getrennt; Begriff der Altlasten; Webseite als Vorentwurf (deutsch); Korrektur 100

**Art der Änderung: MAJOR (Wechsel der geltenden Rechnung von Stand C auf Stand D).** 17. Dezember 2026.

**Beschlüsse der Initiative (17.12.2026):**
- **E28 Begriff der Altlasten:** „Altlasten sind alle Zahlungspflichten aus der Zeit vor dem Neustart: Staatsschulden, Rentenansprüche aus eingezahlten Beiträgen und die Kosten des Übergangs. Fällige Garantien kommen hinzu. Laufende Aufgaben wie der Erhalt von Straßen und Schulen gehören nicht dazu.“
- Version 5.0 mit umgestellter Rechnung; deutsche Webseite als Vorentwurf.
- **E24 entschieden: V2** (Nicht-Arbeit 40 %, Vermögensteuer 1,5 % ab 1 Mio. €).
  - Grundlage der Entscheidung: Rückfrage nach Korrektur 100, Antwort „V2 wie bisher“.
- **E25 entschieden:** Die Dividende startet mit dem, was das Grundsystem trägt; ein Drittel ist Ziel über die Fortschrittsregel.

**Rechnung:** `modell/stand_d.py` (+ `.toml`) → `stand_d.json`; Prüfung `modell/pruefe_stand_d.py` (acht Regeln, Kette).
- `co2_boden_haushalte.main` nimmt Parameter (Anteil, Dividende, Zuschlagsfaktor, Rentenkürzung) und kann nur die Haushalte liefern; die eigene Ausgabe ist unverändert.
- **Grundsystem:** Modell E mit V2, ohne den Zuschlagsanteil, der bisher über die Altrenten an die Dividende ging. Dieser Anteil ist abhängig vom Anteil iteriert (2,06 % BIP; v4.107 nahm 2,38 konstant).
  - Fester Anteil = größter tragbarer Anteil in Schritten von 0,1 Punkten mit Rücklage ≥ 0.
- **Altlastendienst:** Deckel ein Zehntel der Steuern des Grundsystems.
  - Er umfasst Staatsschuld, Beitragsansprüche nach B2 mit Anteilsrente q (für 60 % BIP bis 2098 bei 2,45 %), Altersausgleich R4, Stundung und Übergangskredit der Bodenabgabe.
- **Haushalte:**
  - Mikrosimulation mit der Dividende des Grundsystems und dem Zuschlag ein Zehntel (Faktor 0,587 auf den alten Zuschlag).
  - CO₂, Bodenabgabe (Stundung ab 65, keine Umlage), Rentner nach B2: 69 % × q der Zusage + Dividende.

**Ergebnis (2028, Kaufkraft 2026, DE):**
- **Dividende:** fester Anteil 23.7 % des Grundbedarfs.
  - Paket 679 € je Erwachsenem (bar 231, Netz 448), 633 € je Kind (bar 185).
  - Ein Drittel um 2060; ohne KI-Trend bleibt der Anteil bei 23.7 %.
- **Altlastendienst:** 3.38 % BIP; Anteilsrente 93 % (Zinsregel 100 %, Zins 3 %: 75 %).
  - Fondsspitze 150 % BIP (2058), unter 60 % im Jahr 2098, getilgt 2117.
- **Gesamtlast:** 41.2 % BIP.
- **Haushalte:**
  - 59.4 % mit mehr, Mittel +161 €.
  - Erwerbsalter 78.0 % / +395 €.
  - **Rentner 15.1 % / -394 €** (Eigentümer -532 €, Mieter -248 €).
- **Befund zu den Rentnern:** Unter B2 mit pauschal 31 % politischem Anteil, Anteilsrente 93 % und einer Dividende von 231 € stehen nur 15 % der Rentnerhaushalte besser als heute (R35).

**Umgestellt:** README (Abschnitt „Aktueller Stand“), `CLAUDE.md` (geltende Rechnung), `KENNZAHLEN.md` (neuer Abschnitt Stand D vorne), `alles.py` (Stufen stand_d, pruefe_stand_d).
**Noch auf Stand C (R34):** Konzept, Kurzfassung, Working Paper, Forschungsseite, Webseite in sechs Sprachen, Rechner, übrige Abschnitte der Kennzahlen.
**Webseite:** Vorentwurf deutsch `seite/werkzeuge/stand_d_bau.py` → `seite/stand-d/de.html`, Zahlen aus `stand_d.json`. Nicht veröffentlicht; ohne Impressum.

**Korrektur 100:** siehe Tabelle.

**Datenquelle:** Projektrechnungen v4.104 bis v4.109; Quellen dort.

**Bewegte Zahl (geltend):** Dividende 2028 je Erwachsenem bar 232 € (Stand C) → 231 € (Stand D); 2060 99 € → 414 €. Gesamtlast 40,6 → 41.2 % BIP. Altlast: Zuschlag 17 % → Altlastendienst ein Zehntel.

**Wodurch aufgefallen:** Auftrag der Initiative; Korrektur 100 beim Zusammenführen der Hebel.

---

### v5.1.0 — Haushalt Deutschland in Stand D (Flussbild, Vorzeichenwechsel); zweiter Vorentwurf der deutschen Webseite

**Art der Änderung: MINOR (neue Prüfrechnung, Webseitenentwurf; geltende Zahlen unverändert).** 18. Dezember 2026.

**Auftrag der Initiative (17.12.2026):** Vorentwurf deutlich stärker an Aufbau und Inhalten der vorhandenen Seite ausrichten. Zehntel und Altlasten sind kein Hauptthema und stehen am Ende. Im Mittelpunkt stehen der Vorzeichenwechsel im Zeitalter der Digitalisierung (Arbeit kann nicht Hauptstütze des Aufkommens bleiben) und das „große Erbe“, dessen Früchte als Dividende an alle gehen, abgegrenzt vom kleinen, steuerfreien persönlichen Erbe. Erhalten bleiben die Grafiken Label, Geldfluss (heute und im Konzept), Nachhaltigkeit und Teilnehmerstaaten mit Weltkarte. Dazu: Verteilung nach Einkommenszehnteln leichter lesbar, die 17 Ziele als Liste mit dem, was das Konzept erreichen kann, Einladung an alle Menschen.

**Rechnung:** `modell/haushaltsplan_d.py` (+ `.toml`) → `daten/aggregate/haushaltsplan_d.json` (Stufe nach `stand_d` in `alles.py`).
- Grundlage: Haushaltsplan Deutschland Stand C (`haushaltsplan_de.json`) mit den Stellschrauben von Stand D (Nicht-Arbeit 40 %, Boden 2 % voll eingeführt, Vermögensteuer 1,5 % ab 1 Mio. €, CO₂ 150 €/t, Subventionsabbau); Dividende und Altlastendienst aus `stand_d.json`; Altrenten nach B2 für Deutschland aus `rentenanspruch_neustart.json`.
- **Ergebnis (% BIP 2028, DE):** Steuern 33.80; Altlastendienst 3.38; Ausgaben Dividende 4.67, Gesundheit 7.05, Netz 2.39, Bildung 5.21; Fonds: Renten nach B2 und Altersausgleich 8.96, Zinsen 1.04, Kredite 6.62; konsolidiert 43.8.
- **Rest nach den Ausgaben: 2.55 % BIP** („Rücklage und Ausgleich“). Im Mischland von Modell E liegt die Rücklage 2028 bei rund 0,2 % BIP. Die Abweichung ist nicht geklärt (R36): Deutschland hat eine überdurchschnittliche Basis, die Dividende ist für alle Teilnehmerstaaten im Durchschnitt gerechnet, und Posten der Staatsebene sind im deutschen Plan anders abgegrenzt. Der Rest wird auf der Seite offen ausgewiesen und nicht als Spielraum bezeichnet.
- **Vorzeichenwechsel (Anteil am Aufkommen):** Arbeit 66.2 % → 30.9 %; Kapital, Unternehmen, Boden, Erbe, Vermögen 8.6 % → 26.1 %; Konsum 24.1 % → 35.6 %; Klima 1.0 % → 7.3 %. Annahme: Einkommensteuer und alle Sozialbeiträge gelten als Last auf Arbeit; die Einkommensteuer enthält auch Renten und Kapitalerträge, soweit nicht gesondert erfasst. Der Anteil der Arbeit heute ist dadurch eher überzeichnet.

**Webseite:** `seite/werkzeuge/stand_d_bau.py` neu (zweite Fassung). Grundlage ist jetzt die vorhandene Seite `seite/stand-c/de.html`; das Skript ändert sie abschnittsweise.
- Neu: Abschnitte „Der Vorzeichenwechsel“ (zwei Balken heute/Goldenes Drittel) und „Das große Erbe“ (kleines Erbe frei, großes Erbe trägt mit; Dividendenpaket 679 €) nach „Das heutige System“.
- Konzeptkarten auf Stand D (40 %, Boden 2 % mit Stundung, Vermögen ab 1 Mio. €, Label 7/13/19/27/33⅓, CO₂ 150 €/t, Dividende als fester Anteil).
- Geldfluss mit Daten aus `haushaltsplan_d.json`; Band „Altlastendienst (höchstens ein Zehntel)“ statt Zuschlag.
- Verteilung nach Einkommenszehnteln mit Leseanleitung (Gruppe 1 = die 10 % mit den niedrigsten Einkommen); Gini-Teil und Vergleichstabelle von Stand C verborgen.
- Zeitpfad als Treppe des festen Anteils; 17 Ziele als Liste mit eigenen nummerierten Kacheln (keine offiziellen UN-Symbole im Entwurf); „Was von gestern bleibt“ (Zehntel, Rückgabe der Beiträge, Rangfolge bei Knappheit) am Ende; Einladung zum Mitdenken an alle.
- Rechner und 100-€-Regler (Zahlen von Stand C) verborgen, bis sie umgestellt sind (R34). Weltkarte, Kommunenrechner und Geldfluss laufen ohne Skriptfehler (Prüfung im Browser bei 1280 und 400 px, keine waagrechte Verschiebung).

**Befund zur Aussage „untere 9 von 10“:** Im Mittel haben die Zehntel 2 bis 9 deutlich mehr (+172 bis +304 €), Zehntel 1 im Mittel +1 €; dort haben nur 40 % der Haushalte mehr. Die Seite sagt deshalb „mehr oder gleich viel, in acht davon deutlich mehr“ und färbt Zehntel 1 grau. Höherer Satz auf Kapitaleinkommen und Vermögensteuer sind noch nicht je Haushalt eingerechnet (R29).

**Datenquelle:** Eurostat, Staatsfinanzen 2024 (vorläufig), über `haushaltsplan_de.json`; Projektrechnungen `stand_d.json`, `rentenanspruch_neustart.json`.

**Bewegte Zahl:** keine geltende Zahl. Neu ausgewiesen: Anteil der Arbeit am Aufkommen DE 66.2 % → 30.9 %; Rest Deutschland 2028 2.55 % BIP (R36).

**Wodurch aufgefallen:** Auftrag der Initiative; Rest beim Aufstellen des Flussbilds für Deutschland.

---

### v5.2.0 — Treffgenauigkeit (unterstes Zehntel, Rentner); Altvermögen und Altlasten als Paar, Aufgabenheft mit Zielbudget; Webseite gekürzt

**Art der Änderung: MINOR (zwei Prüfrechnungen, Arbeitspapier, Webseitenentwurf; geltende Zahlen unverändert).** 18. Dezember 2026.

**Auftrag der Initiative (18.12.2026):**
- Seite kürzen: Das Thema Staat–Kommune–Einzelner bleibt Teil des Konzepts, aber nicht auf der Seite.
- Frage, ob die Länderkarte ihre Funktion geändert hat.
- Bessere Lösung für arme Rentner und das unterste Einkommenszehntel: Sind die Haushalte treffgenau genug abgebildet? Zeitliche Effekte und befristete Übergänge berücksichtigen; kein Start innerhalb der nächsten fünf Jahre.
- Ein Werkzeug im Altlastenbaukasten: Staatsreserven und nicht benötigtes Vermögen auflösen, als allgemein gehaltenes Aufgabenheft mit Zielbudget; Altvermögen und Altlasten als Paar.

**Webseite:** Abschnitte „Starke Kommunen und Regionen …“ (Ebenen) und „Kommunen und Regionen rechnen selbst“ verborgen; die Seite ist rund 11 % kürzer.
- Weltkarte: gegen Stand C geprüft, gleiches Skript, gleiche Staaten, gleiche Schaltflächen und Zahlen (41 mit Partnern / 34 ohne). Keine Funktionsänderung gefunden.

**Rechnung 1:** `modell/treffgenauigkeit.py` (+ `.toml`) → `treffgenauigkeit.json`. Zerlegung des geltenden Falls von Stand D; Gegenprobe gegen `stand_d.json` bestanden.
- `co2_boden_haushalte.main` liefert auf Wunsch die Zeilen (`zeilen=True`); die übrigen Ausgaben sind unverändert.
- **Zehntel 1** (5.25 Mio. Haushalte):
  - Zusammensetzung: Bürgergeld 44,6 % (−63 €), Rentner 37,9 % (+44 €), Minijob 10,4 % (−31 €).
  - Aufstockung heute 77.2 %, neu 76.5 %.
  - Ursachen der Verluste: das Grundauskommen Kinderloser liegt unter dem heutigen Bürgergeld (allein 1.024 statt 1.083 €, Paar 1.530 statt 1.632 €), und CO₂ kostet im Mittel 32 €.
- **Rentner:** im Mittel −395 €. Nach Fünfteln des Netto heute: −16 / −115 / −259 / −457 / −1.127 €.
  - Variante „nur GRV“ (kleine Renten realistischer): −89 / −278 / −491 / −751 / −1.648 €.
  - Die verwundbare Gruppe ist das zweite Fünftel knapp über dem Grundauskommen.
- **Hebel (2028, Mrd. € je Jahr):**
  - H0 Grundauskommen ≥ heute: 1,5.
  - H1 CO₂ im Grundbedarf: 2,5.
  - H3 Besitzstand der unteren Hälfte der Rentner: 8,5.
  - H4 Einschleifzone bis zum 3. Quartil: 15,2.
  - H0 + H1 + H3: Zehntel 1 mit 80 % mehr (Mittel +52 €), alle Haushalte 64,7 %.
- **Zeitpfad (Start 2032):** Bestand nach Gompertz (e65 19,6, Annahme); Inflation 2 %; rentennahe Jahrgänge 5 % Zugang je Jahr, zehn Jahre auslaufend.
  - Barwert der Einschleifzone: nominal eingefroren 51 Mrd. € (nur GRV 137), real lebenslang 187 (366).

**Rechnung 2:** `modell/altvermoegen.py` (+ `.toml`) → `altvermoegen.json`.
- Potenzial rund 321 Mrd. € (6.8 % BIP), Spanne 148–458.
  - Grundlage: Finanzvermögen 1.199,1 Mrd. € (Destatis, Ende 2025) mal Quoten je Instrument (Annahme, Struktur nach Bundesbank), Rücklagen der Sozialversicherung 80 %, abzüglich KENFO.
- Altlastendienst: Anteilsrente 100 % bräuchte einen Einmalbetrag von 20.89 % BIP; je 1 % BIP steigt sie nur um 0,33 Punkte.
- **Zielbudget-Vorschlag 150 Mrd. € (3.2 % BIP):** sanfte Landung der Bestandsrentner (obere Spanne) plus Reserve; Ausbaustufe 400 Mrd. €.
- Arbeitspapier: `projekt/Aufgabenheft-Altvermoegen-und-Altlasten-2026-12-18.md`.

**Vorgeschlagene Entscheidungen:** E29 (Paar, Einmalvermögen nur für Einmalaufgaben), E30 (sanfte Landung, Zielbudget), E31 (Grundauskommen ≥ heute, CO₂ im Grundbedarf).

**Datenquelle:**
- Destatis, PM Nr. 335 vom 22.09.2026.
- Deutsche Bundesbank, Finanzierungsrechnung VIII.2 (01.06.2026, maschinell gelesen; Positionen 1,2 % über der Summe, an der Quelle zu prüfen).
- Bundesbank, Geschäftsbericht 2025 (Gold, nur als Merkposten).
- DRV, Kennzahlen (Nachhaltigkeitsrücklage 41,3 Mrd. €).
- KENFO 25,6 Mrd. € (Sekundärquelle).
- Projektrechnungen.

**Bewegte Zahl:** keine geltende Zahl. Neu: Zehntel 1 im Mittel 0 € (Zerlegung), Rentner im 2. Fünftel −115 € (nur GRV −278 €), Potenzial Altvermögen ≈ 320 Mrd. €, Zielbudget 150 Mrd. €.

**Wodurch aufgefallen:** Auftrag der Initiative; Untergrenze der Erwerbshaushalte beim Vergleich der Typhaushalte ohne Einkommen.

---

### v5.3.0 — Arbeit im Alter und fließende Lebensarbeitszeit: Potenzial, Anrechnung am Boden, Ansätze

**Art der Änderung: MINOR (Prüfrechnung, Arbeitspapier; geltende Zahlen unverändert).** 19. Dezember 2026.

**Auftrag der Initiative (19.12.2026):** Potenzial einschätzen, wenn Menschen im Rentenalter leichter ein kleines Arbeitseinkommen haben (wenige Stunden leichter Arbeit je Woche). Ziel: ein fließenderer Wandel der Wochenarbeitszeit über das Leben, eine schwächere Trennung von „erwerbstätig“ und „nicht erwerbstätig“. Ansätze prüfen.

**Rechnung:** `modell/arbeit_im_alter.py` (+ `.toml`) → `arbeit_im_alter.json`.
- Annahmen: 8 Stunden je Woche, 44 Wochen, 15 € je Stunde (Kaufkraft 2026); zusätzliche Quoten 65–69 / 70–74 als Szenarien.
- Ergebnis je Szenario (zusätzliche Erwerbstätige, Vollzeitäquivalente, Arbeitseinkommen, Steuern Stand D):
  - S1 (+5 / +3 Punkte): 0,40 Mio., 83.000, 2,1 Mrd. €, 0,5 Mrd. €.
  - S2 (Estland): 1,10 Mio., 228.000, 5,8 Mrd. €, 1,5 Mrd. €.
  - S3 (Japan, obere Schranke): 2,96 Mio., 613.000, 15,6 Mrd. € (0,33 % BIP), 4,0 Mrd. €.
- Haushalte: 2,3 Stunden je Woche gleichen den mittleren Verlust im 2. Fünftel der Rentner aus (−115 €); in der Variante „nur GRV“ 5,7 Stunden (−278 €).
- **Befund am Boden:** Stand D rechnet Arbeitseinkommen von Rentnern mit Aufstockung voll an (`mikro_rentner_de.neu_haushalt`: max(y, boden)). Im Erwerbsalter gilt dagegen die Halbanrechnung.
  - Von 440 € bleiben 0 €; heute bleiben 132 € (§ 82 Abs. 3 SGB XII).
  - Halbanrechnung: 220 €; Kosten überschlägig 0,31 Mrd. € je Jahr.
  - Das ist eine Regel, die im Erwerbsalter anders lautet, kein Rechenfehler; die Angleichung ist als E32 vorgeschlagen.

**Arbeitspapier:** `projekt/Arbeit-im-Alter-und-fliessende-Lebensarbeitszeit-2026-12-19.md`. Darin:
- Ansätze im Vergleich: Aktivrente, freie Entnahme (Norwegen 2011), Anrechnung am Boden, kommunale Vermittlung (Japan), Arbeitsrecht, Gesundheit, Konten für Lebensarbeitszeit;
- Stand D als Rahmen: ein Tarif, Dividende als Sockel, langfristig kein Rechtsstatus „Rentner“.

**Vorgeschlagene Entscheidungen:**
- E32: Halbanrechnung für Rentner am Boden.
- E33: Eine Arbeit, ein Tarif.
- E34: Kommunale Tätigkeitsbörse.
- E35: Konto für Lebensarbeitszeit (zu prüfen).

**Datenquelle:**
- Destatis: PM N053 vom 05.08.2026; LFS-Zusatzmodul 2023.
- DIW Wochenbericht 48/2025; Brussig 2026.
- Bertelsmann Stiftung 2025.
- BT-Drs. 21/2673; MiLoV 5; § 82 SGB XII.
- Hernæs u. a. 2015 (IZA DP 8812).
- Statistics Bureau of Japan 2025; JILPT Databook 2026.
- Bevölkerung 65–69 abgeleitet (Erwerbspersonen / Quote), an der Quelle zu prüfen.

**Bewegte Zahl:** keine geltende Zahl. Neu: Potenzial kleiner Arbeitseinkommen im Alter 2–6 Mrd. € (obere Schranke 16 Mrd. €); Belastung am Boden für Rentner in Stand D 100 %.

**Wodurch aufgefallen:** Auftrag der Initiative; die volle Anrechnung beim Lesen von `mikro_rentner_de.neu_haushalt`.

---

### v5.4.0 — Zeitplan 2032/2035; Grundsatz zwei Ebenen (einheitliches Grundsystem, nationale Altlastenverwaltung); E32, E35 neu gefasst, E34 erweitert

**Art der Änderung: MINOR (Beschlüsse, Prüfrechnung, Arbeitspapier; geltende Zahlen unverändert).** 19. Dezember 2026.

**Beschlüsse der Initiative (19.12.2026):**
- **E36 Zeitplan:** Diskussion des Konzepts bis 2032, vorbereitende Maßnahmen bis 2035; kommunikative Basis der Rechnungen. Lesart: Start 2035, zu bestätigen.
- **E37 Grundsatz zwei Ebenen:**
  - Renten sind Altlast, begrenzt durch die Regel „höchstens ein Zehntel der Steuern“.
  - Die individuellen Regeln im Grundsystem dürfen nicht vielfältig sein; Besonderheiten sind Aufgabe der nationalen Altlastenverwaltung und werden hier nur beispielhaft bearbeitet.
  - Die Rückwirkung der Rentensituation bleibt für die Verteilungsprognosen maßgeblich.

**Rechnung:** `modell/grundsystem_regeln.py` (+ `.toml`) → `grundsystem_regeln.json`.
- E32a: einheitliche Halbanrechnung im Grundsystem, 0,31 Mrd. €.
- E32b: einheitlicher Boden 1.035 / 1.553 €; der Abstand zum bisherigen Rentnerboden 1.083 / 1.632 € wird nationaler Besitzstand: 0,56 Mrd. €, −0,12 Punkte q.
- E32c: Freibetrag nach dem Muster § 82a als nationales Beispiel: 2,5–5,0 Mrd. €, −0,55 bis −1,1 Punkte q.
- Je 1 Mrd. € im Deckel sinkt q um 0,22 Punkte (Renten im Altlastendienst 423 Mrd. €, q 93,1 %).

**Umstellung auf Start 2035:** `treffgenauigkeit.toml` und `altvermoegen.toml` (start_jahr 2032 → 2035). Nur die Jahresangaben ändern sich; die Barwerte sind relativ zum Start gerechnet und bleiben gleich. Inhaltlich umgestellt ist Stand D noch nicht (R39).

**Arbeitspapier:** `projekt/Grundsystem-und-nationale-Altlastenverwaltung-2026-12-19.md`. Zeitplan in den Papieren vom 18. und 19.12. nachgeführt.

**Neu gefasste Vorschläge:**
- E32 (a Grundsystem; b, c national).
- E31 (Grundbedarf mit CO₂ im Grundsystem; Abstand zum heutigen Niveau national).
- E35 (kein staatliches Zeitkonto, weil es neue aufgeschobene Versprechen schafft; Pflichtvorsorge mit Pause, Nachholung und freier Teilentnahme).
- E34 (Tätigkeitsbörse für alle Altersgruppen mit gemeinsamer offener Plattform, Kommune als Arbeitgeber, Richtlinie (EU) 2024/2831).

**Datenquelle:** Destatis PM Nr. 446 vom 11.12.2025; § 82, § 82a SGB XII; Richtlinie (EU) 2024/2831; Projektrechnungen.

**Bewegte Zahl:** keine geltende Zahl. Neu: Startjahr der Prüfrechnungen 2035; Umrechnung nationaler Regeln in Punkte von q (0,22 je Mrd. €).

**Wodurch aufgefallen:** Beschluss der Initiative.

---

### v5.5.0 — Regeln E31/E32a im Grundsystem, Besitzstand am Boden im Deckel; zwei Schichten der Verteilung; Korrektur 101; Dokumente nachgeführt

**Art der Änderung: MINOR (geltende Rechnung fortgeschrieben, bewegte Zahlen).** 19. Dezember 2026.

**Beschluss der Initiative (19.12.2026):** „Ok soweit alles perfekt und irgendwie kommunizierbar. Fahre fort mit den notwendigen Berechnungen und Anpassungen.“
- Als beschlossen geführt (Lesart, von der Initiative zu bestätigen): E31 neu, E32a, E32b/c als nationale Beispiele, E34, E35 neu.
- Start 2035 bleibt Lesart (E36).

**Rechnung:**
- `modell/mikro_rentner_de.py`: Halbanrechnung als Option `anrechnung_arbeit`; ohne Wert gilt wie bisher die volle Anrechnung, Stand C unverändert.
- `modell/co2_boden_haushalte.py`: Optionen `rentner_regel` und `co2_grundbedarf`; ohne Angabe unverändert.
- `modell/stand_d.py` (+ `.toml` v5.5.0):
  - Regeln E31/E32a im Grundsystem als zusätzliche Ausgaben im Fixpunkt: CO₂ im Grundbedarf 2,7 Mrd. € (Mikrosimulation, Gegenprobe), Halbanrechnung Rentner 0,31, einheitlicher Boden −0,56; zusammen 0,052 % BIP.
  - Besitzstand am Boden (E32b, Beispiel Deutschland) 0,56 Mrd. € im Deckel, mit dem Bestand abnehmend.
  - Anteilsrente bei höherer Altschuld am Start (R39): +5 Punkte → 91,4 %, +10 Punkte → 89,8 %.
- Folgerechnungen nachgezogen: `haushaltsplan_d` (Regelkosten im Netz), `treffgenauigkeit`, `altvermoegen` (Besitzstand im Deckel, Abrundung wie stand_d), `arbeit_im_alter` (Halbanrechnung eingerechnet), `grundsystem_regeln`.
- Neu: `modell/zwei_schichten.py` (+ `.toml`) → `zwei_schichten.json`.
  - Schicht 1 Grundsystem bei unveränderten alten Renten und einheitlichem Boden: 84,0 % der Haushalte mit mehr (+357 €), Rentner 94,8 % (+260 €).
  - Schicht 2 deutsche Altlast: Rentner −650 €, alle −192 €.
  - Baukasten R44 mit Kosten in Punkten von q.

**Korrektur 101:** Die Anteilsrente q wurde auf drei Stellen **gerundet** statt abgerundet. Mit dem Besitzstand am Boden verfehlte die gerundete Quote das Ziel (unter 60 % BIP bis 2098) um ein Jahr (2099); `pruefe_stand_d.py` schlug an.
- Jetzt wird abgerundet (stand_d, altvermoegen).
- Bewegte Zahl: q 0,931 → 0,930.
- Aufgefallen durch die Regelprüfung.

**Bewegte Zahlen (v5.0.0/v5.4.0 → v5.5.0, 2028, Kaufkraft 2026, DE):**

| Größe | vorher | jetzt |
|---|---|---|
| fester Anteil | 23,7 % | 23,4 % |
| bar je Erwachsenem / Kind | 231 / 185 € | 229 / 183 € |
| Paket je Erwachsenem / Kind | 679 / 633 € | 677 / 631 € |
| 2060 | 37,7 % / 414 € | 37,4 % / 411 € |
| q | 93,1 % | 93,0 % |
| Haushalte mit mehr | 59,4 % (+161 €) | 60,5 % (+165 €) |
| Erwerbsalter | 78,0 % (+395 €) | 79,4 % (+398 €) |
| Rentner | 15,1 % (−394 €) | 15,4 % (−390 €) |
| Zehntel 1 | +1 € (40 %) | +39 € (48 %) |
| Rest Haushalt DE | 2,55 % BIP | 2,54 % BIP |

Unverändert: Altlastendienst 3,38 % BIP, Gesamtlast 41,2 % BIP, Fondsschuld unter 60 % im Jahr 2098.

**Dokumente:**
- `KENNZAHLEN.md` (Abschnitt Stand D), `README.md` (Aktueller Stand), `projekt/Projektsteuerung.md` (seit v4.104 nicht nachgeführt; jetzt Stand v5.5.0).
- Neu: `projekt/Kurzfassung-Stand-D-2026-12-19.md` als kommunikative Grundlage.
- Aufgabenheft und Arbeitspapier „Arbeit im Alter“ mit neuen Zahlen.
- Webseitenentwurf: Zwei-Schichten-Kasten, Rentenbeispiel statt q als Kennzahl, Zeitplan, Tätigkeitsbörse (Ziel 8).
- CLAUDE.md: nächste freie Korrekturnummer 102.
- Konzept, Working Paper, Forschungsseite, sechs Sprachen und Rechner bleiben auf Stand C (R34).

**Prüfung der Nutzungsregeln für die SDG-Symbole (Anfrage der Initiative, 19.12.2026):**
- Grundlage: UN-Richtlinien vom September 2023 („Guidelines for the use of the SDG logo, including the colour wheel, and 17 icons“).
- Nutzung zur Information (veranschaulichend, nicht kommerziell, ohne Spendensammlung) ist ohne Genehmigung erlaubt. Bedingungen:
  - Symbole vollständig (Nummer, Titel, Grafik) und unverändert;
  - quadratisch, nicht neu gruppiert;
  - kein Teil eines eigenen Logos;
  - kein Anschein einer Billigung durch die Vereinten Nationen;
  - Verweis auf die Richtlinien auf derselben Seite.
- Die Seite hat keine Spendenfunktion; mit einer solchen wäre eine Genehmigung nötig.
- Deutsche Fassung über UNRIC; die UN übernehmen für Übersetzungen keine Haftung.
- Laut Richtlinie gilt die Erlaubnis bis 31.12.2030, also vor dem Start 2035; die Regel nach 2030 ist offen (R45). Die Lesart wurde der Zusammenfassung des Abrufwerkzeugs entnommen und ist an der Quelle zu prüfen.
- Keine Rechtsberatung.
- Fußnote des Webseitenentwurfs angepasst.

**Datenquelle:** Projektrechnungen (Mikrosimulation, Modell E, Altlastendienst); UN-Richtlinien zu den SDG-Symbolen (September 2023).

**Wodurch aufgefallen:** Beschluss der Initiative; Korrektur 101 durch `pruefe_stand_d.py`.

---

### v5.5.1 — Webseitenentwurf: Kopf gekürzt, Platz für die offiziellen Symbole der 17 Ziele

**Art der Änderung: PATCH (Webseitenentwurf; keine Rechnung).** 19. Dezember 2026.

**Auftrag der Initiative (19.12.2026):** Symbole nach den Regeln einbauen. Im Kopf entfallen der Satz „Das kleine persönliche Erbe bleibt steuerfrei.“, die Schaltflächen „Wer gewinnt?“ und „Konzept ansehen“, der Hinweis „offen prüfbar“, die drei Kennzahlen und ihre Fußnote.

**Umsetzung (`seite/werkzeuge/stand_d_bau.py`):**
- Abschnitt „17 Ziele“ mit den offiziellen Symbolen als eigenen Dateien (`seite/stand-d/sdg/SDG<n>DE.jpg`, deutsche Fassung UNRIC): vollständig, unverändert, quadratisch, 88 px, linksbündig neben dem Text, in der Reihenfolge der Ziele. Fehlt eine Datei, steht ein Nummernfeld.
- Fußnote mit Quelle, Verweis auf die Richtlinien und dem Hinweis, dass die Vereinten Nationen den Inhalt weder geprüft noch gebilligt haben.
- **Offen:** Die Symboldateien liegen noch nicht vor. Der Abruf von unric.org ist aus der Arbeitsumgebung gesperrt (Proxy, HTTP 403). Die Dateien müssen von der Initiative bereitgestellt oder die Adresse freigegeben werden (R45).

**Datenquelle:** UN-Richtlinien zu den SDG-Symbolen (September 2023); UNRIC, deutsche Symbole.

**Bewegte Zahl:** keine.

**Wodurch aufgefallen:** Auftrag der Initiative.

---

### v5.6.0 — Webseite: Grundlagen der Vereinten Nationen und 17 Ziele vor „Das große Erbe“; Fassung und Paket zum Hochladen

**Art der Änderung: MINOR (Webseite, neues Bauwerkzeug; keine Rechnung).** 20. Dezember 2026.

**Auftrag der Initiative (20.12.2026):** Den Block „Abgeleitet aus den Verträgen der Vereinten Nationen“ und „Was das Goldene Drittel für die 17 Ziele erreichen kann“ mit den Symbolen vor „Das große Erbe“ setzen; unric.org sei freigegeben; Webseitendaten für den Upload vorbereiten.

**Umsetzung:**
- `seite/werkzeuge/stand_d_bau.py`:
  - neuer Abschnitt `#grundlagen` (aus „Eine offene Gemeinschaft der Staaten“ herausgelöst); danach `#ziele`, beide vor `#erbe`.
  - Symbole werden immer eingebunden (`sdg/SDG<n>DE.jpg`); fehlt eine Datei, erscheint das Nummernfeld.
  - Meta-Beschreibung auf Stand D.
  - Neue Ausgabe `seite/stand-d/de-hochladen.html`: ohne Vorentwurf-Hinweis und ohne Suchhinweis, Schriften aus `fonts/` auf dem Server statt Google Fonts, Impressum unverändert aus der bisherigen Seite (Name nur dort), Hinweis „Stand D ist intern noch nicht geprüft“.
- Neu `seite/werkzeuge/paket_d_bau.py` → `../paket-stand-d/de/` und `../paket-stand-d/Webseite-v5.6.0-de.zip` (neben dem Repository; zuerst unter `seite/paket/`, von der Projektprüfung als verwaist gemeldet und verlegt).
  - Inhalt: de.html, sdg/, LIESMICH-HOCHLADEN.txt.
  - Geprüft wird, dass nur auf dem Server vorhandene Schriften verlangt werden und keine Vorentwurf-Bestandteile übrig sind.

**Offen:**
- Die Symbole fehlen weiter: unric.org ist in dieser Arbeitssitzung trotz Freigabe gesperrt (Proxy, HTTP 403). Die Freigabe wirkt vermutlich erst in einer neuen Sitzung, oder die Dateien werden angehängt (R45).
- Die übrigen Sprachfassungen stehen auf Stand C (R34).
- Stand D ist nicht geprüft.
- R36 (Rest im Haushalt DE) und R45 (SDG-Erlaubnis bis 2030) sind vor dem Hochladen zu entscheiden.

**Datenquelle:** keine neue.

**Bewegte Zahl:** keine.

**Wodurch aufgefallen:** Auftrag der Initiative.

---

### v5.7.0 — Webseite: Einkommensrechner auf Stand D zurück, Reihenfolge der Abschnitte, Klappfelder, Flussbild beidseitig gleich hoch

**Art der Änderung: MINOR (neues Rechenskript für die Seite; Webseite).** 20. Dezember 2026.

**Auftrag der Initiative (20.12.2026):** Reihenfolge der Blöcke logischer; Flussdiagramm auf Einnahmen- und Ausgabenseite gleich hoch; unwichtigere Inhalte aufklappbar mit Hinweis; der Einkommensrechner soll zurück (der Vorentwurf hatte ihn, v5.2.0 hatte ihn verborgen, weil er noch auf Stand C rechnete).

**Umsetzung:**
- Neu `modell/rechner_d.py` (+ `rechner_d.toml`) → `daten/aggregate/rechner_d.json`. Es liefert dem Rechner der Seite die Werte von Stand D:
  - Dividende je Erwachsenem vor Kinderanteil 241,42 € (2028 bis 2045), steigend bis 385,86 € (2060); Kaufkraft 2026; Topf-Faktor 0,948;
  - Zuschlag des Altlastendienstes 9,859 % (aus szenario38 nach `setze`, wie stand_d);
  - CO₂ direkt je Einkommensfünftel 221 / 298 / 375 / 415 / 456 € im Jahr, indirekt 0,00995 € je Euro Konsum (aus `co2_boden_haushalte`, Rückgabe `zeilen` um Fünftel, Konsum und CO₂ erweitert);
  - Wohnen: Mieter sparen die heutige Umlage der Grundsteuer, 256 € im Jahr; Eigentümer zahlen die Bodenabgabe von 2 %, geschätzt 10,02 € × (Äquivalenzeinkommen)^0,5 im Jahr (Annahme der Haushaltsrechnung, Elastizität 0,5).
  - Gegenprobe: Die Formel der Seite wird gegen `mikro_rentner_de.neu` für fünf Haushalte gerechnet. Abweichung −0,23 bis +0,11 % (größte bei 20.000 € allein). Die Seite nennt „auf 0,3 % genau“.
- `seite/werkzeuge/stand_d_bau.py`:
  - Rechner wieder sichtbar, gerechnet auf Stand D. Neu sind der Schalter Wohnen (zur Miete / im Eigentum) und die Zeile „darin CO₂-Preis und Wohnen“. Haushalte mit Aufstockung zahlen kein CO₂, weil der Grundbedarf es ersetzt. Das Jahr 2028 bleibt Maßstab (Start 2035, Kaufkraft 2026).
  - Flussbild: Beide Spalten werden auf dieselbe Gesamthöhe gestreckt (heute 475,6 / 475,6 Pixel, Goldenes Drittel 446,7 / 446,7). Die Breite der Bänder bleibt proportional zum Anteil am BIP. Bisher war die Einnahmenseite um die neuen Schulden und Entgelte höher.
  - Reihenfolge: Ausgangslage → Vorzeichenwechsel → Grundlagen → 17 Ziele → großes Erbe → Konzept → Rechner → Verteilung → Geldfluss → Zeitpfad → Spielregeln und Karte → Gemeinschaft → Erfahrungen → Altlasten → Mitmachen. Davor stand der Rechner nicht auf der Seite, die Verteilung kam nach dem Geldfluss, und die Gemeinschaft stand hinter den Erfahrungen.
  - Aufklappbar mit Hinweis „Aufklappen: …“ (sechs Felder): die neun Grundlagen, die Beschreibung der 17 Ziele, Netz/Bildung/Forschung/Kommunen, was die Gemeinschaft verbindet, Beispiele anderer Länder, Einzelheiten der Altlasten. Über den 17 Zielen steht eine Zeile mit allen 17 Symbolen, vollständig und unverändert.
  - Navigation ergänzt um „Rechner“.
- Upload-Paket v5.7.0 neu gebaut (`../paket-stand-d/Webseite-v5.7.0-de.zip`).

**Geprüft:** Browsertest 1280 und 400 Pixel ohne Seitenfehler und ohne waagerechten Bildlauf. Fälle 2028 (Kaufkraft 2026, monatlich, mehr im Geldbeutel):
- 42.000 € allein zur Miete +498 €;
- 42.000 € allein im Eigentum +337 €;
- 20.000 € allein +252 €;
- 60.000 € Paar mit zwei Kindern +267 €, im Jahr 2060 +893 €.

**Grenzen:**
- Der Rechner ist eine Formel auf Grundlage der synthetischen Mikrosimulation, keine Einzelfallberechnung.
- Die Bodenabgabe der Eigentümer ist eine Schätzung nach Einkommen; der tatsächliche Bodenwert ist nicht bekannt.
- Die Nicht-Inanspruchnahme heute ist nicht abgebildet; der Rechner nimmt volle Inanspruchnahme an.
- Stand D ist nicht geprüft. Die Symbole fehlen weiter (R45).

**Datenquelle:** keine neue; Werte aus stand_d, szenario38, co2_boden_haushalte, regel_boden und mikro_rentner_de.

**Bewegte Zahl:** keine geltende Kennzahl. Neu ausgewiesen: Rechnerwerte, Beispiel 42.000 € allein zur Miete +498 € im Monat (2028, Kaufkraft 2026); Gegenprobe ≤ 0,23 %.

**Wodurch aufgefallen:** Auftrag der Initiative.

### v5.7.1 — Nachprüfung, 4. Etappe: Bericht abgelegt, Angaben nachgeprüft, Stellungnahme (B27, B30, B31, D3′); Versionsstand aus Git

**Art der Änderung: PATCH (Dokumentation, neue Prüfstufe ohne Rechenwirkung).** 20. Dezember 2026.

**Anlass:** Prüfbericht der internen Prüfung, Zwischenstand vom 20.12.2026 (Prüflog 18–22). Die Nachprüfung wird auf v5.5.1 umgestellt (B30). Die Zitierkette hinkt hinterher (B31). Weitere Instanzen von B27. D3′ erster Teil ohne Fehlerbefund.

**Umsetzung:**
- Bericht abgelegt unter `beitraege/kvribbeck-2028/pruefung4/PRUEFBERICHT-2026-12-20.md`, ohne E-Mail-Adresse und Kontonamen.
- Stellungnahme `projekt/Stellungnahme-Nachpruefung-2026-12-20.md`.
- Angaben des Berichts am Repository nachgeprüft:
  - bestätigt: Commit `51d82aa`, 57 Commits seit v4.63, sieben geänderte Prüfgüter, Dividende 373 → 245 €;
  - richtiggestellt: Die FR-Anteile „ohne forfait“ sind nicht nachgerechnet, sie folgen aus v4.97. In v5.5.1 sind die Anteile mit und ohne forfait gleich; nachgeprüft: Der forfait kehrt an keinem Punkt der Lohnverteilung das Vorzeichen um;
  - richtiggestellt: B27 ist für `verrechnung_haushalte.json` nicht behoben;
  - offen gelegt: Bonifikation im Modell 239,00 € gegen 240,63 € im Bericht, beide nach Sekundärquellen;
  - erklärt: Die konstante Differenz von 190 € ist der forfait logement ab drei Personen (189,57 €).
- B27 systemisch: 68 von 88 Ergebnisdateien mit Versionsfeld tragen ein älteres Feld als ihre letzte inhaltliche Änderung. Neue Stufe `modell/versionsstand.py` → `daten/aggregate/versionsstand.csv`: je Datei die letzte Version mit inhaltlicher Änderung aus `git log`. Maßgeblich ist diese Liste, nicht das Feld.
- B31: `CITATION.cff` auf Stand D und Modellstand des Repositorys (v5.7.1). Dazu der Hinweis, dass Forschungsseite und Archiv (DOI, letzte archivierte Fassung v4.58) Stand C beschreiben.
- B30: Umstellung auf v5.5.1 und Rollforward-Klausel angenommen. Seit v5.5.1 sind `stand_d.json`, `zwei_schichten.json` und `haushaltsplan_d.json` inhaltlich unverändert.

**Grenzen:** Tags lassen sich aus der Arbeitsumgebung nicht übertragen (HTTP 403), auf GitHub fehlen v5.0.0 bis v5.7.1. Die Parameter der prime d'activité bleiben bis zum Abschluss von D3′ unverändert.

**Datenquelle:** keine neue; Git-Geschichte des Repositorys.

**Bewegte Zahl:** keine.

**Wodurch aufgefallen:** Prüfbericht der internen Prüfung (Prüflog 18–22, B27, B30, B31); die Gleichheit der FR-Anteile mit und ohne forfait und das Ausmaß von B27 fielen bei der Nachprüfung der Angaben auf.

### v5.8.0 — Stand D je Land: Frankreich, Italien, Spanien, Polen und Mittel der 30 (Grundsystem, Altlastendienst, Haushalte)

**Art der Änderung: MINOR (neue Rechnung, Prüfrechnung).** 20. Dezember 2026.

**Auftrag der Initiative (20.12.2026):** Die Sprachfassungen der Webseite neu anlegen. Auf Rückfrage entschieden: zuerst Stand D je Land rechnen, dann die Seiten mit eigenen Länderzahlen bauen.

**Rechnung:** neu `modell/stand_d_laender.py` (+ `.toml`) → `daten/aggregate/stand_d_laender.json`.
- **Schicht 1, Grundsystem:**
  - Die Regel ist gleich, der tragbare feste Anteil je Land nicht. Annahme: Verhältnis der Tragfähigkeit Land/DE in Anteilen des eigenen Grundbedarfs wie im Modell des Möglichkeitsraums 2028 (laenderseiten.json, Stand C v4.97), übertragen auf den deutschen Pfad von Stand D, in Schritten von 0,1 Punkten abgerundet.
  - Netz je Einwohner: deutscher Wert × Anteil des Netzes am BIP × BIP je Kopf, je Land gegen DE.
- **Schicht 2, Altlastendienst:**
  - Deckel ein Zehntel der Steuern des Landes; Steuern = Stand D DE + Unterschied der Deckung im Möglichkeitsraum (Annahme).
  - Rentenansprüche nach B2 aus Eurostat (gf1002/gf1003, Tabelle 29, Anteil 65+).
  - Staatsschuld 2028: Referenzländer fortgeschrieben (laenderseiten.toml), übrige Staaten letzter Istwert (Annahme).
  - Übergangskosten wie DE, ohne den deutschen Besitzstand am Boden (Annahme). Gerechnet für alle 30 Staaten.
- **Haushalte:**
  - Formel des Rechners der Seite mit dem heutigen System des Landes (Raster der Länderseiten, OECD-geprüft), Dividende des Landes, Zuschlag 9,859 % wie DE.
  - CO₂ je Einkommensfünftel: deutsche Werte skaliert mit den Emissionen der Haushalte je Einwohner und der Wirtschaft je Euro BIP (Eurostat env_ac_ainah_r2, 2022, abgerufen 20.12.2026).
  - Bodenabgabe der Eigentümer mit dem deutschen Verhältnis von Bodenwert zu Einkommen (Annahme); Mietende ohne Vorteil außerhalb Deutschlands (vorsichtig).
- **Ergebnisse 2028 (Kaufkraft 2026; Polen in Euro umgerechnet):**
  - Frankreich: Anteil 10,6 % (2060: 17,0 %), bar 98 €, Paket 534 €; Altlastendienst 3,3 % BIP, q 67,4 %, Spitze 160 % BIP; Beschäftigte mit mehr (allein / alleinerziehend / Paar mit zwei Kindern) 73,3 / 84,4 / 97,8 %;
  - Italien: Anteil 18,9 % (2060: 30,3 %), bar 155 €, Paket 455 €; Altlastendienst 3,3 % BIP, q 57,6 %, Spitze 165 % BIP; Beschäftigte mit mehr (allein / alleinerziehend / Paar mit zwei Kindern) 100,0 / 100,0 / 100,0 %;
  - Spanien: Anteil 17,0 % (2060: 27,2 %), bar 129 €, Paket 415 €; Altlastendienst 3,4 % BIP, q 84,7 %, Spitze 154 % BIP; Beschäftigte mit mehr (allein / alleinerziehend / Paar mit zwei Kindern) 100,0 / 100,0 / 100,0 %;
  - Polen: Anteil 18,1 % (2060: 29,0 %), bar 114 €, Paket 281 €; Altlastendienst 3,3 % BIP, q 100,0 %, Spitze 132 % BIP; Beschäftigte mit mehr (allein / alleinerziehend / Paar mit zwei Kindern) 100,0 / 91,1 / 97,8 %;
  - Mittel der 30: Anteil 17,3 %, bar 147 €, Paket 508 €; Anteilsrente BIP-gewichtet 87,3 %, alle 30 Staaten erreichen 60 % BIP bis 2098, 21 davon mit voller Rückgabe.
- **Gegenprobe Deutschland:** Mit der Z-Reihe der zehn ergibt die Methode q = 93,2 % (stand_d: 93,0 %; Rest aus Rundung des Zuschlagsanteils). Mit den deutschen Rentenansprüchen statt dem Mittel der zehn steigt q auf 99,9 % (Z 2028 7,9 statt 8,0 % BIP). Der geltende Wert bleibt bis zur Entscheidung 93 %.

**Grenzen:**
- Die Tragfähigkeit je Land stammt aus Stand C; eine eigene Deckungsrechnung von Stand D je Land fehlt.
- Die Anteile mit mehr beruhen auf der groben deutschen Lohnverteilung (sieben Gruppen) und nur auf Beschäftigten. Für Deutschland ergibt dieselbe Methode 100,0 / 100,0 / 91,1 %, die Mikrosimulation 79,4 % der Haushalte im Erwerbsalter. Die Länderanteile sind deshalb eher zu hoch.
- Altersausgleich und nationale Besitzstände sind je Land nicht gerechnet.
- Für Frankreich und Italien bedeutet die Regel einen deutlichen Einschnitt bei den Renten aus Beiträgen (q 67 bzw. 58 %).

**Datenquelle:** Eurostat env_ac_ainah_r2 (CO₂ ohne Biomasse, 2022, Web-Abruf über die Eurostat-API am 20.12.2026); übrige Werte aus vorhandenen Ergebnisdateien (Möglichkeitsraum: Eurostat gf1002/gf1003, nasa_10_pens1).

**Bewegte Zahl:** keine geltende Kennzahl (Prüfrechnung). Neu ausgewiesen: Länderwerte Stand D (Tabelle in `KENNZAHLEN.md`); Nebenbefund q DE mit eigener Z-Reihe 99,9 %.

**Wodurch aufgefallen:** Auftrag der Initiative.

### v5.9.0 — Webseite Stand D in sechs Sprachen (en, fr, it, es, pl neu), mit den Zahlen der Länderrechnung

**Art der Änderung: MINOR (Webseite).** 20. Dezember 2026.

**Auftrag der Initiative (20.12.2026):** „Lege die verschiedenen Sprachen als Webseiten neu an.“ Entschieden: mit Länderzahlen (v5.8.0).

**Umsetzung:**
- `seite/werkzeuge/stand_d_bau.py` hat einen Länder-Modus (`STAND_D_LAND` = FR, IT, ES, PL oder EU30). Er baut die deutsche Zwischenfassung mit den Zahlen des Landes aus `stand_d_laender.json`:
  - Anteil am Grundbedarf, Dividendenpaket, Pfad bis 2060, Anteilsrente q, Jahr unter 60 %, Rentenbeispiel ohne Altersausgleich;
  - Rechner mit dem heutigen System des Landes (Raster der Länderseiten) und den Stand-D-Werten des Landes; en mit Länderwahl DE/FR/IT/ES/PL in Euro;
  - ein Kasten mit den Anteilen der Beschäftigten mit mehr im Land;
  - Verteilung nach Zehnteln, Geldfluss und Vorzeichenwechsel bleiben als „Beispiel Deutschland“ gekennzeichnet, weil es sie nur für Deutschland gibt.
  Ohne `STAND_D_LAND` bleibt die deutsche Seite unverändert (geprüft: nur die Versionsnummer ändert sich).
- Neu `seite/werkzeuge/stand_d_sprachen.py`: übersetzt die Zwischenfassung Token für Token.
  - Unveränderte Teile aus Stand C kommen aus der vorhandenen Sprachfassung von Stand C (Seiten strukturgleich; dort Zahlen des Landes, die Stand D nicht geändert hat, etwa Tarifstufen und Gemeindeformel).
  - Neue Texte kommen aus `seite/werkzeuge/sprachen_d/<sprache>.json` (je etwa 185 Texte; Zahlen werden beim Nachschlagen durch Platzhalter ersetzt und im Format der Sprache wieder eingesetzt).
  - Fehlt eine Übersetzung, bricht der Bau mit Liste ab.
  - Je Sprache entstehen ein Vorentwurf und eine Fassung zum Hochladen.
- Upload-Paket `../paket-stand-d/Webseite-v5.9.0.zip` mit allen sechs Sprachen und Ordner `sdg/` (Symbole je Sprache, `SDG<n><SPRACHE>.jpg`).

**Länderwerte auf den Seiten (2028, Kaufkraft 2026; Beispiel alleinstehend am Durchschnittslohn des Landes, mehr im Monat):**
- Frankreich: Paket 534 € (bar 98 €), Anteil 10,6 %, q 67,4 %; Beispiel 287 €;
- Italien: Paket 455 € (bar 155 €), Anteil 18,9 %, q 57,6 %; Beispiel 397 €;
- Spanien: Paket 415 € (bar 129 €), Anteil 17,0 %, q 84,7 %; Beispiel 262 €;
- Polen: Paket 281 € (bar 114 €), Anteil 18,1 %, q 100,0 %; Beispiel 894 zł;
- Englische Fassung: Mittel der 30 Staaten (Paket 508 €, bar 147 €), Rechner mit Länderwahl.

**Geprüft:**
- Browsertest aller fünf Seiten bei 1280 und 400 Pixel: keine Seitenfehler, kein waagerechter Bildlauf.
- Rechner und Dividendenpaket zeigen die Werte der Länderrechnung; in Polen in Złoty.
- Suche nach deutschen Resten im sichtbaren Text ohne Befund (außer „Länder“ als Eigenname im Geldfluss).

**Grenzen:**
- Die Übersetzungen sind maschinell (Claude) und muttersprachlich gegenzulesen (wie B16).
- Die Namen der 17 Ziele sind die offiziellen Kurzbezeichnungen nach Gedächtnis, an der Quelle zu prüfen.
- Die Symbole fehlen in allen Sprachen (R45).
- Zahlen der Länder sind Prüfrechnung (R46).
- Konzept, Kurzfassung, Working Paper und Forschungsseite stehen weiter auf Stand C (R34).

**Datenquelle:** keine neue.

**Bewegte Zahl:** keine (Darstellung).

**Wodurch aufgefallen:** Auftrag der Initiative.

---

### v5.9.1 — Symbole der 17 Ziele: Regel für fehlende Sprachfassungen, amtliche Namen geprüft

**Art der Änderung: PATCH (Webseite).** 21. Dezember 2026.

**Auftrag der Initiative (21.12.2026):** Symbole laden (DE von UNRIC, EN/FR/ES von un.org, IT/PL von den Informationszentren), unverändert in
`seite/stand-d/sdg/` als `SDG<n><SPRACHE>.jpg` ablegen, Quelle in `LIESMICH.md`; Namen der 17 Ziele in `sprachen_d/*.json` mit den offiziellen
Bezeichnungen abgleichen. Nachtrag: „Ändere niemals die Symbole selbst. Fehlt eines, wähle in der Sprache komplett die englischen Symbole.
Ansonsten entscheide nach Sinnfälligkeit.“

**Umsetzung:**
- Regel in `stand_d_bau.py` (`sdg_fassung`): eigene Fassung, wenn alle 17 Dateien vorliegen; sonst alle 17 englischen; liegen auch die nicht
  vollständig vor, Nummernfelder für alle 17 (kein Gemisch). Die Bilder werden nur noch eingebunden, wenn die Fassung vollständig ist
  (vorher immer mit `onerror`). Im Länder-Modus wählt `stand_d_bau.py` die Fassung der Zielsprache (EU30 → EN); die Ersetzung `DE` → Sprache in
  `stand_d_sprachen.py` entfällt. Der Herkunftshinweis der deutschen Seite nennt die verwendete Fassung.
- Geprüft in einer Kopie mit Platzhalterdateien (16 DE, 17 EN, 17 FR): de → EN, fr → FR, it → EN, en → EN; Hinweis „englische Fassung“ auf der
  deutschen Seite.
- Deutsche Namen der Ziele (entschieden nach Sinnfälligkeit): statt der Kurzformen die Aufschrift der deutschen Symbole (UNRIC), damit Überschrift
  und Symbol übereinstimmen wie in den übrigen fünf Sprachen. Geändert: 6, 7, 8, 9, 11, 12, 13, 16, 17 (z. B. „Sauberes Wasser“ →
  „Sauberes Wasser und Sanitäreinrichtungen“). Ziel 12 nach dem Symbol „Nachhaltige/r Konsum und Produktion“; der Seitentext von UNRIC schreibt
  „Nachhaltiger Konsum und Produktion“. Die Schlüssel in `sprachen_d/*.json` sind entsprechend umbenannt, die Übersetzungen unverändert.
- `seite/stand-d/sdg/LIESMICH.md`: Regel und Fundorte.

**Abgleich der Namen in `sprachen_d/*.json` (en, fr, es, it, pl) mit der Aufschrift der Symbole:** alle 85 gleich, keine Änderung.
- EN, FR: alle 17 Symbole auf un.org/sustainabledevelopment gelesen.
- ES: Symbole 1–16 auf un.org gelesen; Symbol 17 lädt dort nicht, nach Seitentext („Alianzas para lograr los objetivos“).
- IT: Liste auf unric.org/it; Symbole 14 und 15 einzeln gelesen („La vita sott’acqua“, „La vita sulla terra“; der Seitentext lässt „La“ weg).
- PL: Symbole 1–12 auf der Seite von UNIC Warsaw; 13–17 dort abgeschnitten, nach SDG-Portal der Regierung (gov.pl, 13–15) und Bericht des
  Ministeriums für Entwicklung und Technologie (2025, 16–17) – Sekundärquellen.
- Abweichungen der Seitentexte vom Symbol (nicht übernommen): FR 12 Übersicht „durables“ (Symbol „responsables“), ES 12 Übersicht „consumos“
  (Schreibfehler der Seite), IT 14/15 ohne Artikel.

**Nicht erledigt:** Die Symboldateien sind nicht abgelegt. Der Download aus der Arbeitsumgebung ist gesperrt (Proxy, HTTP 403 für unric.org;
der Auslieferungsserver `e4k4c4x9.delivery.rocketcdn.me` und `www.un.org` sind nicht freigegeben). Bis dahin zeigen alle sechs Fassungen
Nummernfelder (R45).

**Datenquelle:** keine neue (Webseiten der Vereinten Nationen, UNRIC, UNIC Warsaw, gov.pl; gelesen am 21.12.2026).

**Bewegte Zahl:** keine (Darstellung).

**Wodurch aufgefallen:** Auftrag der Initiative; die Kurzformen der deutschen Namen beim Abgleich mit UNRIC.

### v5.9.2 — Webseite freigegeben; englische Symbole der 17 Ziele auf allen sechs Fassungen

**Art der Änderung: PATCH (Webseite, Dokumentation).** 21. Dezember 2026.

**Freigabe:** Die Initiative hat die Webseite Stand D in sechs Sprachen (v5.9.0/v5.9.1) am 21.12.2026 freigegeben („Die Webseiten sind freigegeben“). Die Freigabe gilt der Darstellung; die Zahlen bleiben Prüfrechnung (Länder, R46), Stand D ist intern noch nicht geprüft (Nachprüfung läuft, B30). Entscheidung der Initiative vom selben Tag: Es werden die englischen Symbole verwendet.

**Umsetzung:**
- `seite/stand-d/sdg/SDG1EN.jpg` bis `SDG17EN.jpg`: die 17 englischen Symbole, unverändert (466 × 466, JPEG). Die Initiative hat sie übermittelt; die Dateinamen `E_SDG_Icons-01.jpg` bis `-17.jpg` entsprechen dem Ordner der Vereinten Nationen (Adresse aus einer Sekundärquelle, an der Quelle zu prüfen).
- Sichtprüfung: Symbol 10 in der seit 1.1.2018 geltenden Fassung; Aufschriften wie die englischen Kurznamen. Quelle und Prüfung in `seite/stand-d/sdg/LIESMICH.md`.
- Nach der Regel aus v5.9.1 zeigen alle sechs Fassungen die englischen Symbole; der Herkunftshinweis nennt die englische Fassung.
- Die Reihe der 17 Symbole über dem Klappfeld bricht jetzt um, statt seitlich zu scrollen. Vorher waren bei 1280 Pixel Breite nur 15 sichtbar.
- Upload-Paket `../paket-stand-d/Webseite-v5.9.2.zip` mit sechs Seiten und 17 Symbolen.

**Geprüft:** Browsertest (de, fr, pl bei 1280 und 400 Pixel): alle 34 Bildverweise je Seite geladen, keine Seitenfehler, kein waagerechter Bildlauf.

**Datenquelle:** Symbole der Vereinten Nationen (englische Fassung), Nutzung zur Information nach den Richtlinien vom September 2023 (R45).

**Bewegte Zahl:** keine.

**Wodurch aufgefallen:** Freigabe und Auftrag der Initiative.

### v5.9.3 — Upload-Paket mit index.html (Weiterleitung nach Browsersprache)

**Art der Änderung: PATCH (Werkzeug).** 21. Dezember 2026.

**Anlass:** Hinweis der Initiative: Im Paket v5.9.2 fehlte die Startseite `index.html`.

**Umsetzung:** `seite/werkzeuge/paket_d_bau.py` legt `index.html` ins Paket, erzeugt mit `paket_bau.index_html` wie in Stand C (v3.22.1). Die Seite leitet nach der Sprache des Browsers auf de/en/fr/it/es/pl.html weiter, sonst auf en.html. Sie setzt keine Cookies und zeigt ohne JavaScript die sechs Sprachlinks. Die LIESMICH-Datei nennt die Datei.

**Datenquelle:** keine. **Bewegte Zahl:** keine.

**Wodurch aufgefallen:** Hinweis der Initiative beim Hochladen.

### v5.10.0 — Kurzfassung Stand D als PDF (R34, erster Teil)

**Art der Änderung: MINOR (neues Dokument).** 22. Dezember 2026.

**Anlass:** Hinweis der Initiative: Die Anhänge der Webseite (Konzept, Kurzfassung, Working Paper) beschreiben noch Stand C (Fassung 4.68 vom 24.10.2026 bzw. Working Paper v4.104). Entscheidung der Initiative: alle drei Dokumente auf Stand D (Weg 3). Reihenfolge: Kurzfassung (v5.10.0), Konzept (v5.11.0), Working Paper (v5.12.0); danach verweisen die Seiten auf die neuen Dateien.

**Umsetzung:**
- Neu `dokumente/werkzeuge/konzept_d_bau.js` (docx, Modus `--kurz`) → `dokumente/stand-d/Goldenes-Drittel-Kurzfassung-Stand-D.docx` und `.pdf` (zwei Seiten).
- Inhalt nach `projekt/Kurzfassung-Stand-D-2026-12-19.md`, ergänzt um die Länderwerte aus v5.8.0. Jede Zahl stammt aus `stand_d.json`, `zwei_schichten.json`, `haushaltsplan_d.json` und `stand_d_laender.json`.
- Die Anteile der Haushalte mit mehr stehen mit einer Nachkommastelle (84,0 / 60,5 %). Die Fassung vom 19.12. rundete uneinheitlich: 60,5 → „60 von 100“, aber 94,8 → „95 von 100“.
- Die Seiten verweisen noch auf die Dateien von Stand C; die Umstellung folgt, wenn alle drei Dokumente vorliegen.

**Geprüft:** PDF angesehen (zwei Seiten, Tabellen vollständig); Zahlen gegen die Ergebnisdateien und gegen die deutsche Seite.

**Datenquelle:** keine neue. **Bewegte Zahl:** keine.

**Wodurch aufgefallen:** Hinweis der Initiative (Anhänge veraltet).

---

### v5.11.0 — Konzept Stand D als PDF, mit philosophischen Beiträgen (R34, zweiter Teil)

**Art der Änderung: MINOR (neues Dokument, neue Prüfstufe).** 22. Dezember 2026.

**Anlass:** Weg 3 (siehe v5.10.0). Gliederung von der Initiative bestätigt mit dem Auftrag: „Füge den methodischen Ansätzen und Beschreibungen auch jeweils einen kurzen philosophischen Beitrag bei.“

**Umsetzung:**
- Neu `dokumente/werkzeuge/konzept_d_text.js` (Inhalt), eingebunden von `konzept_d_bau.js` (ohne `--kurz`) → `dokumente/stand-d/Goldenes-Drittel-Konzept-Stand-D.docx` und `.pdf` (zehn Seiten, Entwurf zur Freigabe).
- Gliederung: 1 Warum ein neues System, 2 Zeitplan und zwei Ebenen, 3 Grundsystem, 4 Dividendenpaket, 5 nationale Altlastenverwaltung, 6 Finanzierung, 7 Was bei den Menschen ankommt, 8 Andere Länder, 9 Die 17 Ziele und die Gemeinschaft der Staaten, 10 Was noch offen ist, 11 Quellen.
- Je Abschnitt 1 bis 10 ein Kasten „Gedanke“: Arendt und Simon, Subsidiarität und Popper, Smith und George, Paine, Jonas, Aristoteles, Rawls, Smith und Sen, Kant und Ostrom, Popper. Alle Beiträge stehen **sinngemäß und verkürzt**, nicht wörtlich zitiert. Die Stellenangaben (Kapitel, Paragraf) sind aus dem Gedächtnis gesetzt und **an den Ausgaben zu prüfen** (Annahme). Jeder Kasten benennt, wo der Gedanke an Grenzen stößt oder wofür er nur als Maßstab dient.
- Zahlen ausschließlich aus `stand_d.json`, `zwei_schichten.json`, `haushaltsplan_d.json`, `stand_d_laender.json`, `altvermoegen.json`, `arbeit_im_alter.json`, `grundsystem_regeln.json`, `treffgenauigkeit.json`.
- Tabellen und Kästen brechen nicht mehr über Seiten (`cantSplit`); die Kurzfassung wurde mit diesem Werkzeug neu gebaut, Inhalt unverändert (v5.10.0).
- Neue Stufe `modell/pruefe_dokumente_d.py` in `alles.py`: sucht im PDF-Text der Kurzfassung 13 und des Konzepts 15 Kernwerte (Paket, Baranteil, fester Anteil, Deckel, Haushalte mit mehr, Gesamtlast, Länderpakete, q, Jahr unter 60 %). Fehlt einer, ist das Dokument veraltet. Damit ist N81 von „offen“ auf „ok“ gesetzt.
- Quellenangaben gegen die Parameterdateien geprüft: Eurostat-Fundstellen auf die tatsächlich verwendeten Tabellen beschränkt; Automatisierungsliteratur mit Acemoglu (2024, NBER WP 32487) und Filippucci, Gal, Schief (OECD 2024) nach `modell/dynamik33.toml`.

**Geprüft:** zehn Seiten angesehen (keine leeren Felder, kein „undefined“, Tabellen vollständig); `pruefe_dokumente_d.py` ohne Befund.

**Datenquelle:** keine neue. **Bewegte Zahl:** keine.

**Wodurch aufgefallen:** Hinweis der Initiative (Anhänge veraltet).

---

### v5.12.0 — Dokumente Stand D zur Veröffentlichung: Working Paper, Korrektur 103, Seitenlinks, Paket

**Art der Änderung: MINOR (neues Dokument, Korrektur, neue Prüfstufe).** 22. Dezember 2026.

**Anlass:** Freigabe des Konzepts durch die Initiative mit dem Auftrag: „Alles perfekt, arbeite es für die Veröffentlichung fertig durch.“

**Umsetzung:**
- **Working Paper Stand D** (englisch, acht Seiten): neu `dokumente/werkzeuge/working_paper_d_bau.py` → `dokumente/stand-d/Golden-Third-Working-Paper-Stand-D.html` und `.pdf`. Jede Zahl aus den Ergebnisdateien; Abschnitte: Einleitung, normativer Hintergrund (die philosophischen Positionen des Konzepts in Kurzform), Regeln, Modell und Daten, Ergebnisse Deutschland mit Empfindlichkeit, andere Staaten, Grenzen, Prüfstand; Anhang mit 14 Zahlen zum Zitieren samt Ergebnisdatei und Schlüssel. Neue Stufe in `alles.py` (PDF-Stand). Der Prüfwert des PDF-Stands lässt die Zahl der Stufen und Korrekturen aus, damit eine neue Stufe das PDF nicht jedes Mal veraltet macht; das PDF ist nach jeder neuen Korrektur von Hand neu zu bauen. Working Paper Stand C, Forschungsseite und DOI bleiben bis zum Abschluss der Nachprüfung unverändert (R34, R6).
- **Korrektur 103** (siehe Abschnitt 4): Die Aussage, die Dividende bleibe ohne Wachstumsschub „gesichert“, deckt die Rechnung nicht. `stand_d.py` weist jetzt `grundsystem.ohne_ki.ruecklage_min_pct_bip` aus (−6,36 % BIP). Webseite (sechs Sprachen), Konzept, Kurzfassung und Working Paper berichtigt; neue offene Entscheidung **E38**: Welche Regel gilt, wenn der Wachstumsschub ausbleibt (niedrigerer Startanteil, Ausgleich aus anderen Einnahmen oder ein Anteil, der in diesem Fall sinken darf)?
- **Stellenangaben der philosophischen Beiträge** geprüft (Sekundärquellen im Netz): Quadragesimo anno Nr. 79 (Subsidiarität) bestätigt; Simon, Boston Review Oktober/November 2000, Schätzung „mindestens etwa 90 %“ des Einkommens aus gesellschaftlichem Kapital bestätigt und im Text präzisiert (vorher „der größte Teil“); Aristoteles mit Bekker-Zählung 1130b30–1132b20 statt Kapitelzählung; Jonas' Imperativ S. 36 (Ausgabe 1984); Rawls §§ 11–13, 24; Popper, Poverty of Historicism, Abschnitt 21; Smith Buch V, Kap. 2, Teil 2 (vier Grundsätze) und Art. 4 (Leinenhemd); Kant: Erster und Zweiter Definitivartikel. Die Angaben zu Smith, Kant und Popper folgen den üblichen Zitierweisen und sind nicht einzeln an einer Ausgabe geprüft; das Konzept sagt das. Literaturangaben Acemoglu (2024; auch Economic Policy, doi:10.1093/epolic/eiae042) und Filippucci, Gal, Schief (2024; OECD Artificial Intelligence Papers 29, doi:10.1787/b524a072-en) vervollständigt.
- **Konzept und Kurzfassung** auf v5.12.0: Freigabevermerk („freigegeben am 22.12.2026, Korrektur 103 danach eingearbeitet“), Korrektur 103, E38 in Abschnitt 10.1.
- **Seiten:** Die Anhänge verlinken jetzt `dokumente/Goldenes-Drittel-Kurzfassung-Stand-D.pdf`, `dokumente/Goldenes-Drittel-Konzept-Stand-D.pdf` und `dokumente/Golden-Third-Working-Paper-Stand-D.pdf` (vorher Stand C und Working Paper v4.104 auf der Forschungsseite); Beschreibung des Working Paper mit Seitenzahl aus dem PDF, in fünf Sprachen übersetzt (maschinell).
- **Paket** `Webseite-v5.12.0.zip` mit Ordner `dokumente/`; `paket_d_bau.py` bricht ab, wenn eine verlinkte Datei fehlt (Nahtstelle N82).
- `modell/pruefe_dokumente_d.py` prüft auch das Working Paper (15 Werte in englischer Schreibweise) und den Wert ohne Wachstumsschub.

**Geprüft:** alle Seiten der drei PDF angesehen; Browserprüfung der sechs Fassungen zum Hochladen aus dem Paket (1280 und 400 px): keine Fehler, kein waagrechtes Scrollen, 34/34 Symbole, alle drei Dokumentlinks antworten mit 200.

**Datenquelle:** keine neue. **Bewegte Zahl:** keine geltende Zahl; neu ausgewiesen Rücklage ohne Wachstumsschub −6,36 % BIP (Korrektur 103).

**Wodurch aufgefallen:** Gegenprüfung der Aussagen beim Schreiben des Working Paper (Korrektur 103); Auftrag der Initiative (Veröffentlichung).

---

## 4 | Korrekturen, Fortsetzung

Neu ab v3.8: die Nummern 47 bis 61. **Nächste freie Nummer: 62.** Die Nummern 31 bis 41 sind
besetzt (Band I). Punkt B1 ist seit v3.12 Korrektur 52.

| Nr. | Was war falsch | Richtig | Wodurch auffiel |
|---|---|---|---|
| 47 | Band II, „Vorbemerkung zur Lücke": Die Einträge v3.2 bis v3.4 und die Korrekturen 31 bis 41 seien beim Zurücksetzen der Arbeitsumgebung verloren gegangen; die Nummern blieben deshalb unbesetzt | Beides liegt vollständig vor: `doku/Versionsgeschichte.md` (1.070 Zeilen) im Ausgabeordner des Vorchats. Verloren war nur dessen Arbeitsverzeichnis. Die Nummern 31 bis 41 sind besetzt, 42 bis 46 schließen korrekt an | Bericht des Vorchats nach Prüfung von `/mnt/user-data/outputs`; hier zeilenweiser Vergleich (v3.8). Der Vorchat hatte den Ausgabeordner nicht geprüft, bevor er den Verlust feststellte |
| 48 | Band II, „v3.2 bis v3.4 — Rekonstruktion": v3.3 sei der „Möglichkeitsraum" (31 Staaten, 534,8 Mio) und in v3.4 werde die Steuerquote 30,6 % abgeleitet | Der Originaleintrag v3.3 heißt „Kalibrierung behoben". Der Möglichkeitsraum steht in keinem Logbucheintrag, nur in einer eigenen Seite (Export). In v3.4 gilt Quote 27,91 % mit Obergrenze 40 %; 30,6 % kommt mit v3.5. Band II widerspricht sich selbst: Zeile 57 „abgeleitet", Zeile 105 „die gesetzten 30,6 %" | Vergleich der Rekonstruktion mit dem Originaleintrag (v3.8). Die Rekonstruktion stammte nicht aus dem Original, sondern aus später gebauten Dokumenten |
| 49 | Seit v3.9 (Zweitrechnung, `basis.py`, Gesamtkonzept Abschnitt 9): Klub-Einwohner 254,8 Mio; acht Länderwerte (ES, NL, IE, BE, AT, DK, SI, EE) sind Übertragungsfehler | 255,061 Mio laut Eurostat `demo_gind` (AVG, 2024) und `daten.py`; Kopfbeträge um 0,09 % niedriger. Zweitrechnung korrigiert (v3.11); `basis.py` und Gesamtkonzept bleiben unverändert und sind bei der nächsten Überarbeitung neu zu rechnen | Hinweis des Vorchats, Abruf der zehn Werte einzeln bei Eurostat |
| 50 | Band I (v3.1) bis Gesamtkonzept 4. Oktober: Zinsausgaben der zehn Staaten 2024 146 Mrd EUR, effektiver Zins 1,53 %, Zinsdienst 2028 1,20 % des BIP | 180,9 Mrd EUR (1,49 % des BIP), effektiver Zins 1,90 %; mit Auslauf ab 2024 Zinsdienst 2028 1,74 % | Abruf Eurostat `gov_10a_main` D41PAY je Land (v3.12); Herkunft der 146 Mrd unbekannt |
| 51 | Gesamtkonzept 4. Oktober, Abschnitt 4: 30,6 % halte das Versprechen „auch dann in jedem Jahr, wenn die Wirtschaft real überhaupt nicht wächst" | Schon in der Lesart des Originals waren 30,61 % nötig; in stimmiger Lesart (nominal 2 %, auch für den Schuldenabbau) 30,73 %. Neu abgeleitet 30,764 → Quote 30,8 % | Kennzahl `mindestquote_streng` (v3.10) und Prüfagent (v3.12) |
| 52 | Band II (Korrektur 43): Dividendenreihe 550 → 512 → 707 EUR ohne Bezugsgruppe und Zeiteinheit (B1) | Deutschland, EUR je Kopf und Monat, Preise 2028; seit v3.12 533 → 521 → 720 | Abgleich v3.7 |
| 53 | Veröffentlichte Webseite (Stand A, Kasten „Warum Estland im Klub ist"): „Ab Januar 2026 gilt ein Satz von 24 %" | Estland bleibt 2026 bei 22 %; die geplante Anhebung wurde 2025 aufgegeben (Sekundärquellen, amtlich zu prüfen) | Recherche für die Länderbeispiele der neuen Seite (v3.15) |
| 54 | v3.17, Lesart V3b (`laendervarianten.py`, Logbuch v3.17): halbes Existenzminimum 514,50 EUR je Erwachsenem „in Preisen 2028", Deckungsgrad 104,8 % | 514,50 EUR ist der Grundfreibetrag 2026 nominal; in Preisen 2028 (2 % je Jahr, Annahme) 535,29 EUR. Deckungsgrad 2028 bei Quote 30,9 % damit rund 101 %, nicht 105 % | Umsetzung der Entscheidung B17 (v3.20): Preisbasis des Ankers gegen die der Rechnung geprüft |
| 55 | Rechner der Seite zum Stand B: Tarifstufen 12.348 / 25.000 / … EUR (Euro 2026) zusammen mit der Dividende in Preisen 2028 | Beide in Preisen 2028; seit v3.21 Stufen beim 1- bis 5-fachen Grundbedarf 2028 | Umstellung des Tarifs auf den Grundbedarf (v3.21) |
| 56 | v3.24, `daten/aggregate/laender/pl_eingaben.md`, Zeile „Defizit, Regierungsprognose“: „7,1 % BIP (2026 und 2027); 282,6 Mrd. Zł (2027)“ | 7,1 % ist das Defizit des Gesamtstaats; 282,6 Mrd. Zł ist das Defizit des Staatshaushalts (zentraler Haushalt), eine andere Abgrenzung. Seit v3.25 nicht mehr in der Zeile; seit v3.26 als eigene Zeile gekennzeichnet. Keine Rechnung betroffen | Forsal/PAP 28.08.2026 nennt die 282,6 Mrd. Zł ausdrücklich als „deficyt państwa“ (Nachrecherche v3.26) |
| 57 | v3.23 (Frankreich), v3.24 bis v3.26 (Standard 2.4): Klubwirkung mit einem Rest-Saldo der übrigen Länder, der den Klub-Gesamtsaldo bei −2,93 % festhielt. Daraus: „Ein französisches Regierungsdefizit wirkt also neutral; das Wachstum entscheidet“ (v3.23); Frankreich B 81,29 %, C 81,96 %; Spanien C 81,15 %; Frankreich und Spanien gemeinsam 81,82 % (v3.26) | Die übrigen Länder behalten ihren eigenen Saldo 2025 (Status quo). Frankreich B 81,05 %, C 81,72 %; Spanien B 81,07 %, C 80,93 %; Niederlande C 81,49 %; Frankreich, Spanien und Niederlande gemeinsam 81,55 %. Die Neutralität des Defizits war ein Artefakt der Methode. Gesamtrechnung und Konzept nicht betroffen (Sensitivität) | v3.27: Die Spalte „Regierungsdefizit“ ergab für jedes Land genau den Referenzwert 81,29 %; das ließ sich nur aus der Bauart erklären |
| 58 | Gesamtkonzept (seit v3.12), Abschnitt Gemeinden: „Estlands Gemeinden geben 5,8 % aus, Deutschlands 16,8 % … bei vergleichbarem Aufgabenvolumen. Der Weg auf estnisches Niveau setzt 1,02 Punkte des BIP frei.“ | Das vergleichbare Aufgabenvolumen ist nicht belegt; die Aufgaben der Gemeinden unterscheiden sich je Land. Belegt ist eine Einsparung der Verwaltung von netto etwa 0,1 bis 0,3 % des BIP nach 8 bis 12 Jahren (deutsche Ex-ante-Studien); der Verwaltungskern (COFOG GF0101) liegt in Estland mit 1,8 % auf EU-Niveau (1,9 %). Die 1,02 Punkte sind eine rechnerische Obergrenze, keine erreichbare Einsparung. Keine Rechnung betroffen (nicht in der Deckung); Text in der nächsten Fassung zu ändern | Recherche zur Wirkung der Verwaltungsdigitalisierung (v3.35) |
| 59 | v3.36, `modell/justierung.py`, Pakete P6 bis P8: Die Ablösung der Verwaltung der Sozialschutzsysteme (0,45 bis 0,78 % des BIP) schließe die Lücke der Quote; P8 mit Lücke −0,65 bzw. −0,98 und Reserve 1,53 bzw. 1,86 | Diese Verwaltungskosten trägt heute der Beitragshaushalt; die Posten der Quote (Ebenen A und B) enthalten sie nicht. Ihr Wegfall gehört zur Entlastung gegen heute und ist Voraussetzung dafür, dass der Wegfall der Beiträge trägt; er schließt keine Lücke der Quote. P8 ohne Ablösung: +3,12, Lücke −0,20, Reserve 1,08, stabil; P6 und P7 nicht stabil | Durchsicht der Pakete vor dem Einrechnen in die Gesamtrechnung (v3.37) |
| 60 | Gesamtkonzept, Kurzfassung und Webseite (seit v3.11, zuletzt Fassung 12. Oktober 2026): „Die Gesamtlast sinkt um 2,81 Punkte des BIP“ (40,76 gegen 37,95 %) | Der Vergleich enthält heute die Finanzierung des gesamten Sozialschutzes (20,07 % BIP), der Entwurf nur die Dividende (11,86 %) und die Gesundheit. Die Altansprüche über der Dividende (Z, 2028 rund 8,9 % BIP, Schätzung v3.42), eine Pflicht-Vorsorge und Pflichtversicherungen fehlen. Mit ihnen liegt die Last 2028 bei rund 54 %; im Dauerzustand nach dem Auslauf von Z ist der Sozialschutz etwa so groß wie heute. Aussage bis zur Entscheidung über den Übergang zurückzuziehen | Vorschläge Generationenbaustein und Hütte/Route/Seil (16.10.2026), Rechnung v3.42 |
| 61 | v3.47 und v3.48, `modell/projektion33.py`: Anteil der Einkommensteuer am BIP bis 2060 fest; Dividende 2060 48 € (33F) bzw. 83 € (33R), Kaufkraft 2026 | Die Stufen hängen am Grundbedarf, der nur zu 30 % den Löhnen folgt; mit realem Wachstum steigt der Anteil (2060 +1,24 Punkte). Dividende 33R 2060 170 €. Haushalts- und Einwanderungsrechnung damit neu | Nachfrage der Initiative zu Automatisierungsgewinnen; Prüfung, welche Wirkungen des Wachstums fehlen (v3.49) |
| 62 | Webseite v4.0 (alle Sprachen), `drittel_texte.py`, div_p1: „Jedes Land zahlt denselben Anteil seiner Wirtschaftsleistung aus.“ | Im Drittel-System ist die Dividende der Rest nach Dach, Gemeinden und Netz; ihr Anteil am BIP unterscheidet sich je Land (2028: Frankreich 4,6 %, Deutschland 7,3 %, Polen 8,4 %). Der Satz stammt aus 28:28. Ersetzt durch „Ihre Höhe folgt aus der Wirtschaftsleistung und den Aufgaben jedes Landes.“ (v4.1) | Länderrechnung für die Sprachversionen (v4.1) |
| 63 | Webseite DE seit v3.58, Konzept 4.0: „9 von 10 Beschäftigten haben mehr im Geldbeutel“ (haushalte33, heute ohne bedarfsgeprüfte Leistungen) | Mit Bürgergeld-Aufstockung heute (volle Inanspruchnahme angenommen; Näherung auch für Wohngeld und Kinderzuschlag) haben in Deutschland 87 % der Alleinstehenden und Alleinerziehenden, aber nur 60 % der Paare mit einem Einkommen und zwei Kindern mehr (grobe Verteilung, sozial_laender.py). Die Aussage ist für Deutschland so nicht gedeckt; Italien, Spanien, Polen bleiben bei 98–100 %. Die Seite wird beim nächsten Bau angepasst (Entscheidung zu R1–R4 abwarten); das Paket v4.1 nicht hochladen | Frage der Initiative zu Mindestsicherung und Härtefallfonds (v4.2/v4.3) |
| 64 | Seite, Konzept und Freigabevorlage v4.8: Frankreichs Gini steige, „weil Lohnzuschüsse wegfallen und hohe Einkommen weniger zahlen als heute“ | Hauptursache ist die 80-%-Weitergabe der in Frankreich ungedeckelten Arbeitgeberbeiträge (hohe Löhne +24–41 %), dazu die SMIC-Delle und die kleinste Dividende (8 % des Medians); rund die Hälfte des Anstiegs hängt an der Abbildung über Einzelpersonen (Familienabbildung 29,5 statt 32,2). Mit Deckel der Weitergabe sinkt der Gini auch in Frankreich (27,6–29,8). Texte in sechs Sprachen und im Konzept berichtigt (v4.9) | Nachfrage der Initiative zur Anomalie |
| 65 | Konzept 4.8/4.9, Freigabevorlage, Logbuch v4.8, Projektsteuerung: Rentner verlieren durch R1 zusätzlich 19 €, Minus −54 bis −142 € | Die Dividende ist Teil der Bestandsrente (Fonds zahlt nur den Anspruch darüber); R1 ändert das Rentnernetto nicht, sondern die Kosten des Fonds. Richtig −35 bis −123 €. Konzept berichtigt (v4.10) | Nachrechnung für den Rentnerausgleich |
| 66 | README, INDEX, AGENTS, DATENZUGANG, CLAUDE.md bis v4.11: „geltende Rechnung `modell/gesamtrechnung.py`“ (28:28, Stand B) | Geltend ist seit v3.43 das Drittel-System (Stand C); die Einstiegsdokumente verzeichneten es nicht, eine externe Prüfung prüfte deshalb den Vorläufer. Abschnitt „Aktueller Stand“ mit Skriptkarte ergänzt (v4.12) | externe Prüfung vom 19.10.2026 |
| 67 | Repository bis v4.13: zwei Dividendenpfade (netz33 373 €, projektion33 296 € für 2028) und Gesamtlast 45,46 % (systemvarianten, ohne Fonds) ohne Kennzeichnung des geltenden Werts; Stellungnahme 20.10.2026: Vielfache des Durchschnittslohns ohne Lohnbasis | geltend netz33 (mit R1 354 €), Gesamtlast mit Fonds 38,81 % (mit Pflichtvorsorge 42,91 %), Lohnbasis OECD 63.288 €; `KENNZAHLEN.md`, Statusvermerk in projektion33 (v4.14) | zweite externe Prüfung 20.10.2026 |
| 68 | Modellstand in parameter.toml, README, INDEX und Band III nach v4.15–v4.17 nicht fortgeschrieben (blieb v4.14) | alle auf v4.18; README-Skriptkarte ergänzt (v4.18) | Bau des Upload-Pakets, Projektprüfung |
| 69 | haushalte33.py seit v4.5 mit 373 € und Kindern zur Hälfte statt Kinderanteil 0,8 bei gleichem Topf (354/283 €) | Topf-Faktor und Kinderanteil aus regel_boden.toml in neu() (v4.21); Beispiele 42.000 €: allein +608, alleinerziehend +607, Paar mit 2 Kindern +673 € | Hinweis des Prüfers (Kulturverein Ribbeck e.V.), 21.10.2026 |
| 70 | fonds_klub.py übertrug den auf eine Stelle gerundeten Zuschlag der zehn auf den Fonds der 30 (doppelte Rundung) | ungerundete Werte aus altlasten.json (v4.26); Zuschlag 15,5 statt 15,4 %, 42.000 € +606 statt +608 € (zusammen mit Regel E) | eigener Abgleich fondszins.json gegen fonds_geltend.json, 22.10.2026 |
| 73 | `gesamtlast33.json` (seit v4.14): „Steuern 33,53“ neben „Summe 45,47“ – die Summe stammte aus dem Steuerbedarf 33,42; `KENNZAHLEN.md` nannte 45,46/49,56 | Summe aus den ausgewiesenen Teilen 33,53 + 12,05 = 45,58, mit Pflichtvorsorge 49,68; Steuerbedarf-Variante 45,47/49,57 daneben (v4.46) | Dritte Prüfung, Befund B17 |
| 74 | `KENNZAHLEN.md` und Prüfmappe: Z 2028 = 9,45 % BIP, obwohl `altlasten.json` seit v4.37 (Kürzungssatz je Staat) 9,42 enthält | 9,42 (v4.46) | Dritte Prüfung, Befund B18 |
| 75 | Prüfmappe v4.42: Zinsband „Zuschlag 17,1 / 18,7 / 20,4 %; 42.000 € +590 / +570 / +548 €“ – gemeinsame Sätze neben Werten, die mit dem deutschen Satz nach Verrechnung (16,5 / 18,1 / 19,7 %) gerechnet sind | beide Sätze benannt (v4.46); Rechnung unverändert | Dritte Prüfung, Befund B24 (Nachrechnung mit den gemeinsamen Sätzen: 604/583/562 €) |
| 85 | Working Paper v4.62–v4.66, Abschnitt 7: Sonderstufe „im Modell Verbrenner-Fahrzeuge, Tabak, Alkohol“ (Kraftstoffe beim Gegenlesen v4.62 irrtümlich gestrichen) | Kraftstoffe gehören dazu (`projektion33.py`, Konzept) | Beschluss Pestizide/Dünger (v4.67), Nachsehen der Sonderstufe im Modell |
| 86 | Logbuch v4.77: Eintrag, Versionsstand der Register und Forschungsseite fehlten im Commit `d176729` (verkettete Befehle: die Logbuchstufe lief nach einem Fehler des Entwurfsbaus nicht) | Eintrag v4.77 nachgetragen, Stände mit v4.78 nachgeführt | eigene Durchsicht beim Eintrag v4.78 |
| 87 | `KENNZAHLEN.md`, Deckungspositionen (v4.46–v4.81): Herkunft „Kernmodell 45 / 145 / 33 Mrd. € bei 25 %, Konsum 350 Mrd. € bei 18 %“, Umrechnung „Faktor 33/28“ ohne den ersten Schritt | Rechnung nutzt 48,8 / 157,6 / 35,9 Mrd. € bei 28 % und 375,9 Mrd. € bei 20 % brutto (`gesamtrechnung.py`, `systemvarianten.py`); Zahlen der Deckung unverändert | Prüfbericht 14.11.2026, B-3 |
| 88 | Erbschaftsbasis (v4.32–v4.81, `vermoegensbasis33`, Kennzahlen): 150,5 Mrd. € als „steuerpflichtiger Erwerb“ bezeichnet, Status „Basis im Bereich der Daten“ | steuerlich berücksichtigtes Vermögen vor Freibeträgen (Destatis); Status offen, 2024 ergänzt | Prüfbericht 14.11.2026, B-2 |
| 89 | Unternehmenszeile der Prüfrechnung B-1 (v4.87, `einnahmen_belege`, intern): VGR-Aufkommen D51B (125,1 Mrd. €) als Aufkommen nur der Kapitalgesellschaften gelesen, Basis 417 Mrd. €, belegt 3,41 % BIP | D51B enthält die ganze Gewerbesteuer (Personengesellschaften in S.11); Basis aus KSt und Gewerbesteuer-Anteil 260–283 Mrd. € (2025), belegt 2,37 % BIP, Lücke der vier Positionen −3,10 statt −2,06 % BIP | Abgleich mit der Gewerbesteuerstatistik, v4.88 |
| 90 | Vorlage Unternehmensbasis (v4.88–v4.90, Option C zu E5): „weitere Einnahmen, z. B. Bodenwertabgabe, Abbau klimaschädlicher Subventionen“ | beide stehen schon in der Deckung (0,82 / 0,48 % BIP); weitere Einnahmen nur über Tarif, Label, Erbschaftsfreibetrag | Arbeit an der Vorlage E5, v4.93 |
| 91 | Belegrechnung B-1 (v4.87–v4.93, `einnahmen_belege`, intern): Position Übrige mit D212 einschließlich Zöllen (5,5 Mrd. €) | Zölle sind Eigenmittel der EU (neuerer Eurostat-Stand D2121 = 0); Übrige belegt 3,26 statt 3,39 % BIP, Lücke −3,22 statt −3,09; Dividende belegt 2028 195 statt 212 € | Haushaltsplan Deutschland, Abgleich mit dem neuen Eurostat-Stand, v4.94 |
| 92 | Belegrechnung B-1 (v4.87–v4.94): „Übrige“ belegt einschließlich Grundsteuer (0,37 % BIP), obwohl sie in der Grundstücksabgabe (0,82, Gesamtbetrag; Kernmodell „Bodenwertabgabe statt Grundsteuer“) aufgeht | Übrige belegt 2,89 statt 3,26; Lücke B-1 −3,59 statt −3,22 % BIP; Dividende belegt 2028 185 statt 195 € | Prüfung jeder Position im Haushaltsplan, v4.95 |
| 93 | Haushaltsplan Deutschland v4.94: neue Kredite (heute) und Fondsanleihen unter den Einnahmen, Fondsbeitrag als Einnahme ohne Gegenbuchung, Altrenten und Zinsen im Landeshaushalt | Kredite als Finanzierung; Altlastenzuschlag als Aufkommen, Beitrag an den Fonds als Ausgabe; Altrenten, Zinsen und Fondskredite im eigenen Konto des Fonds; Aufkommen heute 46,15 statt „Einnahmen 48,77“ | Rückfrage der Initiative 16.11.2026, v4.95 |
| 94 | Ursache der Rentnerverluste v4.97 als „Dividende sinkt“ angegeben (Logbuch v4.97, Entscheidungsvorlage E5 Abschnitt 10, Antwort an die Initiative) | Rentner erhalten keine Dividende zusätzlich (Korrektur 65); Ursache Label −44 €, Tarif −13 €, Zuschlag −11 €, Satz −2 € (rentner_eichung.json) | Varianten zur Rentnerregel, v4.98 |
| 95 | Quote mit Puffer v4.100 (`quote_optimum.py`, Papier Quote-und-Wirkungslogik, Antwort an die Initiative): Dividende ohne Rückwirkung auf das Netz gerechnet, zu niedrig (37 %: 100 → 137 €) | mit Netz-Rückwirkung wie netz33: 37 % 163 → 224 €; 33⅓ % 90 → 124 €; Schwelle 37 % unverändert | Gegenprobe Szenario 38, v4.101 |
| 96 | Dynamik: Szenario 38 (v4.101) und Quote (v4.100) mit der Dynamik des geltenden Stands; geltende Dynamik (v4.85) auf Eingaben v4.84, nach v4.97 nicht nachgeführt | je Fall neu bestimmt (dynamik_satz.json): geltend +1,7 statt +2,7 % BIP auf Dauer (Dividende −4 bis −6 €), Szenario 38 +0,9 % (142 → 196 € statt 150 → 207 €); geltende Werte nicht berichtigt, Beschluss offen (R25) | Frage der Initiative, v4.102 |
| 97 | Bodenabgabe in `stellschrauben.boden` (v4.103, übernommen in v4.104 Modell E): kapitalisiert gegen den Satz von Stand C (0,82 % BIP / Bodenwert = 0,53 %), obwohl der beobachtete Bodenwert 2024 nur die heutige Grundsteuer enthält (0,24 %) | gegen den heutigen Satz: Boden 2 % +1,13 statt +1,25 % BIP (1,5 %: +0,81 statt +0,93; 1 %: +0,41 statt +0,52); Wertverlust 37 statt 33 %; Modell E 33,7 statt 34,5 %, Stresstests −0,7 bis −0,8 Punkte; Papiere v4.103/v4.104 mit Hinweis versehen. Offen: Auch die Grundstücksabgabe von Stand C (0,82 % BIP) ist auf den unkapitalisierten Wert gerechnet (R28) | Aufbau der Haushaltsrechnung, v4.105 |
| 98 | Fixpunkt in `modell_e.rechne` (v4.104): Abbruch, sobald der Baranteil konvergiert, auch wenn der Nachfrageimpuls noch aus dem Startwert stammt | Abbruch erst, wenn auch das Haushaltsmittel stabil ist. In v4.104 ohne Wirkung (Konvergenz erst im zweiten Schritt); nach Korrektur 97 hätte der Impuls 0,92 statt 1,84 % BIP betragen | Gegenprobe nach Korrektur 97, v4.105 |
| 99 | Papier `CO2-und-Bodenabgabe-Haushalte-2026-11-21.md` (v4.105), Abschnitt 5, und R28: `stellschrauben.kapital` liefere über 38 % keine plausible Abstufung | Bedienfehler: Satz als Anteil (0,38) statt in Prozent (38) übergeben. Die Funktion ist richtig: +0,08 % BIP je Punkt, Wachstum −0,1 % BIP je Punkt (`anteil_drittel.json`). Papier und R28 berichtigt; keine Zahl der Rechnung betroffen | Rechnung der Kapitalseite, v4.106 |
| 100 | `neustart_altlastendienst.toml` und Papiere v4.107 (Grundsystem „mit allen Hebeln 28,5–29,9 %“) und v4.109 (Empfehlung E25 (a) „rund 29–30 %“): Label +2 Punkte als verfügbarer Hebel mit Verweis auf die Grenze „höchstens +2“ (v4.103) | Die +2 Punkte sind seit v4.97 (Label 7/13/19/27) ausgeschöpft. Ohne Label: Nicht-Arbeit 44 % und Vermögensteuer 2 % ab 1 Mio. € tragen 25,6–27,3 %; V2 (Beschluss) trägt 23,7 % (`stand_d.json`). Papiere mit Hinweis versehen | Zusammenführen der Hebel für Stand D, v5.0.0 |
| 101 | `stand_d.py` (Anteilsrente q) | q wurde auf drei Stellen gerundet statt abgerundet; mit dem Besitzstand am Boden (v5.5) verfehlte die gerundete Quote das Ziel „unter 60 % BIP bis 2098“ um ein Jahr (2099). Jetzt abgerundet (auch `altvermoegen.py`); q 0,931 → 0,930 | `pruefe_stand_d.py`, v5.5.0 |
| 102 | `forschung_bau.py` (Zahl der Korrekturen), daraus Working Paper und Forschungsseite (Modell-Repository, seit v5.5.0) | Die Zählung las jede Tabellenzeile des Logbuchs mit einer Zahl in der ersten Spalte, darunter „| 2060 | …“ im Eintrag v5.5.0; Working Paper und Forschungsseite nannten „2060 Korrekturen“. Jetzt nur die Korrekturtabellen (Abschnitt 4); richtig 101, mit dieser 102 | beim Bau der PDFs (Ursache der wiederkehrenden Meldung „PDF veraltet“ war die Zahl der Stufen; dabei fiel die Zahl der Korrekturen auf), v5.8.0 |
| 103 | Webseite Stand D (`stand_d_bau.py`, sechs Sprachen), Konzept und Kurzfassung Stand D (v5.10.0/v5.11.0) | Aussage „Bleibt dieser Fortschritt aus, bleibt die Dividende gesichert, aber ohne Anstieg“ (Konzept: „bleibt die Dividende gesichert, steigt aber nicht“). Die Rechnung deckt sie nicht: Ohne den Beitrag der Automatisierung (ki_pp = 0) wären 21,2 % des Grundbedarfs tragbar statt des festen Anteils von 23,4 %; mit dem festen Anteil fiele die Rücklage im Pfad auf −6,36 % BIP. `stand_d.py` weist den Wert jetzt aus (`grundsystem.ohne_ki.ruecklage_min_pct_bip`); Texte berichtigt, Regel für diesen Fall offen (E38) | Gegenprüfung der Aussagen beim Schreiben des Working Paper Stand D, v5.12.0 |
| 84 | `DATENZUGANG.md`, Prüfmappe, Forschungsseite, Working Paper: Repository „privat, Zugang auf Anfrage“; Webseite: Datum des Modellstands fest „18. Oktober 2026“ seit v4.8 | Repository seit 02.11.2026 öffentlich; Datum aus dem Logbuch je Version | Prüfbericht 4 (B28, B29); Vorschau der Webseite (v4.65) |
| 83 | Forschungsseite v4.56/v4.57 (deutsch und englisch, Übersicht und Kit): „bisher 81 Korrekturen“, „68 Stufen“, beide von Hand geschrieben | 82 Korrekturen (Korrektur 82 in v4.56), 69 Stufen; seit v4.58 aus den Korrekturtabellen des Logbuchs und aus `modell/alles.py` gelesen | Rückmeldung der intern veranlassten Prüfung vom 01.11.2026 („Korrekturlog bei 81“), Gegenprobe gegen das Logbuch (v4.58) |
| 82 | `DATENZUGANG.md`, Prüfmappe: Repository „öffentlich“ (Stand 24.10.2026) | am 01.11.2026 privat; Zugang für Prüfende auf Anfrage | Abfrage der Repository-Einstellungen für GitHub Pages (v4.56) |
| 81 | `KENNZAHLEN.md`: Mikrosimulation (Vollzeit/Teilzeit/Minijob, Bürgergeld, Rentner, Validierung) und Rentnerregel E auf Stand v4.22/v4.26; ebenso Verhaltensuntersuchung 2.10 (30,7 % / −124 €) | Stand v4.38 bzw. v4.30 (Tabelle in v4.53) | Prüfstufe `pruefe_kennzahlen.py` (v4.53) |
| 80 | `KENNZAHLEN.md`, Zeile Deckel der Weitergabe: Beispiele 2× / 3× Durchschnittslohn DE +689 / +400, FR +849 / +717, IT +941 / +999 € (Stand v4.36) | seit v4.38 DE +710 / +431, FR +654 / +440, IT +766 / +749 €; seit v4.52 FR +480 / +269 € | Nachziehen der Kennzahlen v4.52 |
| 79 | `KENNZAHLEN.md`, Zeile Deckel der Weitergabe: Gini 2028 FR 30,4, IT 27,4 | seit v4.38 (Verrechnung je Staat) 29,8 / 26,9; seit v4.51 FR 29,5 | Validierung v4.51 (Gegenprobe der Kennzahlen) |
| 78 | `sozial_laender` (FR, seit v4.3): APL und prime d'activité ohne Anrechnung des forfait logement | bei APL-Bezug mindert der forfait (2026: 76,59 / 153,19 / 189,57 €) die prime d'activité; FR heute bei halbem SMIC 1.219 → 1.136 € | Gegenprobe mit den Fällen des Arbeitsministeriums (v4.51) |
| 77 | `heute_laender.toml` (FR, seit v4.2): prime d'activité mit 61 % der Erwerbseinkommen (Annahme) | amtlich 59,85 % seit 1.4.2025 (DREES, Minima sociaux 2025, Fiche 30) | Validierung gegen OECD Taxing Wages 2026 (v4.51) |
| 76 | `DATENZUGANG.md` und Prüfmappe: Repository „privat“ | laut GitHub am 24.10.2026 öffentlich; Text berichtigt (v4.46) | Nachsehen der Issues (GitHub-Abfrage der Sichtbarkeit) |
| 72 | Logbuch v4.22/v4.23, Validierung der Mikrosimulation: Bürgergeld-Anspruch 4,65 Mio. Haushalte „zu hoch“ gegen rund 3,1 Mio. Bedarfsgemeinschaften | Die Näherung im Modell umfasst Bürgergeld, Wohngeld und Kinderzuschlag. Vergleichswert daher rund 4,0 Mio. (3,1 Mio. BG + 0,62 Mio. Wohngeldhaushalte im Erwerbsalter + 0,56 Mio. Kinderzuschlag-Familien, zur Hälfte überlappend, Annahme). Abstand 0,7 Mio. = Nicht-Inanspruchnahme (Quote 69 % bei Haushalten mit Erwerb), nicht ein Fehler der Verteilung | Umsetzung R8 (v4.40): Abgrenzung der Vergleichsgröße geprüft |
| 71 | Rechner der Webseite (Stand C) in FR seit v4.33: Weitergabe ohne Deckel (Raster `heute_laender.json` mit ungedeckelten Arbeitgeberbeiträgen); Rechnung und Texte gedeckelt | Raster aus `ag_weitergabe`, DE-Raster mit `deckel_lohn` (v4.36); der Rechner zeigte in FR über dem Deckel die Werte ohne Deckel (Rechnung ohne Deckel v4.33 bei 2× Durchschnittslohn: +1.274 € statt +887 €; Rechnerwert nicht nachgeprüft) | Umsetzung des einheitlichen Deckels: Suche aller Stellen, an denen Arbeitgeberbeiträge in die Weitergabe gehen (v4.36) |

Der Originaltext in Band II bleibt stehen, damit der Fehler prüfbar ist; an der Vorbemerkung
steht seit v3.8 ein Verweis auf diese Korrekturen. Maßgeblich für v3.2 bis v3.4 ist Band I.

### Arbeitsfehler beim Aufbau des Repositorys

Fehler des KI-Systems bei der Arbeit an diesem Repository. Sie betreffen die
Übertragung, nicht das Modell, und sind deshalb nicht nummeriert.

| Was war falsch | Richtig | Wodurch auffiel |
|---|---|---|
| Behauptet, die Sitzung sei keinem Projekt zugeordnet | Sie war an das Projekt „2525" gebunden; die Suche lief auf dessen Chats | Treffer des Chats „Steuerkonzept von 2525 auf 3030 umstellen" |
| Die hochgeladene Datei als Band I behandelt | Sie war der Stand v0.9 (1. Oktober 2026), nicht der Projektstand v3.1. Nicht committet | Kopfzeile und Versionsüberschriften der Datei |
| Zwischenhypothese: die Dividendenreihe beruhe auf einer Bezugsgröße von rund 235 Mio Personen, mögliche Folge „Zahlen in verschiedenen Einheiten nebeneinander" | Die Reihe gilt für Deutschland; das Verhältnis zum Klubschnitt (1,087) erklärt alles. Die Hypothese stand kurz als Befund in `nicht-eingetragen.md` (Commit `262e984`) und ist in `23b7050` korrigiert | Suche im Chat des Gesamtkonzepts |
| v3.6: `a_ohne_verteidigung_zins_bip_2028` (6,44) als aus der Dividende 2028 zurückgerechnete Restgröße geführt; daraus gefolgert, die Spalte 2028 sei kein unabhängiger Test | 6,44 ist die Summe der sieben A-Posten ohne Verteidigung (= 8,94 − 2,50). Die Spalte 2028 ist ein unabhängiger Test. Die Übereinstimmung mit der Restgröße 6,439 ist keine Kalibrierung | Suche nach 8,94 und 9,04 im Chat (v3.7) |
| v3.6: Punkt B5 („0,10 Punkte ungeklärt") als Unstimmigkeit geführt | Kein Widerspruch: 8,94 enthält die Verteidigung mit 2,50, die Tabelle 2028 rechnet mit 1,40 (8,94 − 2,50 + 1,40 + 1,20 = 9,04). Ich hatte die Herkunft im Chat nicht gesucht, bevor ich den Punkt eintrug | wie oben |
| v3.6: Die Zahl „etwa neun unabhängige Werte" | Zu niedrig, weil die Spalte 2028 und die Konstante 6,44 als abhängig gezählt wurden | wie oben |
| v3.5.1 bis v3.7, `README.md`, `CLAUDE.md`, `HERKUNFT.md`: Die Skripte und Logbucheinträge bis v3.4 seien verloren und nicht reproduzierbar; `pfad.py`, `aufschlag.py` seien mangels Original Rekonstruktionen ohne Vergleichsmöglichkeit | Die Originale lagen im Ausgabeordner des Vorchats. Ich habe die Verlustaussage aus Band II übernommen, ohne nach einem erhaltenen Ausgabeordner zu fragen | Hochgeladener Export, v3.8 |
| v3.7: `daten/aggregate/nicht-eingetragen.md` und Hinweise in `parameter.toml` nennen `altschuld.py` als Quelle des Aufschlag-Verfahrens | Das Original von `altschuld.py` nutzt eine andere Bemessung (Klubschnitt je Kopf) als `aufschlag.py` (BIP); die Zahlen +254/−728 stammen aus `aufschlag.py` | Vergleich mit den Originalen, v3.8 |
| Commit-Nachricht von `23b7050` nennt „26 gesamt" | Es sind 25 Parameter | Zählung im Lauf-Skript. Die Nachricht wurde nicht per Force-Push geändert |

**Ablaufnotiz, kein Fehler.** Der Push des Tags `v3.5` wurde von der Verbindung dieser
Sitzung mit HTTP 403 abgelehnt, der Push des Branches nicht. Der Tag wurde danach
über ein GitHub-Release am Commit `a5808b1` gesetzt. Die Ursache der Ablehnung ist
nicht geklärt.

---

## 7 | Offene Punkte, Stand v5.6.0

Bereinigt am 23.10.2026 (v4.27). Die ungeordnete Sammelliste der Versionen v3.23 bis v4.26 ist aufgelöst: Erledigtes steht mit der Version, in der es
abgeschlossen wurde, Überholtes mit dem Grund; nur Offenes bleibt in 7.1. Die frühere Fassung dieses Abschnitts steht im Git-Verlauf (Commit v4.26).
Reihenfolge in 7.1: erwartete Wirkung auf die Rechnung der verfügbaren Einkommen (heute gegen neu), größte zuerst (Begründung im Logbuch v4.27).

### 7.1 Offen – Rechnung (nach Wirkung auf die Einkommen)

| Nr. | Punkt | Wirkung auf die Einkommen | Herkunft |
|---|---|---|---|
| R1 | **erledigt v4.28** (Zulage als Vorschlag, Entscheidung E9; Kosten der Zulage gegen Beihilfe und Versorgung gegenrechnen) – **Beamte und Selbständige in der Mikrosimulation** (rund 1,9 Mio. Beamte mit Pensionären, 3,9 Mio. Selbständige): heute ohne Sozialbeiträge bzw. mit eigener Vorsorge; neu ohne Gewinn aus wegfallenden Beiträgen, aber mit voller Besteuerung | Vorzeichen offen; kann die Aussage „9 von 10 Beschäftigten“ berühren (Beamte sind Beschäftigte) | Mehrheitsaussage, v4.22 |
| R2 | **erledigt v4.29** (offen: Einstufung je Produkt statt je Gruppe, Vorsteueranteil steuerfreier Bereiche belegen) – **Mehrwertsteuer: Zuordnung der Produkte zu den Labelstufen und Konsumquoten** (effektiver Satz 18,84 % gegen 15,97 %, Konsumquote 0,95 bis 0,60 als Annahme) | trifft jeden Haushalt; je Punkt effektiver Satz rund 20 € im Monat bei 42.000 €; zugleich Aufkommen und Dividende | Konsumaufkommen (v3.33), Labels (externe Prüfung) |
| R3 | **erledigt v4.30 für Kapital und Miete** (offen: Spitze der Vermögen, Erbschaften, Untererfassung) – **Kapitaleinkommen, Vermögen und Erbschaften in der Mikrosimulation** (33 % auf alle Erträge statt 26,4 %, Mindeststeuer ab 2 Mio. €) | obere Dezile; Gewinneraussage im obersten Dezil | Rechner „hohe Einkommen“, Ausweichen |
| R4 | **v4.46 ergänzt aus der dritten Prüfung:** Basis und Definition der Position Unternehmen belegen (B23), Erbschaft: Schenkungs-Parität und reale Übertragungen als Obergrenze (B22), Einkommensposition gegen Lohn- und Einkommensteuerstatistik eichen, oberes Ausweichband Vermögen (M3); **teilweise erledigt v4.31/v4.32** (BIP-Neuabruf als Schalter; Vermögens- und Erbschaftsbasis geprüft; offen: Renditen, COFOG, B19) – **Einnahmeseite der Dividende belastbar machen:** Ausweichreaktionen mit Verteilungsdaten (bisher −55 € Dividende 2028 im ungünstigen Fall), Neuabruf BIP und Posten (B15, BIP DE 2024 +1,34 % revidiert), Zuordnung der Posten (B19) | Dividende 354 € je Erwachsenem ist der größte Einzelposten unterer Einkommen | B15, B19, v4.18 |
| R5 | **v4.54: Mehrwertsteuer nach Einkommen FR (HBS 2020); IT, ES, PL offen (Abruf lieferte nur FR);** **v4.51: Ländermodelle gegen OECD Taxing Wages 2026 validiert (7 von 10 Typen ±2 Pp), prime d'activité berichtigt (Korrekturen 77/78); offen: Mehrwertsteuer nach Einkommen FR/IT/ES/PL, Lohnverteilungen je Land, Verhaltensgrößen V5;** **teilweise erledigt v4.35** (Mindestsicherung heute IT, ES, PL; offen: Mehrwertsteuer nach Einkommen, FR RSA) – **Länderrechnungen FR, IT, ES, PL:** feinere Lohnverteilungen, Mindestsicherung und Bedarfsleistungen heute in IT und PL, Familienleistungen FR; Deckel der Weitergabe in FR (N24, N28) | Gewinneraussage je Land; FR heute 73 % (allein) | v4.1–v4.9 |
| R6 | **erledigt v4.37** (offen: Boden B1 je Staat, Verteilungsform je Staat; Entscheidung E11) – **Fonds der 30 direkt rechnen:** Verrechnung je Staat, effektiver Kürzungssatz der Renten je Staat (bisher DE-Verteilung), T1 (0,50 % BIP) prüfen | Zuschlag: je Punkt rund 13 € im Monat bei 42.000 € | v4.20, v4.26 |
| R7 | **teilweise erledigt v4.39** (H1 DE aus Mietdaten; offen: Mietdaten FR/IT/ES/PL, H2/H3 belegen, H1 auch über der Aufstockung) – **Härtefall mit Mietdaten (H1)** und Kosten von H1–H3 | einkommensschwache Haushalte mit hohen Mieten | N27 |
| R8 | **teilweise erledigt v4.40** (Nicht-Inanspruchnahme als Variante; offen: Teilzeit-Dezile, Alterseinkommen nach Einkommenshöhe, Rentner mit Minijob, Haushaltsmischung im Gini) – **Mikrosimulation verfeinern:** Teilzeit-Dezile, Nicht-Inanspruchnahme, Zusammensetzung der Alterseinkommen nach Einkommenshöhe, Rentner mit Minijob, Haushaltsmischung im Gini | Feinheit; Ergebnisse bisher stabil (Ziehungen < 0,5 Punkte) | v4.22, v4.23 |
| R9 | **teilweise erledigt v4.41** (Einwanderung und Automatisierung umgerechnet; offen: Altersprofil je Staat, Preisniveau mit Zweitrundeneffekten und CO₂-Pfad) – **Langfristpfad:** Einwanderung und Automatisierung auf Netz-Beschluss und Fonds der 30 umrechnen; Altersprofil je Staat (Ageing Report); Preisniveau mit Zweitrundeneffekten und CO₂-Pfad | Dividende 2035–2060 | v3.48–v4.18 |
| R10 | **Möglichkeitsraum:** UK und Kanada; Staaten mit Lücke im Dauerzustand (SE, DK, CZ, FR); Wachstum je Land | Länder außerhalb der Referenzländer | v3.52/v3.53 |
| R11 | **Regionen und gemeinsame Aufgaben:** heutige Gemeindeeinnahmen je Kreis (Daten der Initiative, `2828-Daten`), Strukturzuschlag 10 %, Kassenanteile und Bemessung am BNE, Anrechnung neutraler Staaten (N32, N33) | Gemeindehaushalte, nicht Haushaltseinkommen | v4.15/v4.16 |
| R13 | **Abgrenzung erledigt v4.52 (E16); offen: Gesundheitsbeitrag PL bei der OECD, Paar mit zwei Einkommen, Alleinerziehende FR, Sätze AT/EP ES und AGS FR belegen** – **Abgrenzung der wegfallenden Arbeitgeberabgaben je Staat (v4.51):** welche Abgaben im neuen System entfallen und der Weitergabe unterliegen (Unfallversicherung, Fonds, Ausbildungs-, Wohnungs- und Verkehrsabgaben); DE nur KV/PV/RV/AV, IT an der OECD geeicht, FR und PL mit allen Abgaben. Dazu: Gesundheitsbeitrag PL bei der OECD; Paar mit zwei Einkommen (OECD Tab. 1.5) im Modell nicht abbildbar; Alleinerziehende FR gegen Ministerium (+200 bis +400 €) | Weitergabe je Staat; PL ohne Wirkung auf die Anteile | v4.51 |
| R14 | **erledigt v4.53** (`modell/pruefe_kennzahlen.py`, 40 Werte; Korrektur 81) – **Kennzahlen maschinell prüfen (v4.52):** Werte in `KENNZAHLEN.md` mit Status „geltend“ gegen die Ergebnisdateien abgleichen (Korrekturen 74, 79, 80) | keine; Verlässlichkeit der Angaben | v4.52 |
| R12 | **Verhaltenswirkungen, Stufe 2 (v4.48):** V1 Grenzbelastung 0–30.000 € mit Aufstockung je Haushaltstyp; V2 Arbeitsangebot als Band (Elastizitäten mit Quelle) in der Mikrosimulation; V3 asymmetrische Überwälzung der Mehrwertsteuer im Preisniveau; V4 Ausweichband Vermögen gegen Jakobsen u. a. 2020; V5 Länderwerte (Nicht-Inanspruchnahme, nicht erklärte Arbeit, Vertrauen; zu R5); V6 Akzeptanzbefragung | Aufkommen und Dividende (V2–V4), Darstellung (V6) | v4.48, `projekt/Verhaltenswirkungen-Voruntersuchung-2026-10-24.md` |
| R15 | **Rentnerregel BS35 je Staat (v4.72):** Verteilung von Zusagen und Versicherungsjahren außerhalb Deutschlands (bisher DE-Form, Annahme; LU 29,6 % als Grenzfall); Versicherungsjahre in DE aus Daten statt Zuschätzung (DRV-Statistik, Anhang A 3.1 des Rentenversicherungsberichts); Rentnerhaushalte FR/IT/ES/PL; Boden und SDG 1.2 | Rentner aller Staaten; Zuschlag über die Verrechnung | v4.69–v4.72 |
| R16 | **Rentnerregel nach der Umstellung v4.97 neu eichen:** Rentnerhaushalte mit mehr 23,1 % (vorher 63,7 %), Mittel −197 €; Ursache vor allem das Label (v4.98, Korrektur 94); Varianten R0–R4, Empfehlung Altersausgleich R4 (55 € je Person, 0,23 % BIP), Entscheidung offen; dazu Kursgewinne (später), Fortschrittskriterium der Brücke, Automatisierungs- und Erbschaftstrend im Langfristpfad | Rentner; Zuschlag | v4.97 |
| R17 | **CO₂-Position (B-3, v4.98):** freie Zuteilung im EU-ETS 1 nicht abgezogen (−0,38 % BIP); Entscheidung K1 (berichtigen) oder K2 (nationale Abgabe auf frei zugeteilte Mengen) oder K3 (150 €/t); Rechtsprüfung (P1) | Dividende −20 bis +12 € | v4.98 |
| R18 | **CO₂-Kosten in den Haushaltsrechnungen (B-4, v4.98):** heute und neu aufnehmen; Mehrlast 2028 gegen 2025 rund 0,6 % BIP, Rentner grob −41 € | alle Haushalte, vor allem Rentner | v4.98 |
| R19 | **Ausgleichsregel statt Restgröße (v4.99, S1/S2/S7):** Dividende an stabile Basis binden, Ausgleichsrücklage; Lenkungsabgaben (2,8 % BIP 2028) dem auslaufenden Fonds zuweisen | Dividende, Fonds | v4.99 |
| R20 | **Staatsebene und Abdeckung (v4.99, S5/S6):** Verwaltung der Staaten (−2,22 % BIP gegen DE), Justiz (−0,27), Fernverkehrswege, EU-Beiträge abgrenzen; Einnahmen und Ausgaben für dasselbe Land rechnen | Deckung, Dividende | v4.99 |
| R21 | **Trends Kapital und Erbe, kalte Progression (v4.99, S3/S4):** Kapitalquote und Erbvolumen als Trend; Progression +1,25 % BIP bis 2060 offen ausweisen und entscheiden | Langfristpfad | v4.99 |
| R22 | **Quote und Regel L (v4.100):** Regel L und Glättung beschließen; Satz 37 % (ohne Staatsebene) oder 40 % (mit); Verlagerung bei 37–40 % mit ausweichen33 prüfen; Name „Goldenes Drittel“ als Ziel nach Tilgung erklären | Dividende, Zuschlag | v4.100 |
| R23 | **Wirkungslogik (v4.100, UNDG 2017):** Register der Annahmen und Risiken, Wirkungslogik auf einer Seite, Wirkung nach Geschlecht, Beteiligung | Methode | v4.100 |
| R24 | **Szenario 38 feinsteuern (v4.101):** Altersausgleich auf untere Fünftel begrenzen; 38 % nur für Kapital, Unternehmen, Erbschaft (Arbeit bei ein Drittel); Glättung 0,5 %; Selbständige und Beamte (Zulage) prüfen | Haushalte, Dividende | v4.101 |
| R25 | **Geltende Dynamik nachführen (v4.102, Korrektur 96):** Eingaben in wirtschaftsdynamik.toml [geltend] auf Stand v4.97 (Impuls 2,46, Arbeitsvolumen +1,3, ln Netto 0,135); Rückwirkung der Beschäftigung auf das Netz aufnehmen; Variante 38 % nur für Kapital, Unternehmen, Erbschaft mit eigener Dynamik rechnen | Dividende, Kennzahlen, Webseite | v4.102 |
| R26 | **Maxime stabile Dividende (v4.103):** Formulierung beschließen (fester Anteil am Grundbedarf, nie sinkend, Fortschrittsregel bis ½); Paket A als erste Stufe; Bodenabgabe: Übergang, Stundung für Rentner mit Wohneigentum, Mieten; Staatsebene digital belegen | Dividende, Regeln | v4.103 |
| R27 | **teilweise erledigt v4.105** (fester Anteil 30 % beschlossen, E23; Bodenabgabe und CO₂ als Hintergrundrechnung) – **Modell E (v4.104):** fester Anteil (Vorschlag 30 %), Zinsregel (Boden- und Kapitalsätze in fester Spanne bei Fondszins über Wachstum), Obergrenze der Rücklage beschließen; Bodenabgabe, Kapital 38 % und CO₂ in die Mikrosimulation aufnehmen | Dividende, Fonds, Haushalte | v4.104 |
| R28 | **Bodenabgabe und Zinsregel (v4.105):** Eigentümerquote und Bodenwert nach Einkommen und Region belegen (EVS/Mikrozensus Wohnen, Gutachterausschüsse); Rückflüsse der Stundung; Härtefall für Eigentümer im Erwerbsalter; Kapitalseite der Zinsregel (**v4.106: erledigt**, die frühere Aussage, `stellschrauben.kapital` liefere keine Abstufung, war falsch, Korrektur 99); Grundstücksabgabe von Stand C (0,82 % BIP) gegen den kapitalisierten Wert prüfen (Korrektur 97); CO₂-Kosten in die geltende Haushaltsrechnung (R18) | Haushalte, Dividende, geltender Stand | v4.105 |
| R29 | **Nicht-Arbeit und Vermögen (v4.106):** Mieteinkünfte aus der Position Einkommen lösen und mit dem Satz für Nicht-Arbeit belasten; Anrechnung der Bodenabgabe auf die Vermögensteuer rechnen; höheren Satz auf Kapitaleinkommen und Vermögensteuer in die Mikrosimulation; Ausweichen der Vermögensteuer gegen Literatur (Jakobsen u. a. 2020, Brülhart u. a. 2022) belegen; Bewertung (BVerfG 1995) | oberes Dezil, Dividende | v4.106 |
| R30 | **Fortschrittsregel mit Vorschau (v4.106):** Anteil nur anheben, wenn die Rücklage in der Zehnjahresvorschau nicht unter null fällt; schnellere Anhebung über 4 % BIP, Überschuss über 6 % BIP an den Fonds | Dividende, Rücklage | v4.106 |
| R31 | **Neustart (v4.107):** Zuschlagsanteil an der Dividende abhängig vom Anteil statt konstant rechnen; Label +2 mit Ausweichen und Wachstum; Indikatoren 1.3.1, 3.8.1, 10.4.1, 10.4.2, 12.c.1, 17.1.1/17.1.2 aus dem Modell ausweisen; Altlastendienst je Staat (zehn Staaten); rechtliche Prüfung des Zinsdeckels für den Fonds | Grundsystem, Altlastendienst, Länder | v4.107 |
| R32 | **teilweise erledigt v4.109** (Aufstockung nach B2 sinkt, 2,2 → 0,9 Mrd. €) – **Beitragsanspruch (v4.108):** Mehrkosten der Mindestrente im Netz für Rentner, die nach der Trennung unter den Grundbedarf fallen (Mikrosimulation der Rentner); politischen Anteil je Person aus der Verteilung der Entgeltpunkte nach Art (DRV-Statistik) statt pauschal 31 %; Beamtenversorgung mit Maßstab Nachversicherung rechnen; Übergangsregel für Hinterbliebene, Erwerbsgeminderte, Hochbetagte; juristische Prüfung (Art. 14, Art. 33 Abs. 5 GG) | Rentner, Altlastendienst | v4.108 |
| R33 | **Webseite (v4.109):** Umstellung der geltenden Rechnung auf Modell E (Stand D) beschließen; danach Texte (sechs Sprachen), Geldfluss mit zwei Bändern, Grafik der Dividende, Rechner; externe Prüfung und Beteiligung Betroffener | Webseite, Konzept, Kennzahlen | v4.109 |
| R34 | **Dokumente auf Stand D (v5.0.0):** Konzept und Kurzfassung (`konzept33-bau.js`), Working Paper, Forschungsseite, Webseite in sechs Sprachen, Rechner, Geldfluss-Grafik, übrige Abschnitte von `KENNZAHLEN.md`; fällige Garantien (E28) beziffern | Dokumente, Webseite | v5.0.0 |
| R35 | **Rentner in Stand D (v5.0.0):** 15 % der Rentnerhaushalte besser als heute, im Mittel −394 €. Politischen Anteil je Person aus der Art der Entgeltpunkte statt pauschal 31 %; Altersausgleich und Übergang für Bestandsrentner prüfen; Satz auf Kapitaleinkommen und Vermögensteuer in die Mikrosimulation | Rentner, Akzeptanz | v5.0.0 |
| R36 | **Rest im Haushalt Deutschland (v5.1.0):** Stand D lässt in Deutschland 2028 nach allen Ausgaben 2,55 % BIP übrig, im Mischland von Modell E nur rund 0,2 % BIP Rücklage. Abgrenzung der Staatsebene, Basis DE gegen Durchschnitt und Verrechnung je Staat klären; vor Veröffentlichung entscheiden, ob der Rest in die Rücklage, an die Gemeinschaft oder an die Dividende geht | Dividende DE, Geldfluss der Seite | v5.1.0 |
| R37 | **Unterstes Zehntel (v5.1.0):** im Mittel +1 €, nur 40 % der Haushalte mit mehr. Ursachen trennen (Rentner, Bezieher von Bürgergeld, Studierende); Aussage „untere 9 von 10“ erst nach Klärung verwenden | Akzeptanz, Text der Seite | v5.1.0 |
| R38 | **Treffgenauigkeit (v5.2.0):** Zusammensetzung der Alterseinkommen nach Einkommenshöhe statt einheitlich (ASID); politischer Anteil je Person (mit R35); Wohnkosten-Härtefall H1 in der Mikrosimulation; verdeckte Armut im Alter; Grundauskommen Kinderloser unter heutigem Bürgergeld klären (E31) | unterste Zehntel, Rentner im 2. Fünftel | v5.2.0 |
| R39 | **Startjahr 2035 (v5.2.0, seit v5.4.0 Start 2035):** Stand D vom Basisjahr 2028 auf den Start 2035 umstellen (Ausgangsschuld, Rentenbestand, Rücklagen, Dividende); Kohorten statt Momentaufnahme; Vorlauf 2027–2031 | alle Zahlen | v5.2.0 |
| R40 | **Altvermögen belegen (v5.2.0):** Finanzvermögen nach Instrument und Ebene (Destatis 71411), Sachvermögen, Versorgungsrücklagen, Struktur der Bundesbank an der Quelle prüfen; Zugriff auf Rücklagen der Sozialversicherung rechtlich prüfen (Art. 14 GG) | Zielbudget | v5.2.0 |
| R41 | **Arbeit im Alter, Potenzial (v5.3.0):** Szenarien mit den Jahrgängen am Start 2032; Verdrängung und Mitnahme; Bevölkerung 65–69 und Quote 70–74 aus Destatis 12411 und Mikrozensus statt abgeleitet | Potenzial, Vollzeitäquivalente | v5.3.0 |
| R42 | **Lebensarbeitszeit (v5.3.0):** Arbeitsrecht (Befristung nach Regelaltersgrenze, Altersgrenzenklauseln, Teilzeit ab 60); Gutschrift von Pflege und Ehrenamt im Konto für Lebensarbeitszeit; Erwerb der Rentner in der Mikrosimulation nach Einkommenshöhe statt pauschal 13 % | E32 bis E35 | v5.3.0 |
| R43 | **Verteilung in zwei Schichten (v5.4.0):** Schicht 1 Grundsystem (gleich gerechnet in allen Ländern), Schicht 2 nationale Altlast (Deutschland beispielhaft); Seite und Kennzahlen danach ausrichten | Verteilungsaussagen | v5.4.0 |
| R44 | **Baukasten der nationalen Altlastenverwaltung (v5.4.0):** Stellschrauben (q, Besitzstand, Freibetrag am Boden, Altvermögen), zulässige Spannen, Berichtspflicht im Register; Kosten in Punkten von q | E32b/c, A6 | v5.4.0 |
| R45 | **SDG-Symbole (v5.5.0):** Erlaubnis zur Nutzung laut Richtlinie bis 31.12.2030; vor Veröffentlichung Wortlaut an der Quelle prüfen, deutsche Fassung (UNRIC) verwenden, Hinweis auf fehlende Billigung und Verweis auf die Richtlinien auf der Seite; bei Spendenfunktion Genehmigung einholen | Webseite, Ziele-Abschnitt | v5.5.0 |
| R46 | **Stand D je Land (v5.8.0):** eigene Deckungsrechnung des Grundsystems je Land statt der Tragfähigkeit aus Stand C; Altlastendienst Deutschland mit eigener statt der Z-Reihe der zehn (q 93 gegen 99,8 %) entscheiden; Altersausgleich und Besitzstände je Land; Anteile mit mehr aus Mikrodaten statt grober Lohnverteilung | Länderseiten, Altlastendienst | v5.8.0 |

### 7.2 Offen – Entscheidungen der Initiative

| Nr. | Punkt |
|---|---|
| E1 | Architekturvariante „Regelwerk statt Dach“ (Vorlage v4.13) |
| E2 | **entschieden, geltend seit v4.36:** Deckel der Weitergabe einheitlich beim 6-fachen Grundbedarf in allen Staaten (v4.33 bis v4.35: nur FR, 1,6 × Durchschnittslohn); offen: Familienleistungen FR |
| E10 | **entschieden v4.34:** Rest über dem Deckel bleibt beim Betrieb (keine Abgabe) |
| E11 | **entschieden v4.38 (24.10.2026):** Verrechnung je Staat in Haushaltsrechnungen und auf den Seiten (2028 FR 21,3 %, IT 22,3 %, ES 18,3 %, DE 15,0 %, PL 13,5 %; bis 2058 Angleichung an 15,5 %) |
| E3 | Härtefall H1–H3 und Rolle der Gemeinden G1–G5 (N27; Kindergewicht 0,55 gilt seit v4.8) |
| E4 | Sicherheitsunion (50 % der Verteidigung über rund 15 % der Mehrwertsteuer, N34) |
| E5 | Neustartverfahren |
| E6 | Stufenbindung (Preise oder Löhne); Erwerbstätigenleistung im Netz |
| E7 | Dauer der Dividende unter Trends, Mindestniveau (N23) |
| E8 | Weitergabe nach dem Stichtag: neue Arbeitsverträge (N30) |
| E9 | **entschieden v4.31:** 20 % der Beihilfe-Ersparnis an Beamte, keine Versicherungszulage |
| E12 | **entschieden v4.50:** Aufstockung auf Antrag bei der Kommune, mit Hinweis und vorausgefülltem Antrag von Amts wegen, Weiterbewilligung ohne neuen Antrag |
| E13 | **entschieden v4.49/v4.50:** Pflichtvorsorge als Sperrkonto bis zur Altersgrenze, wenige Anlageoptionen, Standardfonds |
| E14 | **entschieden v4.49:** Rentenkürzung pauschal auf alle Rentenzahlungen aus dem alten System, unabhängig vom Rentenbeginn |
| E15 | **entschieden v4.49:** Dividende beteiligt an Lenkung und Digitalisierungsgewinnen (Plattformen); Label mit Zertifizierung durch zugelassene, staatlich überwachte Stellen |
| E16 | **entschieden v4.52:** Weitergabe nur aus den entfallenden Beiträgen zur sozialen Sicherung, in allen Staaten wie DE (Unfallversicherung, Garantiefonds, Ausbildungs-, Wohnungs- und Verkehrsabgaben bleiben) |
| E17 | **entschieden v4.72 (5.11.2026):** Rentnerregel BS35 als internationale Grundversion statt Regel E; offen: Obergrenze des oberen Satzes (55,1 %), Boden mit Blick auf SDG 1.2 |
| E18 | Staatenauswahl nach Rechtsstaatlichkeit und UN-Grundlagen (v4.73): Leitbild, Kriterien, Schwellen, Umgang mit SK, HR, RO, EL, BG, HU, Fonds je Währungsraum, Verfahren (EV1–EV9, `projekt/Entscheidungsvorlage-Staatenauswahl-2026-11-07.md`) |
| E19 | **entschieden v4.75 (7.11.2026), Bestätigung offen: Partner ganz selbst, Obergrenze 32 % je Staat.** Spielregeln (v4.74): fünf Regeln, Schwelle 0,66, Fonds 50/50, Partner ganz selbst oder Brücke 25 %, Wegfall des Dachs (gemeinsame Kasse, Sicherheitsunion, Einzug durch das Dach) (`projekt/Spielregeln-Staaten-und-Fonds-2026-11-07.md`) |
| E20 | Gemeinschaft der Staaten (v4.76): Variante B, Kasse G1 mit Erweiterung zu G2, Gericht (eigenes oder Anbindung), Freizügigkeit ohne Wartezeit, Sicherheit als Angebot (`projekt/Gemeinschaft-der-Staaten-2026-11-07.md`) |
| E21 | **entschieden v4.97 (16.11.2026):** Lücke der belegten Einnahmen (B-1, E5 der Vorlage vom 15.11.2026): Satz ein Drittel, Grundbedarf im Tarif 12.072 €, Label 7/13/19/27 + Stufenwanderung, Erbschaftsfreibetrag 2 × Grundbedarf, Stundungskredit Elternhaus 1 % bis 20 Jahre; Verlustvorträge 5 Jahre, über 1 Mio. € höchstens 50 % Verrechnung; Personengesellschaften in Einkommen; Brücke 25 → 33 → 50 % |
| E22 | **entschieden v4.104 (21.11.2026):** Die Dividende ist ein Paket aus steuerfinanziertem Netz und Baranteil; Baranteil mindestens 100 € je Erwachsenem und je Kind; Kommunikation mit dem Gesamtwert, davon X für das Netz |
| E23 | **entschieden v4.105 (21.11.2026):** Fester Baranteil 30 % des Grundbedarfs in Modell E; Empfehlungen v4.104 übernommen (Modell E als Arbeitsgrundlage, Zinsregel, Obergrenze der Rücklage, Bodenabgabe durchrechnen). Offen: Spanne der Zinsregel, Obergrenze (Vorschlag 4 % / 6 % BIP), Umlageverbot, Stundung ab 65, Einführung bis 2030 mit Kassenkredit (`projekt/CO2-und-Bodenabgabe-Haushalte-2026-11-21.md`) |
| E24 | **entschieden v4.106 (21.11.2026), ersetzt den Anteil aus E23:** Baranteil ein Drittel des Grundbedarfs; Boden höchstens 2 %; Mehrbedarf und Zinsregel über eine gleichmäßige Belastung aller Einkommensarten außer Arbeit, Vermögensteuer prüfen; Übergang über den Fonds. **v5.0.0: V2 gewählt.** Vorher offen: Wahl V1/V2/V3, Spanne der Zinsregel (Vorschlag 40–44 %) (`projekt/Baranteil-ein-Drittel-2026-11-21.md`) |
| E25 | **entschieden v5.0.0 (17.12.2026):** Start mit dem, was das Grundsystem trägt (23.7 % mit V2), ein Drittel über die Fortschrittsregel. Vorlage: (a) Grundsystem ehrlich trennen: Start mit rund 30 % des Grundbedarfs, ein Drittel über die Fortschrittsregel (2045–2050); oder (b) ein Drittel sofort mit offen ausgewiesener Brücke von 0,9 bis 1,1 % BIP aus dem Altlastendienst. Dazu: Deckel ein Zehntel, Ende unter 60 % BIP, spätestens 2098; Zinsdeckel Wachstum − 1 Punkt (`projekt/Neustart-Grundsystem-und-Altlastendienst-2026-12-16.md`) |
| E26 | **entschieden v4.109 (17.12.2026): B2.** Vorlage (v4.108): Systematik Beitragsanspruch / politische Zusage; Rückgabe nach B1 (Dividende angerechnet, Dienst 2,64 % BIP) oder B2 (Dividende ersetzt die politische Zusage, Dienst 3,61 % BIP, mit Zinsregel 3,07); Anteilsrente bei bindendem Deckel; Gleichrang von Rentnern und Anleihegläubigern nach dem Zinsverzicht (`projekt/Rentner-als-Kreditgeber-2026-12-16.md`) |
| E27 | **entschieden v4.109 (17.12.2026):** Höchstens 10 % der Steuern für Altaufgaben (Fonds, Altersausgleich, Stundung, Übergang). Herleitung: gleichmäßige Verteilung über 70 Jahre (9,2–10,8 %), Stabilitätsrat 9,4 %, LIC-DSF 14 %, London 1953 (`projekt/Ein-Zehntel-fuer-das-Alte-Herleitung-2026-12-17.md`) |
| E28 | **entschieden v5.0.0 (17.12.2026):** Begriff der Altlasten: Staatsschulden, Rentenansprüche aus eingezahlten Beiträgen, Kosten des Übergangs; fällige Garantien kommen hinzu; laufender Erhalt gehört nicht dazu. Dazu: Version 5.0 mit Stand D als geltender Rechnung |

### 7.3 Offen – Prüfungen von außen, Texte, Verwaltung

| Nr. | Punkt |
|---|---|
| P1 | Rechtsprüfung: Eigentumsschutz der Anwartschaften (Art. 14 GG, Regel E), Art. 125 AEUV (Neustart), Sicherheitsunion, Europarecht der Dividende nach Preisniveau (B17), WTO (Labels); v4.49: Neutralitätsgrundsatz bei anbieterbezogenen Labelsätzen (EuGH C-515/20), Zulassung und Aufsicht der Zertifizierer, Schutz des Vorsorgekontos gegen Zugriff des Gesetzgebers |
| P2 | Webseite: Texte zur Rentnerregel – **v4.44: Satz zur Regel E im Abschnitt Altlasten in sechs Sprachen** (Fassung des Projekts, Gegenlesen durch die Initiative offen); Entwurf `seite/entwurf/rentner-e/` |
| P3 | Übersetzungen und Wortmarken muttersprachlich gegenlesen (B16, mindestens FR, PL); Konzept in weiteren Sprachen |
| P4 | Namen markenrechtlich prüfen (Goldenes Drittel, Transformationsdividende) |
| P9 | **Forschungsseite (v4.56–v4.58):** seit 01.11.2026 online (GitHub Pages, `archicrowd/goldenes-drittel`); offen: Beschreibung, Website und Topics des Repositorys, Search Console, Zenodo verbunden (v4.59, Concept-DOI 10.5281/zenodo.23855733); Nachprüfung v4.42 → v4.63 (`projekt/Pruefprogramm-Delta-v4.42-v4.63.md`); englische Fassungen der Stellungnahmen; nationale Lohnverteilungen statt Übertragung der deutschen; Working Paper veröffentlicht (v4.63); Release für das Archiv, eigener DOI optional |
| P5 | Webseitenpaket nach P2 bauen und hochladen (Initiative); **v4.55: Paket mit Texten nach Projektstand gebaut, Hochladen durch die Initiative** |
| P6 | Tags v3.47 und v4.22 ff. auf dem Server setzen (aus der Sitzung abgelehnt) |
| P7 | Prüfer: Rechenweg-Skript, Schreibrechte, Unabhängigkeit (`Buch-Rueckfragen.md`); **v4.42: Prüfmappe für Externe liegt vor** (`projekt/Pruefmappe-Extern-2026-10-24.md`), Prüfer zu benennen |
| P8 | Obergrenze des Dachs (32 %) für Stand C neu herleiten; Estland-Satz prüfen |

### 7.4 Erledigt (mit Version)

Rentnerpaket A, T1, B1, L1 (v4.11) · Rentnerausgleich, Rentner im Minus (Regel E, v4.26) · Rentenverteilung statt Beispielrenten (v4.22/v4.23,
Haushaltseinkommen statt DRV-Verteilung) · Fonds auf den Länderseiten vereinheitlichen, B11 (v4.17) · Zins des Fonds je Land (überholt durch den
gemeinsamen Fonds, v4.17/v4.20) · Zinsvorteil des gemeinsamen Fonds beziffern (v4.19) · dritte Prüfung (v4.18) · Weitergabe: Gesetz, Nachweis,
Rückfallregel, Monitoring (v4.13, v4.18) · Ausweichreaktionen und Preisniveau, statisch (v4.18) · Wertungen der Seite (v4.19) · Regel Boden und
Kinderanteil 0,8 in den Seiten (v4.8) · Entscheidung R1–R4 (v4.4/v4.5) · Kosten des Bodens (v4.6; Mikrosimulation v4.22) · Grundbedarf gegen
Armutsschwellen (v4.6) · Aussage „9 von 10“ nach Korrektur 63 (v4.8, gestützt v4.21/v4.22) · Bedarfsleistungen heute DE, FR, ES (v4.3) ·
Mikrosimulation mit Teilzeit, Minijob und Bedarfsleistungen (v4.22) · Fälle ohne Einkommen (v4.22) · Härtefall gerechnet und im Netzbudget (v4.7/v4.8) ·
Freigabe Fassung 4.0/4.8 (v4.0, v4.8; seither Fassungen 4.x) · Gesamtlast-Aussage (Korrektur 60) neu gefasst (v4.14) · Durchsetzung der
80-%-Pflicht (v4.13) · Ländervergleich Abgabenkeil (OECD Taxing Wages, v4.1) · Steuerpflicht der Dividende im Rechner (Tarif auf Lohn und Dividende, Fußnote der Seite) · B18 Gruppenschätzung
(ersetzt durch die Mikrosimulation, v4.22) · Rentner-Grundauskommen B1 (v4.11, Höhe v4.26).

### 7.5 Überholt

Entscheidungen des Weges zum Drittel-System, gefallen und umgesetzt: F1–F4 (v3.48–v3.51), E1–E6 (v3.46), D1–D5 (v3.44–v3.46), V1–V4 (Drittel
gewählt), S1–S13 (v3.42–v3.47), Beschlüsse 17.10.2026 (Stand-C-Kette statt Umstellung der Gesamtrechnung Stand B) · Verhandlung der zweiten Hälfte
der Altrenten (v3.47: keine Halbierung) · Gesamtrechnung Stand B umstellen (Stand C rechnet in eigener Kette; `gesamtrechnung.py` bleibt Vorläufer) ·
Punkte des Stands B (Quote 30,x %, Deckung auf Klubebene B12, Aufgabenliste und Ausgleichsrücklage des Dachs, Leitlinie und Mindestdividende V3a/V2,
Klubquote, Gemeindeformel je Land gegen Klub, Niederlande/Belgien/Polen-Daten, Schuldenstrategie, Spanien nach dem Standard, RTF-Einführung):
ruhen mit Stand B; einzelne Inhalte sind in R2, R4 und R10 übernommen.

### 7.6 Frühere Prüfpunkte (B1–B19) und Registerhinweise

| Punkt | Status |
|---|---|
| B1–B10, B12–B14 | geschlossen (v3.7 bis v3.12); Einzelheiten im Git-Verlauf und in Band II |
| B15: Neu abrufen | BIP 2024 neu abgerufen v4.31 (Schalter, Wirkung auf Stand C gering); Übernahme mit der nächsten Gesamtumstellung; Renditen, COFOG, Schuldenstände offen → R4 |
| B16: Seite gegenlesen | offen → P3 |
| B17: Dividende nach Preisniveau | entschieden v3.20; Europarecht offen → P1 |
| B18: 95 % für Stand B | ersetzt durch die Mikrosimulation (v4.22) |
| B19: Posten der Ebenen A und B | offen → R4 |
| Registerpflege | dauerhaft: nach jeder Version `alles.py`, `bausteine.csv`, `nahtstellen.csv`, Projektraum |
| Stand A und Stand B | ruhen; Stand C gilt |
| Rohdaten | Abrufadressen in `eingangswerte.csv`; keine Rohdaten im Repository |
| Alle offenen Punkte aus Band I und Band II | soweit nicht in 7.1–7.3 übernommen: ruhen mit Stand A/B |
