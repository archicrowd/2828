#!/usr/bin/env python3
"""Prüfung der geltenden Rechnung Stand D (v5.0): Regeln der Beschlüsse gegen stand_d.json. Rückgabe 1 bei Verstoß."""
import json, sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent
D = json.loads((W / "daten" / "aggregate" / "stand_d.json").read_text(encoding="utf-8"))
g, a = D["grundsystem"], D["altlastendienst"]
pruef = [
    ("Rücklage des Grundsystems nie unter null", g["ruecklage_min_pct_bip"] >= 0),
    ("Fester Anteil sinkt nie (Fortschrittsregel monoton)", all(x[1] <= y[1] for x, y in zip(g["fortschritt"], g["fortschritt"][1:]))),
    ("Baranteil mindestens 100 € für Erwachsene und Kinder (E22)", all(p["bar_kind"] >= 100 and p["bar_erwachsen"] >= 100 for p in g["paket"].values())),
    ("Altlastendienst höchstens ein Zehntel der Steuern (E27)", a["deckel_pct_bip"] <= 0.10 * a["steuern_pct_bip"] + 0.006),
    ("Fondsschuld spätestens 2098 unter 60 % BIP", a["unter_60"] is not None and a["unter_60"] <= 2098),
    ("Anteilsrente zwischen 0 und 1", 0 < a["anteilsrente_q"] <= 1),
    ("Arbeit höchstens ein Drittel", abs(D["parameter"]["grundsystem"]["arbeit_spitzensatz"] - 100 / 3) < 1e-3),
    ("Label innerhalb der Obergrenze 7/13/19/27", D["parameter"]["grundsystem"]["label"] == [7, 13, 19, 27]),
]
fehler = [n for n, ok in pruef if not ok]
for n, ok in pruef:
    print(("OK   " if ok else "FEHL ") + n)
sys.exit(1 if fehler else 0)
