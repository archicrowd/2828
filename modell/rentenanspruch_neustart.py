#!/usr/bin/env python3
"""Rentner als Kreditgeber: Beitragsanspruch und politische Zusage getrennt (Logbuch v4.108). Prüfrechnung.

Altrenten über der Dividende (Z) in vier Regeln, Grundlage Modell E, ein Drittel, V2 (wie neustart_altlastendienst):
  G  geltend: Anspruch um 6,95 % (BS35, je Staat) gekürzt, Dividende angerechnet;
  B1 nur Beitragsanspruch (politischer Anteil p entfällt), Dividende angerechnet;
  B2 nur Beitragsanspruch, Dividende ersetzt die politische Zusage (keine Anrechnung auf den Beitragsanspruch);
  jeweils mit dem Deckel ein Zehntel (weit, wie v4.107): Jahr unter 60 % BIP, und die zumutbare Rückgabequote q (Anteil des Beitragsanspruchs,
  der bei Deckel und Fondszins zurückgegeben werden kann, damit 2098 die 60 % erreicht werden).
Ausgabe: daten/aggregate/rentenanspruch_neustart.json
"""
import contextlib, importlib.util, io, json, tomllib
from pathlib import Path

W = Path(__file__).resolve().parent.parent
AGG = W / "daten" / "aggregate"
P = tomllib.loads((W / "modell" / "rentenanspruch_neustart.toml").read_text(encoding="utf-8"))


def lade(name, datei):
    spec = importlib.util.spec_from_file_location(name, W / "modell" / datei)
    m = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(m)
    return m


NA = lade("na_r", "neustart_altlastendienst.py")
AD, ME, DGM = NA.AD, NA.ME, NA.DGM
SZ = DGM.ALM.SZ
K_GELTEND = SZ.KUERZUNG
Z_PFAD = SZ.z_pfad


def z_variante(div28, dy, regel, p=0.0, q=1.0):
    """Z-Reihe (Klub, % BIP, real wie fonds_c) für eine Regel; q skaliert den Beitragsanspruch (zumutbare Rückgabe)."""
    def zp(c, rente_pct, anteil65, div_erw, fak):
        je = rente_pct / anteil65 * 100
        out = []
        for j in range(2028, 2101):
            f = SZ.z_anteil_vor_stichtag(j)
            zahl = anteil65 * fak(j) * SZ.kopplung_faktor(j)
            # wie sozialschutz.z_pfad mit anteiliger Verrechnung (T1): der Altanteil f verrechnet die Dividende nur zu f
            if regel == "G":
                ueber = f * max(je * (1 - SZ.kuerzung(c)) - div_erw, 0.0)
            elif regel == "B1":
                ueber = f * max(q * je * (1 - p) - div_erw, 0.0)
            else:                                            # B2: Dividende ersetzt den politischen Teil; Beitragsanspruch ohne Anrechnung
                ueber = f * q * je * (1 - p)
            b1 = SZ.P.get("rentner", {}).get("grundauskommen_bestand_pct_bip", 0.0) * f * fak(j)
            out.append(dict(land=c, jahr=j, anteil_vor_stichtag=f, z_pct_bip=zahl / 100 * ueber + b1))
        return out
    SZ.z_pfad = zp
    try:
        return NA.z_reihe(div28, dy)
    finally:
        SZ.z_pfad = Z_PFAD


def main():
    k0 = AD.kosten_basis()
    u, _ = AD.uebergang(2030)
    ausg = {j: k0[j] + u[j] for j in ME.JAHRE}
    AD.lauf(40, ausg, extra=0.24)
    div28, dy, _ = NA._fang["x"]
    d0 = DGM.ALM.G["schuldenquote_2028"]
    Z_ = P["zumutbar"]
    deckel = Z_["deckel_anteil_steuern"] * Z_["steuern_pct_bip"]
    cw = lambda j: deckel - ausg.get(j, ausg[max(ausg)])
    # Rentenausgabe je Rentner gegen Dividende (DE) zur Einordnung
    rente_de = SZ.wert("DE", "GF1002") + SZ.wert("DE", "GF1003")
    a65 = float(SZ.D["anteil_65plus"]["DE"]["wert"])
    k = DGM.ALM.G["anteil_minderjaehrige"] / 100
    je_de = rente_de / a65 * 100
    div_erw = div28 / (1 - k / 2)
    erg = dict(rente_je_rentner_de_pct_bip_je_kopf=round(je_de, 1), dividende_je_erwachsenem_pct_bip_je_kopf=round(div_erw, 1),
               politischer_anteil_je_rentner_de=round(je_de * P["gesetzliche_rente_de"]["anteil_politisch"], 1), regeln={})
    for p in [P["gesetzliche_rente_de"]["anteil_politisch"]] + P["gesetzliche_rente_de"]["spanne"]:
        for regel in (["G"] if p == P["gesetzliche_rente_de"]["anteil_politisch"] else []) + ["B1", "B2"]:
            zs = z_variante(div28, dy, regel, p)
            name = regel if regel == "G" else f"{regel} p={p:.2f}"
            r = dict(z_2028=round(zs[0], 2), z_2040=round(zs[12], 2), z_2060=round(zs[32], 2), z_summe_2028_2100=round(sum(zs), 1))
            for i in Z_["zinsen"]:
                pw = NA.pfad(cw, zs, dy, i / 100, d0, 2200)
                r[f"zins_{i}"] = dict(unter_60=next((j for j, v in pw.items() if v <= 60), None), spitze=round(max(pw.values())), schuld_2098=round(pw[2098], 1))
                dmin = NA.bisekt(lambda dk: NA.pfad(lambda j: dk - ausg.get(j, ausg[max(ausg)]), zs, dy, i / 100, d0, 2098)[2098] - Z_["ziel_quote"], 0.0, 8.0, n=40)
                r[f"zins_{i}"]["dienst_noetig_pct_bip"] = round(dmin, 2)
                r[f"zins_{i}"]["dienst_noetig_anteil_steuern_pct"] = round(dmin / Z_["steuern_pct_bip"] * 100, 1)
                if regel != "G":
                    def f(q):
                        return NA.pfad(cw, z_variante(div28, dy, regel, p, q), dy, i / 100, d0, 2098)[2098] - Z_["ziel_quote"]
                    q = 1.0 if f(1.0) <= 0 else NA.bisekt(lambda x: f(1 - x), 0.0, 1.0, n=30)
                    r[f"zins_{i}"]["rueckgabequote_zumutbar"] = 1.0 if q == 1.0 else round(1 - q, 3)
            erg["regeln"][name] = r
    E = dict(version=P["version"], status="Prüfrechnung", ergebnis=erg, deckel_pct_bip=round(deckel, 2),
             hinweis="Prozent des BIP (Klub, Mischland), real wie stellschrauben.fonds_c. Politischer Anteil 31 % aus der deutschen gesetzlichen "
                     "Rente für alle Staaten und Beamtenpensionen übernommen (Annahme). Kosten der Mindestrente im Netz für Rentner, die mit dem "
                     "Beitragsanspruch unter den Grundbedarf fallen, sind nicht gegengerechnet (R32).")
    (AGG / "rentenanspruch_neustart.json").write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(erg, ensure_ascii=False, indent=0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
