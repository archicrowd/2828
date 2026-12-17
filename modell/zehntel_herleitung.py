#!/usr/bin/env python3
"""Herleitung des Zehntels für Altaufgaben und Gesamtrechnung zu B2 (Logbuch v4.109). Prüfrechnung, ändert die geltende Rechnung nicht.

A  Innere Herleitung: Welcher Anteil der Steuern trägt die Altlast nach B2 gleichmäßig (fester Anteil) bis zur Frist auf 60 % BIP?
   Fristen 50/70/97 Jahre, Fondszins 2,0/2,45/3,0 %, politischer Anteil 25/31/35 %. Dazu der Barwert der Altlast in % BIP und in Jahressteuern.
B  Spielraum unter dem Zehntel für das Grundsystem (Brücke E25).
C  R32: Aufstockung der Rentnerhaushalte bis zum Grundauskommen (Mikrosimulation der Rentner), geltend (BS35) gegen B2.
D  Äußere Anker als Vergleich.
Ausgabe: daten/aggregate/zehntel_herleitung.json
"""
import contextlib, importlib.util, io, json, tomllib
from pathlib import Path
import numpy as np

W = Path(__file__).resolve().parent.parent
AGG = W / "daten" / "aggregate"
P = tomllib.loads((W / "modell" / "zehntel_herleitung.toml").read_text(encoding="utf-8"))


def lade(name, datei):
    spec = importlib.util.spec_from_file_location(name, W / "modell" / datei)
    m = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(m)
    return m


RN = lade("rn_z", "rentenanspruch_neustart.py")
NA, AD, ME, DGM = RN.NA, RN.AD, RN.ME, RN.DGM


def main():
    I = P["innen"]
    k0 = AD.kosten_basis()
    u, _ = AD.uebergang(2030)
    ausg = {j: k0[j] + u[j] for j in ME.JAHRE}
    AD.lauf(40, ausg, extra=0.24)
    div28, dy, _ = NA._fang["x"]
    d0 = DGM.ALM.G["schuldenquote_2028"]
    T = I["steuern_pct_bip"]
    g = DGM.ALM.G_NOM
    # A: nötiger fester Anteil je Fall
    tab = []
    for p in I["politischer_anteil"]:
        zs = RN.z_variante(div28, dy, "B2", p)
        for i in I["zinsen"]:
            for bis in I["fristen"]:
                c = NA.bisekt(lambda dk: NA.pfad(lambda j: dk - ausg.get(j, ausg[max(ausg)]), zs, dy, i / 100, d0, bis)[bis] - I["ziel_quote"], 0.0, 12.0, n=40)
                tab.append(dict(politischer_anteil=p, zins=i, frist=bis, dienst_pct_bip=round(c, 2), anteil_steuern_pct=round(c / T * 100, 1)))
        if p == 0.31:
            # Barwert der Altlast 2028 (zum Fondszins 2,45 %, Wachstum wie pfad): Staatsschuld + Altrenten B2 + Altersausgleich/Stundung/Übergang
            v, pv_z, pv_a, pv_t = 1.0, 0.0, 0.0, 0.0
            for t in range(2098 - 2028):
                j = 2029 + t
                w = (1 + dy.get(j, dy[max(dy)])) / (1 + dy.get(j - 1, dy[max(dy)]))
                v *= (1 + g) * w / 1.0245
                pv_z += (zs[t] if t < len(zs) else 0) * v
                pv_a += ausg.get(j, ausg[max(ausg)]) * v
                pv_t += T * v
            barwert = dict(staatsschuld=round(d0, 1), altrenten_b2=round(pv_z, 1), uebergang_r4_stundung=round(pv_a, 1),
                           summe=round(d0 + pv_z + pv_a, 1), rest_2098_60_pct=round(60 * v, 1), steuern_70_jahre=round(pv_t, 1),
                           anteil_gleichmaessig_pct=round((d0 + pv_z + pv_a - 60 * v) / pv_t * 100, 1),
                           in_jahressteuern=round((d0 + pv_z + pv_a) / T, 1))
    zentral = {(r["zins"], r["frist"]): r["anteil_steuern_pct"] for r in tab if r["politischer_anteil"] == 0.31}
    # B: Spielraum unter dem Zehntel (Brücke für das Grundsystem, E25)
    spiel = {f"zins_{i}": round((10.0 - zentral[(i, 2098)]) / 100 * T, 2) for i in I["zinsen"]}
    # C: R32 Mindestrente
    R = P["r32"]
    MD = ME.MD
    MR = MD.MR
    with contextlib.redirect_stdout(io.StringIO()):
        pop = MD.ziehe(MD.P["seeds"][0], MD.P["partner"]["basis_korrelation"])
        w_hh, wr, _ = MD.eiche(*pop)
    rr = pop[1]
    f = MD.P["lohn_2024_2026"]
    wg = MD.P["szenarien"]["basis_weitergabe"]
    def lauf_r(regel):
        alt = MR.H.kuerze
        if regel == "B2":
            MR.H.kuerze = lambda z, satz=None, jahre=None: (1 - R["politischer_anteil"]) * z + 12 * R["dividende_bar_monat"]
        try:
            out = [MR.rechne(r, f, wg, "asid", "voll") for r in rr]
        finally:
            MR.H.kuerze = alt
        return out
    rg, rb = lauf_r("G"), lauf_r("B2")
    wr = np.asarray(wr)
    def summe(xs, k):
        return float(sum(wi * x[k] for wi, x in zip(wr, xs)))
    heute = np.array([x[0] for x in rg]); neu_g = np.array([x[1] for x in rg]); neu_b = np.array([x[1] for x in rb])
    auf_g, auf_b = summe(rg, 2), summe(rb, 2)
    r32 = dict(aufstockung_geltend_mrd=round(auf_g / 1e9, 2), aufstockung_b2_mrd=round(auf_b / 1e9, 2),
               mehr_b2_pct_bip=round((auf_b - auf_g) / 1e9 / R["bip_2028_mrd"] * 100, 3),
               anteil_aufgestockt_geltend_pct=round(float(wr[np.array([x[2] > 0 for x in rg])].sum() / wr.sum() * 100), 1),
               anteil_aufgestockt_b2_pct=round(float(wr[np.array([x[2] > 0 for x in rb])].sum() / wr.sum() * 100), 1),
               mit_mehr_als_heute_geltend_pct=round(float(wr[neu_g > heute].sum() / wr.sum() * 100), 1),
               mit_mehr_als_heute_b2_pct=round(float(wr[neu_b > heute].sum() / wr.sum() * 100), 1),
               mittel_monat_geltend=round(float((wr * (neu_g - heute)).sum() / wr.sum() / 12)),
               mittel_monat_b2=round(float((wr * (neu_b - heute)).sum() / wr.sum() / 12)),
               hinweis="Rentnerhaushalte Deutschland, 2028, Kaufkraft 2026, Steuern und Label wie geltend (Stand C); B2: 69 % der Zusage + Dividende 325 € je Person.")
    A = P["anker"]
    E = dict(version=P["version"], status="Prüfrechnung", noetiger_anteil=tab, barwert_2028_pct_bip=barwert, spielraum_unter_zehntel_pct_bip=spiel, r32=r32,
             anker=dict(A, bundesmittel_rente_anteil_steuern_pct=round(A["bundesmittel_rente_2024_mrd"] / A["steuern_2024_mrd"] * 100, 1)),
             hinweis="Prozent des BIP (Mischland); Anteil der Steuern bei 33,5 % BIP. Altlastendienst weit (Fonds, Altersausgleich, Stundung, Übergang).")
    (AGG / "zehntel_herleitung.json").write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding="utf-8")
    for r in tab:
        print(r)
    print(json.dumps(dict(barwert=barwert, spiel=spiel, r32=r32), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
