# Aufgabenheft der Umstellung: Altvermögen und Altlasten als Paar

Initiative 28:28 · Arbeitspapier zu Stand D · v5.2.0 · 18. Dezember 2026 · Prüfrechnung, nicht beschlossen · Zeitplan nachgeführt in v5.4.0 · Zahlen nachgeführt in v5.5.0 (Regeln E31/E32a)

Rechnungen: `modell/treffgenauigkeit.py` → `daten/aggregate/treffgenauigkeit.json`; `modell/altvermoegen.py` → `daten/aggregate/altvermoegen.json`.
Beträge in Mrd. € (Bestände nominal Ende 2025, Bedarf in Kaufkraft 2026), Haushaltswerte in € je Monat (2028, Kaufkraft 2026).

## 1 Anlass und Ergebnis in Kürze

Die Initiative fragt, warum das unterste Einkommenszehntel im Mittel nur rund 1 € gewinnt und warum die meisten Rentner verlieren. Sie fragt außerdem, ob die Haushaltsrechnung diese Gruppen treffgenau genug abbildet. Vorgabe: Der Start liegt nicht innerhalb der nächsten fünf Jahre. Seit v5.4.0 gilt der Zeitplan der Initiative: Diskussion bis 2032, Vorbereitung bis 2035, Start 2035 (E36). Gesucht ist ein Werkzeug, mit dem altes Staatsvermögen befristete Übergänge bezahlt.

Ergebnis:
1. **Unterstes Zehntel:** Drei Viertel dieser Haushalte erhalten heute und neu eine Aufstockung. Dass sie im Mittel gleich viel haben, ist also angelegt.
   - Verluste entstehen an zwei Stellen. Erstens liegt das Grundauskommen für Kinderlose unter dem heutigen Bürgergeld: alleinstehend 1.024 € statt 1.083 €, Paar 1.530 € statt 1.632 €. Zweitens ersetzt der Grundbedarf die CO₂-Mehrkosten nicht (im Mittel 32 €).
   - Zwei dauerhafte Regeln beheben das für zusammen 4,0 Mrd. € im Jahr: H0 setzt das Grundauskommen mindestens auf heutiges Niveau, H1 nimmt die CO₂-Mehrkosten in den Grundbedarf auf.
2. **Rentner:** Die Verluste liegen vor allem in der oberen Hälfte. Dort wirkt die Rückgabe nach B2, und das ist gewollt.
   - Das Problem der armen Rentner sitzt **knapp über dem Grundauskommen**, im zweiten Fünftel (Haushaltsnetto heute rund 1.940 €). Dort verlieren 73 % der Haushalte, im Mittel 115 €.
   - Rechnet man kleine Renten realistischer als reine Rente der gesetzlichen Rentenversicherung (GRV), verlieren dort 96 %, im Mittel 278 €.
3. **Treffgenauigkeit:** Für diese Gruppen reicht sie noch nicht (Abschnitt 2). Die größte Lücke: Alle Rentner haben dieselbe Zusammensetzung ihrer Alterseinkommen, und der politische Anteil von 31 % gilt pauschal.
4. **Altvermögen:** Der Öffentliche Gesamthaushalt hat 1.199 Mrd. € Finanzvermögen (Destatis, Ende 2025).
   - Mit vorsichtigen Annahmen lassen sich rund 320 Mrd. € (6,8 % BIP) für die Umstellung freimachen, Spanne 150 bis 460 Mrd. €. Der größte Posten sind die Rücklagen der Sozialversicherung, die mit dem Wegfall der Beiträge frei werden.
5. **Zielbudget: 150 Mrd. € (3,2 % BIP)** für eine „sanfte Landung“ der Bestandsrentner. Der Besitzstand gilt bis zum Median voll und läuft bis zum dritten Quartil aus; er ist nominal eingefroren, sodass die Lücken innerhalb weniger Jahre verschwinden.
   - Ausbaustufe mit lebenslangem, realem Besitzstand: 410 Mrd. €.
   - Ein Einmalbetrag in den Altlastendienst wirkt dagegen schwach: Je 1 % BIP steigt die Anteilsrente nur um 0,33 Punkte. Anteilsrente 100 % würde 21 % BIP kosten.

## 2 Befund: Wie treffgenau ist die Haushaltsrechnung?

**Unterstes Zehntel (5,25 Mio. Haushalte).**

| Gruppe | Anteil | Mittel € | mit mehr |
|---|---|---|---|
| ohne Erwerb (Bürgergeld) | 44,6 % | −63 | 10,6 % |
| Rentner | 37,9 % | +44 | 72,9 % |
| Minijob | 10,4 % | −31 | 15,2 % |
| Teilzeit | 4,5 % | +189 | 90,5 % |
| übrige | 2,5 % | | |

- Aufstockung heute 77 %, neu 77 %.
- Das Grundauskommen der Erwerbshaushalte folgt dem Grundbedarf mal Bedarfsskala. Für Rentner gilt dagegen seit v4.26 die heutige Grundsicherung.
  - Für Familien liegt das neue Grundauskommen gleich hoch oder höher als heute.
  - Für Kinderlose liegt es darunter, weil das heutige Bürgergeld die tatsächlichen Wohnkosten enthält.
  - Der Wohnkosten-Härtefall H1 der Kommunen ist im Konzept vorgesehen, in der Mikrosimulation aber nicht abgebildet. Wie viel davon nur eine Lücke der Abbildung ist, ist offen (R38).

**Rentner (12,15 Mio. Haushalte).** Im Mittel −395 €, 15 % mit mehr.

| Fünftel nach Netto heute | Netto heute | Mittel (ASID-Mischung) | mit mehr | Mittel (nur GRV) | mit mehr |
|---|---|---|---|---|---|
| 1 | 1.316 € | −16 € | 44 % | −89 € | 37 % |
| 2 | 1.943 € | −115 € | 27 % | −278 € | 4 % |
| 3 | 2.725 € | −259 € | 4 % | −491 € | 0 % |
| 4 | 3.710 € | −457 € | 0 % | −751 € | 0 % |
| 5 | 6.482 € | −1.127 € | 0 % | −1.648 € | 0 % |

- Das unterste Fünftel ist durch das Grundauskommen geschützt. Das zweite ist die verwundbare Gruppe.
- „Nur GRV“ ist die obere Schranke des Verlusts. Kleine Renten bestehen in Wirklichkeit fast ganz aus GRV; die Wahrheit liegt für die unteren Fünftel näher an dieser Spalte (Annahme, R38).

**Grenzen der Abbildung (zu beheben vor Veröffentlichung von Gewinneraussagen):**
1. Gleiche Zusammensetzung der Alterseinkommen für alle Rentner: GRV 53 %, andere Systeme 17 %, Betriebsrente 7 %, privat 9 %, Erwerb 13 % (Alterssicherungsbericht 2024, Sekundärquelle).
2. Politischer Anteil pauschal 31 %. Nicht beitragsgedeckte Teile (Hinterbliebenenrente, Kindererziehungszeiten, Grundrente, Zurechnungszeiten) liegen vor allem bei Frauen und kleinen Renten.
3. Verdeckte Armut im Alter fehlt; heute ist volle Inanspruchnahme der Grundsicherung angenommen.
4. Der Wohnkosten-Härtefall (H1 der Kommunen) fehlt in der Mikrosimulation.
5. Momentaufnahme 2028 ohne Kohorten und ohne Start 2032.
6. Einkommenszehntel nach dem Äquivalenzeinkommen heute. Vermögen ist nur über eine Eigentümerquote erfasst.

## 3 Zeit: Start 2035 (seit v5.4.0; vorher frühestens 2032)

Fünf Jahre Vorlauf sind ein Vorteil:
- Regeln, Register und Rentenkonten lassen sich aufbauen.
- Vermögen lässt sich geordnet statt unter Zeitdruck auflösen.
- Bestandsrentner, rentennahe Jahrgänge und Berufseinsteiger können sich auf feste Regeln einstellen.

Mit dem Start 2032 ändert sich auch die Ausgangslage: Schuldenstand, Rentenbestand, Rücklagen. Die Rechnung von Stand D (Basisjahr 2028) ist dafür noch nicht umgestellt (R39).

Der Rentnerbestand schrumpft (Sterbetafel, e65 = 19,6 Jahre, Annahme): Nach 10 Jahren leben rund 54 %, nach 20 Jahren 19 % des Bestands am Start. Ein Besitzstand für Bestandsrentner ist deshalb **befristet von selbst**.

| Besitzstand (Barwert ab Start, 2,45 %) | nominal eingefroren | real, lebenslang |
|---|---|---|
| untere Hälfte, Kante am Median | 32 (90) | 107 (221) |
| **Einschleifzone: voll bis Median, abnehmend bis 3. Quartil (4.015 €)** | **52 (139)** | **190 (369)** |
| alle Rentner | 279 (583) | 741 (1.200) |

- Die Werte enthalten die rentennahen Jahrgänge (Zugang 5 % des Bestands je Jahr, Schutz läuft über zehn Jahre aus, Annahme). In Klammern steht die obere Spanne „nur GRV“.
- Nominal eingefroren heißt: Der Betrag am Start bleibt in Euro gleich und schmilzt bei 2 % Inflation. Die Einschleifzone kostet im ersten Jahr 15,5 Mrd. €; nach zwei Jahren ist es die Hälfte, nach sechs Jahren weniger als ein Zehntel.
- Die steigende Dividende (Fortschrittsregel) verkürzt beide Pfade.

## 4 Das Paar: Grundsätze

1. **Altvermögen und Altlasten gehören zusammen.** Was vor dem Neustart angespart wurde, dient zuerst den Pflichten aus der Zeit vor dem Neustart.
2. **Einmalvermögen nur für Einmalaufgaben.** Dauerhafte Regeln wie H0 und H1 trägt das Grundsystem, nicht der Verkauf von Vermögen. Sonst fehlt das Geld, wenn das Vermögen verbraucht ist.
3. **Rücklagen der Beitragssysteme folgen den Beitragszahlern.** Fallen die Beiträge weg, werden die Rücklagen von Renten-, Kranken-, Pflege- und Arbeitslosenversicherung frei. Sie fließen in den Übergang derer, die eingezahlt haben.
4. **Öffentliche Aufgabe vor Erlös.** Netze, Wasser, Stadtwerke, Förderbanken und Schienen bleiben öffentlich, solange sie eine Aufgabe erfüllen. Aufgelöst wird, was keiner Aufgabe dient.
5. **Kein Verkauf unter Zeitdruck.** Die Vermögen werden in der Vorbereitung 2032 bis 2035 in einen Übergangsfonds überführt und erst nach Bedarf verwertet.
6. **Zweckbindung bleibt.** Fonds mit fester Verpflichtung bleiben unangetastet, zum Beispiel der KENFO für die kerntechnische Entsorgung.
7. **Gold der Bundesbank nur als Merkposten.** Es gehört der Bundesbank (395 Mrd. €, Bilanzwert Ende 2025). Ein Zugriff verstieße gegen die Unabhängigkeit der Notenbank und das Verbot der Staatsfinanzierung (Art. 123 und 130 AEUV, Einschätzung, juristisch zu prüfen).

## 5 Potenzial

| Korb | Bestand | Quote (Annahme) | Mrd. € |
|---|---|---|---|
| Einlagen | 17,7 % des Vermögens ohne Sozialversicherung | 25 % | 45 |
| Wertpapiere, börsennotierte Aktien, Fonds | 20,0 % | 50 % | 102 |
| Kredite | 17,2 % | 10 % | 18 |
| Unternehmensbeteiligungen (nicht börsennotiert, sonstige) | 36,8 % | 10 % | 37 |
| Sonstige Forderungen | 8,4 % | 0 % | 0 |
| Rücklagen der Sozialversicherung | 181,6 | 80 % | 145 |
| ab zweckgebunden (KENFO) | | | −26 |
| **Summe** | **1.199,1** | | **≈ 320 (Spanne 150–460)** |

- Bestand: Destatis, Pressemitteilung Nr. 335 vom 22.09.2026, Finanzvermögen des Öffentlichen Gesamthaushalts beim nicht-öffentlichen Bereich. Bund 457,2, Länder 307,5, Gemeinden 252,8, Sozialversicherung 181,6 Mrd. €.
- Struktur der Instrumente: Bundesbank, Finanzierungsrechnung, Sektor Staat unkonsolidiert, Ende 2025. Maschinell aus dem PDF gelesen, an der Quelle zu prüfen; die gelesenen Positionen ergeben 1,2 % mehr als die gelesene Summe.
- Die Quoten sind Annahmen zur Größenordnung, keine Verkaufsliste.
- Nicht enthalten:
  - Sachvermögen (Grundstücke, Gebäude ohne Aufgabe); amtlich nicht aufgegliedert, nur als Aufgabe A5;
  - Versorgungsrücklagen der Beamten, soweit nicht im Finanzvermögen erfasst;
  - das Gold der Bundesbank.

## 6 Aufgabenheft

| Nr. | Aufgabe | Ziel | Ebene | Zeit | Budget |
|---|---|---|---|---|---|
| A1 | Vermögensregister | alle Vermögen der Staatsebenen und Sozialversicherungen mit Zweck, Wert und Bindung offenlegen | alle | 2032–2033 | Verwaltung |
| A2 | Übergangsfonds gründen | Rücklagen und freie Finanzanlagen bündeln, getrennt vom Haushalt, mit Anlageregeln wie der KENFO; freie Einlagen und auslaufende Kredite einbringen | Gemeinschaft / Staat | ab 2033 | ≈ 60 |
| A3 | Rücklagen der Beitragssysteme überführen | zum Start in den Übergangsfonds; 20 % Liquidität bleiben für das erste Jahr | Sozialversicherung | 2034–2035 | ≈ 145 |
| A4 | Finanzanlagen und Beteiligungen prüfen | Wertpapiere und Fonds zur Hälfte; Beteiligungen: Aufgabe ja, bleibt öffentlich; Aufgabe nein, Verkauf über mehrere Jahre | Bund, Länder, Gemeinden | 2032–2040 | ≈ 140 |
| A5 | Liegenschaften prüfen | ungenutzte Grundstücke und Gebäude verwerten, bevorzugt für Wohnen, Erbbaurecht statt Verkauf | alle | 2032–2045 | offen |
| A6 | Sanfte Landung der Bestandsrentner | Besitzstand voll bis zum Median, abnehmend bis zum 3. Quartil, nominal eingefroren | Staat | ab Start | **≈ 139 mit A7** |
| A7 | Rentennahe Jahrgänge | Besitzstand auf bis zum Start erworbene Ansprüche, über zehn Jahre auslaufend | Staat | Start bis +10 Jahre | in A6 |
| A8 | Grundauskommen am Boden | H0: nicht unter dem heutigen Niveau; H1: CO₂-Mehrkosten im Grundbedarf | Grundsystem (dauerhaft) | ab Start | 4,0 je Jahr, nicht aus Altvermögen |
| A9 | Rest an den Altlastendienst | was nach A6/A7 bleibt, senkt die Altschuld | Altlastendienst | nach Verwertung | ≈ 170 (Anteilsrente +1,2 Punkte) |

## 7 Zielbudget

- **Zielbudget 150 Mrd. € (3,2 % BIP 2028).** Das ist die sanfte Landung (A6, A7) in der oberen Spanne, dazu 10 % Reserve. Das Potenzial deckt es etwa doppelt.
- **Ausbaustufe 410 Mrd. € (8,7 % BIP)** für einen realen, lebenslangen Besitzstand der Einschleifzone. Das liegt über dem mittleren Potenzial und nur in der oberen Spanne darin.
- Dauerhafte Regeln (A8) kosten 0,085 % BIP im Jahr. Das sind überschlägig 0,4 Punkte am festen Anteil der Dividende (23,7 → 23,3 %), es sei denn, der Rest im deutschen Haushalt (R36) trägt sie.

**Wirkung von A8 mit Besitzstand der unteren Hälfte (Prüfrechnung 2028, gerechnet mit der Kante am Median; die Einschleifzone A6 schützt zusätzlich bis zum 3. Quartil):**
- Unterstes Zehntel: 80 % mit mehr, Mittel +52 € (vorher 40 % / +0 €).
- Alle Haushalte: 65 % mit mehr.
- Rentner mit Einschleifzone A6: erstes Fünftel im Mittel +20 €, zweites +30 €, drittes −25 € (vorher −16 / −115 / −259 €).
- Die obere Hälfte der Rentner trägt weiter mit, wie es die Regel B2 vorsieht.

## 8 Zur Entscheidung und offen

- **E29 (Vorschlag):** Grundsatz „Altvermögen und Altlasten als Paar“ und „Einmalvermögen nur für Einmalaufgaben“.
- **E30 (Vorschlag):** Sanfte Landung der Bestandsrentner nach A6/A7 mit Zielbudget 150 Mrd. €. Alternative: Ausbaustufe 400 Mrd. €.
- **E31 (Vorschlag):** Grundauskommen mindestens auf heutigem Niveau, CO₂-Mehrkosten im Grundbedarf (A8).
- **R38:** Treffgenauigkeit:
  - Zusammensetzung der Alterseinkommen nach Einkommenshöhe;
  - politischer Anteil je Person aus der Art der Entgeltpunkte (mit R35);
  - Wohnkosten-Härtefall H1 in der Mikrosimulation;
  - verdeckte Armut im Alter.
- **R39:** Stand D auf Startjahr 2035 umstellen (vorher 2032) (Ausgangsschuld, Rentenbestand, Rücklagen, Dividende); Kohorten statt Momentaufnahme.
- **R40:** Potenzial belegen:
  - Gliederung des Finanzvermögens nach Instrument und Ebene aus dem Statistischen Bericht (Destatis 71411);
  - Sachvermögen;
  - Versorgungsrücklagen;
  - rechtliche Prüfung des Zugriffs auf Rücklagen der Sozialversicherung (Eigentumsschutz, Art. 14 GG).

## Quellen

- Statistisches Bundesamt: Pressemitteilung Nr. 335 vom 22. September 2026, Öffentliches Finanzvermögen steigt im Jahr 2025 um 5,9 %.
- Deutsche Bundesbank: Finanzierungsrechnung, Tabelle VIII.2 Staat, Stand 01.06.2026 (maschinell gelesen, an der Quelle zu prüfen).
- Deutsche Bundesbank: Geschäftsbericht 2025, Goldbestand 395 Mrd. € (Pressemitteilung zum Jahresabschluss).
- Deutsche Rentenversicherung: Kennzahlen der Finanzentwicklung, Nachhaltigkeitsrücklage Ende 2025 41,3 Mrd. € (41.302,9 Mio. €).
- KENFO: Vermögen Ende 2025 25,6 Mrd. € (Fachpresse zum Geschäftsbericht, Sekundärquelle).
- Projektrechnungen: `stand_d.json`, `haushaltsplan_d.json`, `treffgenauigkeit.json`, `altvermoegen.json`.


**Nachtrag v5.5.0:** Grundauskommen mindestens auf heutigem Niveau (A8, H0) ist seit E31 neu eine nationale Option; die CO₂-Mehrkosten im Grundbedarf (H1) und die Halbanrechnung für Rentner (E32a) gehören seit v5.5 zum Grundsystem. Unterstes Zehntel in Stand D jetzt im Mittel +39 € (48 % mit mehr), mit H0 als nationaler Option +63 € (81 %).
