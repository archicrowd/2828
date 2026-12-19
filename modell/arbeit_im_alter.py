#!/usr/bin/env python3
"""Kleine Arbeitseinkommen im Rentenalter: Potenzial und Regeln in Stand D (Logbuch v5.3.0). Prüfrechnung.

Frage der Initiative (19.12.2026): Welches Potenzial hat es, wenn Menschen im Rentenalter leichter ein kleines Arbeitseinkommen haben
(wenige Stunden leichter Arbeit je Woche)? Ziel ist ein fließenderer Wandel der Wochenarbeitszeit über das Leben und eine schwächere
Trennung von „erwerbstätig“ und „nicht erwerbstätig“.

1. Potenzial: zusätzliche Erwerbstätige 65–74 in drei Szenarien (Quoten als Annahmen, verankert an Befragung, Estland, Japan),
   Stunden, Vollzeitäquivalente, Arbeitseinkommen, Steuern in Stand D.
2. Haushalte: Stunden, die den Verlust der Rentner im 2. Fünftel ausgleichen (treffgenauigkeit.json); was am Boden ankommt
   (heute: 30 % frei, höchstens 281,50 €; Stand D Rentner: volle Anrechnung; Vorschlag: Halbanrechnung wie im Erwerbsalter).
3. Kosten der Halbanrechnung für Rentner am Boden (Überschlag).
Ausgabe: daten/aggregate/arbeit_im_alter.json
"""
import json, tomllib
from pathlib import Path

W = Path(__file__).resolve().parent.parent
AGG = W / "daten" / "aggregate"
P = tomllib.loads((W / "modell" / "arbeit_im_alter.toml").read_text(encoding="utf-8"))
TG = json.loads((AGG / "treffgenauigkeit.json").read_text(encoding="utf-8"))


def tarif(x):
    st, sa = P["steuer"]["stufen"], P["steuer"]["saetze"]
    grenzen = [0] + st + [float("inf")]
    return sum(max(0.0, min(x, grenzen[i + 1]) - grenzen[i]) * sa[i] / 100 for i in range(len(sa)))


def main():
    B, S, T = P["bevoelkerung"], P["szenario"], P["steuer"]
    q70 = B["erwerbspersonen_70_74"] / B["alter_70_74"]
    std_jahr = S["stunden_woche"] * S["wochen_jahr"]
    brutto_person = std_jahr * S["lohn_stunde"]
    abgabe = T["grenzsatz_typisch"] / 100 + (1 - T["grenzsatz_typisch"] / 100) * T["konsumquote"] * T["konsum_steuer_satz"] / (1 + T["konsum_steuer_satz"])
    sz = {}
    for k, v in S.items():
        if not isinstance(v, dict):
            continue
        n = B["alter_65_69"] * v["plus_65_69"] / 100 + B["alter_70_74"] * v["plus_70_74"] / 100
        std = n * std_jahr                                                   # Mio. Stunden
        lohn = n * brutto_person / 1000                                      # Mrd. €
        sz[k] = dict(name=v["name"], quote_65_69_pct=round(P["quote_heute"]["alter_65_69"] * 100 + v["plus_65_69"], 1),
                     quote_70_74_pct=round(q70 * 100 + v["plus_70_74"], 1), zusaetzlich_mio=round(n, 2),
                     stunden_mio=round(std), vollzeitaequivalente_tsd=round(std / S["vza_stunden"] * 1000),
                     arbeitseinkommen_mrd=round(lohn, 1), pct_bip=round(lohn / P["bip_2028_mrd"] * 100, 2),
                     steuern_stand_d_mrd=round(lohn * abgabe, 1))
    # Haushalte: Stunden je Woche, die den mittleren Verlust im 2. Fünftel ausgleichen (Grenzsatz 11 %, Rentner in der ersten Stufe)
    netto_std = S["lohn_stunde"] * (1 - 0.11)
    f2 = TG["rentner"]["fuenftel"][1]["mittel_eur"]
    f2g = TG["variante_nur_grv"]["rentner"]["fuenftel"][1]["mittel_eur"]
    woche = lambda eur: round(-eur / netto_std / (S["wochen_jahr"] / 12), 1)
    hh = dict(netto_je_stunde_eur=round(netto_std, 2), fuenftel2_verlust_eur=f2, stunden_woche_ausgleich=woche(f2),
              fuenftel2_nur_grv_verlust_eur=f2g, stunden_woche_ausgleich_nur_grv=woche(f2g))
    # Boden: was von 8 Stunden je Woche bleibt
    Bo = P["boden"]
    brutto_monat = brutto_person / 12
    heute = min(Bo["heute_frei_anteil"] * brutto_monat, Bo["heute_frei_deckel"])
    stand_d = (1 - Bo["stand_d_rentner_anrechnung"]) * brutto_monat
    stand_d_alt = (1 - Bo.get("stand_d_rentner_anrechnung_bis_v54", 1.0)) * brutto_monat
    halb = (1 - Bo["stand_d_erwerb_anrechnung"]) * brutto_monat
    boden = dict(brutto_monat_eur=round(brutto_monat), heute_bleibt_eur=round(heute), stand_d_rentner_bleibt_eur=round(stand_d), stand_d_rentner_bis_v54_bleibt_eur=round(stand_d_alt),
                 halbanrechnung_bleibt_eur=round(halb),
                 effektive_belastung_pct=dict(heute=round((1 - heute / brutto_monat) * 100), stand_d_rentner=round(Bo["stand_d_rentner_anrechnung"] * 100), stand_d_rentner_bis_v54=100, halbanrechnung=50))
    kosten_halb = Bo["rentner_am_boden_mio"] * Bo["anteil_mit_arbeit"] * halb * 12 / 1000
    boden["kosten_halbanrechnung_mrd_jahr_ueberschlag"] = round(kosten_halb, 2)
    # Grenzbelastung des ersten Euros je Monatseinkommen (Person) in Stand D
    grenz = {str(m): round((tarif(12 * m + 100) - tarif(12 * m)) / 100 * 100, 0) for m in (900, 1200, 1600, 2000, 2500)}
    E = dict(version=P["version"], status="Prüfrechnung (Szenarien mit Annahmen, keine Prognose)", kaufkraft=2026,
             quote_70_74_heute_pct=round(q70 * 100, 1), stunden_jahr_person=std_jahr, brutto_jahr_person_eur=round(brutto_person),
             abgabe_anteil_stand_d=round(abgabe, 3), szenarien=sz, haushalte=hh, boden=boden, grenzsatz_stand_d_pct_nach_monatseinkommen=grenz,
             vergleich=dict(aktivrente_vza_bertelsmann=33000, aktivrente_kosten_mrd=0.89,
                            hinweis="Aktivrente: Befragung im Auftrag der Bertelsmann Stiftung (bis zu +10 % Arbeitsvolumen der 66–70-Jährigen ≈ 33.000 Vollzeitstellen); Steuermindereinnahmen 890 Mio. € je Jahr (BT-Drs. 21/2673)"))
    (AGG / "arbeit_im_alter.json").write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding="utf-8")
    for k, v in sz.items():
        print(k, v)
    print("Haushalte", hh)
    print("Boden", boden)
    print("Grenzsatz", grenz, "Abgabe", round(abgabe, 3), "q70", round(q70, 3))


if __name__ == "__main__":
    main()
