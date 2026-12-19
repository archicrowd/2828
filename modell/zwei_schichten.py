#!/usr/bin/env python3
"""Verteilung in zwei Schichten (R43) und Baukasten der nationalen Altlastenverwaltung (R44) (Logbuch v5.5.0). Prüfrechnung.

Schicht 1 – Grundsystem: alle Regeln von Stand D, aber die alten Renten unverändert (als würde die Altlast voll bedient) und das einheitliche
            Grundauskommen für alle (1.035 / 1.553 €). So ist die Wirkung des Grundsystems in allen Ländern gleich gerechnet.
Schicht 2 – nationale Altlast (Beispiel Deutschland): Rückgabe nach B2 mit Anteilsrente q, Besitzstand am Boden (E32b), Altersausgleich.
Gesamt     = geltender Fall von Stand D (stand_d.json). Schicht 2 = Gesamt − Schicht 1 (Mittelwerte je Gruppe, gleiche Gewichte).
Baukasten: Kosten jeder Stellschraube in Mrd. € und in Punkten von q (grundsystem_regeln.json, treffgenauigkeit.json, altvermoegen.json).
Ausgabe: daten/aggregate/zwei_schichten.json
"""
import contextlib, importlib.util, io, json, tomllib
from pathlib import Path

W = Path(__file__).resolve().parent.parent
AGG = W / "daten" / "aggregate"
P = tomllib.loads((W / "modell" / "zwei_schichten.toml").read_text(encoding="utf-8"))
SDP = tomllib.loads((W / "modell" / "stand_d.toml").read_text(encoding="utf-8"))
SD = json.loads((AGG / "stand_d.json").read_text(encoding="utf-8"))
FALL = "E mit CO₂ und Boden (Stundung ab 65, keine Umlage)"


def lade(name, datei):
    spec = importlib.util.spec_from_file_location(name, W / "modell" / datei)
    m = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(m)
    return m


def main():
    CB = lade("cb_zs", "co2_boden_haushalte.py")
    ME, QO = CB.ME, CB.QO
    a = SD["grundsystem"]["anteil_fest_pct"] / 100
    A_ = SDP["altlastendienst"]
    RG = SDP["grundsystem"]["regeln"]
    D = ME.ziel_eur(SDP["jahr"], a)
    f = A_["deckel_anteil_steuern"] / (QO.FONDS / 31.22)
    bar = D * ME.TOPF
    voll = lambda z, satz=None, jahre=None: z + 12 * bar                      # alte Rente unverändert, Dividende dazu
    with contextlib.redirect_stdout(io.StringIO()):
        G = CB.main(a=a, D=D, f=f, kuerze=voll, nur_haushalte=True,
                    rentner_regel={"anrechnung_arbeit": RG["rentner_anrechnung_arbeit"], "boden_monat": P["schicht1"]["boden_monat"]},
                    co2_grundbedarf=RG["co2_im_grundbedarf"])
    g, t = G["faelle"][FALL], SD["haushalte"]["faelle"][FALL]
    gruppen = ("gesamt", "erwerbsalter", "rentner", "mieter", "eigentuemer")
    s1 = {k: g[k] for k in gruppen}
    s2 = {k: dict(mittel_eur=t[k]["mittel_eur"] - g[k]["mittel_eur"]) for k in gruppen}
    ges = {k: t[k] for k in gruppen}
    dez = [dict(dezil=i + 1, schicht1_eur=g["dezile"][i]["mittel_eur"], schicht1_mit_mehr_pct=g["dezile"][i]["mit_mehr_pct"],
                schicht2_eur=t["dezile"][i]["mittel_eur"] - g["dezile"][i]["mittel_eur"], gesamt_eur=t["dezile"][i]["mittel_eur"],
                gesamt_mit_mehr_pct=t["dezile"][i]["mit_mehr_pct"]) for i in range(10)]
    # Baukasten
    GR = json.loads((AGG / "grundsystem_regeln.json").read_text(encoding="utf-8"))
    TG = json.loads((AGG / "treffgenauigkeit.json").read_text(encoding="utf-8"))
    AV = json.loads((AGG / "altvermoegen.json").read_text(encoding="utf-8"))
    je = GR["je_mrd_q_punkte"]
    h4 = TG["hebel"]["H4_einschleifzone"]["kosten_mrd_jahr_start"]
    bk = {k: dict(v) for k, v in P["baukasten"].items()}
    bk["q"]["deutschland"] = dict(wert=SD["altlastendienst"]["anteilsrente_q"], mit_zinsregel=SD["altlastendienst"]["anteilsrente_q_zinsregel"],
                                  bei_hoeherer_altschuld=SD["altlastendienst"]["anteilsrente_q_bei_hoeherer_altschuld"])
    bk["besitzstand"]["deutschland"] = dict(kosten_start_mrd_jahr=h4, q_punkte_falls_im_deckel=round(h4 * je, 1),
                                            barwert_abschmelzend_mrd=TG["zeitpfad_besitzstand"]["abschmelzend"]["H4_einschleifzone"]["summe_barwert_mrd"],
                                            zielbudget_altvermoegen_mrd=AV["zielbudget"]["mrd"])
    bk["freibetrag"]["deutschland"] = dict(kosten_mrd_jahr=GR["e32"]["c_freibetrag_beispiel"]["kosten_mrd_jahr"], q_punkte=GR["e32"]["c_freibetrag_beispiel"]["q_punkte"])
    bk["boden"]["deutschland"] = dict(kosten_mrd_jahr=GR["e32"]["b_boden_besitzstand"]["kosten_mrd_jahr"], q_punkte=GR["e32"]["b_boden_besitzstand"]["q_punkte"],
                                      in_stand_d="enthalten (E32b)")
    bk["altvermoegen"]["deutschland"] = dict(potenzial_mrd=AV["potenzial"]["summe_mrd"], rest_mrd=AV["zielbudget"]["rest_fuer_altlastendienst_mrd"],
                                             q_punkte_rest=AV["zielbudget"]["rest_q_wirkung_punkte"])
    E = dict(version=P["version"], status="Prüfrechnung (Darstellung; Gesamt = geltender Fall Stand D)", fall=FALL, jahr=2028, kaufkraft=2026,
             schicht1_grundsystem=s1, schicht2_altlast_deutschland=s2, gesamt=ges, dezile=dez, je_mrd_q_punkte=je, baukasten=bk,
             hinweis="Schicht 1 mit unveränderten alten Renten und einheitlichem Grundauskommen; Schicht 2 = Gesamt − Schicht 1. "
                     "Die Altlast ist nicht frei wählbar: der Deckel (ein Zehntel der Steuern) gilt; Schicht 1 zeigt, was das Grundsystem allein bewirkt.")
    (AGG / "zwei_schichten.json").write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Schicht 1", s1)
    print("Schicht 2", s2)
    print("Gesamt", ges)
    for x in dez:
        print(x)
    print("Baukasten", json.dumps({k: v.get("deutschland") for k, v in bk.items()}, ensure_ascii=False))


if __name__ == "__main__":
    main()
