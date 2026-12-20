#!/usr/bin/env python3
"""Stand D je Land: Grundsystem, Altlastendienst und Haushalte für FR, IT, ES, PL und das Mittel der 30 (Logbuch v5.8.0). Prüfrechnung.

Schicht 1 (Grundsystem, gleiche Regeln in jedem Land):
  - fester Anteil am eigenen Grundbedarf: deutscher Pfad von Stand D × Verhältnis der Tragfähigkeit Land/DE (Möglichkeitsraum 2028, Annahme),
    in Schritten von 0,1 Punkten abgerundet; Dividende bar je Erwachsenem und Kind, Netz je Einwohner, Paket.
Schicht 2 (nationale Altlastenverwaltung, Deckel ein Zehntel der Steuern):
  - Rentenansprüche nach B2 je Land (Eurostat gf1002/gf1003, Tabelle 29), Staatsschuld 2028, Übergangskosten wie DE (Annahme);
    Anteilsrente q für 60 % BIP bis 2098 bei 2,45 % (wie stand_d), auch für alle 30 Staaten des Möglichkeitsraums.
Haushalte (Rechner der Seiten):
  - Formel des deutschen Rechners (stand_d_bau.py, neuR) mit dem heutigen System des Landes (heute_laender, Raster der Länderseiten),
    Dividende, Zuschlag ein Zehntel (9,859 % wie DE), CO₂ je Einkommensfünftel (skaliert mit Eurostat-Emissionen) und Bodenabgabe der Eigentümer.
  - Anteil der Beschäftigten mit mehr: deutsche Lohnverteilung (7 Gruppen) auf den Durchschnittslohn des Landes skaliert (wie Stand C, grob).
Gegenprobe: Deutschland mit derselben Methode gegen stand_d.json (Anteilsrente mit der Z-Reihe der zehn gegen die deutsche Z-Reihe).
Ausgabe: daten/aggregate/stand_d_laender.json
"""
import contextlib, importlib.util, io, json, math, os, tomllib
from pathlib import Path

HIER = Path(__file__).resolve().parent
W = Path(os.environ.get("TAX2828", HIER.parent))
AGG = W / "daten" / "aggregate"
AUS = Path(os.environ.get("STAND_D_LAENDER_AUS", AGG))
P = tomllib.loads((HIER / "stand_d_laender.toml").read_text(encoding="utf-8"))


def lade(name, datei):
    spec = importlib.util.spec_from_file_location(name, datei)
    m = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(m)
    return m


SD = lade("sd_l", W / "modell" / "stand_d.py")
MR = lade("mr_l", W / "modell" / "moeglichkeitsraum33.py")
HL = lade("hl_l", W / "modell" / "heute_laender.py")
DB = lade("db_l", W / "seite" / "werkzeuge" / "drittel_bau.py")
SDJ = json.loads((AGG / "stand_d.json").read_text(encoding="utf-8"))
RD = json.loads((AGG / "rechner_d.json").read_text(encoding="utf-8"))
LS = json.loads((AGG / "laenderseiten.json").read_text(encoding="utf-8"))["staaten"]
LST = tomllib.loads((W / "modell" / "laenderseiten.toml").read_text(encoding="utf-8"))
NA, AD, RN = SD.NA, SD.AD, SD.RN
SZ = RN.SZ
A_ = SD.A_
JAHRE = RD["jahre"]
FX = DB.FX


def dynamik():
    """Dynamik und Übergang wie stand_d (aus dem geltenden festen Anteil)."""
    g = SDJ["grundsystem"]
    SD.grund(g["anteil_fest_pct"] / 100, g["zuschlagsanteil_abgezogen_pct_bip"], SD.G["vermoegen"]["mehr_pct_bip"], SD.G["nicht_arbeit_satz"])
    div28, dy, _ = NA._fang["x"]
    k0 = AD.kosten_basis()
    u, _ = AD.uebergang(2030)
    return div28, dy, {j: k0[j] + u[j] for j in SD.ME.JAHRE}


def z_b2(c, q, dy, p):
    """Beitragsansprüche nach B2 je Land (% BIP, 2028–2100), wie rentenanspruch_neustart.z_variante, Daten des Möglichkeitsraums."""
    rente = MR.D["gf1002"][c] + MR.D["gf1003"][c]
    pv = sum(rente * SZ.z_anteil_vor_stichtag(j) / 1.01 ** (j - 2028) for j in range(2028, 2101))
    rente *= min(1.0, MR.D["s13pu_2021"][c] / pv)
    a65 = MR.D["anteil65"][c]
    je = rente / a65 * 100
    b1 = SZ.P.get("rentner", {}).get("grundauskommen_bestand_pct_bip", 0.0)
    za = SD.NA.DGM.AL["beschluss"]["z_anteil"]
    z = []
    for t, j in enumerate(range(2028, 2101)):
        f = SZ.z_anteil_vor_stichtag(j)
        zj = a65 * SZ.kopplung_faktor(j) / 100 * f * q * je * (1 - p) + b1 * f
        z.append(zj * za / (1 + dy.get(j, dy[max(dy)])))
    return z


def altlast(deckel, uebergang, d0, zfun, dy):
    cw = lambda j: deckel - uebergang.get(j, uebergang[max(uebergang)])
    pf = lambda q, zins: NA.pfad(cw, zfun(q), dy, zins / 100, d0, 2200)
    ziel, zj = A_["ziel_quote"], A_["ziel_jahr"]

    def quote(zins):
        if pf(1.0, zins)[zj] <= ziel:
            return 1.0
        if pf(0.0, zins)[zj] > ziel:
            return 0.0
        return math.floor((1 - NA.bisekt(lambda y: pf(1 - y, zins)[zj] - ziel, 0.0, 1.0, n=30)) * 1000) / 1000
    q = quote(A_["fondszins"])
    p_ = pf(q, A_["fondszins"])
    erg = dict(anteilsrente_q=q, anteilsrente_q_zinsregel=quote(A_["zinsregel"]), schuld_2098=round(p_[zj], 1),
               unter_60=next((j for j, v in p_.items() if v <= ziel), None), spitze=round(max(p_.values())), spitze_jahr=max(p_, key=p_.get),
               z_b2_2028_bei_q=round(zfun(q)[0], 2), z_b2_2028_voll=round(zfun(1.0)[0], 2))
    erg["ziel_erreicht"] = p_[zj] <= ziel + 0.05
    return erg


def deckung(c):
    with contextlib.redirect_stdout(io.StringIO()):
        return MR.land(c, "2028")["deckung_pct_bip"]


def r_tragfaehig(c):
    """Tragfähigkeit Land/DE in Anteilen des eigenen Grundbedarfs (Möglichkeitsraum 2028, laenderseiten)."""
    l, d = LS[c], LS["DE"]
    return (l["dividende_erw_eur"][0] / (l["grundbedarf_jahr_eur"] / 12)) / (d["dividende_erw_eur"][0] / (d["grundbedarf_jahr_eur"] / 12))


def anteil_pfad(r):
    a28 = SDJ["grundsystem"]["anteil_fest_pct"]
    st = P["schritt_anteil_pct"]
    return [math.floor(a28 * d / RD["div"][0] * r / st + 1e-9) * st for d in RD["div"]]


def co2_land(c, fx, s):
    e, de = P["co2_kt_2022"][c], P["co2_kt_2022"]["DE"]
    ew = lambda x: float(MR.EW[x]["einwohner_mio"])
    hh = (e["hh"] / ew(c)) / (de["hh"] / ew("DE"))
    ind = (e["total"] / MR.D["bip_mio_eur"][c]) / (de["total"] / MR.D["bip_mio_eur"]["DE"])
    co = RD["co2"]
    return dict(dir=[round(x * hh * fx, 1) for x in co["direkt_je_fuenftel_eur"]], gr=[round(g * s) for g in co["grenzen_aeq"]],
                ind=round(co["indirekt_je_euro_konsum"] * ind, 6), faktor_haushalte=round(hh, 3), faktor_wirtschaft_je_euro=round(ind, 3))


def rechner_land(c, anteile):
    """Rechner-Raster des Landes (Landeswährung) mit den Werten von Stand D."""
    R = DB.rr_de() if c == "DE" else DB.rr_land(c)
    fx = FX.get(c, 1.0)
    dl = HL.P["oecd"]["durchschnittslohn"]
    s = dl[c] / dl["DE"]                                    # Landeswährung je Euro in Deutschland (Lohnniveau)
    gb_de = LS["DE"]["grundbedarf_jahr_eur"]
    # Dividende vor Kinderanteil: deutscher Wert 2028 × (Anteil Land / Anteil DE 2028) × (Grundbedarf Land / DE), in Landeswährung
    div = [round(RD["div"][0] * a / SDJ["grundsystem"]["anteil_fest_pct"] * LS[c]["grundbedarf_jahr_eur"] / gb_de * fx, 2) for a in anteile]
    R.update(div=div, topf=RD["topf"], zu=[RD["zuschlag_pct"]] * len(R["jahre"]), zuschlag=RD["zuschlag_pct"])
    if c == "DE":
        R.update(co2=dict(dir=RD["co2"]["direkt_je_fuenftel_eur"], gr=RD["co2"]["grenzen_aeq"], ind=RD["co2"]["indirekt_je_euro_konsum"]),
                 boden=dict(c=RD["boden"]["eigentuemer_faktor"], mieter=RD["boden"]["mieter_vorteil_eur"]))
    else:
        R.update(co2=co2_land(c, fx, s), boden=dict(c=round(RD["boden"]["eigentuemer_faktor"] * s ** 0.5, 4), mieter=P["mieter_vorteil_ausser_de"]))
    return R, s


def neu(R, i, e, k, j, wohn="miete"):
    """Formel der Seite (neuR und rechner, Stand D), Regime 2028 bzw. 2035."""
    t = R["jahre"].index(j)
    reg = "2035" if j >= 2035 else "2028"
    b = R["brutto"][i]
    g = R["stufen"] + [float("inf")]

    def est(x):
        s_, u = 0.0, 0.0
        for gi, sa in zip(g, R["saetze"]):
            if x > u:
                s_ += (min(x, gi) - u) * sa / 100
            u = gi
        return s_

    def kq(n):
        p_ = R["kq"]
        if n <= p_[0][0]:
            return p_[0][1]
        for (a_, x), (b_, y) in zip(p_, p_[1:]):
            if n <= b_:
                return x + (y - x) * (n - a_) / (b_ - a_)
        return p_[-1][1]
    DIV = R["div"][t] * 12 * R["topf"]
    EFF = R["eff"][t]
    brutto = b + R["weitergabe"] * R["ag"][reg][i]
    st = est(brutto + DIV) + (e - 1) * est(DIV)
    div = DIV * e + k * DIV * R["s"]
    netto = brutto - st + div
    konsum = kq(netto) * netto
    mm = konsum * ((1 + EFF / 100) / (1 + R["eff_alt"] / 100) - 1)
    mb = konsum * EFF / (100 + EFF)
    x = netto - mm - R["zu"][t] / 100 * (st + mb)
    F = R["gb"] * (1 + 0.5 * (e - 1) + R["kw"] * k)
    auf = max(0.0, F - div - R["anr"] * max(0.0, x - div))
    n = x + auf - R["vorsorge"] * b
    h = R["heute"][f"{reg}|{e}|{k}"][i]
    aeq = h / (1 + 0.5 * (e - 1) + 0.3 * k)
    q = sum(1 for gg in R["co2"]["gr"] if aeq >= gg)
    co2 = 0.0 if auf > 0 else R["co2"]["dir"][q] + R["co2"]["ind"] * konsum
    wo = -R["boden"]["c"] * math.sqrt(max(aeq, 1)) if wohn == "eigen" else R["boden"]["mieter"]
    return dict(heute=h, neu=n - co2 + wo, div=div, co2=co2, wohnen=wo, mehr=n - co2 + wo - h)


def idx(R, b):
    return max(0, min(len(R["brutto"]) - 1, round((b - R["brutto"][0]) / R["schritt"])))


def main():
    div28, dy, ueb = dynamik()
    p = A_["politischer_anteil"]
    steuern_de = SDJ["altlastendienst"]["steuern_pct_bip"]
    dk_de = deckung("DE")
    erg, alle30 = {}, {}
    # Altlastendienst für alle 30 Staaten (Startschuld: Referenzländer fortgeschrieben, sonst letzter Istwert)
    for c in MR.LAENDER:
        d0 = LST["schuld_2028"].get(c, MR.D["schuld"][c])
        st = steuern_de + deckung(c) - dk_de
        al = altlast(0.1 * st, ueb, d0, lambda q, c=c: z_b2(c, q, dy, p), dy)
        al.update(steuern_pct_bip=round(st, 2), deckel_pct_bip=round(0.1 * st, 2), staatsschuld_start=d0,
                  startschuld_quelle="laenderseiten.toml (fortgeschrieben 2028)" if c in LST["schuld_2028"] else "Möglichkeitsraum, letzter Istwert")
        alle30[c] = al
    bip = {c: MR.D["bip_mio_eur"][c] for c in MR.LAENDER}
    sb = sum(bip.values())
    eu30_alt = dict(anteilsrente_q_bip_gewichtet=round(sum(bip[c] * alle30[c]["anteilsrente_q"] for c in MR.LAENDER) / sb, 3),
                    staaten_ziel_erreicht=sum(1 for c in MR.LAENDER if alle30[c]["ziel_erreicht"]),
                    staaten_q_null=[c for c in MR.LAENDER if alle30[c]["anteilsrente_q"] == 0.0],
                    staaten_q_voll=[c for c in MR.LAENDER if alle30[c]["anteilsrente_q"] == 1.0])
    # Gegenprobe DE: deutsche Z-Reihe gegen die Z-Reihe der zehn (stand_d) bei gleicher Methode
    bs = A_.get("besitzstand_boden_mrd", 0.0) / SD.P["bip_2028_mrd"] * 100
    ueb_de = {j: v + bs * float(__import__("numpy").interp(j - 2028, *zip(*sorted((int(a), b) for a, b in A_["ueberleben"].items())))) for j, v in ueb.items()}
    klub = altlast(SDJ["altlastendienst"]["deckel_pct_bip"], ueb_de, SDJ["altlastendienst"]["staatsschuld_2028_pct_bip"],
                   lambda q: RN.z_variante(div28, dy, "B2", p, q), dy)
    de_eigen = altlast(SDJ["altlastendienst"]["deckel_pct_bip"], ueb_de, SDJ["altlastendienst"]["staatsschuld_2028_pct_bip"],
                       lambda q: z_b2("DE", q, dy, p), dy)
    gp = dict(q_stand_d=SDJ["altlastendienst"]["anteilsrente_q"], q_klub_nachgerechnet=klub["anteilsrente_q"], q_de_eigene_z=de_eigen["anteilsrente_q"],
              z_2028_klub=klub["z_b2_2028_voll"], z_2028_de=de_eigen["z_b2_2028_voll"])
    for c in P["staaten"] + ["EU30"]:
        r = r_tragfaehig(c)
        ant = anteil_pfad(r)
        gb = LS[c]["grundbedarf_jahr_eur"] / 12
        bar = lambda t: RD["div"][0] * RD["topf"] * ant[t] / SDJ["grundsystem"]["anteil_fest_pct"] * LS[c]["grundbedarf_jahr_eur"] / LS["DE"]["grundbedarf_jahr_eur"]
        f_netz = (LS[c]["netz_pct_bip"][0] / LS["DE"]["netz_pct_bip"][0]) * (LS[c]["f_kopf"] / LS["DE"]["f_kopf"])
        pk = SDJ["grundsystem"]["paket"]
        t60 = JAHRE.index(2060)
        e = dict(name=LST["namen"][c], tragfaehigkeit_gegen_de=round(r, 3), anteil_pct={"2028": round(ant[0], 1), "2045": round(ant[JAHRE.index(2045)], 1), "2060": round(ant[t60], 1)},
                 grundbedarf_monat_eur=round(gb), dividende_bar_erwachsen_eur={"2028": round(bar(0)), "2060": round(bar(t60))},
                 dividende_bar_kind_eur={"2028": round(bar(0) * 0.8), "2060": round(bar(t60) * 0.8)},
                 netz_je_einwohner_eur={"2028": round(pk["2028"]["netz_x_je_einwohner"] * f_netz), "2060": round(pk["2060"]["netz_x_je_einwohner"] * f_netz)})
        e["paket_erwachsen_eur"] = {j: e["dividende_bar_erwachsen_eur"][j] + e["netz_je_einwohner_eur"][j] for j in ("2028", "2060")}
        e["anteil_pfad_pct"] = {str(j): round(ant[JAHRE.index(j)], 1) for j in (2028, 2030, 2035, 2040, 2045, 2050, 2055, 2060)}
        if c == "EU30":
            e["altlastendienst"] = eu30_alt
            erg[c] = e
            continue
        e["altlastendienst"] = alle30[c]
        R, s = rechner_land(c, ant)
        dl = HL.P["oecd"]["durchschnittslohn"][c]
        bsp = []
        for m, ee, kk in P["beispiele"]:
            i = idx(R, m * dl)
            x = neu(R, i, ee, kk, 2028)
            x6 = neu(R, i, ee, kk, 2060)
            bsp.append(dict(vielfaches=m, erwachsene=ee, kinder=kk, brutto=R["brutto"][i], mehr_monat_2028=round(x["mehr"] / 12),
                            mehr_monat_2028_eigentum=round(neu(R, i, ee, kk, 2028, "eigen")["mehr"] / 12), mehr_monat_2060=round(x6["mehr"] / 12),
                            heute_monat=round(x["heute"] / 12), co2_monat=round(x["co2"] / 12)))
        vert = [(w, b * s) for w, b in HL.VERT_DE]
        tot = sum(w for w, _ in vert)
        anteile = {n: round(sum(w for w, b in vert if neu(R, idx(R, b), ee, kk, 2028)["mehr"] > 0) / tot * 100, 1)
                   for n, ee, kk in (("alleinstehend", 1, 0), ("alleinerziehend, 1 Kind", 1, 1), ("Paar, ein Einkommen, 2 Kinder", 2, 2))}
        # Beispielrente (Schicht 2): 1.500 € in Deutschland, im Land nach dem Lohnniveau skaliert (auf 50 gerundet); Rente aus Beiträgen
        # = Anspruch × (1 − politischer Anteil) × q, dazu die Dividende (ohne Altersausgleich, der je Land festzulegen ist)
        fx = FX.get(c, 1.0)
        r0 = 1500.0 if c == "DE" else round(1500.0 * s / 50) * 50
        rb = r0 * (1 - p) * e["altlastendienst"]["anteilsrente_q"]
        e["rentenbeispiel"] = dict(anspruch=r0, rente_aus_beitraegen=round(rb), dividende=round(bar(0) * fx), zusammen_ohne_altersausgleich=round(rb + bar(0) * fx),
                                   politischer_anteil=p, q=e["altlastendienst"]["anteilsrente_q"], waehrung="zł" if c == "PL" else "€")
        e.update(waehrung="zł" if c == "PL" else "€", fx=FX.get(c, 1.0), beispiele=bsp, anteil_beschaeftigte_mit_mehr=anteile,
                 rechner=dict(div=R["div"], topf=R["topf"], zu=R["zu"], co2=R["co2"], boden=R["boden"]))
        erg[c] = e
    E = dict(version=P["version"], status="Prüfrechnung", gegenprobe_de=gp, staaten=erg, altlastendienst_30=alle30,
             hinweis="Grundsystem: deutscher Pfad × Tragfähigkeit Land/DE (Möglichkeitsraum 2028, Annahme). Altlastendienst: Deckel ein Zehntel der Steuern "
                     "des Landes, Rentenansprüche B2 je Land, Übergang wie DE (Annahme), Ziel 60 % BIP bis 2098 bei 2,45 %. Haushalte: Formel des Rechners "
                     "mit dem heutigen System des Landes; CO₂ skaliert mit Eurostat-Emissionen 2022; Anteile mit grober deutscher Lohnverteilung. "
                     "Euro je Monat, Kaufkraft 2026; Polen in Złoty (Kurs wie Stand C).")
    (AUS / "stand_d_laender.json").write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Gegenprobe DE:", gp)
    print(f"{'Land':<6}{'trag':>6}{'A28':>6}{'A60':>6}{'bar28':>7}{'kind':>6}{'netz':>6}{'Paket':>7}{'Deckel':>7}{'q':>7}{'2098':>7}{'Spitze':>7}")
    for c, e in erg.items():
        a = e["altlastendienst"]
        print(f"{c:<6}{e['tragfaehigkeit_gegen_de']:>6.2f}{e['anteil_pct']['2028']:>6}{e['anteil_pct']['2060']:>6}{e['dividende_bar_erwachsen_eur']['2028']:>7}"
              f"{e['dividende_bar_kind_eur']['2028']:>6}{e['netz_je_einwohner_eur']['2028']:>6}{e['paket_erwachsen_eur']['2028']:>7}"
              f"{a.get('deckel_pct_bip', ''):>7}{a.get('anteilsrente_q', a.get('anteilsrente_q_bip_gewichtet')):>7}{a.get('schuld_2098', ''):>7}{a.get('spitze', ''):>7}")
        if "beispiele" in e:
            print("      Beispiele (mehr/Monat 2028):", [(b["vielfaches"], b["erwachsene"], b["kinder"], b["mehr_monat_2028"]) for b in e["beispiele"]], e["anteil_beschaeftigte_mit_mehr"])
    print("EU30:", eu30_alt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
