#!/usr/bin/env python3
"""Stand D – geltende Rechnung ab Version 5.0. Grundsystem und Altlastendienst getrennt.

Grundsystem: Modell E mit V2 (Nicht-Arbeit 40 %, Vermögensteuer 1,5 % ab 1 Mio. €), ohne Altlastenzuschlag. Die Dividende ist der größte feste
Anteil des Grundbedarfs, den das Grundsystem trägt, ohne dass die Rücklage unter null fällt; die Fortschrittsregel hebt ihn an.
Altlastendienst: höchstens ein Zehntel der Steuern; Staatsschuld 2028, Beitragsansprüche nach B2 (Anteilsrente q), Altersausgleich, Stundung,
Übergang der Bodenabgabe. Haushalte: Mikrosimulation mit Dividende, Zuschlag ein Zehntel, CO₂, Boden und B2 für Rentner.
Ausgabe: daten/aggregate/stand_d.json
"""
import contextlib, math, importlib.util, io, json, tomllib
from pathlib import Path

W = Path(__file__).resolve().parent.parent
AGG = W / "daten" / "aggregate"
P = tomllib.loads((W / "modell" / "stand_d.toml").read_text(encoding="utf-8"))


def lade(name, datei):
    spec = importlib.util.spec_from_file_location(name, W / "modell" / datei)
    m = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(m)
    return m


RN = lade("rn_d", "rentenanspruch_neustart.py")
NA, AD, ME, DGM = RN.NA, RN.AD, RN.ME, RN.DGM
ST, QO = ME.ST, ME.QO
CB = lade("cb_d", "co2_boden_haushalte.py")
G = P["grundsystem"]
A_ = P["altlastendienst"]
JAHRE_AUSWEIS = ["2028", "2030", "2035", "2040", "2045", "2050", "2055", "2060"]


R_ = G.get("regeln", {})
ZUSATZ = sum(R_.get("kosten_mrd", {}).values()) / P["bip_2028_mrd"] * 100     # v5.5: Regeln E31/E32 im Grundsystem (% BIP)


def grund(a, ent, x, ks, stress=None):
    st = dict(anteil_fest=a, ausgaben={j: ent - x + ZUSATZ for j in ME.JAHRE}, kapital_satz=float(ks))
    st.update(stress or {})
    return ME.rechne(st)


def ent_von(a, div28, dy):
    c, _ = NA._orig(div28 * a * 3, dy)
    return QO.FONDS * (1 - c / ST.C_G)


def main():
    ks, x = G["nicht_arbeit_satz"], G["vermoegen"]["mehr_pct_bip"]
    # 1 Grundsystem: tragbarer Anteil (Fixpunkt über den Zuschlagsanteil, der heute an die Dividende geht)
    e = grund(1 / 3, 2.38, x, ks)
    div28, dy, _ = NA._fang["x"]
    a = e["anteil_tragbar_pct"] / 100
    for _ in range(4):
        ent = ent_von(a, div28, dy)
        a = grund(1 / 3, ent, x, ks)["anteil_tragbar_pct"] / 100
    a_fest = int(a * 1000) / 1000
    while True:
        e = grund(a_fest, ent, x, ks)
        if e["ruecklage_min_pct_bip"] >= 0:
            break
        a_fest -= G["schritt_anteil"] / 100
    div28, dy, _ = NA._fang["x"]
    paket = {j: e["paket"][j] for j in JAHRE_AUSWEIS if j in e["paket"]}
    drittel = next((f["jahr"] for f in e["fortschritt"] if f["anteil_pct"] >= 33.3), None)
    e_diw = grund(a_fest, ent, G["vermoegen"]["mehr_pct_bip_diw"], ks)
    e_ohne_ki = grund(a_fest, ent, x, ks, dict(ki_pp=0.0))
    # Steuern Stand D 2028 (% BIP)
    with contextlib.redirect_stdout(io.StringIO()):
        k38 = ST.kapital(38)[0]
        k_mehr = ST.kapital(ks)[0] - k38
    steuern = 31.17 + sum(ME.SCHRAUBEN[n]["wirkung"][2028] for n in ("Boden 2.0 %", "Kapital 38 %", "Subventionen mittel")) + ST.P["co2"]["k3_minus_k2_2028"] + k_mehr + x
    # 2 Altlastendienst
    deckel = A_["deckel_anteil_steuern"] * steuern
    k0 = AD.kosten_basis()
    u, ueb = AD.uebergang(2030)
    ub = A_.get("ueberleben", {"0": 1.0})
    ub_t = sorted((int(k), v) for k, v in ub.items())
    import numpy as _np
    bs = lambda j: A_.get("besitzstand_boden_mrd", 0.0) / P["bip_2028_mrd"] * 100 * float(_np.interp(j - P["jahr"], [x_ for x_, _ in ub_t], [v for _, v in ub_t]))
    uebergang = {j: k0[j] + u[j] + bs(j) for j in ME.JAHRE}            # Altersausgleich R4, Stundung, Übergangskredit (u < 0: Fonds deckt); v5.5: Besitzstand am Boden (E32b)
    cw = lambda j: deckel - uebergang.get(j, uebergang[max(uebergang)])
    d0 = DGM.ALM.G["schuldenquote_2028"]
    p = A_["politischer_anteil"]

    def pfad(q, zins, d=None):
        return NA.pfad(cw, RN.z_variante(div28, dy, "B2", p, q), dy, zins / 100, d0 if d is None else d, 2200)

    def quote(zins, d=None):
        if pfad(1.0, zins, d)[A_["ziel_jahr"]] <= A_["ziel_quote"]:
            return 1.0
        # Korrektur 101 (v5.5): abrunden statt runden, damit die gerundete Quote das Ziel (60 % bis 2098) nicht verfehlt
        return math.floor((1 - NA.bisekt(lambda y: pfad(1 - y, zins, d)[A_["ziel_jahr"]] - A_["ziel_quote"], 0.0, 1.0, n=30)) * 1000) / 1000
    q = quote(A_["fondszins"])
    pf = pfad(q, A_["fondszins"])
    zs = RN.z_variante(div28, dy, "B2", p, q)
    alt = dict(deckel_pct_bip=round(deckel, 2), steuern_pct_bip=round(steuern, 2), staatsschuld_2028_pct_bip=d0,
               altrenten_b2_2028_pct_bip=round(zs[0], 2), altrenten_b2_2045_pct_bip=round(zs[17], 2), altrenten_b2_2060_pct_bip=round(zs[32], 2),
               uebergang_2028_pct_bip=round(uebergang[2028], 2), uebergang_2035_pct_bip=round(uebergang[2035], 2), uebergangskredit=ueb,
               anteilsrente_q=q, anteilsrente_q_zinsregel=quote(A_["zinsregel"]), anteilsrente_q_zins_3=quote(3.0),
               fondsschuld={str(j): round(pf[j]) for j in (2030, 2040, 2050, 2060, 2070, 2080, 2090, 2098)},
               unter_60=next((j for j, v in pf.items() if v <= 60), None), spitze=round(max(pf.values())),
               spitze_jahr=max(pf, key=pf.get), getilgt=next((j for j, v in pf.items() if v <= 0), None), begriff=A_["begriff"],
               besitzstand_boden_2028_pct_bip=round(bs(P["jahr"]), 3),
               anteilsrente_q_bei_hoeherer_altschuld={f"plus_{int(s_)}_punkte": quote(A_["fondszins"], d0 + s_) for s_ in A_.get("schuld_empfindlichkeit", [])})
    # 3 Haushalte (Mikrosimulation): Dividende des Grundsystems, Zuschlag ein Zehntel statt des alten Zuschlags, B2 für Rentner
    D = ME.ziel_eur(P["jahr"], a_fest)
    f = A_["deckel_anteil_steuern"] / (QO.FONDS / 31.22)
    bar = D * ME.TOPF
    kz = lambda z, satz=None, jahre=None: (1 - p) * q * z + 12 * bar
    regel_r = {"anrechnung_arbeit": R_["rentner_anrechnung_arbeit"]} if "rentner_anrechnung_arbeit" in R_ else None
    hh = CB.main(a=a_fest, D=D, f=f, kuerze=kz, nur_haushalte=True, rentner_regel=regel_r, co2_grundbedarf=R_.get("co2_im_grundbedarf", False))
    # 4 Gesamtlast
    last = dict(steuern_grundsystem=round(steuern, 2), altlastendienst=round(deckel, 2), vorsorge=P["vorsorge"]["pflicht_pct_bip"],
                zusammen=round(steuern + deckel + P["vorsorge"]["pflicht_pct_bip"], 1))
    E = dict(version=P["version"], status="geltend (Stand D)", parameter=dict(grundsystem=G, altlastendienst=A_),
             grundsystem=dict(regeln=dict(zusatz_ausgaben_pct_bip=round(ZUSATZ, 3), co2_grundbedarf_mrd_mikro=hh.get("co2_grundbedarf_mrd"),
                                          hinweis="E31/E32a einheitlich im Grundsystem; Rentnerboden in der Haushaltsrechnung weiter auf heutiger Grundsicherung = Besitzstand E32b (Beispiel Deutschland, aus dem Deckel)"),
                              anteil_fest_pct=round(a_fest * 100, 1), anteil_tragbar_pct=round(a * 100, 1), zuschlagsanteil_abgezogen_pct_bip=round(ent, 2),
                              drittel_erreicht=drittel, fortschritt=[(f_["jahr"], f_["anteil_pct"]) for f_ in e["fortschritt"]],
                              ruecklage_min_pct_bip=e["ruecklage_min_pct_bip"], ruecklage_max_pct_bip=e["ruecklage_max_pct_bip"],
                              paket={j: {k: v for k, v in x_.items() if k in ("anteil_grundbedarf_pct", "bar_erwachsen", "bar_kind", "netz_x_je_einwohner", "gesamt_erwachsen", "gesamt_kind", "halber_grundbedarf")} for j, x_ in paket.items()},
                              dynamik={j: e["dynamik"][j]["bip_pct"] for j in JAHRE_AUSWEIS if j in e["dynamik"]},
                              dynamik_2045_kanaele=e["dynamik"]["2045"]["kanaele"],
                              mit_diw_vermoegen=dict(anteil_tragbar_pct=e_diw["anteil_tragbar_pct"]),
                              ohne_ki=dict(anteil_tragbar_pct=e_ohne_ki["anteil_tragbar_pct"], ruecklage_min_pct_bip=e_ohne_ki["ruecklage_min_pct_bip"],   # Korrektur 103
                                           drittel_erreicht=next((f_["jahr"] for f_ in e_ohne_ki["fortschritt"] if f_["anteil_pct"] >= 33.3), None),
                                           anteil_2060=e_ohne_ki["paket"].get("2060", {}).get("anteil_grundbedarf_pct"))),
             altlastendienst=alt, haushalte=hh, gesamtlast_pct_bip=last,
             hinweis="Prozent des BIP; Euro je Monat, 2028, Kaufkraft 2026, Deutschland (Ausgaben im Mischland der zehn Staaten). Haushalte mit dem Steuersystem "
                     "der Mikrosimulation (Satz auf Kapitaleinkommen und Vermögensteuer der Haushalte nicht enthalten). Altlastendienst ohne Zinsverzicht "
                     "der Kreditgeber (vorsichtig); mit Zinsregel steigt die Anteilsrente.")
    (AGG / "stand_d.json").write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: E[k] for k in ("grundsystem", "altlastendienst", "gesamtlast_pct_bip")}, ensure_ascii=False)[:3500])
    print({k: hh[k] for k in hh if k not in ("faelle", "co2_dezile")})
    print({k: {x_: v[x_] for x_ in ("gesamt", "erwerbsalter", "rentner")} for k, v in hh["faelle"].items()})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
