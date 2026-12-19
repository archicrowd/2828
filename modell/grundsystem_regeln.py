#!/usr/bin/env python3
"""Einheitliche Regeln im Grundsystem, Besonderheiten der Rentner bei der nationalen Altlastenverwaltung (Logbuch v5.4.0). Prüfrechnung.

Grundsatz der Initiative (19.12.2026): Renten sind Altlast; die Altlast ist im Grundmodell durch die Regel „höchstens ein Zehntel der Steuern“
begrenzt. Die individuellen Regeln im Grundsystem dürfen nicht vielfältig sein; Besonderheiten bleiben Aufgabe der nationalen
Altlastenverwaltung und werden hier nur beispielhaft für Deutschland bearbeitet.

Prüfung von E32 vor diesem Hintergrund:
  a) Einheitliche Halbanrechnung von Arbeitseinkommen für alle am Grundauskommen, auch Rentner (Kosten aus arbeit_im_alter.json).
  b) Einheitliches Grundauskommen für alle Altersgruppen: der höhere Boden der Rentner (heutige Grundsicherung) wird Besitzstand der
     nationalen Altlastenverwaltung.
  c) Beispiel einer nationalen Regel: Freibetrag auf die alte Rente am Boden (Muster § 82a SGB XII).
Jede nationale Regel wird innerhalb des Deckels bezahlt; ausgewiesen wird, um wie viele Punkte die Anteilsrente q dafür sinkt.
Ausgabe: daten/aggregate/grundsystem_regeln.json
"""
import json, tomllib
from pathlib import Path

W = Path(__file__).resolve().parent.parent
AGG = W / "daten" / "aggregate"
P = tomllib.loads((W / "modell" / "grundsystem_regeln.toml").read_text(encoding="utf-8"))
AA = json.loads((AGG / "arbeit_im_alter.json").read_text(encoding="utf-8"))
HP = json.loads((AGG / "haushaltsplan_d.json").read_text(encoding="utf-8"))
SD = json.loads((AGG / "stand_d.json").read_text(encoding="utf-8"))


def main():
    B, F = P["boden"], P["freibetrag_beispiel"]
    bip = P["bip_2028_mrd"]
    renten_mrd = HP["fonds"]["renten_b2_und_altersausgleich"] / 100 * bip          # Zahlungen des Altlastendienstes an Rentner (B2 + R4)
    q = SD["altlastendienst"]["anteilsrente_q"]
    q_punkte = lambda mrd: round(mrd / renten_mrd * q * 100, 2)                     # Senkung von q, wenn die Regel im Deckel bezahlt wird
    a = AA["boden"]["kosten_halbanrechnung_mrd_jahr_ueberschlag"]
    diff = [r - g for r, g in zip(B["rentner_heute_monat"], B["grundsystem_monat"])]
    mittel = B["anteil_allein"] * diff[0] + (1 - B["anteil_allein"]) * diff[1]
    b = B["rentner_am_boden_mio"] * mittel * 12 / 1000
    c_lo = B["rentner_am_boden_mio"] * F["mittel_eur_monat"] * 12 / 1000
    c_hi = c_lo * F["faktor_neu_berechtigte"]
    E = dict(version=P["version"], status="Prüfrechnung (Überschläge, Annahmen in der toml)", zeitplan=P["zeitplan"],
             altlastendienst_renten_mrd=round(renten_mrd), anteilsrente_q=q,
             e32=dict(
                 a_halbanrechnung_alle=dict(ebene="Grundsystem (einheitlich)", kosten_mrd_jahr=a, q_punkte_falls_im_deckel=None,
                                            hinweis="keine Sonderregel: dieselbe Halbanrechnung wie im Erwerbsalter; Kosten trägt das Grundsystem"),
                 b_boden_besitzstand=dict(ebene="nationale Altlastenverwaltung", differenz_eur_monat=dict(allein=diff[0], paar=diff[1]),
                                          mittel_eur_monat=round(mittel, 1), kosten_mrd_jahr=round(b, 2), q_punkte=q_punkte(b)),
                 c_freibetrag_beispiel=dict(ebene="nationale Altlastenverwaltung (Beispiel)", kosten_mrd_jahr=dict(niedrig=round(c_lo, 1), hoch=round(c_hi, 1)),
                                            q_punkte=dict(niedrig=q_punkte(c_lo), hoch=q_punkte(c_hi)))),
             je_mrd_q_punkte=q_punkte(1.0))
    (AGG / "grundsystem_regeln.json").write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(E, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
