#!/usr/bin/env python3
"""Upload-Paket der Webseite Stand D in sechs Sprachen (v5.9.0; bis v5.7.0 nur deutsch).

Stellt zusammen, was auf dem Server die Seiten von Stand C ersetzt:
  de.html, en.html, fr.html, it.html, es.html, pl.html   aus seite/stand-d/<sprache>-hochladen.html (stand_d_bau.py, stand_d_sprachen.py;
                     ohne Vorentwurf-Hinweis, Impressum wie bisher, Schriften aus fonts/ auf dem Server)
  sdg/SDG<n><SPRACHE>.jpg   die offiziellen Symbole der 17 Ziele je Sprache, soweit in seite/stand-d/sdg/ vorhanden
  dokumente/        Kurzfassung, Konzept (deutsch) und Working Paper (englisch) Stand D, aus dokumente/stand-d/ (v5.12.0)
  index.html         Weiterleitung nach Browsersprache, sonst Englisch (aus paket_bau.index_html)
  LIESMICH-HOCHLADEN.txt
Nicht im Paket: fonts/ (liegt auf dem Server; geprüft wird, dass die Seiten nur dort vorhandene Schriften verlangen).

Aufruf: python3 seite/werkzeuge/paket_d_bau.py [Zielordner]   (Vorgabe: ../paket-stand-d neben dem Repository; im Repository meldet die Projektprüfung den Ordner als verwaist)
"""
import re
import shutil
import sys
import zipfile
from pathlib import Path

W = Path(__file__).resolve().parents[2]
SDG = W / "seite" / "stand-d" / "sdg"
VERSION = "v5.12.0"
SPRACHEN = ("de", "en", "fr", "it", "es", "pl")
ZIEL = Path(sys.argv[1]) if len(sys.argv) > 1 else W.parent / "paket-stand-d" / "seite"
SCHRIFTEN_ALT = W / "seite" / "stand-a-national" / "de.html"


def main() -> int:
    muster = re.compile(r"url\('(fonts/[^']+)'\)")
    alt = set(muster.findall(SCHRIFTEN_ALT.read_text(encoding="utf-8")))
    if ZIEL.exists():
        shutil.rmtree(ZIEL)
    (ZIEL / "sdg").mkdir(parents=True)
    (ZIEL / "dokumente").mkdir()
    fehlen = {}
    verlinkt = set()
    for sp in SPRACHEN:
        quelle = W / "seite" / "stand-d" / f"{sp}-hochladen.html"
        html = quelle.read_text(encoding="utf-8")
        neu = set(muster.findall(html))
        if not neu <= alt:
            sys.exit(f"FEHLER: {sp}.html verlangt Schriften, die auf dem Server fehlen könnten: {sorted(neu - alt)}")
        if "fonts.googleapis" in html or 'class="vorentwurf"' in html:
            sys.exit(f"FEHLER: {sp}.html enthält noch Vorentwurf-Bestandteile")
        shutil.copy2(quelle, ZIEL / f"{sp}.html")
        verlinkt |= set(re.findall(r'href="dokumente/([^"]+)"', html))
        verlangt = sorted(set(re.findall(r'src="sdg/(SDG\d+[A-Z]{2}\.jpg)"', html)))
        for n in verlangt:
            if (SDG / n).exists():
                shutil.copy2(SDG / n, ZIEL / "sdg" / n)
        fehlen[sp] = [n for n in verlangt if not (SDG / n).exists()]
    # Anhänge: jede verlinkte Datei muss in dokumente/stand-d/ liegen (v5.12.0)
    for n in sorted(verlinkt):
        q = W / "dokumente" / "stand-d" / n
        if not q.exists():
            sys.exit(f"FEHLER: verlinkte Datei fehlt: dokumente/stand-d/{n}")
        shutil.copy2(q, ZIEL / "dokumente" / n)
    # index.html: Weiterleitung nach Browsersprache, sonst Englisch (wie Stand C, paket_bau.index_html)
    import importlib.util as _u
    _sp = _u.spec_from_file_location("paket_bau", W / "seite" / "werkzeuge" / "paket_bau.py")
    _pb = _u.module_from_spec(_sp)
    _sp.loader.exec_module(_pb)
    (ZIEL / "index.html").write_text(_pb.index_html(), encoding="utf-8")
    (ZIEL / "LIESMICH-HOCHLADEN.txt").write_text(
        f"Das Goldene Drittel – Webseite Stand D in sechs Sprachen ({VERSION})\n\n"
        "1. index.html, de.html, en.html, fr.html, it.html, es.html und pl.html ersetzen die bisherigen Dateien im Wurzelverzeichnis der Seite\n"
        "   (index.html leitet nach der Sprache des Browsers weiter, sonst auf en.html; ohne Cookies).\n"
        "2. Ordner sdg/ neben die Seiten hochladen (Symbole der 17 Ziele je Sprache, unverändert: SDG<n>DE.jpg, SDG<n>EN.jpg usw.).\n"
        "3. Ordner dokumente/ neben die Seiten hochladen: Kurzfassung und Konzept Stand D (deutsch), Working Paper Stand D (englisch).\n"
        "   Die alten Dateien TAX-Drittel-Kurzfassung.pdf und TAX-Drittel-Konzept.pdf (Stand C) werden nicht mehr verlinkt und können bleiben.\n"
        "4. fonts/ bleibt auf dem Server unverändert.\n"
        "5. Die Zahlen der Sprachfassungen stammen aus der Länderrechnung (stand_d_laender, Prüfrechnung); en zeigt das Mittel der 30 Staaten\n"
        "   und einen Rechner mit Länderwahl. Übersetzungen maschinell, muttersprachlich gegenzulesen.\n\n"
        + "".join(f"ACHTUNG {sp}: {len(f)} Symbole fehlen; die Seite zeigt dort Nummernfelder.\n" for sp, f in fehlen.items() if f),
        encoding="utf-8")
    dateien = sorted(p for p in ZIEL.rglob("*") if p.is_file())
    zipname = ZIEL.parent / f"Webseite-{VERSION}.zip"
    with zipfile.ZipFile(zipname, "w", zipfile.ZIP_DEFLATED) as z:
        for p in dateien:
            z.write(p, p.relative_to(ZIEL))
    for p in dateien:
        print(f"{p.relative_to(ZIEL)!s:<30}{p.stat().st_size:>9} Bytes")
    print(f"Schriften geprüft (alle auf dem Server). Fehlende Symbole je Sprache: { {k: len(v) for k, v in fehlen.items()} }. Paket: {zipname}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
