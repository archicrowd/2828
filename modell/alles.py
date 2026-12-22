#!/usr/bin/env python3
"""Führt alle Prüfungen in fester Reihenfolge aus und fasst das Ergebnis zusammen.

Aufruf:  python3 modell/alles.py
Rückgabe: 0, wenn jede Stufe 0 liefert.

Reihenfolge: siehe Liste STUFEN unten (Parameter, Zweitrechnung und Vergleich mit den Originalen, Konstanten,
Kennzahlen, Aussagen der Fassung 4. Oktober, Gesamtrechnung, Dokumente gegen Rechnung, Datenzugang, Projektprüfung).
Der Lauf schreibt Ergebnisdateien nach daten/aggregate/ und projekt/manifest.json; er ist wiederholbar
(gleicher Stand ergibt gleiche Dateien). Wer nichts verändern will, arbeitet in einer Kopie. Jede Stufe schreibt ihre Ergebnisdatei nach daten/aggregate/.
Ändert sich ein Parameter, ein Skript oder ein Dokument, zeigt dieser Lauf, welcher Baustein betroffen ist.
"""
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
STUFEN = [
    ("Parameterfile prüfen", ["modell/lauf.py"]),
    ("Zeitpfad (Zweitrechnung)", ["modell/pfad.py"]),
    ("Aufschlag (Zweitrechnung)", ["modell/aufschlag.py"]),
    ("Zweitrechnung gegen Originale", ["modell/vergleich_original.py"]),
    ("Konstanten der Originalskripte", ["modell/pruefe_konstanten.py"]),
    ("Kennzahlen", ["modell/kennzahlen.py"]),
    ("Aussagen (Fassung 4.10.)", ["modell/pruefe_aussagen.py"]),
    ("Schuldenpfad bis 2028", ["modell/schuldenpfad.py"]),
    ("Tarif nach Grundbedarf", ["modell/tarif_grundbedarf.py"]),
    ("Gesamtrechnung (Fassung 6.10.)", ["modell/gesamtrechnung.py"]),
    ("Ländervarianten (B17)", ["modell/laendervarianten.py"]),
    ("Länderpfade nach Standard", ["modell/laender/rechne.py"]),
    ("Anreize je Land (Abgabenkeil)", ["modell/anreize.py"]),
    ("Ländervergleich (Webseite)", ["modell/laendervergleich.py"]),
    ("Übergangsrechnung 2028–2060", ["modell/uebergang.py"]),
    ("Nachfrageprüfung", ["modell/nachfrage.py"]),
    ("Tragfähigkeit (Entscheidungen)", ["modell/tragfaehigkeit.py"]),
    ("Justierung und Stabilität", ["modell/justierung.py"]),
    ("Sozialschutz und Übergang (Vorbereitung)", ["modell/sozialschutz.py"]),
    ("Unternehmensbasis nach Rechtsform und Hebeln (Option C, intern)", ["modell/unternehmensbasis.py"]),
    ("Belegte Deckung mit den Regeln vom 16.11.2026 (geltend ab v4.97)", ["modell/deckung_belegt.py"]),
    ("Systemvarianten 25:25 und 33:33", ["modell/systemvarianten.py"]),
    ("Altlastenfonds (Streckung)", ["modell/altlasten.py"]),
    ("Erwartete Dynamik in der geltenden Rechnung (mittlerer Fall, v4.85)", ["modell/dynamik_geltend.py"]),
    ("Drittel-System: Zeitpfad mit Trends", ["modell/projektion33.py"]),
    ("Mehrwertsteuer nach Einkommen (EVS 2023)", ["modell/mwst_verteilung.py"]),
    ("Mehrwertsteuer nach Einkommen je Staat (HBS 2020)", ["modell/mwst_laender.py"]),
    ("Drittel-System: Starkes Netz (Grundversorgung)", ["modell/netz33.py"]),
    ("Drittel-System: Möglichkeitsraum", ["modell/moeglichkeitsraum33.py"]),
    ("Gemeinsamer Fonds der 30 Staaten (geltend), Klubvergleich", ["modell/fonds_klub.py"]),
    ("Drittel-System: Einwanderung (v4.41 nach dem Fonds der 30)", ["modell/einwanderung33.py"]),
    ("Drittel-System: Beschäftigung und Automatisierung", ["modell/dynamik33.py"]),
    ("Wirtschaftliche Dynamik: Thesen und Werte (Prüfrechnung)", ["modell/wirtschaftsdynamik.py"]),
    ("Plattformen am Ort der Nutzung mit Untergrenze (Variante)", ["modell/plattformen33.py"]),
    ("Beleg der vier Einnahmepositionen (Prüfbefund B-1, Prüfrechnung)", ["modell/einnahmen_belege.py"]),
    ("Haushaltsplan Deutschland vorher – nachher", ["modell/haushaltsplan_de.py"]),
    ("Drittel-System: Haushalte gegen heute", ["modell/haushalte33.py"]),
    ("Drittel-System: Neustartverfahren", ["modell/neustart33.py"]),
    ("Drittel-System: Webseitenentwurf (alt, eigene Gliederung)", ["seite/werkzeuge/entwurf33_bau.py"]),
    ("Länderseiten: Pfade, Fluss, Gemeinde, Fonds je Staat", ["modell/laenderseiten.py"]),
    ("Länderseiten: Haushalte heute gegen neu (FR, IT, ES, PL)", ["modell/heute_laender.py"]),
    ("Länderseiten: Zerlegung neu gegen heute (FR, IT)", ["modell/zerlegung_laender.py"]),
    ("Länderseiten: Bedarfsleistungen, Kinderanteil, Mindestlohn", ["modell/sozial_laender.py"]),
    ("Regeln R1–R4 in der Modellrechnung", ["modell/regeln_r1_r4.py"]),
    ("Regel Boden: Grundbedarf, Halbanrechnung, Vorsorge ab dem ersten Euro", ["modell/regel_boden.py"]),
    ("Fonds der 30: Verrechnung je Staat in den Haushalten (Empfindlichkeit, R6)", ["modell/verrechnung_haushalte.py"]),
    ("Grenzbelastung heute gegen neu, bereinigt um Gegenwerte", ["modell/grenzbelastung33.py"]),
    ("Regel Boden: Kosten aus der Dezilverteilung (EU-SILC)", ["modell/boden_kosten.py"]),
    ("Kindergewicht im Boden: Varianten 0,3–0,8", ["modell/kindergewicht.py"]),
    ("Härtefall H1–H3 gegen das Netzbudget", ["modell/haertefall.py"]),
    ("Gini heute und neu (EU-SILC)", ["modell/gini.py"]),
    ("UN-Nachhaltigkeitsziele: Armutsquote (SDG 1.2), untere 40 % (SDG 10.1)", ["modell/sdg_kennzahlen.py"]),
    ("Rentner: Varianten zur Regel E (Entwicklungsmodus)", ["modell/rentner_varianten.py"]),
    ("Rentner: Kürzung nach Zusage je Versicherungsjahr (Entwicklungsmodus)", ["modell/rentner_beitragsjahre.py"]),
    ("Staatenauswahl nach Rechtsstaatlichkeit und UN-Grundlagen (Vorbereitung)", ["modell/staatenauswahl.py"]),
    ("Altlastenfonds mit geteilter Verantwortung 50/50 (Entwicklungsmodus)", ["modell/fonds_5050.py"]),
    ("Brücke für Partner 25 / 33 % (Entwicklungsmodus)", ["modell/bruecke.py"]),
    ("Zweite Quelle Rechtsstaatsschwelle (TTDI 2024)", ["modell/rechtsstaat_zweitquelle.py"]),
    ("Gemeinschaft der Staaten: gemeinsame Kasse in drei Varianten (Entwicklungsmodus)", ["modell/gemeinschaft_kasse.py"]),
    ("Gini Frankreich und Polen: Zerlegung, Gegenproben", ["modell/gini_frankreich.py"]),
    ("Validierung der Ländermodelle gegen OECD Taxing Wages 2026 und Ministerium (FR)", ["modell/validierung_laender.py"]),
    ("Rentnerausgleich und Lebensarbeitszeit", ["modell/rentnerausgleich.py"]),
    ("Weitergabe der Arbeitgeberbeiträge: Empfindlichkeit", ["modell/weitergabe_sensitivitaet.py"]),
    ("Weitergabe: Rückfallregel (Differenz an den Fonds)", ["modell/weitergabe_rueckfall.py"]),
    ("Preisniveauschub bei Einführung (statisch)", ["modell/preisniveau33.py"]),
    ("Ausweichreaktionen Erbschaft und Vermögen: Empfindlichkeit", ["modell/ausweichen33.py"]),
    ("Basis Große Vermögen und Erbschaften gegen Verteilungsdaten", ["modell/vermoegensbasis33.py"]),
    ("Deckel der Weitergabe: einheitliche Regel (Option)", ["modell/deckel_einheitlich.py"]),
    ("Fondszins gegen Marktrenditen", ["modell/fondszins.py"]),
    ("Mikrosimulation DE, synthetische Population (Stufe 1)", ["modell/mikro_de.py"]),
    ("Rentner: Grundbedarf garantiert, Zusagen darüber gekürzt (Vorschlag)", ["modell/rentner_kombi.py"]),
    ("Rentner: Kürzungssatz der Zusagen je Staat (R6)", ["modell/kuerzung_laender.py"]),
    ("Rentnerregel nach der Umstellung neu eichen: Zerlegung und Varianten R0–R4 (Prüfrechnung)", ["modell/rentner_eichung.py"]),
    ("CO₂-Position: bezahlte Mengen und strengere Bepreisung K0–K5 (Prüfrechnung)", ["modell/co2_varianten.py"]),
    ("Strukturvergleich Einnahmen nach Quelle und Ausgaben nach Zweck, heute gegen Goldenes Drittel (Prüfrechnung)", ["modell/struktur_vergleich.py"]),
    ("Satz und Puffer für eine auf Dauer steigende Dividende, Regel L und Glättung (Prüfrechnung)", ["modell/quote_optimum.py"]),
    ("Szenario 38: neue Regeln mit einheitlichem Satz 38 %, Haushalte und Rentner (Prüfrechnung)", ["modell/szenario38.py"]),
    ("Dynamik je Regelstand: Eingaben neu bestimmt, Szenario 38 mit eigener Dynamik (Prüfrechnung)", ["modell/dynamik_satz.py"]),
    ("Stabile Dividende als Maxime (½ Grundbedarf): Stellschrauben und Pakete (Prüfrechnung)", ["modell/stellschrauben.py"]),
    ("Modell E: Dividendenpaket, eigene Dynamik, Stabilität und Stresstests (Prüfrechnung)", ["modell/modell_e.py"]),
    ("CO₂ und Bodenabgabe in den Haushalten, fester Anteil 30 % (Prüfrechnung)", ["modell/co2_boden_haushalte.py"]),
    ("Baranteil ein Drittel: Nicht-Arbeit einheitlich, Vermögensteuer, Übergang über den Fonds (Prüfrechnung)", ["modell/anteil_drittel.py"]),
    ("Neustart: Grundsystem ohne Altlasten, zumutbarer Altlastendienst, Kreditgeber (Prüfrechnung)", ["modell/neustart_altlastendienst.py"]),
    ("Rentner als Kreditgeber: Beitragsanspruch und politische Zusage (Prüfrechnung)", ["modell/rentenanspruch_neustart.py"]),
    ("Herleitung des Zehntels, Mindestrente nach B2 (Prüfrechnung)", ["modell/zehntel_herleitung.py"]),
    ("Stand D: geltende Gesamtrechnung (Grundsystem, Altlastendienst, Haushalte)", ["modell/stand_d.py"]),
    ("Stand D: Prüfung der Regeln", ["modell/pruefe_stand_d.py"]),
    ("Stand D: Haushalt Deutschland (Flussbild, Vorzeichenwechsel)", ["modell/haushaltsplan_d.py"]),
    ("Stand D: Treffgenauigkeit (unterstes Zehntel, Rentner, Zeitpfad Besitzstand)", ["modell/treffgenauigkeit.py"]),
    ("Stand D: Altvermögen und Altlasten (Potenzial, Zielbudget)", ["modell/altvermoegen.py"]),
    ("Stand D: Arbeit im Alter (Potenzial, Anrechnung am Boden)", ["modell/arbeit_im_alter.py"]),
    ("Stand D: Regeln im Grundsystem und nationale Altlastenverwaltung (E32)", ["modell/grundsystem_regeln.py"]),
    ("Stand D: Verteilung in zwei Schichten und Baukasten (R43, R44)", ["modell/zwei_schichten.py"]),
    ("Stand D: Einkommensrechner der Webseite, Parameter und Gegenprobe", ["modell/rechner_d.py"]),
    ("Stand D je Land: FR, IT, ES, PL, Mittel der 30 (Grundsystem, Altlastendienst, Haushalte)", ["modell/stand_d_laender.py"]),
    ("Gesamtlast Stand C mit Fonds und Pflichtvorsorge", ["modell/gesamtlast33.py"]),
    ("Gemeinsame Aufgaben: Pflichtquote, Kasse und Anrechnung", ["modell/dach_beitrag.py"]),
    ("Gemeindeformel je Kreis (Deutschland), Strukturzuschlag", ["modell/regionen_de.py"]),
    ("Vergleich Dänemark/Schweden, Härtefall", ["modell/vergleich_dk_se.py"]),
    ("Webseite Fassung 4.x (sechs Sprachen, Länderbezug)", ["seite/werkzeuge/drittel_bau.py"]),
    ("Webseite: Spielregeln, Gemeinschaft der Staaten, Weltkarte (sechs Sprachen)", ["seite/werkzeuge/gemeinschaft_bau.py"]),
    ("Webseite: Wohin das Geld fließt, heute ↔ Goldenes Drittel (sechs Sprachen)", ["seite/werkzeuge/geldfluss_bau.py"]),
    ("Forschungsseite (docs/, GitHub Pages): Themen, Prüfungen, Zahlen zum Zitieren", ["seite/werkzeuge/forschung_bau.py"]),
    ("Working Paper (englisch, aus den Ergebnisdateien; PDF-Stand)", ["dokumente/werkzeuge/working_paper_bau.py"]),
    ("Working Paper Stand D (englisch, PDF-Stand)", ["dokumente/werkzeuge/working_paper_d_bau.py"]),
    ("Kurzfassung, Konzept und Working Paper Stand D gegen Rechnung (PDF, N81)", ["modell/pruefe_dokumente_d.py"]),
    ("Gesamtkonzept gegen Rechnung", ["modell/pruefe_konzept.py"]),
    ("Textentwurf gegen Rechnung", ["modell/pruefe_konzept.py", "--entwurf"]),
    ("Kennzahlen gegen Ergebnisdateien (KENNZAHLEN.md)", ["modell/pruefe_kennzahlen.py"]),
    ("Eingangswerte (Datenzugang)", ["modell/eingangswerte.py"]),
    ("Versionsstand der Ergebnisdateien aus Git (Nachprüfung B27)", ["modell/versionsstand.py"]),
    ("Projektkarte (Datenzugang)", ["projekt/manifest.py"]),
    ("Projektprüfung", ["projekt/pruefe_projekt.py"]),
]


def main() -> int:
    ergebnis = []
    for name, cmd in STUFEN:
        p = subprocess.run([sys.executable, *cmd], cwd=WURZEL, capture_output=True, text=True)
        letzte = (p.stdout.strip().splitlines() or [""])[-1] if p.returncode == 0 else \
            " | ".join((p.stdout + p.stderr).strip().splitlines()[:3])
        ergebnis.append((name, p.returncode, letzte[:110]))
    breite = max(len(n) for n, _, _ in ergebnis)
    for name, rc, text in ergebnis:
        print(f"{'OK  ' if rc == 0 else 'FEHL'} {name:<{breite}}  {text}")
    schlecht = [n for n, rc, _ in ergebnis if rc != 0]
    print(f"\n{len(ergebnis) - len(schlecht)} von {len(ergebnis)} Stufen ohne Fehler.")
    return 1 if schlecht else 0


if __name__ == "__main__":
    sys.exit(main())
