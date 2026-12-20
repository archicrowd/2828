#!/usr/bin/env python3
"""Upload-Paket der deutschen Webseite Stand D (v5.6.0).

Stellt zusammen, was auf dem Server die deutsche Seite (de.html, Stand C) ersetzt:
  de.html            aus seite/stand-d/de-hochladen.html (gebaut mit stand_d_bau.py; ohne Vorentwurf-Hinweis, Impressum wie bisher,
                     Schriften aus fonts/ auf dem Server)
  sdg/SDG<n>DE.jpg   die 17 offiziellen Symbole (deutsche Fassung UNRIC), soweit in seite/stand-d/sdg/ vorhanden
  LIESMICH-HOCHLADEN.txt
Nicht im Paket: fonts/ (liegt auf dem Server; geprüft wird, dass die Seite nur dort vorhandene Schriften verlangt), die übrigen
Sprachfassungen (stehen weiter auf Stand C, R34).

Aufruf: python3 seite/werkzeuge/paket_d_bau.py [Zielordner]   (Vorgabe: ../paket-stand-d neben dem Repository; im Repository meldet die Projektprüfung den Ordner als verwaist)
"""
import re
import shutil
import sys
import zipfile
from pathlib import Path

W = Path(__file__).resolve().parents[2]
QUELLE = W / "seite" / "stand-d" / "de-hochladen.html"
SDG = W / "seite" / "stand-d" / "sdg"
VERSION = "v5.6.0"
ZIEL = Path(sys.argv[1]) if len(sys.argv) > 1 else W.parent / "paket-stand-d" / "de"
SCHRIFTEN_ALT = W / "seite" / "stand-a-national" / "de.html"


def main() -> int:
    html = QUELLE.read_text(encoding="utf-8")
    muster = re.compile(r"url\('(fonts/[^']+)'\)")
    alt = set(muster.findall(SCHRIFTEN_ALT.read_text(encoding="utf-8")))
    neu = set(muster.findall(html))
    if not neu <= alt:
        sys.exit(f"FEHLER: de.html verlangt Schriften, die auf dem Server fehlen könnten: {sorted(neu - alt)}")
    if "fonts.googleapis" in html or 'class="vorentwurf"' in html:
        sys.exit("FEHLER: Fassung zum Hochladen enthält noch Vorentwurf-Bestandteile")
    verlangt = sorted(set(re.findall(r'src="(sdg/SDG\d+DE\.jpg)"', html)))
    vorhanden = sorted(p.name for p in SDG.glob("SDG*DE.jpg"))
    if ZIEL.exists():
        shutil.rmtree(ZIEL)
    (ZIEL / "sdg").mkdir(parents=True)
    shutil.copy2(QUELLE, ZIEL / "de.html")
    for n in vorhanden:
        shutil.copy2(SDG / n, ZIEL / "sdg" / n)
    fehlt = 17 - len(vorhanden)
    (ZIEL / "LIESMICH-HOCHLADEN.txt").write_text(
        f"Das Goldene Drittel – deutsche Seite Stand D ({VERSION})\n\n"
        "1. de.html ersetzt die bisherige de.html im Wurzelverzeichnis der Seite.\n"
        "2. Ordner sdg/ neben de.html hochladen (17 Symbole der Ziele, deutsche Fassung UNRIC, unverändert).\n"
        "3. fonts/ bleibt auf dem Server unverändert.\n"
        "4. Die übrigen Sprachfassungen (en, fr, it, es, pl) stehen weiter auf Stand C und zeigen andere Zahlen.\n\n"
        + (f"ACHTUNG: {fehlt} Symbole fehlen; die Seite zeigt dort Nummernfelder.\n" if fehlt else "Alle 17 Symbole enthalten.\n"),
        encoding="utf-8")
    dateien = sorted(p for p in ZIEL.rglob("*") if p.is_file())
    zipname = ZIEL.parent / f"Webseite-{VERSION}-de.zip"
    with zipfile.ZipFile(zipname, "w", zipfile.ZIP_DEFLATED) as z:
        for p in dateien:
            z.write(p, p.relative_to(ZIEL))
    for p in dateien:
        print(f"{p.relative_to(ZIEL)!s:<30}{p.stat().st_size:>9} Bytes")
    print(f"Schriften geprüft ({len(neu)} verlangt, alle auf dem Server). Symbole: {len(vorhanden)} von 17 (verlangt in de.html: {len(verlangt)}). Paket: {zipname}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
