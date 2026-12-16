#!/usr/bin/env python3
"""Gedanklicher Neustart und zumutbarer Altlastendienst (Logbuch v4.107). Prüfrechnung, ändert die geltende Rechnung nicht.

1. Grundsystem ohne Altlasten: Welchen Baranteil tragen die Steuern allein, ohne Altlastenzuschlag und ohne den Teil des Zuschlags, der
   heute über die kleineren Altrenten an die Dividende geht (fonds_entlastung)? Grundlage Modell E, ein Drittel, V2.
2. Altlastendienst: Pfad der Fondsschuld (Staatsschuld 2028 + Altrenten über der Dividende) bei festem Beitrag; nötiger Beitrag je Frist;
   bei einem Deckel von einem Zehntel der Steuern: nötiger Zinsverzicht oder Schuldenschnitt der Kreditgeber (auf die Staatsschuld 2028).
Ausgabe: daten/aggregate/neustart_altlastendienst.json
"""
import contextlib, importlib.util, io, json, tomllib
from pathlib import Path

W = Path(__file__).resolve().parent.parent
AGG = W / "daten" / "aggregate"
P = tomllib.loads((W / "modell" / "neustart_altlastendienst.toml").read_text(encoding="utf-8"))


def lade(name, datei):
    spec = importlib.util.spec_from_file_location(name, W / "modell" / datei)
    m = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(m)
    return m


AD = lade("ad_n", "anteil_drittel.py")
ME, ST = AD.ME, AD.ST
QO = ME.QO
DGM = ST.DGM
_fang = {}
_orig = ME.fonds


def _fonds(div28, dy, zins=None):
    r = _orig(div28, dy, zins)
    _fang["x"] = (div28, dict(dy), r)
    return r


ME.fonds = _fonds


def z_reihe(div28, dy):
    B = DGM.AL["beschluss"]
    k = DGM.ALM.G["anteil_minderjaehrige"] / 100
    z = [x * B["z_anteil"] for x in DGM.ALM.SZ.z_klub(div28 / (1 - k / 2))]
    return [z[t] / (1 + dy.get(2028 + t, dy[max(dy)])) for t in range(len(z))]


def pfad(c, zs, dy, i, d0, bis):
    """Schuld des Fonds in % BIP je Jahr 2029..bis (wie stellschrauben.fonds_c)."""
    g = DGM.ALM.G_NOM
    d, o = d0, {}
    for t in range(bis - 2028):
        j = 2029 + t
        w = (1 + dy.get(j, dy[max(dy)])) / (1 + dy.get(j - 1, dy[max(dy)]))
        d = d * (1 + i) / ((1 + g) * w) + (zs[t] if t < len(zs) else 0) - (c(j) if callable(c) else c)
        o[j] = d
    return o


def bisekt(f, lo, hi, n=60):
    """f steigend; kleinster Wert mit f(x) <= 0."""
    for _ in range(n):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) > 0 else (lo, m)
    return hi


def main():
    k0 = AD.kosten_basis()
    u, _ = AD.uebergang(2030)
    ausg = {j: k0[j] + u[j] for j in ME.JAHRE}
    e_v2 = AD.lauf(P["v2_satz"], ausg, extra=P["v2_vermoegen_pct_bip"])
    div28, dy, (c_e, spitze_e) = _fang["x"]
    ent = QO.FONDS * (1 - c_e / ST.C_G)                            # Teil des Zuschlags, der heute an die Dividende geht
    # 1. Grundsystem ohne Altlasten
    rein = {j: ent for j in ME.JAHRE}                              # ohne Zuschlagsanteil, ohne R4, Stundung, Übergang (alles Altlast oder Übergang)
    e_neu = AD.lauf(P["v2_satz"], rein, extra=P["v2_vermoegen_pct_bip"])
    mit_ueb = {j: ausg[j] + ent for j in ME.JAHRE}
    e_neu_u = AD.lauf(P["v2_satz"], mit_ueb, extra=P["v2_vermoegen_pct_bip"])
    # Mehraufkommen, das das Grundsystem für ein Drittel braucht
    def luecke(x):
        return 33.33 - AD.lauf(P["v2_satz"], rein, extra=P["v2_vermoegen_pct_bip"] + x)["anteil_tragbar_pct"]
    x_noetig = bisekt(luecke, 0.0, 4.0, n=9)
    # Grundsystem mit allen Hebeln an ihrer Grenze: Nicht-Arbeit 44 %, Label +2 Punkte, Vermögensteuer 2 % ab 1 Mio. € (Mehr gegen V2)
    G_ = P["grundsystem_hebel"]
    hebel = {}
    for name, verm in (("PHF", G_["vermoegen_mehr_phf"]), ("DIW", G_["vermoegen_mehr_diw"])):
        x = P["v2_vermoegen_pct_bip"] + verm + G_["label_mehr_pct_bip"]
        e1 = ME.rechne(dict(anteil_fest=1 / 3, ausgaben={j: rein[j] - x for j in ME.JAHRE}, kapital_satz=float(G_["satz"])))
        t = e1["anteil_tragbar_pct"]
        e2 = ME.rechne(dict(anteil_fest=t / 100, ausgaben={j: rein[j] - x for j in ME.JAHRE}, kapital_satz=float(G_["satz"])))
        drittel = next((x["jahr"] for x in e2["fortschritt"] if x["anteil_pct"] >= 33.3), None)
        hebel[name] = dict(mehr_gegen_v2_pct_bip=round(x - P["v2_vermoegen_pct_bip"], 2), anteil_tragbar_pct=t,
                           bar_2028=round(ME.ziel_eur(2028, t / 100) * ME.TOPF), drittel_erreicht=drittel, fortschritt=[(x["jahr"], x["anteil_pct"]) for x in e2["fortschritt"]],
                           bip_2045_pct=e2["dynamik"]["2045"]["bip_pct"], ruecklage_min_pct_bip=e2["ruecklage_min_pct_bip"])
    eur_je_punkt = ME.ziel_eur(2028, 1 / 3) / (div28 / 1.0) if div28 else None   # € bar je Erwachsenem je % BIP Dividende (Näherung)
    grund = dict(zuschlag_heute_pct_bip=QO.FONDS, davon_fonds_pct_bip=round(c_e, 2), davon_an_dividende_pct_bip=round(ent, 2),
                 anteil_mit_zuschlag_pct=e_v2["anteil_tragbar_pct"],
                 anteil_ohne_altlasten_pct=e_neu["anteil_tragbar_pct"], bar_2028_ohne_altlasten=round(ME.ziel_eur(2028, e_neu["anteil_tragbar_pct"] / 100) * ME.TOPF),
                 anteil_ohne_altlasten_mit_uebergangskosten_pct=e_neu_u["anteil_tragbar_pct"],
                 mehraufkommen_fuer_ein_drittel_pct_bip=round(x_noetig, 2),
                 dividende_2028_pct_bip=round(div28, 2), mit_allen_hebeln=hebel)
    # 2. Altlastendienst
    zs = z_reihe(div28, dy)
    d0 = DGM.ALM.G["schuldenquote_2028"]
    deckel = P["dienst"]["anteil_steuern"] * P["steuern_e_pct_bip"]
    dienst = dict(staatsschuld_2028_pct_bip=d0, altrenten_ueber_dividende_2028_pct_bip=round(zs[0], 2),
                  altrenten_2040=round(zs[12], 2), altrenten_2060=round(zs[32], 2), deckel_pct_bip=round(deckel, 2), faelle=[])
    for i in P["dienst"]["zinsen"]:
        for bis in P["dienst"]["fristen"]:
            c_n = bisekt(lambda c: pfad(c, zs, dy, i / 100, d0, bis)[bis], -5, 20)
            p_n = pfad(c_n, zs, dy, i / 100, d0, bis)
            p_d = pfad(deckel, zs, dy, i / 100, d0, 2200)
            frei = next((j for j, v in p_d.items() if v <= 0), None)
            # Kreditgeber: Zinsverzicht (Fondszins i* < i) oder Schnitt h auf die Staatsschuld 2028, damit der Deckel zur Frist tilgt
            zinsv = -bisekt(lambda x: pfad(deckel, zs, dy, -x / 100, d0, 2098)[2098] - 60, -6, 3)   # höchster Fondszins, bei dem der Deckel 2098 auf 60 % führt
            schnitt = bisekt(lambda h: pfad(deckel, zs, dy, i / 100, d0 * (1 - h), bis)[bis], 0, 1.0) if p_d[bis] > 0 else 0.0
            schnitt_moeglich = pfad(deckel, zs, dy, i / 100, 0.0, bis)[bis] <= 0
            unter60 = next((j for j, v in p_d.items() if v <= 60), None)
            s60 = bisekt(lambda h: pfad(deckel, zs, dy, i / 100, d0 * (1 - h), 2098)[2098] - 60, 0, 1.0)
            dienst["faelle"].append(dict(zins=i, mit_deckel_unter_60=unter60, schnitt_fuer_60_bis_2098_pct=round(s60 * 100), frist=bis, beitrag_noetig_pct_bip=round(c_n, 2), spitze_noetig_pct_bip=round(max(p_n.values())),
                                         mit_deckel_schuld_zur_frist=round(p_d[bis], 1), mit_deckel_getilgt=frei, mit_deckel_spitze=round(max(v for j, v in p_d.items() if j <= max(bis, frei or bis))),
                                         zins_fuer_60_bis_2098_pct=round(zinsv, 2),
                                         schnitt_staatsschuld_pct=round(schnitt * 100) if schnitt_moeglich else None,
                                         schnitt_reicht=schnitt_moeglich))
    # Altlastendienst im weiten Sinn: Deckel umfasst auch Altersausgleich R4, Stundung und Übergangskredit (alles, was nur wegen der Vergangenheit anfällt)
    weit = {j: k0[j] + u[j] for j in ME.JAHRE}
    cw = lambda j: deckel - weit.get(j, weit[max(weit)])
    pw = pfad(cw, zs, dy, 0.0245, d0, 2200)
    dienst["weit"] = dict(beschreibung="Deckel ein Zehntel umfasst Fondsbeitrag, Altersausgleich R4, Stundung und Übergangskredit",
                          an_fonds_2028_pct_bip=round(cw(2029), 2), an_fonds_2045_pct_bip=round(cw(2045), 2), an_fonds_2060_pct_bip=round(cw(2060), 2),
                          unter_60=next((j for j, v in pw.items() if v <= 60), None), getilgt=next((j for j, v in pw.items() if v <= 0), None),
                          spitze=round(max(pw.values())), schuld_2098=round(pw[2098], 1),
                          zins_fuer_60_bis_2098_pct=round(-bisekt(lambda x: pfad(cw, zs, dy, -x / 100, d0, 2098)[2098] - 60, -6, 3), 2),
                          schnitt_fuer_60_bis_2098_pct=round(bisekt(lambda h: pfad(cw, zs, dy, 0.0245, d0 * (1 - h), 2098)[2098] - 60, 0, 1.0) * 100))
    pw2 = pfad(cw, zs, dy, 0.02, d0, 2200)
    dienst["weit"]["zins_2_0_wachstum_minus_1"] = dict(unter_60=next((j for j, v in pw2.items() if v <= 60), None), getilgt=next((j for j, v in pw2.items() if v <= 0), None),
                                                       spitze=round(max(pw2.values())), schuld_2098=round(pw2[2098], 1))
    pw3 = pfad(cw, zs, dy, 0.03, d0, 2200)
    dienst["weit"]["zins_3_0"] = dict(unter_60=next((j for j, v in pw3.items() if v <= 60), None), spitze=round(max(pw3.values())), schuld_2098=round(pw3[2098], 1),
                                      schnitt_fuer_60_bis_2098_pct=round(bisekt(lambda h: pfad(cw, zs, dy, 0.03, d0 * (1 - h), 2098)[2098] - 60, 0, 1.0) * 100))
    nur_z = bisekt(lambda c: pfad(c, zs, dy, 0.0245, 0.0, 2098)[2098], -5, 20)
    nur_d = bisekt(lambda c: pfad(c, [0] * len(zs), dy, 0.0245, d0, 2098)[2098], -5, 20)
    dienst["anteile_2098_2_45"] = dict(nur_altrenten_pct_bip=round(nur_z, 2), nur_staatsschuld_pct_bip=round(nur_d, 2))
    E = dict(version=P["version"], status="Prüfrechnung", grundlage=P["grundlage"], grundsystem=grund, altlastendienst=dienst,
             modell_e_fonds=dict(beitrag_pct_bip=round(c_e, 2), schuld_spitze_pct_bip=round(spitze_e)),
             hinweis="Prozent des BIP; Euro je Monat, Kaufkraft 2026, Deutschland. Fondsschuld wie stellschrauben.fonds_c (Zins konstant, Wachstum nominal 3 % "
                     "zuzüglich Dynamik von Modell E). Der Schnitt trifft nur die Staatsschuld 2028; Altrenten über der Dividende bleiben geschützt. "
                     "Deckel = ein Zehntel der Steuern von Modell E (Setzung).")
    (AGG / "neustart_altlastendienst.json").write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(grund, ensure_ascii=False))
    print({k: v for k, v in dienst.items() if k != "faelle"})
    for f in dienst["faelle"]:
        print(f)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
