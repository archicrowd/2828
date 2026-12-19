#!/usr/bin/env python3
"""Treffgenauigkeit der Haushaltsrechnung in Stand D (Logbuch v5.2.0). Prüfrechnung.

Frage der Initiative (18.12.2026): Warum gewinnt das unterste Einkommenszehntel im Mittel nur rund 1 €, warum verlieren die meisten Rentner,
und bildet die Mikrosimulation diese Haushalte treffgenau genug ab?
Zerlegt wird der geltende Fall von Stand D („E mit CO₂ und Boden, Stundung ab 65, keine Umlage“) mit denselben Eingaben wie stand_d.py:
  1. Zehntel 1: Zusammensetzung nach Status, Anteil mit Aufstockung heute und neu, Mehr je Gruppe; Beitrag von CO₂ und Bodenabgabe.
  2. Rentner: Zerlegung des Mittels in Rückgabe nach B2, Dividende, Altersausgleich, Steuern/Label (Rest), CO₂, Boden; Verlust nach Rentenhöhe.
  3. Drei gezielte Hebel (Prüfrechnung, nicht beschlossen): Grundbedarf um die CO₂-Mehrkosten anheben; Besitzstand für Bestandsrentner;
     Rentner am Boden. Kosten je Jahr in Mrd. € (2028, Kaufkraft 2026).
Ausgabe: daten/aggregate/treffgenauigkeit.json
"""
import contextlib, importlib.util, io, json, tomllib
from pathlib import Path
import numpy as np

W = Path(__file__).resolve().parent.parent
AGG = W / "daten" / "aggregate"
P = tomllib.loads((W / "modell" / "treffgenauigkeit.toml").read_text(encoding="utf-8"))
SDP = tomllib.loads((W / "modell" / "stand_d.toml").read_text(encoding="utf-8"))
SD = json.loads((AGG / "stand_d.json").read_text(encoding="utf-8"))


def lade(name, datei):
    spec = importlib.util.spec_from_file_location(name, W / "modell" / datei)
    m = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(m)
    return m


CB = lade("cb_t", "co2_boden_haushalte.py")
ME, QO = CB.ME, CB.QO


def main(nur_grv=False):
    MR = CB.MD.MR
    alt_anteile = MR.ANTEILE
    if nur_grv:
        MR.ANTEILE = MR.NUR_GRV                                   # obere Schranke: alle Alterseinkommen als GRV-Rente (kleine Renten näherungsweise)
    try:
        return _main(nur_grv)
    finally:
        MR.ANTEILE = alt_anteile


def _main(nur_grv):
    a = SD["grundsystem"]["anteil_fest_pct"] / 100
    A_ = SDP["altlastendienst"]
    p, q = A_["politischer_anteil"], SD["altlastendienst"]["anteilsrente_q"]
    D = ME.ziel_eur(SDP["jahr"], a)
    f = A_["deckel_anteil_steuern"] / (QO.FONDS / 31.22)
    bar = D * ME.TOPF
    kz = lambda z, satz=None, jahre=None: (1 - p) * q * z + 12 * bar
    with contextlib.redirect_stdout(io.StringIO()):
        RG = SDP["grundsystem"].get("regeln", {})                    # v5.5: dieselben Regeln wie stand_d (E31, E32a)
        Z = CB.main(a=a, D=D, f=f, kuerze=kz, nur_haushalte=True, zeilen=True,
                    rentner_regel={"anrechnung_arbeit": RG["rentner_anrechnung_arbeit"]} if "rentner_anrechnung_arbeit" in RG else None,
                    co2_grundbedarf=RG.get("co2_im_grundbedarf", False))
    w, p_own, rent, dez = Z["w"], Z["p_own"], Z["rent"], Z["dez"]
    y0, y1, co2, r4 = Z["y0"], Z["y1"], Z["co2"], Z["r4"]
    status = np.array(Z["status"])
    n = len(w)
    # Eigentümer- und Mieterfall wie in co2_boden_haushalte.auswertung (Stundung ab 65, keine Umlage)
    Wt = np.concatenate([w * p_own, w * (1 - p_own)])
    boden = np.concatenate([Z["boden_eig"] + Z["boden_verm"], np.full(n, -Z["mieter_heute"]) + Z["boden_verm"]])
    dup = lambda x: np.concatenate([x, x])
    d = (dup(y1) + dup(r4) - dup(co2) - boden - dup(y0)) / 12
    R, DZ, ST = dup(rent), dup(dez), dup(status)
    AUF0 = dup((Z["bg_heute"] > 0) | (Z["gs_heute"] > 0)); AUF1 = dup(Z["auf_neu"] > 0)
    EIG = np.concatenate([np.ones(n, bool), np.zeros(n, bool)])
    g = P["schwellen"]["gleich_eur_monat"]

    def st(m, x=d):
        s = Wt[m].sum()
        return dict(anteil_pct=None, mit_mehr_pct=round(float(Wt[m & (x > 0)].sum() / s * 100), 1),
                    etwa_gleich_pct=round(float(Wt[m & (abs(x) < g)].sum() / s * 100), 1),
                    weniger_pct=round(float(Wt[m & (x <= -g)].sum() / s * 100), 1),
                    mittel_eur=round(float((Wt[m] * x[m]).sum() / s)), haushalte_mio=round(float(s / 1e6), 2))

    gesamt = st(np.ones(2 * n, bool))
    # Gegenprobe gegen stand_d.json
    soll = SD["haushalte"]["faelle"]["E mit CO₂ und Boden (Stundung ab 65, keine Umlage)"]["gesamt"]
    assert nur_grv or abs(gesamt["mittel_eur"] - soll["mittel_eur"]) <= 1 and abs(gesamt["mit_mehr_pct"] - soll["mit_mehr_pct"]) <= 0.2, (gesamt, soll)

    # 1 Zehntel 1
    d1 = DZ == 0
    gruppen = {}
    for s in sorted(set(status)):
        m = d1 & (ST == s)
        if Wt[m].sum() > 0:
            x = st(m); x["anteil_pct"] = round(float(Wt[m].sum() / Wt[d1].sum() * 100), 1); gruppen[s] = x
    co2_d1 = float((Wt[d1] * dup(co2)[d1]).sum() / Wt[d1].sum() / 12)
    boden_d1 = float((Wt[d1] * boden[d1]).sum() / Wt[d1].sum() / 12)
    z1 = dict(gesamt=st(d1), gruppen=gruppen,
              aufstockung_heute_pct=round(float(Wt[d1 & AUF0].sum() / Wt[d1].sum() * 100), 1),
              aufstockung_neu_pct=round(float(Wt[d1 & AUF1].sum() / Wt[d1].sum() * 100), 1),
              mit_aufstockung_neu=st(d1 & AUF1), ohne_aufstockung_neu=st(d1 & ~AUF1),
              co2_eur_monat=round(co2_d1), boden_eur_monat=round(boden_d1),
              mittel_ohne_co2_eur=round(float((Wt[d1] * (d + dup(co2) / 12)[d1]).sum() / Wt[d1].sum())))

    # 2 Rentner: Zerlegung je Haushalt (Jahr → Monat)
    rz = {}
    zr = rent
    if zr.any():
        pv = Z["p"]
        div_r = 12 * bar * pv                                         # Dividende (in kz enthalten, je Person)
        heute = y0
        neu_ohne_div = y1 - div_r
        ww = lambda x, m: float((w[m] * x[m]).sum() / w[m].sum() / 12)
        rz = dict(mittel_eur=st(R)["mittel_eur"], mit_mehr_pct=st(R)["mit_mehr_pct"],
                  heute_netto_eur=round(ww(heute, zr)), neu_ohne_dividende_eur=round(ww(neu_ohne_div, zr)),
                  dividende_eur=round(ww(div_r, zr)), altersausgleich_eur=round(ww(r4, zr)), co2_eur=round(ww(co2, zr)),
                  boden_eur=round(float((Wt[R] * boden[R]).sum() / Wt[R].sum() / 12)),
                  aufstockung_neu_pct=round(float(Wt[R & AUF1].sum() / Wt[R].sum() * 100), 1),
                  eigentuemer=st(R & EIG), mieter=st(R & ~EIG))
        # nach Rentenhöhe heute (Fünftel der Rentnerhaushalte nach Netto heute)
        o = np.argsort(y0[zr]); c = np.cumsum(w[zr][o]) / w[zr].sum(); fz = np.empty(zr.sum(), int); fz[o] = np.minimum((c * 5).astype(int), 4)
        F = np.full(n, -1); F[np.where(zr)[0]] = fz; FF = dup(F)
        rz["fuenftel"] = [dict(fuenftel=i + 1, netto_heute_eur=round(ww(y0, F == i)), **st(R & (FF == i))) for i in range(5)]
        # Verluste insgesamt (Summe der Minderbeträge der Rentnerhaushalte mit weniger)
        neg = R & (d < 0)
        rz["verlust_summe_mrd_jahr"] = round(float((Wt[neg] * -d[neg]).sum() * 12 / 1e9), 1)
        rz["verlierer_haushalte_mio"] = round(float(Wt[neg].sum() / 1e6), 2)

    # 3 Hebel (Prüfrechnung)
    hebel = {}
    # H1: Grundbedarf um die CO₂-Mehrkosten anheben (nur wer neu aufgestockt wird, erhält sie voll ersetzt)
    m = AUF1
    k1 = float((Wt[m] * dup(co2)[m]).sum() / 1e9)
    d_h1 = d + np.where(AUF1, dup(co2) / 12, 0.0)
    hebel["H1_grundbedarf_co2"] = dict(hinweis="seit v5.5 im Grundsystem (E31); Kosten hier deshalb 0, siehe stand_d.json grundsystem.regeln", kosten_mrd_jahr=round(k1, 1), zehntel1=st(d1, d_h1), gesamt=st(np.ones(2 * n, bool), d_h1), rentner=st(R, d_h1))
    # H2: Besitzstand für Bestandsrentner: kein Rentnerhaushalt unter sein heutiges Netto (Ausgleich der Differenz)
    k2 = float((Wt[R & (d < 0)] * -d[R & (d < 0)]).sum() * 12 / 1e9)
    d_h2 = np.where(R & (d < 0), 0.0, d)
    hebel["H2_besitzstand_rentner"] = dict(kosten_mrd_jahr_start=round(k2, 1), rentner=st(R, d_h2), gesamt=st(np.ones(2 * n, bool), d_h2))
    # H3: Besitzstand nur bis zum Median der Rentnernetto heute (Schutz der unteren Hälfte), darüber Verlust bleibt
    med = float(np.median(np.repeat(y0[zr], 1))) if zr.any() else 0.0
    o = np.argsort(y0[zr]); c = np.cumsum(w[zr][o]) / w[zr].sum(); med = float(y0[zr][o][np.searchsorted(c, 0.5)])
    unten = dup(rent & (y0 <= med))
    d_h3 = np.where(unten & (d < 0), 0.0, d)
    k3 = float((Wt[unten & (d < 0)] * -d[unten & (d < 0)]).sum() * 12 / 1e9)
    hebel["H3_besitzstand_untere_haelfte"] = dict(median_netto_eur_monat=round(med / 12), kosten_mrd_jahr_start=round(k3, 1), rentner=st(R, d_h3), gesamt=st(np.ones(2 * n, bool), d_h3))
    d_h13 = np.where(unten & (d_h1 < 0), 0.0, d_h1)
    hebel["H1_und_H3"] = dict(kosten_mrd_jahr_start=round(k1 + float((Wt[unten & (d_h1 < 0)] * -d_h1[unten & (d_h1 < 0)]).sum() * 12 / 1e9), 1),
                             zehntel1=st(d1, d_h13), rentner=st(R, d_h13), gesamt=st(np.ones(2 * n, bool), d_h13),
                             dezile=[st(DZ == i, d_h13)["mittel_eur"] for i in range(10)])

    # H0: Grundauskommen der Erwerbshaushalte mindestens auf heutigem Bürgergeldniveau (wie bei Rentnern die heutige Grundsicherung):
    # wer heute Bürgergeld bezieht und neu aufgestockt wird, fällt vor CO₂ und Boden nicht unter das heutige Einkommen
    BG = dup(Z["bg_heute"] > 0)
    d_vor = (dup(y1) + dup(r4) - dup(y0)) / 12
    lift = np.where(BG & AUF1 & ~R & (d_vor < 0), -d_vor, 0.0)
    k0 = float((Wt * lift).sum() * 12 / 1e9)
    d_h0 = d + lift
    hebel["H0_boden_mindestens_heute"] = dict(hinweis="seit v5.4 (E31 neu) nationale Option, nicht Grundsystem", kosten_mrd_jahr=round(k0, 1), zehntel1=st(d1, d_h0), gesamt=st(np.ones(2 * n, bool), d_h0),
                                              betroffene_haushalte_mio=round(float(Wt[lift > 0].sum() / 1e6), 2))
    d_h01 = d_h0 + np.where(AUF1, dup(co2) / 12, 0.0)
    d_h013 = np.where(unten & (d_h01 < 0), 0.0, d_h01)
    k013 = k0 + k1 + float((Wt[unten & (d_h01 < 0)] * -d_h01[unten & (d_h01 < 0)]).sum() * 12 / 1e9)
    hebel["H0_H1_H3"] = dict(kosten_mrd_jahr_start=round(k013, 1), zehntel1=st(d1, d_h013), rentner=st(R, d_h013), gesamt=st(np.ones(2 * n, bool), d_h013),
                             dezile=[st(DZ == i, d_h013)["mittel_eur"] for i in range(10)], dezile_mit_mehr=[st(DZ == i, d_h013)["mit_mehr_pct"] for i in range(10)])

    # 5 Zeitpfad des Besitzstands (untere Hälfte H3, alle Rentner H2): Sterblichkeit, Inflation (nominal eingefroren), steigende Dividende
    # H4: Einschleifzone statt Kante: voller Schutz bis zum Median, abnehmend bis zum 3. Quartil der Rentnernetto heute, darüber keiner
    q75 = float(y0[zr][o][np.searchsorted(c, P["zeit"]["einschleif_bis_quantil"])])
    fak = np.where(R, np.clip((q75 - dup(y0)) / (q75 - med), 0.0, 1.0), 0.0)
    d_h4 = np.where(R & (d < 0), d * (1 - fak), d)
    k4 = float((Wt[R & (d < 0)] * -d[R & (d < 0)] * fak[R & (d < 0)]).sum() * 12 / 1e9)
    hebel["H4_einschleifzone"] = dict(bis_netto_eur_monat=round(q75 / 12), kosten_mrd_jahr_start=round(k4, 1), rentner=st(R, d_h4),
                                      fuenftel=[st(R & (dup(F) == i), d_h4)["mittel_eur"] for i in range(5)])
    mk = {"H3_untere_haelfte": unten & R & (d < 0), "H4_einschleifzone": (R & (d < 0) & (fak > 0), fak), "H2_alle": R & (d < 0)}
    zeit = dict(abschmelzend=zeitpfad(Wt, d, dup(y0) / 12, dup(Z["p"]), bar, mk),
                real_lebenslang=zeitpfad(Wt, d, dup(y0) / 12, dup(Z["p"]), bar, mk, inflation=0.0))

    # 4 Grenzen der Abbildung (qualitativ, aus dem Code der Mikrosimulation)
    grenzen = [
        "Rentner: gleiche Zusammensetzung der Alterseinkommen für alle (Anteile GRV, andere, bAV, privat aus ASID); kleine Renten bestehen in Wirklichkeit fast ganz aus GRV, große haben mehr Betriebs-, Privat- und Beamtenversorgung.",
        "B2: politischer Anteil pauschal 31 % für jede Rente; in Wirklichkeit konzentrieren sich nicht beitragsgedeckte Teile (Hinterbliebenenrente, Mütterrente, Grundrente, Zurechnungszeiten) bei Frauen und kleinen Renten.",
        "Boden heute und neu: Rentner werden heute nur bis zur Grundsicherung aufgestockt, wenn sie unter dem Bedarf liegen (volle Inanspruchnahme angenommen); verdeckte Armut im Alter ist nicht abgebildet.",
        "Zehntel nach dem Äquivalenzeinkommen heute: Rentner und Erwerbshaushalte stehen in derselben Rangfolge; Vermögen bleibt außer Betracht (Eigentum nur über eine Quote nach Rang).",
        "Zeit: eine Momentaufnahme 2028 ohne Kohorten. Bestandsrentner, rentennahe Jahrgänge und künftige Rentner unterscheiden sich in B2 stark; der Start ist frühestens 2032 (Vorgabe der Initiative 18.12.2026).",
        "CO₂ und Label treffen auch Haushalte am Boden, deren Aufstockung den Grundbedarf zu heutigen Preisen sichert, nicht zu Preisen mit CO₂-Preis 150 €/t.",
    ]
    E = dict(version=P["version"], status="Prüfrechnung (Zerlegung des geltenden Falls von Stand D, Hebel nicht beschlossen)", jahr=SDP["jahr"], kaufkraft=2026,
             fall="E mit CO₂ und Boden (Stundung ab 65, keine Umlage)", gesamt=gesamt, zehntel1=z1, rentner=rz, hebel=hebel, grenzen=grenzen, zeitpfad_besitzstand=zeit,
             pruefwerte=P["pruefwerte"])
    if nur_grv:
        return E
    V = _main_var()
    E["variante_nur_grv"] = dict(hinweis="Alle Alterseinkommen als GRV-Rente (Zusammensetzung kleiner Renten, obere Schranke der Kürzung); nur Rentner.",
                                 rentner={k: v for k, v in V["rentner"].items()}, hebel_H3=V["hebel"]["H3_besitzstand_untere_haelfte"])
    (AGG / "treffgenauigkeit.json").write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Variante nur GRV: Rentner", {k: v for k, v in V["rentner"].items() if k != "fuenftel"})
    for x in V["rentner"]["fuenftel"]:
        print("   ", x)
    print("   H3", V["hebel"]["H3_besitzstand_untere_haelfte"]["kosten_mrd_jahr_start"])
    E["variante_nur_grv"]["zeitpfad_besitzstand"] = V["zeitpfad_besitzstand"]
    (AGG / "treffgenauigkeit.json").write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Zeitpfad", json.dumps(E["zeitpfad_besitzstand"], ensure_ascii=False))
    print("Zeitpfad nur GRV", json.dumps({k: v for k, v in V["zeitpfad_besitzstand"].items() if k != "annahmen"}, ensure_ascii=False))
    print("Gesamt", gesamt)
    print("Zehntel 1", z1["gesamt"], "Aufstockung heute/neu", z1["aufstockung_heute_pct"], z1["aufstockung_neu_pct"], "CO2", z1["co2_eur_monat"], "Boden", z1["boden_eur_monat"])
    for k, v in gruppen.items():
        print("   ", k, v)
    print("   mit Aufst. neu", z1["mit_aufstockung_neu"], "ohne", z1["ohne_aufstockung_neu"])
    print("Rentner", {k: v for k, v in rz.items() if k != "fuenftel"})
    for x in rz.get("fuenftel", []):
        print("   ", x)
    for k, v in hebel.items():
        print(k, v)


def ueberleben(T):
    """Anteil des Rentnerbestands, der nach t Jahren noch lebt (Gompertz, stationärer Bestand ab 65; Annahme)."""
    Z_ = P["zeit"]
    b = Z_["gompertz_b"]
    xs = np.arange(0, 60)
    def e65(A):
        l = np.exp(-A / b * (np.exp(b * xs) - 1))
        return float(l.sum() - 0.5)
    lo, hi = 1e-4, 0.2
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if e65(m) > Z_["e65"] else (lo, m)
    A = (lo + hi) / 2
    l = lambda x: np.exp(-A / b * (np.exp(b * x) - 1))
    basis = l(xs).sum()
    return np.array([float(l(xs + t).sum() / basis) for t in range(T)]), A


def zeitpfad(Wt, d, y0m, pers, bar_monat, masken, inflation=None):
    Z_ = dict(P["zeit"])
    if inflation is not None:
        Z_["inflation"] = inflation
    T = Z_["jahre"]
    S, A = ueberleben(T)
    fs = dict(SD["grundsystem"]["fortschritt"])
    jahre = sorted(fs)
    def anteil(t):                                               # Jahre seit Start → Modelljahr 2028 + t (Annahme)
        j = 2028 + t
        if j >= jahre[-1]:
            return fs[jahre[-1]]
        return float(np.interp(j, jahre, [fs[x] for x in jahre]))
    a0 = anteil(0)
    i = Z_["fondszins"] / 100
    out = {}
    for name, m in masken.items():
        if isinstance(m, tuple):
            m, fak = m
        else:
            fak = np.ones(len(d))
        g0 = -d[m] * fak[m]; w_ = Wt[m]; y_ = y0m[m]; p_ = pers[m]
        kosten = []
        for t in range(T):
            ddiv = bar_monat * (anteil(t) / a0 - 1) * p_
            g = np.maximum(0.0, g0 - y_ * (1 - (1 + Z_["inflation"]) ** -t) - ddiv)
            kosten.append(float((w_ * g).sum() * 12 / 1e9) * S[t])
        # rentennahe Jahrgänge: Zugang k mit gleicher Lückenverteilung, Besitzstand läuft linear aus
        zug = []
        for t in range(T):
            s_ = 0.0
            for k in range(1, min(t, Z_["zugang_auslauf_jahre"] - 1) + 1):
                s_ += Z_["zugang_anteil"] * (1 - k / Z_["zugang_auslauf_jahre"]) * kosten[t - k] / max(S[t - k], 1e-9) * S[t - k] if t - k >= 0 else 0.0
            zug.append(s_)
        bw = sum(k / (1 + i) ** t for t, k in enumerate(kosten))
        bwz = sum(k / (1 + i) ** t for t, k in enumerate(zug))
        out[name] = dict(start_jahr=Z_["start_jahr"], kosten_mrd={str(Z_["start_jahr"] + t): round(kosten[t], 1) for t in (0, 1, 2, 5, 10, 15, 20, 25, 30, 40)},
                         barwert_mrd=round(bw, 0), rentennah_barwert_mrd=round(bwz, 0), summe_barwert_mrd=round(bw + bwz, 0),
                         halbiert_nach_jahren=next((t for t, k in enumerate(kosten) if k <= kosten[0] / 2), None),
                         unter_10_pct_nach_jahren=next((t for t, k in enumerate(kosten) if k <= kosten[0] / 10), None))
    out["annahmen"] = dict(ueberleben={str(t): round(float(S[t]), 3) for t in (5, 10, 20, 30)}, gompertz_a=round(A, 5), **{k: v for k, v in Z_.items()})
    return out


def _main_var():
    with contextlib.redirect_stdout(io.StringIO()):
        return main(nur_grv=True)


if __name__ == "__main__":
    main()
