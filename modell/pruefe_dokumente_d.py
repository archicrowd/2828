#!/usr/bin/env python3
"""Prüft, ob Kurzfassung, Konzept und Working Paper Stand D (dokumente/stand-d/*.pdf) die geltenden Zahlen tragen (Nahtstelle N81, v5.11.0).

Liest den Text der PDF (pdftotext) und sucht die Kernwerte aus stand_d.json, zwei_schichten.json und stand_d_laender.json in deutscher
Schreibweise. Fehlt ein Wert, ist das Dokument veraltet: neu bauen mit dokumente/werkzeuge/konzept_d_bau.js (--kurz bzw. ohne) und soffice, Working Paper mit working_paper_d_bau.py --pdf.
Rückgabe 0 = alle Werte gefunden, 1 = veraltet oder Datei fehlt.
"""
import json, subprocess, sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent
AGG = W / "daten" / "aggregate"
DOK = W / "dokumente" / "stand-d"


def de(x, n=0):
    return f"{x:,.{n}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def en(x, n=0):
    return f"{x:,.{n}f}"


def main():
    SD = json.loads((AGG / "stand_d.json").read_text(encoding="utf-8"))
    ZS = json.loads((AGG / "zwei_schichten.json").read_text(encoding="utf-8"))
    LD = json.loads((AGG / "stand_d_laender.json").read_text(encoding="utf-8"))["staaten"]
    g, a, p28 = SD["grundsystem"], SD["altlastendienst"], SD["grundsystem"]["paket"]["2028"]
    werte = [f"{de(p28['bar_erwachsen'])} €", f"{de(p28['gesamt_erwachsen'])} €", f"{de(p28['bar_kind'])} €", f"{de(g['anteil_fest_pct'], 1)} %",
             f"{de(a['deckel_pct_bip'], 2)} %", f"{de(ZS['gesamt']['gesamt']['mit_mehr_pct'], 1)} %", f"{de(ZS['schicht1_grundsystem']['gesamt']['mit_mehr_pct'], 1)} %",
             f"{de(SD['gesamtlast_pct_bip']['zusammen'], 1)} %"] + [f"{de(LD[c]['paket_erwachsen_eur']['2028'])} €" for c in ("FR", "IT", "ES", "PL", "EU30")]
    konzept = werte + [f"{de(a['anteilsrente_q'] * 100, 0)} %", str(a["unter_60"])]
    konzept.append(f"{de(g['ohne_ki']['anteil_tragbar_pct'], 1)} %")   # Korrektur 103
    wp = [f"{en(p28['bar_erwachsen'])} €", f"{en(p28['gesamt_erwachsen'])} €", f"{en(g['anteil_fest_pct'], 1)} %", f"{en(a['deckel_pct_bip'], 2)} %",
          f"{en(ZS['gesamt']['gesamt']['mit_mehr_pct'], 1)} %", f"{en(ZS['schicht1_grundsystem']['gesamt']['mit_mehr_pct'], 1)} %", f"{en(SD['gesamtlast_pct_bip']['zusammen'], 1)} %",
          f"{en(a['anteilsrente_q'] * 100, 0)} %", str(a["unter_60"]), f"{en(g['ohne_ki']['anteil_tragbar_pct'], 1)} %"] + \
         [f"{en(LD[c]['paket_erwachsen_eur']['2028'])} €" for c in ("FR", "IT", "ES", "PL", "EU30")]
    fehler = 0
    for datei, soll in (("Goldenes-Drittel-Kurzfassung-Stand-D.pdf", werte), ("Goldenes-Drittel-Konzept-Stand-D.pdf", konzept),
                        ("Golden-Third-Working-Paper-Stand-D.pdf", wp)):
        p = DOK / datei
        if not p.exists():
            print(f"FEHLT: {p.relative_to(W)}"); fehler += 1; continue
        text = subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True, text=True).stdout.replace("\u202f", " ").replace("\u00a0", " ")
        text = " ".join(text.split())
        fehlt = [w for w in soll if w not in text]
        if fehlt:
            print(f"VERALTET: {datei}: nicht gefunden {fehlt}"); fehler += 1
        else:
            print(f"OK: {datei} ({len(soll)} Kernwerte)")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
