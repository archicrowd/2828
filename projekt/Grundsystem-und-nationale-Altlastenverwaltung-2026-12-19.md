# Einheitliches Grundsystem, nationale Altlastenverwaltung: E32, E34 und E35 neu betrachtet

Initiative 28:28 · Arbeitspapier zu Stand D · v5.4.0 · 19. Dezember 2026 · Prüfrechnung

Rechnung: `modell/grundsystem_regeln.py` (+ `.toml`) → `daten/aggregate/grundsystem_regeln.json`. Beträge in Kaufkraft 2026, Deutschland.

## 1 Zeitplan (Beschluss der Initiative, E36)

| Phase | Zeitraum |
|---|---|
| Diskussion des Konzepts | bis 2032 |
| Vorbereitende Maßnahmen (Register, Konten, Übergangsfonds, Gesetzgebung) | 2032 bis 2035 |
| Start des Grundsystems | 2035 (Lesart; zu bestätigen, ob 1. Januar 2035 oder nach Abschluss der Vorbereitung 2036) |

- Der Zeitplan ist die kommunikative Basis aller Rechnungen. Die Prüfrechnungen zu Treffgenauigkeit und Altvermögen sind auf Start 2035 umgestellt.
- Die Zahlen bleiben dabei gleich, weil sie relativ zum Start gerechnet sind. Inhaltlich umgestellt ist Stand D noch nicht (Basisjahr 2028, R39).
- Bis 2035 wächst die Zahl der Menschen ab 67 auf rund ein Viertel der Bevölkerung (Destatis, 16. koordinierte Bevölkerungsvorausberechnung). Der Rentnerbestand am Start ist damit größer als in der Momentaufnahme 2028.

## 2 Grundsatz: zwei Ebenen (E37)

**Grundsystem, einheitlich in allen Teilnehmerstaaten:**
- ein Tarif;
- eine Dividende;
- ein Grundauskommen (Grundbedarf × Bedarfsskala, am Wohnort mit dem Preisniveau übertragen);
- eine Anrechnungsregel: eigenes Arbeitseinkommen zur Hälfte, alle anderen Einkommen voll;
- der Wohnkosten-Härtefall der Kommunen.

Keine Regeln nach Alter, Status oder Herkunft des Anspruchs.

**Nationale Altlastenverwaltung:**
- alles, was aus der Zeit vor dem Neustart stammt: Staatsschulden, Rentenansprüche nach B2, Besitzstände, Übergänge;
- ihr Budget ist durch die Regel „höchstens ein Zehntel der Steuern“ fest begrenzt.

**Wie die Ausschläge sozial und systemstabil gesteuert werden:**
1. **Der Deckel ist fest.** Kein Land kann seine Rentenlast in das Grundsystem oder an die Gemeinschaft verschieben. Ausnahme ist das geordnete Neustartverfahren.
2. **Ein Baukasten mit wenigen Stellschrauben statt freier Gestaltung:**
   - Anteilsrente q;
   - Besitzstand (Höhe, Einschleifzone, Abschmelzen);
   - Freibetrag auf die alte Rente am Boden;
   - Einsatz des Altvermögens.

   Jedes Land wählt Werte, nicht neue Instrumente. Das hält die Unterschiede vergleichbar und prüfbar.
3. **Innerhalb des Deckels wird umverteilt, nicht ausgeweitet.** Was unten geschützt wird, bezahlen die höheren alten Renten über ein geringeres q.
   - Für Deutschland gilt: 1 Mrd. € je Jahr kostet 0,22 Punkte der Anteilsrente.
   - Grundlage: Der Altlastendienst zahlt 423 Mrd. € an Rentner, q = 93,1 %.
4. **Öffentliches Register.** Jede nationale Wahl steht mit ihren Kosten in Punkten von q im Register der Gemeinschaft.
5. **Verteilungsprognosen in zwei Schichten.**
   - Schicht 1: die Wirkung des Grundsystems, gleich gerechnet in allen Ländern.
   - Schicht 2: die Wirkung der nationalen Altlast, beispielhaft für Deutschland.

   So bleiben die Rückschläge aus der Rentensituation sichtbar, ohne die Aussage über das Grundsystem zu überdecken (R43).

## 3 E32 neu gefasst

Bisher: Halbanrechnung von Arbeitseinkommen für Rentner am Boden. Vor dem Grundsatz zerfällt E32 in drei Teile.

| Teil | Ebene | Inhalt | Kosten je Jahr | Wirkung auf q |
|---|---|---|---|---|
| a | **Grundsystem** | Dieselbe Halbanrechnung von Arbeitseinkommen für alle am Grundauskommen. Das ist keine neue Sonderregel, eine bestehende Ausnahme (volle Anrechnung bei Rentnern) entfällt | 0,3 Mrd. € | – (Grundsystem) |
| b | **national** | Ein Grundauskommen für alle Altersgruppen: 1.035 / 1.553 €. Der bisher höhere Boden der Rentner (heutige Grundsicherung 1.083 / 1.632 €) wird Besitzstand der Altlastenverwaltung, im Mittel 56 € | 0,6 Mrd. € | −0,12 Punkte |
| c | **national, Beispiel** | Freibetrag auf die alte Rente am Boden nach dem Muster des § 82a SGB XII (100 € + 30 %, höchstens 281,50 €) | 2,5–5,0 Mrd. € | −0,55 bis −1,1 Punkte |

**Folge für E31:** „Grundauskommen mindestens auf heutigem Bürgergeldniveau“ ist eine nationale Bezugsgröße und gehört nicht ins Grundsystem. E31 wird geteilt:
- **Grundsystem:** Grundbedarf einschließlich der CO₂-Mehrkosten (H1); Wohnkosten über den Härtefall der Kommunen.
- **National:** Ein verbleibender Abstand zum heutigen Niveau ist Besitzstand der Altlastenverwaltung.

**Empfehlung:** E32a beschließen. E32b und E32c als Beispiele der deutschen Altlastenverwaltung führen; ihre Wahl liegt bei der nationalen Ebene. Der Besitzstand der unteren Rentnerhälfte (Aufgabenheft A6) gehört ebenfalls dorthin.

## 4 E35 neu gefasst: kein staatliches Zeitkonto

Ein staatliches Konto für Lebensarbeitszeit verstößt in zwei Punkten gegen den Grundsatz:
1. **Es schafft neue aufgeschobene Versprechen.** Staatlich garantierte Zeitguthaben oder Gutschriften für Pflege und Ehrenamt sind Ansprüche, die später zu bedienen sind. Das sind die Altlasten von morgen, genau das, was der Neustart beenden soll.
2. **Es braucht viele individuelle Regeln:** Anlässe, Höchstdauern, Nachweise, Rückzahlung.

**Neufassung (Vorschlag):** Das Grundsystem leistet nur, was es ohnehin hat.
- **Ein Tarif und die Dividende** machen weniger Stunden in der Lebensmitte tragbar und kleine Arbeit im Alter lohnend. Pflege und Ehrenamt werden über die bedingungslose Dividende anerkannt, nicht über Konten.
- **Die Pflichtvorsorge** (eigenes Konto, 4,1 % BIP) erhält eine einheitliche Regel:
  - Einzahlungen dürfen pausieren und später nachgeholt werden;
  - ab einem einheitlichen Alter darf frei in Teilen entnommen werden;
  - es ist eigenes Geld ohne staatliche Garantie, also keine neue Altlast.
- **Arbeitszeitrechte** (Teilzeitanspruch, Rückkehrrecht, Auszeiten) bleiben nationales Arbeitsrecht und Sache der Tarifpartner.

## 5 E34 erweitert: Tätigkeitsbörse vor Ort mit gemeinsamer digitaler Plattform

- **Vor Ort:** Kommunen oder von ihnen beauftragte Träger vermitteln kurze, leichte Tätigkeiten. Vorbild sind Japans Zentren für Ältere mit rund 1.300 Standorten, die von Staat und Kommunen bezuschusst werden. Finanziert aus dem kommunalen Betrag je Einwohner.
- **Überregional digital:**
  - eine offene Plattform, einmal gebaut von der Gemeinschaft oder dem Staat, genutzt von allen Kommunen;
  - Funktionen: Profil, Vermittlung, Vertrag, Lohnabrechnung, Unfallversicherung;
  - auch Fern- und Wissensarbeit über Ortsgrenzen hinweg (Beratung, Nachhilfe, Begleitung).
- **Für alle Altersgruppen**, nicht als „Seniorenbörse“: Schülerinnen, Eltern, Rentner nutzen dieselbe Börse. Das entspricht dem Ziel, die Trennung „erwerbstätig / nicht erwerbstätig“ aufzulösen.
- **Gute Arbeit eingebaut:**
  - Kommune oder Träger ist Arbeitgeber, sodass keine Scheinselbständigkeit entsteht;
  - Lohn mindestens Mindestlohn;
  - keine Bewertungen mit automatischen Sperren.

  Die EU-Plattformrichtlinie (EU) 2024/2831 verlangt die Vermutung eines Arbeitsverhältnisses und Regeln für automatisierte Entscheidungen; umzusetzen bis 2. Dezember 2026. Eine öffentliche Börse mit Arbeitgeberrolle erfüllt das von vornherein.
- **Lehre aus Japan:** Die Mitgliederzahl fiel unter 700.000, als Ältere besser bezahlte Arbeit fanden. Die Börse muss fair zahlen und darf reguläre Arbeit nicht verdrängen.
- **Einordnung:** E34 ist ein Beispiel für eine Aufgabe der Kommunen, keine Regel des Grundsystems. Die Plattform ist gemeinsame Infrastruktur.

## 6 Zur Entscheidung

- **E36 (beschlossen 19.12.2026):** Zeitplan: Diskussion bis 2032, Vorbereitung bis 2035, Start 2035. Lesart des Startjahres zu bestätigen.
- **E37 (beschlossen 19.12.2026):** Zwei Ebenen; einheitliche Regeln im Grundsystem; Rentenfragen bei der nationalen Altlastenverwaltung innerhalb des Deckels.
- **E32 neu (Vorschlag):** a) einheitliche Halbanrechnung für alle (Grundsystem). b) und c) als nationale Beispiele.
- **E31 neu (Vorschlag):** Grundbedarf mit CO₂ im Grundsystem; Abstand zum heutigen Niveau als nationaler Besitzstand.
- **E35 neu (Vorschlag):** kein staatliches Zeitkonto; Pflichtvorsorge mit Pause, Nachholung und freier Teilentnahme.
- **E34 (Vorschlag):** kommunale Tätigkeitsbörse für alle Altersgruppen mit gemeinsamer offener Plattform.

**Offen:**
- **R39:** Stand D auf Start 2035 umstellen (Bestand, Schulden, Dividende).
- **R43:** Verteilung in zwei Schichten darstellen.
- **R44:** Baukasten der nationalen Altlastenverwaltung normieren (Stellschrauben, Spannen, Berichtspflicht).

## Quellen

- Statistisches Bundesamt: Pressemitteilung Nr. 446 vom 11. Dezember 2025 (16. koordinierte Bevölkerungsvorausberechnung).
- § 82 Abs. 3 und § 82a SGB XII.
- Richtlinie (EU) 2024/2831 zur Verbesserung der Arbeitsbedingungen in der Plattformarbeit.
- Silver Human Resource Centers: Honolulu Star-Advertiser / The Japan News 2021 (Sekundärquelle); BMC Geriatrics 2023.
- Projektrechnungen: `grundsystem_regeln.json`, `arbeit_im_alter.json`, `treffgenauigkeit.json`, `haushaltsplan_d.json`, `stand_d.json`.
