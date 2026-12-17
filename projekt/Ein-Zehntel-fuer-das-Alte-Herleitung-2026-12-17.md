# Ein Zehntel für das Alte: Herleitung und Prüfung des Grenzwerts

Initiative 28:28 · 17. Dezember 2026 · Modellstand v4.109 (Prüfrechnung; geltende Zahlen unverändert)
> **Berichtigt in v5.0.0 (Korrektur 100):** Das Label war hier als zusätzlicher Hebel (+2 Punkte) angesetzt; die +2 Punkte sind seit v4.97 ausgeschöpft. Ohne ihn trägt das Grundsystem mit V2 (Beschluss) 23,7 % des Grundbedarfs (231 € bar 2028); maßgeblich ist `stand_d.json`.

Rechnung: `modell/zehntel_herleitung.py` → `daten/aggregate/zehntel_herleitung.json`. Grundlage: Modell E, ein Drittel, V2, Rückgabe nach B2 (v4.108). % BIP, Durchschnitt der zehn Staaten; Anteil der Steuern bei 33,5 % BIP.

**Beschlüsse der Initiative (17.12.2026):**
- Rückgabe nach B2: Die Dividende ersetzt die politische Zusage, der Beitragsanspruch kommt voll obendrauf.
- Grundentscheidung: höchstens 10 % der Steuern für Altaufgaben. Der Grenzwert wird hergeleitet und geprüft.

## 1 Ergebnis in Kürze

Ein Zehntel lässt sich aus vier unabhängigen Richtungen begründen, und alle landen in derselben Größenordnung:
- aus der Altlast selbst, die über 70 Jahre gleichmäßig verteilt wird;
- aus dem deutschen Frühwarnsystem für Haushaltsnotlagen;
- aus den Schwellen von IWF und Weltbank;
- aus dem Londoner Schuldenabkommen von 1953.

Das Zehntel ist streng genug, um künftige Generationen zu schützen, und es reicht, wenn die Zinsregel gilt.

| Herleitung | Wert | Einordnung |
|---|---|---|
| **1 Gleichmäßige Verteilung der Altlast über 70 Jahre** (B2) | **9,2 % (Zins 2,0 %) · 10,8 % (2,45 %) · 12,8 % (3,0 %)** | Ein Zehntel trägt die Altlast fristgerecht, wenn der Fondszins höchstens Wachstum − 1 Punkt beträgt |
| **2 Stabilitätsrat:** Schwellenwert der Zins-Steuer-Quote des Bundes | 9,4 % (2022, Finanzplanung) | Darüber gilt ein Warnzeichen für eine drohende Haushaltsnotlage |
| **3 Erfahrung des Bundes:** Zins-Steuer-Quote | 13,2 % (1990) · 21,3 % (2011) · 7,2 % (2015) · 1,5 % (2021) · 7,7 % (2025) | Die Quote schwankte zwischen 1,5 und 21,3 %; ein Zehntel ist erlebte Größenordnung |
| **4 IWF und Weltbank:** Schuldendienst zu Einnahmen (Niedrigeinkommensländer) | 14 / 18 / 23 % | Ein Zehntel liegt unter der strengsten Schwelle |
| **5 Londoner Schuldenabkommen 1953** | Schuldendienst höchstens 3 bis 5 % der Exporterlöse, rund die Hälfte erlassen | Vorbild für die Grenze nach Zahlungsfähigkeit und die Beteiligung der Gläubiger |
| **6 Heute:** Bundesmittel an die Rentenversicherung | 116 Mrd. € = 11,5 % aller Steuern (2024) | Schon heute fließt mehr als ein Zehntel der Steuern in die Rente, ohne dass es so heißt |

## 2 Die innere Herleitung: Was ist die Altlast, und was heißt gleichmäßig?

**Barwert der Altlast 2028**, in % BIP (abgezinst mit dem Fondszins 2,45 %, Wachstum wie im Modell):
- Staatsschuld: 81
- Beitragsansprüche der Rentner über 70 Jahre (B2): 312
- Altersausgleich, Stundung und Übergang: 29
- **Zusammen 422 % BIP, das sind 12,6 Jahressteuern.**

Davon bleiben 2098 rund 60 % BIP als gewöhnliche Staatsschuld stehen, im Barwert 94.

Verteilt man den Rest gleichmäßig auf 70 Jahre Steueraufkommen (Barwert 3.043 % BIP), ergibt sich ein **Anteil von 10,8 % der Steuern**.

**Warum 70 Jahre:** Die dynamische Umlagerente wurde 1957 eingeführt (eigene Kenntnis, nicht erneut geprüft). Was in rund 70 Jahren entstanden ist, wird in 70 Jahren getragen. Bis 2098 sind das gut zwei Generationen, die jeweils höchstens ein Zehntel tragen.

**Empfindlichkeit**, nötiger Anteil der Steuern:

| Frist \ Fondszins | 2,0 % | 2,45 % | 3,0 % |
|---|---|---|---|
| 50 Jahre (2078) | 14,3 % | 15,6 % | 17,2 % |
| **70 Jahre (2098)** | **9,2 %** | **10,8 %** | **12,8 %** |
| 97 Jahre (2125) | 5,3 % | 7,1 % | 9,4 % |

**Spanne des politischen Anteils** bei 70 Jahren und 2,45 %: 10,2 % (Anteil 35 %) bis 11,7 % (Anteil 25 %).

**Lesart:**
- Ein Zehntel ist kein Wunschwert. Es ist genau der Anteil, mit dem die Altlast in 70 Jahren auf ein gewöhnliches Maß sinkt, wenn der Fonds höchstens Zinsen in Höhe des Wachstums minus einen Punkt zahlt.
- Bei höherem Zins greift die Reihenfolge der Kreditgeber (v4.107/v4.108):
  1. Zinsverzicht.
  2. Anteilsrente: Bei 2,45 % werden 92 % des Beitragsanspruchs zurückgegeben.
  3. Gleichrang mit den Anleihegläubigern.
- So bleibt das Zehntel eine harte Grenze für die kommenden Generationen.

## 3 Was das für die übrigen Entscheidungen bedeutet

1. **Grundsystem (E25):** Unter dem Zehntel bleibt Raum für eine Brücke zur Dividende, aber nur bei der Zinsregel.
   - Bei 2,0 % sind es 0,27 % BIP; bei 2,45 % fehlen 0,27 % BIP.
   - Für ein Drittel ab dem Start bräuchte das Grundsystem 0,9 bis 1,1 % BIP. Die Brücke reicht dafür nicht.
   - **Folgerung:** E25 (a). Die Dividende startet mit dem, was das Grundsystem trägt (28,5 bis 29,9 % des Grundbedarfs), und erreicht ein Drittel über die Fortschrittsregel. Andernfalls müsste das Grundsystem selbst 0,9 bis 1,1 % BIP mehr aufbringen.
2. **Mindestrente (R32, jetzt gerechnet):** Die Aufstockung der Rentnerhaushalte bis zum Grundauskommen sinkt mit B2 von 2,2 auf 0,9 Mrd. € (−0,03 % BIP), weil jeder Rentner die Dividende erhält. B2 erzeugt also keine neue Lücke im Netz.
   - **Verteilung:** Im Mittel haben Rentnerhaushalte mit B2 312 € im Monat weniger als heute, nach der geltenden Regel 197 €. Mehr als heute haben 20 % statt 23 %.
   - B2 trifft vor allem hohe Renten, weil der politische Anteil hier gleichmäßig angesetzt ist. Die Rechnung nutzt Steuern und Label des geltenden Stands; Deutschland, 2028, Kaufkraft 2026.
   - Der Altersausgleich R4 und eine genauere Zuordnung des politischen Anteils je Person sind die Stellschrauben (R32).

## 4 Vorschlag für die Begründung in einem Satz

> „Für das Alte zahlt jede Generation höchstens ein Zehntel ihrer Steuern. So viel braucht es, um in 70 Jahren abzutragen, was in 70 Jahren entstanden ist. Es ist nicht mehr, als das Frühwarnsystem von Bund und Ländern für unbedenklich hält.“

## Grenzen

- **Rechnung:** Mischland, konstanter Zins.
- **Politischer Anteil:** 31 % für alle Staaten und Beamte (Annahme; Spanne 25 bis 35 %).
- **Vergleichsmaßstäbe:** Sie messen Verschiedenes:
  - Zinsen gegen Bundessteuern (Stabilitätsrat);
  - Auslandsschuldendienst armer Länder (IWF/Weltbank);
  - Exporterlöse (London 1953);
  - Rentenzuschüsse, die nicht alle Altlast sind (Bundesmittel).
- Sie stützen die Größenordnung, nicht die Nachkommastelle.

## Quellen

- **Stabilitätsrat:** Kennziffern des Bundes, Bericht vom 16.12.2022, nach BMF-Monatsbericht Januar 2023.
- **Zins-Steuer-Quote des Bundes:**
  - 1990 bis 2015: Bundeszentrale für politische Bildung, Lexikon der Wirtschaft.
  - 2021 und 2025: IMK Policy Brief 219 (2026) und Böckler Impuls 12/2026.
- **IWF:** LIC-DSF, Schwellenwerte; Präsentation zur Überprüfung 2026.
- **Londoner Schuldenabkommen:**
  - Galofré-Vilà u. a. (2016), NBER Working Paper 22557 (3 %).
  - Guinnane, Yale EGC Discussion Paper 880 (Erlass rund 50 %).
  - Toussaint, CADTM (5 %; Sekundärquelle).
- **Bundesmittel 2024:** IG Metall nach DRV (Sekundärquelle). Steuern 2024: Eurostat D2+D5+D91 (`einnahmen_belege.toml`).
- **Projektrechnungen:** `zehntel_herleitung.json`, `rentenanspruch_neustart.json`, `neustart_altlastendienst.json`, `mikro_rentner_de`.
