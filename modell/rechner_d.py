#!/usr/bin/env python3
"""Einkommensrechner der Webseite auf Stand D (Logbuch v5.7.0).

Der Rechner der Seite (Formel wie mikro_de.neu, im Browser gerechnet) erhält die Werte von Stand D:
  - Dividende je Erwachsenem vor Kinderanteil, 2028 bis 2060 (fester Anteil nach der Fortschrittsregel, Kaufkraft 2026);
  - Zuschlag für den Altlastendienst (ein Zehntel der Steuern; Faktor f wie in stand_d auf den Zuschlag des Haushaltsmodells);
  - CO₂-Mehrkosten: direkt nach Fünftel des Äquivalenzeinkommens heute, indirekt je Euro Konsum (wie co2_boden_haushalte);
    Haushalte mit Aufstockung erhalten sie im Grundbedarf ersetzt (E31);
  - Wohnen: Mieter sparen die heutige Umlage der Grundsteuer; Eigentümer zahlen die Bodenabgabe (Bodenwert ∝ Äquivalenzeinkommen^0,5).
Gegenprobe: dieselbe Formel in Python gegen mikro_de.neu für Beispielhaushalte (ohne CO₂ und Boden, die das Haushaltsmodell getrennt rechnet).
Ausgabe: daten/aggregate/rechner_d.json
"""
import contextlib, importlib.util, io, json, tomllib
from pathlib import Path
import numpy as np

W = Path(__file__).resolve().parent.parent
AGG = W / "daten" / "aggregate"
P = tomllib.loads((W / "modell" / "rechner_d.toml").read_text(encoding="utf-8"))
SDP = tomllib.loads((W / "modell" / "stand_d.toml").read_text(encoding="utf-8"))
SD = json.loads((AGG / "stand_d.json").read_text(encoding="utf-8"))


def lade(name, datei):
    spec = importlib.util.spec_from_file_location(name, W / "modell" / datei)
    m = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(m)
    return m


def formel_seite(R, b, e, k, DIV, ZU):
    """Formel des Rechners der Seite (neuR, Regime 2028), ohne CO₂ und Boden; ohne Mehrwertsteuer nach Einkommen (wie bisher)."""
    D_ = R["deckel_lohn"]
    c = R["beitrag"]["2028"]
    ag = c[0] * min(b, D_, R["bbg_kv"]) + c[1] * min(b, D_, R["bbg_rv"])
    g = R["stufen"] + [float("inf")]
    def est(x):
        s_, u = 0.0, 0.0
        for gi, sa in zip(g, R["saetze"]):
            if x > u:
                s_ += (min(x, gi) - u) * sa / 100
            u = gi
        return s_
    def kq(n):
        pk = R["kq"]
        if n <= pk[0][0]:
            return pk[0][1]
        for (a_, x), (b_, y) in zip(pk, pk[1:]):
            if n <= b_:
                return x + (y - x) * (n - a_) / (b_ - a_)
        return pk[-1][1]
    EFF = R["eff"][0]
    brutto = b + R["weitergabe"] * ag
    st = est(brutto + DIV) + (e - 1) * est(DIV)
    div = DIV * e + k * DIV * 0.8
    netto = brutto - st + div
    konsum = kq(netto) * netto
    mm = konsum * ((1 + EFF / 100) / (1 + R["eff_alt"] / 100) - 1)
    mb = konsum * EFF / (100 + EFF)
    x = netto - mm - ZU / 100 * (st + mb)
    F = 12420.0 * (1 + 0.5 * (e - 1) + 0.55 * k)
    auf = max(0.0, F - div - 0.5 * max(0.0, x - div))
    return x + auf - R["vorsorge"] * b


def main():
    CB = lade("cb_rd", "co2_boden_haushalte.py")
    ME, QO, MD, S38 = CB.ME, CB.QO, CB.MD, CB.S38
    a = SD["grundsystem"]["anteil_fest_pct"] / 100
    A_ = SDP["altlastendienst"]
    RG = SDP["grundsystem"]["regeln"]
    D = ME.ziel_eur(SDP["jahr"], a)
    f = A_["deckel_anteil_steuern"] / (QO.FONDS / 31.22)
    bar = D * ME.TOPF
    kz = lambda z, satz=None, jahre=None: (1 - A_["politischer_anteil"]) * SD["altlastendienst"]["anteilsrente_q"] * z + 12 * bar
    with contextlib.redirect_stdout(io.StringIO()):
        Z = CB.main(a=a, D=D, f=f, kuerze=kz, nur_haushalte=True, zeilen=True,
                    rentner_regel={"anrechnung_arbeit": RG["rentner_anrechnung_arbeit"]}, co2_grundbedarf=RG["co2_im_grundbedarf"])
    w, aeq, quint = Z["w"], Z["aeq"], Z["quint"]
    # CO₂ direkt je Fünftel (Haushalt, €/Jahr), Grenzen des Äquivalenzeinkommens heute
    dir_q = [float((w[quint == q] * Z["co2_dir"][quint == q]).sum() / w[quint == q].sum()) for q in range(5)]
    grenzen = [float(aeq[quint == q].min()) for q in range(1, 5)]
    ind_satz = float((w * Z["co2_ind"]).sum() / (w * Z["kons"]).sum())
    # Boden: Eigentümer c·aeq^0,5 (Mehr je Jahr), Mieter sparen die heutige Umlage
    el = CB.P["boden"]["bodenwert_elastizitaet"]
    eig = Z["boden_eig"] > 0
    c_boden = float(np.median(Z["boden_eig"][eig] / np.power(np.maximum(aeq[eig], 1.0), el)))
    mieter = float(Z["mieter_heute"])
    # Zuschlag und Dividende wie im Haushaltsmodell
    with contextlib.redirect_stdout(io.StringIO()):
        S38.setze(D, f, 1.0)
    try:
        zu, div_md = float(MD.ZU), float(MD.DIV)
        # Gegenprobe: Formel der Seite (ohne Mehrwertsteuer nach Einkommen) gegen mikro_de.neu
        R = json.loads((AGG / "haushalte33_raster.json").read_text(encoding="utf-8"))["rechner"]
        probe = []
        for b, e, k in P["haushalte_beispiel"]:
            hh = dict(erw=[(float(b), "vz")] + [(0.0, "ohne")] * (e - 1), kind=k, vkind=None, paar=e == 2)
            n_md = MD.neu(hh, MD.HL.P["weitergabe"])[0]
            n_js = formel_seite(R, b, e, k, div_md, zu)
            probe.append(dict(brutto=b, erw=e, kind=k, mikro_de_neu=round(n_md), formel_seite=round(n_js), abweichung_pct=round((n_js / n_md - 1) * 100, 2)))
    finally:
        with contextlib.redirect_stdout(io.StringIO()):
            S38.setze()
    # Dividendenpfad (vor Kinderanteil, wie D.rr.div der Seite: Monat je Erwachsenem, × Topf = Baranteil)
    fs = dict((int(j), v) for j, v in SD["grundsystem"]["fortschritt"])
    js = sorted(fs)
    jahre = list(range(P["jahre"][0], P["jahre"][1] + 1))
    a0 = SD["grundsystem"]["anteil_fest_pct"]
    div = [round(D * float(np.interp(j, js, [fs[x] for x in js])) / a0, 2) for j in jahre]
    E = dict(version=P["version"], status="Werte für den Rechner der Seite (Stand D)", kaufkraft=2026, jahre=jahre, div=div, topf=ME.TOPF,
             zuschlag_pct=round(zu, 3), div_mikro_de=round(div_md, 2),
             co2=dict(direkt_je_fuenftel_eur=[round(x) for x in dir_q], grenzen_aeq=[round(x) for x in grenzen], indirekt_je_euro_konsum=round(ind_satz, 5)),
             boden=dict(eigentuemer_faktor=round(c_boden, 4), elastizitaet=el, mieter_vorteil_eur=round(mieter)),
             gegenprobe=probe)
    (AGG / "rechner_d.json").write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(E, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    main()
