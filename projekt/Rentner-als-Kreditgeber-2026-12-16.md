# Rentner als Kreditgeber: Beitragsanspruch und politische Zusage trennen

Initiative 28:28 · 16. Dezember 2026 · Überarbeitungsvorschlag, Modellstand v4.108 (Prüfrechnung; geltende Zahlen unverändert)
Rechnung: `modell/rentenanspruch_neustart.py` → `daten/aggregate/rentenanspruch_neustart.json`. Grundlage: Modell E, ein Drittel, V2, Altlastendienst wie v4.107. % BIP, Durchschnitt der zehn Staaten (Mischland).

**Auftrag der Initiative (16.12.2026):**
- Rentner sind gedanklich auch Kreditgeber.
- Ihr Anspruch aus eingezahlter oder eingebrachter Leistung wird sauber von politischen Zuwendungsversprechen getrennt.
- Politische Versprechen müssen beim Neustart nicht übernommen werden.
- Eingebrachte Leistung wird konkret erfasst und als zumutbarer Anteil am BIP zurückgegeben, zumutbar für die kommenden Generationen.

## 1 Die Systematik: zwei Arten von Ansprüchen

| | **Beitragsanspruch** (eingebrachte Leistung) | **Politische Zusage** |
|---|---|---|
| **Was** | Entgeltpunkte aus gezahlten Beiträgen: eigene, des Arbeitgebers und Beiträge, die Dritte für die Person tatsächlich gezahlt haben (Arbeitsagentur, Bund für Kindererziehung) | Leistung ohne Beitrag: beitragsfreie Zeiten (Anrechnungs-, Ersatz-, Zurechnungszeiten), Höherwertungen, Zuschläge ohne Beitrag, Hinterbliebenenleistung über dem Splitting |
| **Erfasst** | im Versicherungskonto je Person, Zeit für Zeit getrennt nach Art der Entgeltpunkte | ebenda, als beitragsfreie Entgeltpunkte |
| **Beamte** | Maßstab Nachversicherung: Beiträge, die für die Dienstzeit zu zahlen wären, wenn der Beamte ausscheidet (§ 8 SGB VI) | Versorgung über diesem Wert |
| **Beim Neustart** | ein Recht wie ein Kredit, wird zurückgegeben | wird nicht übernommen; ihren Zweck erfüllen Dividende und Netz (Mindestrente bis zum Grundbedarf) |
| **Rechtlich** | Eigentumsschutz der Anwartschaften, soweit sie auf eigener Leistung beruhen (BVerfGE 53, 257, 1980) | Gestaltungsspielraum des Gesetzgebers, mit Vertrauensschutz |

- **Betriebs- und Privatrenten sowie Versorgungswerke** sind angespart. Sie sind Eigentum und gehören nicht zur Altlast.
- **Größenordnung:** Die nicht beitragsgedeckten Leistungen der Rentenversicherung betrugen 2023 nach der erweiterten Abgrenzung 124,1 Mrd. €. Die Ausgaben lagen 2024 bei 397,4 Mrd. €, davon 305,3 Mrd. € (77 %) aus Beiträgen.
  - Der politische Anteil beträgt damit rund 31 % der Rentenausgaben, mit einer Spanne von 25 bis 35 %.
  - Die Abgrenzung hängt nach der Rentenversicherung selbst von politischen Werturteilen ab. Die Jahre sind gemischt.
  - Der Anteil ist für alle zehn Staaten und für die Beamtenversorgung übernommen. Das ist eine Annahme.

## 2 Zwei Regeln zur Rückgabe

- **B1, Dividende wird angerechnet:** Zurückgegeben wird der Beitragsanspruch, soweit er über der Dividende liegt. Jeder Rentner erhält die Dividende und dazu den Rest seines Beitragsanspruchs.
- **B2, Dividende statt politischer Zusage:** Die Dividende ersetzt die politische Zusage. Der Beitragsanspruch kommt voll obendrauf, denn die Dividende steht jedem Bürger zu und ist keine Rente.

| % BIP | geltend (Kürzung 6,95 %) | **B1** | **B2** |
|---|---|---|---|
| Altrenten aus dem Fonds 2028 / 2040 / 2060 | 8,4 / 7,6 / 4,2 | 5,8 / 5,2 / 2,9 | 8,0 / 7,3 / 4,0 |
| nötiger Altlastendienst für 60 % bis 2098, Fondszins 2,45 % | 3,77 (11,3 % der Steuern) | **2,64 (7,9 %)** | 3,61 (10,8 %) |
| dito, Fondszins 2,0 % (Zinsregel) | 3,22 (9,6 %) | **2,17 (6,5 %)** | 3,07 (9,2 %) |
| mit Deckel ein Zehntel: Fonds unter 60 % BIP (2,45 / 2,0 %) | 2106 / 2097 | 2086 / 2079 | 2103 / 2095 |
| Spitze der Fondsschuld (2,45 %) | 172 % | 115 % | 164 % |
| zumutbare Rückgabequote des Beitragsanspruchs (2,45 / 2,0 %) | – | 100 % / 100 % | 92 % / 100 % |

Der Altlastendienst umfasst hier wie in v4.107 auch Altersausgleich, Stundung und den Übergangskredit.

**Spanne des politischen Anteils (25 bis 35 %):**
- B1 braucht 2,45 bis 2,93 % BIP;
- B2 braucht 3,42 bis 3,90 % BIP;
- jeweils bei 2,45 % Fondszins.

## 3 Lesart

1. **Die Trennung macht die Altlast kleiner und gerechter begründet.**
   - Nach B1 sinkt der nötige Altlastendienst um 1,1 % BIP auf 7,9 % der Steuern.
   - Die Fondsschuld erreicht höchstens 115 statt 172 % BIP und liegt schon 2086 unter 60 %.
   - Das frei werdende 1,1 % BIP entspricht der Lücke, die das Grundsystem für ein Drittel ab dem Start hat (v4.107). Damit wäre E25 (b) ohne Brücke möglich.
2. **B2 behandelt Beitragszahler als volle Kreditgeber.**
   - Es kostet ungefähr so viel wie die geltende Regel.
   - Es passt mit der Zinsregel (2,0 %) ins Zehntel. Ohne sie werden 92 % des Beitragsanspruchs zurückgegeben.
3. **Zumutbare Rückgabe als Anteil am BIP:**
   - Reicht der Deckel nicht, erhält jeder Beitragspunkt denselben Anteil am Altlastentopf (Anteilsrente). Der Anteil steigt wieder, sobald es die Fondsschuld erlaubt.
   - So trägt jede Generation höchstens ein Zehntel, und kein Beitragszahler wird schlechter gestellt als ein anderer.
4. **Reihenfolge der Kreditgeber**, wenn der Deckel nicht reicht:
   1. Finanzgläubiger verzichten auf Gewinne (Zins höchstens Wachstum − 1 Punkt).
   2. Danach tragen Rentner und Anleihegläubiger im Gleichrang: Rückgabequote der Beitragsansprüche und Schnitt der Staatsschuld im gleichen Verhältnis. Beide sind Kreditgeber.
   - Geschützt bleiben in jedem Fall Grundbedarf, Netz und die angesparte Vorsorge.

## 4 Empfehlung

1. **Systematik beschließen:** Beitragsanspruch und politische Zusage, Punkt für Punkt aus dem Versicherungskonto. Für Beamte gilt der Maßstab der Nachversicherung.
2. **Politische Zusagen beim Neustart nicht übernehmen.** Ihren Zweck übernehmen Dividende und Netz.
   - Härten fängt die Mindestrente bis zum Grundbedarf auf.
   - Für Hinterbliebene, Erwerbsgeminderte und Menschen über 80 gibt es eine Übergangsregel.
3. **Zwischen B1 und B2 entscheiden (E26):**
   - **B1** ist günstiger für die kommenden Generationen und schließt die Lücke des Grundsystems.
   - **B2** ist großzügiger gegenüber Beitragszahlern und braucht die Zinsregel.
   - Mein Vorschlag ist B2 mit Anteilsrente, denn er trennt am klarsten: Die Dividende gehört allen, der Beitrag gehört dem, der ihn gezahlt hat. B1 wäre die Rückfallstufe, wenn die Zinsregel nicht durchsetzbar ist.
4. **Kommunikation:** „Was Sie eingezahlt haben, bekommen Sie zurück. Was die Politik zusätzlich versprochen hat, ersetzt die Dividende, die jeder erhält. Für das Alte zahlt jede Generation höchstens ein Zehntel.“

## 5 Grenzen

- **Politischer Anteil:**
  - Nur für die deutsche gesetzliche Rente belegt und nach DRV abgrenzungsabhängig.
  - Für alle Staaten, für Beamte und gleichmäßig über alle Rentner angesetzt; tatsächlich ist er bei Frauen, in Ostdeutschland und bei kleinen Renten höher.
- **Nicht gerechnet:** Mehrkosten der Mindestrente im Netz für Rentner, die mit dem Beitragsanspruch und der Dividende unter den Grundbedarf fallen. Diese mindern die Ersparnis von B1 (R32); die Verteilung nach Haushalten steht aus.
- **Recht:**
  - Die Beamtenversorgung ist verfassungsrechtlich besonders geschützt (Art. 33 Abs. 5 GG).
  - Die Trennung nach Eigenleistung entspricht der Linie des Bundesverfassungsgerichts zum Eigentumsschutz; im Einzelnen ist sie juristisch zu prüfen.

## Quellen

- Deutsche Rentenversicherung Bund: Nicht beitragsgedeckte Leistungen und Bundeszuschüsse 2023 (Presseseminar Mai 2025), nach Ihre-Vorsorge (DRV) und Berliner Zeitung (Sekundärquellen). Ausgaben und Beiträge 2024 nach Ihre-Vorsorge (DRV).
- Deutscher Bundestag, Drucksache 20/14454 (nicht beitragsgedeckte Leistungen 2020: 112 Mrd. €).
- SGB VI § 8 (Nachversicherung); BVerfGE 53, 257 (1980, Eigentumsschutz von Rentenanwartschaften); Art. 33 Abs. 5 GG. Nicht erneut an der Quelle geprüft.
- Projektrechnungen: `rentenanspruch_neustart.json`, `neustart_altlastendienst.json`, `sozialschutz` (Altrenten Z, T1), `altlasten.toml` (Kürzung BS35).
