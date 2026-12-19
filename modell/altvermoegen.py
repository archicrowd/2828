#!/usr/bin/env python3
"""Altvermögen und Altlasten als Paar: Potenzial, Bedarf der Übergangsmaßnahmen, Zielbudget (Logbuch v5.2.0). Prüfrechnung.

Auftrag der Initiative (18.12.2026): Für arme Rentner und das unterste Einkommenszehntel eine bessere Lösung; zeitliche Effekte und befristete
Übergangsmaßnahmen berücksichtigen; Start nicht vor Ablauf von fünf Jahren; ein Werkzeug im Altlastenbaukasten: Staatsreserven und nicht
benötigtes Vermögen auflösen, als allgemein gehaltenes Aufgabenheft der Umstellung mit Zielbudget. Altvermögen und Altlasten bilden ein Paar.

1. Potenzial: Finanzvermögen des Öffentlichen Gesamthaushalts (Destatis) × Mobilisierungsquote je Instrument (Struktur nach Bundesbank,
   Quoten als Annahme), Rücklagen der Sozialversicherung, Abzug zweckgebundener Fonds. Gold der Bundesbank nur als Merkposten.
2. Bedarf: Barwerte des Besitzstands für Bestandsrentner aus treffgenauigkeit.json (befristet: Einmalvermögen nur für Einmalaufgaben);
   Einmalbetrag in den Altlastendienst, der die Anteilsrente q auf 100 % hebt (stand_d, Pfad der Altschuld bei geringerer Anfangsschuld).
3. Zielbudget: Bedarf der befristeten Aufgaben gegen das Potenzial; dauerhafte Regeln (Grundauskommen) gehören ins Grundsystem.
Ausgabe: daten/aggregate/altvermoegen.json
"""
import contextlib, importlib.util, io, json, math, tomllib
from pathlib import Path

W = Path(__file__).resolve().parent.parent
AGG = W / "daten" / "aggregate"
P = tomllib.loads((W / "modell" / "altvermoegen.toml").read_text(encoding="utf-8"))
TG = json.loads((AGG / "treffgenauigkeit.json").read_text(encoding="utf-8"))
SD = json.loads((AGG / "stand_d.json").read_text(encoding="utf-8"))


def lade(name, datei):
    spec = importlib.util.spec_from_file_location(name, W / "modell" / datei)
    m = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(m)
    return m


def potenzial():
    B, S, Q = P["bestand"], P["struktur"], P["quote"]
    gv = S["geldvermoegen"]
    anteile = dict(einlagen=S["einlagen"] / gv,
                   wertpapiere_und_fonds=(S["schuldverschreibungen"] + S["aktien_boerse_inland"] + S["aktien_boerse_ausland"] + S["investmentfonds"]) / gv,
                   kredite=S["kredite"] / gv,
                   anteilsrechte_unternehmen=(S["aktien_nicht_boerse"] + S["sonstige_anteilsrechte"]) / gv,
                   sonstige_forderungen=S["sonstige_forderungen"] / gv)
    # Die maschinell gelesenen Positionen ergeben 1,2 % mehr als die gelesene Summe (an der Quelle zu prüfen); Struktur auf die Positionen normiert
    abw = sum(anteile.values()) - 1
    assert abs(abw) < 0.02, anteile
    anteile = {k: v / (1 + abw) for k, v in anteile.items()}
    q_w = sum(anteile[k] * Q[k] for k in anteile)
    ohne_sv = B["gesamt"] - B["sozialversicherung"]
    korb = {k: round(ohne_sv * anteile[k] * Q[k], 1) for k in anteile}
    sv = B["sozialversicherung"] * Q["sozialversicherung"]
    abzug = sum(P["zweckgebunden"].values())
    summe = ohne_sv * q_w + sv - abzug
    bip = P["bip_2028_mrd"]
    return dict(bestand_mrd=B["gesamt"], quote_gewichtet_ohne_sv=round(q_w, 3), koerbe_mrd=korb, sozialversicherung_mrd=round(sv, 1),
                zweckgebunden_abzug_mrd=abzug, summe_mrd=round(summe, 0), summe_pct_bip_2028=round(summe / bip * 100, 1),
                anteile_struktur={k: round(v, 3) for k, v in anteile.items()}, abweichung_positionen_summe_pct=round(abw * 100, 1),
                spanne_mrd=dict(niedrig=round((ohne_sv * q_w * 0.5 + sv * 0.5 - abzug), 0), hoch=round((ohne_sv * q_w * 1.5 + B["sozialversicherung"] - abzug), 0)))


def altlast_q():
    """Einmalbetrag (% BIP) in den Altlastendienst, mit dem die Anteilsrente q 100 % erreicht (Ziel 60 % BIP bis 2098)."""
    SDm = lade("sd_av", "stand_d.py")
    G, A_ = SDm.G, SDm.A_
    NA, AD, DGM, RN, ME, ST = SDm.NA, SDm.AD, SDm.DGM, SDm.RN, SDm.ME, SDm.ST
    ks, x = G["nicht_arbeit_satz"], G["vermoegen"]["mehr_pct_bip"]
    with contextlib.redirect_stdout(io.StringIO()):
        a = SD["grundsystem"]["anteil_fest_pct"] / 100
        ent = SD["grundsystem"]["zuschlagsanteil_abgezogen_pct_bip"]
        SDm.grund(a, ent, x, ks)
        div28, dy, _ = NA._fang["x"]
        k_mehr = ST.kapital(ks)[0] - ST.kapital(38)[0]
    steuern = 31.17 + sum(ME.SCHRAUBEN[n]["wirkung"][2028] for n in ("Boden 2.0 %", "Kapital 38 %", "Subventionen mittel")) + ST.P["co2"]["k3_minus_k2_2028"] + k_mehr + x
    deckel = A_["deckel_anteil_steuern"] * steuern
    k0 = AD.kosten_basis()
    u, _ = AD.uebergang(2030)
    import numpy as _np
    ub_t = sorted((int(k), v) for k, v in A_.get("ueberleben", {"0": 1.0}).items())
    bs = lambda j: A_.get("besitzstand_boden_mrd", 0.0) / SDm.P["bip_2028_mrd"] * 100 * float(_np.interp(j - SDm.P["jahr"], [x for x, _ in ub_t], [v for _, v in ub_t]))
    ueb = {j: k0[j] + u[j] + bs(j) for j in ME.JAHRE}                  # v5.5: wie stand_d (Besitzstand am Boden E32b)
    cw = lambda j: deckel - ueb.get(j, ueb[max(ueb)])
    d0 = DGM.ALM.G["schuldenquote_2028"]
    p = A_["politischer_anteil"]
    pfad = lambda q, d: NA.pfad(cw, RN.z_variante(div28, dy, "B2", p, q), dy, A_["fondszins"] / 100, d, 2200)
    def quote(d):
        if pfad(1.0, d)[A_["ziel_jahr"]] <= A_["ziel_quote"]:
            return 1.0
        return math.floor((1 - NA.bisekt(lambda y: pfad(1 - y, d)[A_["ziel_jahr"]] - A_["ziel_quote"], 0.0, 1.0, n=30)) * 1000) / 1000   # wie stand_d (Korrektur 101)
    q0 = quote(d0)
    assert abs(q0 - SD["altlastendienst"]["anteilsrente_q"]) < 0.002, (q0, SD["altlastendienst"]["anteilsrente_q"])
    # kleinste Senkung der Anfangsschuld, mit der q = 1
    lo, hi = 0.0, d0
    for _ in range(40):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if quote(d0 - m) < 1.0 else (lo, m)
    einmal = hi
    pf0, pf1 = pfad(q0, d0), pfad(1.0, d0 - einmal)
    je = {f"{s}_pct_bip": quote(d0 - s) for s in (2, 4, 6)}
    return dict(anfangsschuld_pct_bip=d0, q_heute=q0, einmalbetrag_fuer_q100_pct_bip=round(einmal, 2),
                einmalbetrag_fuer_q100_mrd=round(einmal / 100 * P["bip_2028_mrd"], 0), q_bei_einmalbetrag=je,
                fondsspitze_vorher_pct_bip=round(max(pf0.values())), fondsspitze_nachher_pct_bip=round(max(pf1.values())))


def main():
    pot = potenzial()
    z, zv = TG["zeitpfad_besitzstand"], TG["variante_nur_grv"]["zeitpfad_besitzstand"]
    hb = TG["hebel"]
    bedarf = dict(
        besitzstand_untere_haelfte_abschmelzend=dict(barwert_mrd=z["abschmelzend"]["H3_untere_haelfte"]["summe_barwert_mrd"],
                                                    spanne_nur_grv_mrd=zv["abschmelzend"]["H3_untere_haelfte"]["summe_barwert_mrd"]),
        besitzstand_untere_haelfte_lebenslang=dict(barwert_mrd=z["real_lebenslang"]["H3_untere_haelfte"]["summe_barwert_mrd"],
                                                  spanne_nur_grv_mrd=zv["real_lebenslang"]["H3_untere_haelfte"]["summe_barwert_mrd"]),
        einschleifzone_abschmelzend=dict(barwert_mrd=z["abschmelzend"]["H4_einschleifzone"]["summe_barwert_mrd"],
                                         spanne_nur_grv_mrd=zv["abschmelzend"]["H4_einschleifzone"]["summe_barwert_mrd"],
                                         start_mrd_jahr=z["abschmelzend"]["H4_einschleifzone"]["kosten_mrd"][str(P["start_jahr"])]),
        einschleifzone_lebenslang=dict(barwert_mrd=z["real_lebenslang"]["H4_einschleifzone"]["summe_barwert_mrd"],
                                       spanne_nur_grv_mrd=zv["real_lebenslang"]["H4_einschleifzone"]["summe_barwert_mrd"]),
        besitzstand_alle_abschmelzend=dict(barwert_mrd=z["abschmelzend"]["H2_alle"]["summe_barwert_mrd"],
                                           spanne_nur_grv_mrd=zv["abschmelzend"]["H2_alle"]["summe_barwert_mrd"]),
        dauerhaft_grundsystem=dict(hinweis="Grundauskommen mindestens heutiges Bürgergeldniveau (H0) und CO₂-Mehrkosten im Grundbedarf (H1): dauerhafte Regel, nicht aus Einmalvermögen",
                                   kosten_mrd_jahr=round(hb["H0_boden_mindestens_heute"]["kosten_mrd_jahr"] + hb["H1_grundbedarf_co2"]["kosten_mrd_jahr"], 1)))
    aq = altlast_q()
    bedarf["altlastendienst_q100"] = dict(barwert_mrd=aq["einmalbetrag_fuer_q100_mrd"], pct_bip=aq["einmalbetrag_fuer_q100_pct_bip"])
    # Dividendenwirkung der dauerhaften Regeln (Überschlag): Dividende 2028 in % BIP je Punkt Anteil
    hp = json.loads((AGG / "haushaltsplan_d.json").read_text(encoding="utf-8"))
    je_punkt = hp["ausgaben"]["dividende"] / SD["grundsystem"]["anteil_fest_pct"]
    dauer_pct = bedarf["dauerhaft_grundsystem"]["kosten_mrd_jahr"] / P["bip_2028_mrd"] * 100
    bedarf["dauerhaft_grundsystem"]["pct_bip"] = round(dauer_pct, 3)
    bedarf["dauerhaft_grundsystem"]["anteil_punkte_ueberschlag"] = round(dauer_pct / je_punkt, 2)
    # Zielbudget: Sanfte Landung (Einschleifzone, abschmelzend, obere Spanne) + 10 % Reserve; Ausbaustufe: lebenslanger realer Besitzstand
    ziel = round(bedarf["einschleifzone_abschmelzend"]["spanne_nur_grv_mrd"] * 1.1 / 10) * 10
    ausbau = round(bedarf["einschleifzone_lebenslang"]["spanne_nur_grv_mrd"] * 1.1 / 10) * 10
    rest = pot["summe_mrd"] - ziel
    je_pct = (aq["q_bei_einmalbetrag"]["6_pct_bip"] - aq["q_heute"]) / 6
    E = dict(version=P["version"], status="Prüfrechnung (Aufgabenheft; Quoten und Zielbudget sind Vorschläge, nicht beschlossen)", start_jahr=P["start_jahr"],
             kaufkraft="Bestände nominal Ende 2025, Bedarf in Kaufkraft 2026 (Abweichung vernachlässigt)",
             potenzial=pot, bedarf=bedarf, altlastendienst=aq,
             zielbudget=dict(mrd=ziel, pct_bip_2028=round(ziel / P["bip_2028_mrd"] * 100, 1),
                             zusammensetzung="Sanfte Landung: Besitzstand der Bestandsrentner bis zum Median voll, bis zum 3. Quartil abnehmend, nominal eingefroren; obere Spanne (kleine Renten nur GRV) + 10 % Reserve",
                             ausbaustufe_mrd=ausbau, ausbaustufe="Besitzstand der Einschleifzone real und lebenslang (obere Spanne) + 10 % Reserve",
                             deckung_durch_potenzial_pct=round(pot["summe_mrd"] / ziel * 100),
                             rest_fuer_altlastendienst_mrd=round(rest), rest_q_wirkung_punkte=round(rest / P["bip_2028_mrd"] * 100 * je_pct * 100, 1),
                             q_punkte_je_pct_bip=round(je_pct * 100, 2)),
             merkposten=P["merkposten"], quellen=dict(bestand=P["bestand"]["quelle"], struktur=P["struktur"]["quelle"]))
    (AGG / "altvermoegen.json").write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Potenzial", pot)
    print("Bedarf", json.dumps(bedarf, ensure_ascii=False))
    print("Altlast", aq)
    print("Zielbudget", E["zielbudget"])


if __name__ == "__main__":
    main()
