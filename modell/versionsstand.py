#!/usr/bin/env python3
"""Versionsstand der Ergebnisdateien aus der Git-Geschichte (Nachprüfung B27, Logbuch v5.7.1).

Das Feld „version“ einer Ergebnisdatei nennt die Fassung des Skripts oder Parameterfiles, das sie schreibt. Es wird von Hand gepflegt und
blieb oft stehen, wenn sich die Werte durch Änderungen an anderer Stelle bewegten (B27: 68 Dateien im Dezember 2026). Maßgeblich für den
Stand des Inhalts ist deshalb diese Liste: je Datei die letzte Version, in der sich der Inhalt (ohne das Feld „version“) geändert hat,
ermittelt aus `git log`. Weicht der Arbeitsstand vom letzten Commit ab, steht dort die laufende Version aus dem Logbuch (Band III).

Ausgabe: daten/aggregate/versionsstand.csv (Datei, Versionsfeld, letzte inhaltliche Änderung, Commit, Versionsfeld veraltet ja/nein).
Rückgabe 0; veraltete Felder sind ein Hinweis, kein Fehler.
"""
import csv, glob, json, re, subprocess
from pathlib import Path

W = Path(__file__).resolve().parent.parent
AGG = W / "daten" / "aggregate"
OHNE = ("version", "datum", "erstellt")


def git(*a):
    return subprocess.run(["git", *a], cwd=W, capture_output=True).stdout


def inhalt(b):
    try:
        d = json.loads(b)
    except Exception:
        return None
    if isinstance(d, dict):
        d = {k: v for k, v in d.items() if k not in OHNE}
    return json.dumps(d, sort_keys=True)


def schluessel(v):
    return tuple(int(x) for x in re.findall(r"\d+", v))


def laufende_version():
    t = (W / "logbuch" / "Versionsgeschichte-TAX-2828-BandIII.md").read_text(encoding="utf-8")
    v = re.findall(r"^### (v\d+\.\d+\.\d+)", t, flags=re.M)
    return max(v, key=schluessel) if v else "?"


def main():
    lv = laufende_version()
    zeilen, veraltet = [], 0
    for f in sorted(glob.glob(str(AGG / "*.json"))):
        rel = str(Path(f).relative_to(W))
        try:
            cur = json.loads(Path(f).read_text(encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(cur, dict) or "version" not in cur:
            continue
        vf = str(cur["version"])
        kopf = git("show", f"HEAD:{rel}")
        if not kopf:
            stand, commit = lv, "neu, nicht eingecheckt"
        elif inhalt(kopf) != inhalt(Path(f).read_bytes()):
            stand, commit = lv, "Arbeitsstand"
        else:
            stand, commit = "?", ""
            for r in git("log", "--format=%h %s", "--", rel).decode().splitlines():
                h = r.split()[0]
                vor, nach = git("show", f"{h}^:{rel}"), git("show", f"{h}:{rel}")
                if not vor or inhalt(vor) != inhalt(nach):
                    m = re.match(r"\S+ (v\d+\.\d+(?:\.\d+)?)", r)
                    stand, commit = (m.group(1) if m else "?"), h
                    break
        alt = bool(re.match(r"v\d", vf) and re.match(r"v\d", stand) and schluessel(vf) < schluessel(stand))
        veraltet += alt
        zeilen.append([rel, vf, stand, commit, "ja" if alt else "nein"])
    with open(AGG / "versionsstand.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["datei", "versionsfeld", "letzte_inhaltliche_aenderung", "commit", "versionsfeld_veraltet"])
        w.writerows(zeilen)
    print(f"Versionsstand: {len(zeilen)} Ergebnisdateien mit Versionsfeld, davon {veraltet} mit veraltetem Feld "
          f"(maßgeblich ist daten/aggregate/versionsstand.csv; laufende Version {lv})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
