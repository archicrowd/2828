#!/usr/bin/env python3
"""Haushalt Deutschland 2028 in Stand D: Flussbild (Einnahmen, Ausgaben, Altlastendienst) und Vorzeichenwechsel der Lasten (Logbuch v5.1.0).

Stand C (haushaltsplan_de.json, Deutschland) plus die Stellschrauben von Stand D: Nicht-Arbeit 40 % (auf Kapitalerträge, Unternehmen, Erbschaft
anteilig), Boden 2 %, Vermögensteuer, CO₂ 150 €/t, Subventionsabbau; Gesundheit digital, Staatsebene. Dividende wie stand_d (bar je Erwachsenem).
Altlastendienst: ein Zehntel (stand_d); Fonds: Altrenten nach B2 für Deutschland (Verhältnis B2/geltend im Klub auf den deutschen Wert),
Altersausgleich, Zinsen auf die übernommene Schuld wie Stand C. Bodenabgabe voll eingeführt (Übergang über den Fonds).
Der Rest der Steuern nach den Ausgaben ist ausgewiesen (Rücklage, Puffer, Ausgleich; Abweichung zur Rechnung im Mischland, R36).
Ausgabe: daten/aggregate/haushaltsplan_d.json
"""
import contextlib, importlib.util, io, json, tomllib
from pathlib import Path

W = Path(__file__).resolve().parent.parent
AGG = W / "daten" / "aggregate"
P = tomllib.loads((W / "modell" / "haushaltsplan_d.toml").read_text(encoding="utf-8"))
C = json.loads((AGG / "haushaltsplan_de.json").read_text(encoding="utf-8"))
SD = json.loads((AGG / "stand_d.json").read_text(encoding="utf-8"))
RN = json.loads((AGG / "rentenanspruch_neustart.json").read_text(encoding="utf-8"))


def lade(name, datei):
    spec = importlib.util.spec_from_file_location(name, W / "modell" / datei)
    m = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(m)
    return m


ME = lade("me_hp", "modell_e.py")
ST = ME.ST
E, A, F = C["einnahmen"], C["ausgaben"], C["fondskonto"]
h = lambda L, s: next(x for x in L if x["position"].startswith(s) or (x.get("nachher_position") or "").startswith(s))
nv = lambda L, s: h(L, s)["nachher_pct_bip"] or 0.0
hv = lambda L, s: h(L, s)["heute_pct_bip"] or 0.0
w = lambda n: ME.SCHRAUBEN[n]["wirkung"][2028]
r2 = lambda x: round(x, 2)


def main():
    # Einnahmen Stand D (DE, 2028, % BIP)
    kap_c = nv(E, "Kapital") + nv(E, "Unternehmen") + nv(E, "Erbschaften")
    f_kap = 1 + w("Kapital 40 %") / kap_c
    ein = dict(einkommen=nv(E, "Einkommen") + nv(E, "Progression"), kapital=nv(E, "Kapital") * f_kap, unternehmen=nv(E, "Unternehmen") * f_kap,
               erbschaft=nv(E, "Erbschaften") * f_kap, konsum=nv(E, "Konsum"), uebrige=nv(E, "Übrige"), co2=nv(E, "CO₂") + ST.P["co2"]["k3_minus_k2_2028"],
               boden=nv(E, "Grundstück") + w("Boden 2.0 %"), vermoegen=nv(E, "Große") + P["vermoegen_mehr_pct_bip"],
               subventionen=nv(E, "Subvention") + w("Subventionen mittel"))
    steuern = sum(ein.values())
    dienst = SD["altlastendienst"]["deckel_pct_bip"]
    # Ausgaben Grundsystem
    a = {x["position"]: x["nachher_pct_bip"] or 0.0 for x in A}
    ges = nv(A, "Gesundheit") - w("Gesundheit digital mittel")
    verw = nv(A, "Allgemeine") - w("Staatsebene digital verschlankt")
    div_c = next(x for x in A if x["position"].startswith("– (neu)") and abs((x["nachher_pct_bip"] or 0) - 4.69) < 0.01)["nachher_pct_bip"]
    div = div_c * SD["grundsystem"]["paket"]["2028"]["bar_erwachsen"] / 232.0                       # Stand C: 232 € bar je Erwachsenem
    regeln = SD["grundsystem"].get("regeln", {}).get("zusatz_ausgaben_pct_bip", 0.0)          # v5.5: E31/E32a (Grundauskommen) im Netz
    ausg = dict(dividende=div, gesundheit=ges, netz=nv(A, "Krankheit") + nv(A, "Arbeitslos") + nv(A, "Familie") + regeln,
                bildung=nv(A, "Schulen") + nv(A, "Hochschulen"), wirtschaft=nv(A, "Wirtschaft") + nv(A, "Umwelt"), verwaltung=verw,
                sicherheit=nv(A, "Verteidigung") + nv(A, "Öffentliche"), kommunal=nv(A, "Wohnen") + nv(A, "Freizeit"))
    rest = steuern - sum(ausg.values())
    # Fonds (Altlastendienst)
    z_g, z_b2 = RN["ergebnis"]["regeln"]["G"]["z_2028"], SD["altlastendienst"]["altrenten_b2_2028_pct_bip"]
    renten = F["ausgaben"][0]["pct_bip"] * z_b2 / z_g + 0.23                                          # + Altersausgleich R4
    zinsen = F["ausgaben"][1]["pct_bip"]
    kredite = renten + zinsen - dienst
    # Vorzeichenwechsel: Quellen der Lasten heute und in Stand D (ohne Gebühren und Kredite; Altlastendienst anteilig auf alle Steuern)
    sv = sum(x["heute_pct_bip"] for x in E if x["gruppe"] == "Sozialbeiträge")
    heute = dict(arbeit=hv(E, "Lohn") + sv, konsum=hv(E, "Mehrwert") + hv(E, "Verbrauch"),
                 kapital_boden_vermoegen=hv(E, "Körperschaft") + hv(E, "Grundsteuer") + hv(E, "Erbschaft"), klima=hv(E, "Emission"))
    neu = dict(arbeit=ein["einkommen"], konsum=ein["konsum"] + ein["uebrige"],
               kapital_boden_vermoegen=ein["kapital"] + ein["unternehmen"] + ein["erbschaft"] + ein["boden"] + ein["vermoegen"],
               klima=ein["co2"] + ein["subventionen"])
    anteil = lambda d: {k: round(v / sum(d.values()) * 100, 1) for k, v in d.items()}
    E_ = dict(version=P["version"], status="Prüfrechnung zur Webseite (Deutschland)",
              einnahmen={k: r2(v) for k, v in ein.items()}, steuern=r2(steuern), altlastendienst=r2(dienst),
              ausgaben={k: r2(v) for k, v in ausg.items()}, rest_ruecklage_ausgleich=r2(rest),
              fonds=dict(renten_b2_und_altersausgleich=r2(renten), zinsen=r2(zinsen), kredite=r2(kredite)),
              summe_konsolidiert=r2(sum(ausg.values()) + rest + renten + zinsen),
              vorzeichen=dict(heute_pct_bip={k: r2(v) for k, v in heute.items()}, neu_pct_bip={k: r2(v) for k, v in neu.items()},
                              heute_anteil_pct=anteil(heute), neu_anteil_pct=anteil(neu)),
              heute=dict(summe_ausgaben=C["summen"]["ausgaben_heute_pct"]),
              hinweis="Deutschland, 2028, % BIP. Der Rest nach den Ausgaben (Rücklage, Puffer, Ausgleich der Lenkungsabgaben) weicht von der Rechnung "
                      "im Mischland ab, in der das Grundsystem 2028 kaum Überschuss hat (R36). Zuordnung zu Arbeit: Einkommensteuer und alle "
                      "Sozialbeiträge (Annahme).")
    (AGG / "haushaltsplan_d.json").write_text(json.dumps(E_, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(E_, ensure_ascii=False, indent=0)[:2500])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
