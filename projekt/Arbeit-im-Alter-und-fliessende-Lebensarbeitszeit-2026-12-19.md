# Arbeit im Alter und fließende Lebensarbeitszeit

Initiative 28:28 · Arbeitspapier zu Stand D · v5.3.0 · 19. Dezember 2026 · Prüfrechnung · Nachtrag v5.5.0: Halbanrechnung für Rentner (E32a) beschlossen und eingerechnet

Rechnung: `modell/arbeit_im_alter.py` (+ `.toml`) → `daten/aggregate/arbeit_im_alter.json`. Beträge in Kaufkraft 2026.

## 1 Frage und Ergebnis in Kürze

Welches Potenzial hat es, wenn Menschen im Rentenalter leichter ein kleines Arbeitseinkommen haben können, etwa einige Stunden leichter Arbeit je Woche? Ziel der Initiative ist ein fließenderer Wandel der Wochenarbeitszeit über das Leben und eine schwächere Trennung von „erwerbstätig“ und „nicht erwerbstätig“.

1. **Für die Staatsfinanzen ist das Potenzial klein.** Bei 8 Stunden je Woche und 15 € je Stunde:
   - zusätzliche Arbeitseinkommen von 2 bis 6 Mrd. € im Jahr (0,04 bis 0,12 % BIP);
   - als obere Schranke nach japanischem Muster 16 Mrd. € (0,33 % BIP);
   - Steuern in Stand D davon rund ein Viertel.

   Das passt zum Vorzeichenwechsel: Arbeit soll das Gemeinwesen nicht tragen müssen.
2. **Für die Menschen ist es groß.**
   - Gut 2 Stunden je Woche gleichen den mittleren Verlust der Rentner im zweiten Fünftel aus (−115 €). In der Variante „nur GRV“ (kleine Renten bestehen ganz aus gesetzlicher Rente) sind es knapp 6 Stunden (−278 €).
   - Für Arbeitskräfte: 80.000 bis 230.000 Vollzeitäquivalente. Zum Vergleich: Für die Aktivrente werden rund 33.000 geschätzt.
3. **Stand D hat eine Lücke genau dort, wo es am meisten zählt.** Für Rentner am Grundauskommen wird jedes Arbeitseinkommen **voll** angerechnet.
   - Von 440 € für 8 Stunden je Woche bleibt nichts. Heute bleiben 132 €, im Erwerbsalter in Stand D die Hälfte.
   - Die Halbanrechnung auch für Rentner kostet überschlägig 0,3 Mrd. € im Jahr.
4. **Strukturell kommt Stand D dem Ziel schon nahe:**
   - keine Sozialbeiträge, also keine Minijob- und Midijob-Schwellen;
   - Einzelbesteuerung;
   - ein Tarif für jede Arbeit in jedem Alter;
   - eine Dividende für alle, auch ohne Status „Rentner“ oder „arbeitslos“.

   Hinzu kommen müssen: Anrechnung am Boden, Arbeitsrecht, Vermittlung vor Ort und ein Konto für Lebensarbeitszeit.

## 2 Ausgangslage in Deutschland

- **Erwerbstätigenquote:** 21 % der 65- bis 69-Jährigen arbeiten (2024; 2014: 14 %).
  - 70 bis 74 Jahre: rund 10 %, abgeleitet aus 0,43 Mio. Erwerbspersonen und 4,39 Mio. Personen, an der Quelle zu prüfen.
  - Von den Rentenbeziehern zwischen 65 und 74 Jahren arbeiteten 2025 14 % (Destatis, Mikrozensus).
- **Umfang:** Erwerbstätige ab 66 arbeiten im Mittel 19 Stunden je Woche, Frauen 15.
  - Rund 500.000 sind geringfügig beschäftigt, mit knapp 9 Stunden (DIW 2025, Mikrozensus 2022).
  - Etwa die Hälfte der erwerbstätigen Rentner arbeitet weniger als 15 Stunden (Brussig 2026).
- **Gesundheit begrenzt, aber nicht allein:** Auch bei guter oder sehr guter Gesundheit arbeitet in keiner Altersgruppe über 66 mehr als jeder Vierte (DIW 2025).
- **Motive:** Überwiegend sozial und persönlich: Freude, Kontakt, Aufgabe (IAB 2018). Ein Drittel der erwerbstätigen Rentnerinnen nennt aber finanzielle Notwendigkeit (Destatis, Zusatzmodul 2023).
- **Geltende Regeln:**
  - Seit 2023 darf bei vorgezogenen Altersrenten unbegrenzt hinzuverdient werden.
  - Seit 2026 gilt die Aktivrente: bis 2.000 € im Monat steuerfrei, nur für sozialversicherungspflichtige Arbeitnehmer ab der Regelaltersgrenze; Mindereinnahmen 890 Mio. € je Jahr.
  - In der Grundsicherung im Alter bleiben 30 % des Arbeitseinkommens frei, höchstens 281,50 € (§ 82 Abs. 3 SGB XII).
- **Vergleich:**
  - Japan 2025: 54,5 % (65–69) und 36,2 % (70–74).
  - Estland 2019: 27,5 % der 65- bis 74-Jährigen.
  - Deutschland 2024: Frauen 65–69 17,5 %.

## 3 Potenzial

| Szenario (Annahme) | Quote 65–69 | Quote 70–74 | zusätzlich | Vollzeitäquivalente | Arbeitseinkommen | Steuern Stand D |
|---|---|---|---|---|---|---|
| S1 Erleichtert (+5 / +3 Punkte) | 26 % | 13 % | 0,40 Mio. | 83.000 | 2,1 Mrd. € | 0,5 Mrd. € |
| S2 Nordeuropa/Estland | 35 % | 18 % | 1,10 Mio. | 228.000 | 5,8 Mrd. € | 1,5 Mrd. € |
| S3 Japan (obere Schranke, kein Ziel) | 54,5 % | 36,2 % | 2,96 Mio. | 613.000 | 15,6 Mrd. € | 4,0 Mrd. € |

Annahmen:
- 8 Stunden je Woche, 44 Wochen, 15 € je Stunde (Mindestlohn 2026: 13,90 €).
- Vollzeitäquivalent 1.700 Stunden.
- Abgaben in Stand D: 15 % Einkommensteuer und Konsumsteuern auf das Ausgegebene, zusammen 26 %.
- S1 orientiert sich an der Befragung zur Aktivrente: Der Anteil derer, die nicht weiterarbeiten wollen, sinkt um rund fünf Punkte (Bertelsmann Stiftung 2025).

Grenzen:
- Die Szenarien sind keine Prognose.
- Verdrängung jüngerer Beschäftigter und Mitnahme durch ohnehin Arbeitende sind nicht abgezogen.
- Die geburtenstarken Jahrgänge vergrößern die Gruppe 65–74 bis in die 2030er Jahre. Das Potenzial steigt dadurch, ist aber nicht eingerechnet (R41).

## 4 Was beim Einzelnen ankommt

| | Brutto 8 h/Woche | bleibt | Belastung |
|---|---|---|---|
| Rentner über dem Boden, Stand D (Stufe 11 %) | 440 € | 392 € | 11 % |
| Rentner am Boden, heute (§ 82 SGB XII) | 440 € | 132 € | 70 % |
| Rentner am Boden, Stand D bis v5.4 (volle Anrechnung) | 440 € | 0 € | 100 % |
| **Rentner am Boden, Stand D seit v5.5 (Halbanrechnung, E32a)** | 440 € | **220 €** | **50 %** |

Grenzsatz in Stand D nach Monatseinkommen der Person:

| bis 1.035 € | bis 1.550 € | bis 2.070 € | bis 3.105 € | darüber |
|---|---|---|---|---|
| 0 % | 11 % | 19 % | 25 % | 33⅓ % |

Wer heute im zweiten Fünftel der Rentner liegt, gleicht seinen mittleren Verlust mit gut 2 Stunden je Woche aus, in der Variante „nur GRV“ mit knapp 6 Stunden. Das ist eine Möglichkeit, keine Pflicht. Der Besitzstand des Aufgabenhefts (A6) bleibt nötig für alle, die nicht arbeiten können oder wollen.

## 5 Ansätze im Vergleich

| Ansatz | Beispiel | Wirkung (Befund) | Passt zu Stand D? |
|---|---|---|---|
| Steuerprivileg nach Alter | Aktivrente DE 2026 | +10 % Arbeitsvolumen der 66–70-Jährigen erwartet (Befragung); 0,89 Mrd. € Mindereinnahmen; Selbständige, Minijobs und Beamte ausgenommen | **nein**: schafft eine neue Statusgrenze. Stand D erreicht die geringe Belastung für alle Altersgruppen über einen Tarif |
| Verdienstgrenzen abschaffen, freie Entnahme | Norwegen 2011, Deutschland 2023 | Norwegen: Ohne Verdienstgrenze ab 63 stiegen die Arbeitseinkommen sofort um rund 90.000 NOK je Jahr (Hernæs u. a. 2015); Elastizität etwa 0,25 | **ja**: Vorsorgekonto mit freier Teilentnahme, keine Hinzuverdienstgrenze |
| Anrechnung am Boden senken | § 82 SGB XII (30 % frei) | gerade für kleine Einkommen entscheidend | **Lücke**: Stand D rechnet bei Rentnern voll an → Halbanrechnung (E32) |
| Vermittlung leichter Arbeit vor Ort | Japan: Silver Human Resource Centers, rund 1.300 Zentren, etwa 700.000 Mitglieder | kurze, leichte Tätigkeiten; Studien finden gesundheitlichen Nutzen (Gebrechlichkeitsvorstufe) | **ja**: Aufgabe der Kommunen (E34) |
| Arbeitsrecht | Altersgrenzenklauseln, Vorbeschäftigungsverbot bei Befristung (§ 14 TzBfG) | Die Aktivrente begründet keinen Anspruch auf Weiterbeschäftigung; ein neuer Vertrag ist nötig | **zu regeln**: Befristung ohne Sachgrund nach der Regelaltersgrenze erleichtern, Teilzeitrecht ab 60 |
| Gesundheit und Weiterbildung | Empfehlung DIW 2025 | Gesundheit und Bildung sind die stärksten Merkmale der Erwerbsbeteiligung im Alter | **ja**, über Gesundheit und Bildung im Netz |
| Konten für Lebensarbeitszeit | Wertguthaben (§ 7b SGB IV), Optionszeiten-Modelle, belgischer Zeitkredit | erlauben weniger Stunden in Phasen mit Kindern, Pflege oder Weiterbildung und mehr später | **zu prüfen** (E35) |

## 6 Fließende Lebensarbeitszeit: Wie Stand D die Trennung auflöst

1. **Ein Tarif für jede Arbeit.** Ob Student, Rentnerin, Selbständiger oder Angestellte: Jeder Euro aus Arbeit folgt demselben Tarif. Es gibt keine Minijob-, Midijob- oder Aktivrenten-Sonderwege.
2. **Die Dividende als Sockel in jedem Alter.** Sie macht weniger Stunden in der Mitte des Lebens tragbar und mehr Stunden im Alter freiwillig.
3. **„Rentner“ wird langfristig kein Rechtsstatus mehr.**
   - Im neuen System gibt es Dividende, Grundauskommen und eine eigene Vorsorge mit freier Teilentnahme.
   - Die alte Rente nach B2 läuft aus.
   - Ein Renteneintritt als Schalter entfällt; es bleibt eine Kurve der Stunden.
4. **Ein Konto für Lebensarbeitszeit.** Wer zwischen 30 und 45 fünfzehn Jahre lang 4 Stunden weniger arbeitet, für Kinder, Pflege oder Weiterbildung, kann das zwischen 65 und 75 mit 6 Stunden je Woche ausgleichen; die Lebensarbeitszeit bleibt gleich.
   - Das Konto wäre persönlich, vom Arbeitgeber unabhängig und steuerlich neutral.
   - Offen ist, ob Pflege und Ehrenamt dem Konto gutgeschrieben werden (R42).
5. **Freiwilligkeit als Bedingung.** Arbeit im Alter darf nicht zur stillen Voraussetzung werden, um über den Grundbedarf zu kommen. Grundauskommen und Besitzstand bleiben unabhängig von Arbeit.

## 7 Zur Entscheidung und offen

- **E32 (Vorschlag):** Halbanrechnung von Arbeitseinkommen auch für Rentner am Grundauskommen, wie im Erwerbsalter; rund 0,3 Mrd. € je Jahr. Neu gefasst in v5.4.0 (E32a Grundsystem, E32b/c national).
- **E33 (Vorschlag):** Grundsatz „Eine Arbeit, ein Tarif“: keine Steuerregeln nach Alter oder Status.
- **E34 (Vorschlag):** Kommunale Tätigkeitsbörse für kurze, leichte Arbeit nach dem Vorbild der japanischen Zentren, aus dem kommunalen Betrag je Einwohner.
- **E35 (zu prüfen):** Persönliches Konto für Lebensarbeitszeit. Neu gefasst in v5.4.0: kein staatliches Zeitkonto, Pflichtvorsorge mit Pause und Nachholung.
- **R41:**
  - Potenzial mit den Jahrgängen am Start 2035 rechnen (Zeitplan E36);
  - Verdrängung und Mitnahme schätzen;
  - Quote 70–74 und Bevölkerung an der Quelle prüfen (Destatis 12411, Mikrozensus).
- **R42:**
  - Arbeitsrecht: Befristung nach der Regelaltersgrenze, Altersgrenzenklauseln, Teilzeitanspruch;
  - Anrechnung von Pflege und Ehrenamt;
  - Mikrosimulation: Rentner mit Arbeitseinkommen nach Einkommenshöhe statt pauschal 13 %.

## Quellen

- Statistisches Bundesamt: Pressemitteilung N053 vom 5. August 2026 (14 % der Rentner 65–74 erwerbstätig); Zusatzmodul der Arbeitskräfteerhebung 2023, Tabellen 1, 2, 4, 6.
- Brussig, M. (2026): Erwerbstätigkeit im Rentenbezug, Altersübergangs-Report 2026-01, Universität Duisburg-Essen.
- Bindler, A. u. a. (2025): Erwerbstätigkeit im Rentenalter, DIW Wochenbericht 48/2025.
- Bertelsmann Stiftung (2025): Mit der Aktivrente gegen den Fachkräftemangel.
- Bundesregierung: Aktivrente (in Kraft seit 1. Januar 2026); BT-Drs. 21/2673 (Mindereinnahmen); Fünfte Mindestlohnanpassungsverordnung.
- § 82 Abs. 3 SGB XII.
- Hernæs, E., Markussen, S., Piggott, J., Røed, K. (2015): Pension Reform and Labor Supply, IZA DP 8812.
- Statistics Bureau of Japan, Labour Force Survey 2025; JILPT Databook of International Labour Statistics 2026, Tab. 2-10-2, 2-13-2.
- Eurostat, Ageing Europe (Erwerbstätigenquote 65–74, Estland 2019).
- Silver Human Resource Centers: Mitgliederzahl rund 698.000 (2021, BMC Geriatrics 2023, Sekundärquelle).
- Anger, S., Trahms, A., Westermeier, C. (2018): IAB-Kurzbericht 24/2018.
- Projektrechnungen: `arbeit_im_alter.json`, `treffgenauigkeit.json`.
