#!/usr/bin/env python3
"""Webseite Stand D, deutscher Vorentwurf (v5.1.0), mit Länder-Modus für die Sprachfassungen (v5.9.0).

Grundlage ist die vorhandene Seite seite/stand-c/de.html (Aufbau, Gestaltung, Grafiken: Stufentarif, Label, Ebenen, Geldfluss, Kommunenrechner,
Weltkarte der Teilnehmerstaaten, Vereinte Nationen). Dieses Skript übernimmt sie und ändert Abschnitt für Abschnitt:
  - Kopf: Vorzeichenwechsel im Zeitalter der Digitalisierung, das große Erbe, Kennzahlen von Stand D;
  - neu: „Der Vorzeichenwechsel“ (Quellen der Lasten heute und im Goldenen Drittel) und „Das große Erbe“ (Dividendenpaket);
  - Konzept: Regeln von Stand D, Label 7/13/19/27, Dividende als fester Anteil;
  - Geldfluss: Daten von Stand D (haushaltsplan_d.json), Altlastendienst statt Altlastenzuschlag;
  - Chancen: neue Verteilung nach Einkommenszehnteln statt Gini;
  - Zeitpfad: die Dividende wächst mit dem Fortschritt;
  - neu: die 17 Ziele mit dem, was das Konzept für jedes erreichen kann;
  - neu, am Ende: „Was von gestern bleibt“ (Altlasten, ein Zehntel, Rückgabe der Beiträge);
  - Mitmachen: Einladung an alle.
Elemente mit Zahlen aus Stand C, die Skripte der Seite brauchen (Rechner, 100-€-Regler, alter Zeitpfad, Gini), bleiben verborgen im Dokument.
Zahlen aus stand_d.json und haushaltsplan_d.json. Ausgabe: seite/stand-d/de.html (nicht veröffentlicht, ohne Impressum).
"""
import copy
import html
import json
import os
from pathlib import Path

W = Path(os.environ.get("TAX2828", Path(__file__).resolve().parents[2]))
# Länder-Modus (v5.9.0): STAND_D_LAND = FR, IT, ES, PL oder EU30 baut die deutsche Zwischenfassung mit den Zahlen des Landes
# (stand_d_laender.json); stand_d_sprachen.py übersetzt sie. ⟦LAND⟧ und ⟦HEUTE⟧ sind Platzhalter für die Übersetzung.
LAND = os.environ.get("STAND_D_LAND") or None
AGG = W / "daten" / "aggregate"
SD = json.loads((AGG / "stand_d.json").read_text(encoding="utf-8"))
HP = json.loads((AGG / "haushaltsplan_d.json").read_text(encoding="utf-8"))
ZS = json.loads((AGG / "zwei_schichten.json").read_text(encoding="utf-8"))
S = (W / "seite" / "stand-c" / "de.html").read_text(encoding="utf-8")
_i = S.index('<div><h4>Impressum und Datenschutz</h4><p>')
IMPRESSUM = S[_i:S.index('</p></div>', _i) + len('</p></div>')]          # für die Fassung zum Hochladen unverändert (Name nur im Impressum)
VERSION = "v5.9.2"
AUS_UPLOAD = W / "seite" / "stand-d" / "de-hochladen.html"
AUS = Path(os.environ["STAND_D_AUS"]) if LAND else W / "seite" / "stand-d" / "de.html"
e = html.escape

g, a, hh = SD["grundsystem"], SD["altlastendienst"], SD["haushalte"]
P = SD["parameter"]["grundsystem"]
p28, p60 = g["paket"]["2028"], g["paket"]["2060"]
fall = hh["faelle"]["E mit CO₂ und Boden (Stundung ab 65, keine Umlage)"]
vz = HP["vorzeichen"]
_q, _p = SD["altlastendienst"]["anteilsrente_q"], SD["parameter"]["altlastendienst"]["politischer_anteil"]
BSP = dict(rente=1500, beitrag=round(1500 * (1 - _p) * _q), div=SD["grundsystem"]["paket"]["2028"]["bar_erwachsen"], r4=55)   # R4: 55 € je Person (co2_boden_haushalte.toml)
BSP["summe"] = BSP["beitrag"] + BSP["div"] + BSP["r4"]
CUR = "€"


def de(x, n=0):
    s = f"{x:,.{n}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def eur(x):
    return de(x) + " " + CUR


def eur_de(x):
    """Beträge des deutschen Beispiels (Mikrosimulation) bleiben in Euro."""
    return de(x) + " €"


if LAND:
    LJ = json.loads((AGG / "stand_d_laender.json").read_text(encoding="utf-8"))["staaten"]
    LX = LJ[LAND]
    FXL = LX.get("fx", 1.0)
    CUR = "zł" if LAND == "PL" else "€"
    g, a = copy.deepcopy(g), copy.deepcopy(a)
    g["anteil_fest_pct"] = LX["anteil_pct"]["2028"]
    _bar, _kind, _netz = (round(LX[k]["2028"] * FXL) for k in ("dividende_bar_erwachsen_eur", "dividende_bar_kind_eur", "netz_je_einwohner_eur"))
    if "rechner" in LX:      # Baranteil wie im Rechner (ungerundet aus der Dividende vor Kinderanteil, in Landeswährung)
        _bar = round(LX["rechner"]["div"][0] * LX["rechner"]["topf"])
        _kind = round(LX["rechner"]["div"][0] * LX["rechner"]["topf"] * 0.8)
    p28 = dict(p28, bar_erwachsen=_bar, bar_kind=_kind, netz_x_je_einwohner=_netz, gesamt_erwachsen=_bar + _netz, gesamt_kind=_kind + _netz)
    p60 = dict(p60, bar_erwachsen=round(LX["rechner"]["div"][-1] * LX["rechner"]["topf"]) if "rechner" in LX else round(LX["dividende_bar_erwachsen_eur"]["2060"] * FXL))
    g["fortschritt"] = [[int(j), v] for j, v in LX["anteil_pfad_pct"].items()]
    g["drittel_erreicht"] = next((j for j, v in g["fortschritt"] if v >= 33.3), None)
    if LAND == "EU30":
        _q = LX["altlastendienst"]["anteilsrente_q_bip_gewichtet"]
        a.update(anteilsrente_q=_q, unter_60=2098)
        _r0 = round(1500 * LX["grundbedarf_monat_eur"] / LJ["DE"]["grundbedarf_monat_eur"] / 50) * 50
        BSP = dict(rente=_r0, beitrag=round(_r0 * (1 - _p) * _q), div=_bar, r4=None)
    else:
        a.update(anteilsrente_q=LX["altlastendienst"]["anteilsrente_q"], unter_60=LX["altlastendienst"]["unter_60"])
        _rb = LX["rentenbeispiel"]
        BSP = dict(rente=_rb["anspruch"], beitrag=_rb["rente_aus_beitraegen"], div=_bar, r4=None)
    BSP["summe"] = BSP["beitrag"] + BSP["div"]


def _finde(alt):
    """Die Seite setzt vor % und € ein geschütztes Leerzeichen; beide Schreibweisen zulassen."""
    for v in (alt, alt.replace(" %", "\xa0%").replace(" €", "\xa0€"), alt.replace(" %", "\xa0%")):
        if v in S:
            return v
    raise SystemExit(f"nicht gefunden: {alt[:80]}")


def ersetze(alt, neu, n=1):
    global S
    S = S.replace(_finde(alt), neu, n)


def zwischen(anfang, ende, neu, inklusiv=True):
    """Ersetzt den Text von anfang bis ende (inklusiv: einschließlich ende)."""
    global S
    anfang, ende = _finde(anfang), _finde(ende)
    i = S.index(anfang)
    j = S.index(ende, i) + (len(ende) if inklusiv else 0)
    S = S[:i] + neu + S[j:]


def verbergen(anfang, ende):
    """Legt den Bereich unsichtbar ab (bleibt für die Skripte im Dokument)."""
    global S
    anfang, ende = _finde(anfang), _finde(ende)
    i = S.index(anfang)
    j = S.index(ende, i) + len(ende)
    S = S[:i] + '<div hidden class="stand-c-alt">' + S[i:j] + "</div>" + S[j:]


# ---------------------------------------------------------------- Kopf, Schriften, Hinweis
ersetze("<title>Das Goldene Drittel</title>", "<title>Das Goldene Drittel – Vorentwurf Stand D</title>\n"
        '<meta name="claude:search" content="Vorentwurf der deutschen Webseite des Steuerkonzepts Das Goldene Drittel, Stand D. Erklärt den Vorzeichenwechsel '
        'der Steuern im Zeitalter der Digitalisierung, das große Erbe und das Dividendenpaket, die Regeln, den Geldfluss, die Verteilung nach Einkommen, '
        'die 17 Nachhaltigkeitsziele und die Gemeinschaft der Staaten mit Weltkarte.">\n'
        '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
        '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&'
        'family=Space+Grotesk:wght@400;500;700&display=swap" rel="stylesheet">')
NEUCSS = """
<style>
.vorentwurf{background:#B8860B;color:#1b1300;font:500 14px/1.4 var(--disp);padding:8px 20px;text-align:center;margin:0}
.vz{display:grid;gap:14px;margin-top:26px}.vz .zeile{display:grid;grid-template-columns:150px minmax(0,1fr);gap:16px;align-items:center}
.vz .bar{display:flex;height:46px;border-radius:3px;overflow:hidden}.vz .bar i{display:flex;align-items:center;justify-content:center;color:#fff;font:600 13px var(--disp);white-space:nowrap;overflow:hidden;font-style:normal}
.vz .lbl{font:600 15px var(--disp)}.vz .lbl small{display:block;font:400 12.5px var(--mono);color:var(--dim)}
.q-arbeit{background:#B4452F}.q-konsum{background:#6497B8}.q-kapital{background:#0F3B5C}.q-klima{background:#1D7A4F}
.vzleg{display:flex;flex-wrap:wrap;gap:16px;margin-top:12px;font:13px var(--disp)}.vzleg b{display:inline-block;width:12px;height:12px;margin-right:6px;vertical-align:-1px}
.vzzahl{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:1px;background:var(--line);border:1px solid var(--line);margin-top:26px}
.vzzahl>div{background:var(--paper);padding:20px}.vzzahl .num{font:600 26px var(--mono);color:var(--accent)}.vzzahl .num.alt{color:var(--warn)}
.erbe{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:34px;align-items:start;margin-top:22px}
.konto{border:1.5px solid var(--ink);border-radius:3px;background:#fff;padding:24px}.konto .gross{font:600 52px/1 var(--mono);color:var(--ink);margin:8px 0 14px}
.konto .st{display:flex;height:24px;border-radius:3px;overflow:hidden}.konto .st i:first-child{background:#1D7A4F}.konto .st i:last-child{background:#B9C9D6}
.konto dl{display:grid;grid-template-columns:1fr auto;gap:6px 14px;margin:14px 0 0;font:15px var(--disp)}.konto dd{margin:0;text-align:right;font-family:var(--mono)}
.zwei-erbe{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin-top:18px}.zwei-erbe>div{border:1px solid var(--line);border-radius:3px;padding:18px;background:#fff}
.zwei-erbe h3{font:700 17px var(--disp);margin-bottom:6px}
@media(max-width:820px){.erbe{grid-template-columns:minmax(0,1fr)}.vz .zeile{grid-template-columns:minmax(0,1fr)}}
.dezil{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:6px;align-items:end;height:230px;margin-top:8px}
.dezil .d{display:grid;grid-template-rows:auto 1fr auto;height:100%;text-align:center}.dezil .s{display:flex;align-items:flex-end}.dezil .s i{display:block;width:100%;border-radius:2px 2px 0 0}
.dezil .w{font:600 13px var(--mono)}.dezil .n{font:12px var(--mono);color:var(--dim);margin-top:4px}
.dezil .pos{background:#1D7A4F}.dezil .null{background:#9AA9B6}.dezil .neg{background:#B4452F}
@media(max-width:560px){.dezil{gap:3px}.dezil .w{font-size:10px;letter-spacing:-.3px}.dezil .eu{display:none}}
.dezachse{display:flex;justify-content:space-between;gap:12px;font:13px var(--disp);color:var(--dim);margin-top:6px;border-top:1px solid var(--line);padding-top:6px}
.gruppen{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:1px;background:var(--line);border:1px solid var(--line);margin-top:22px}
.gruppen>div{background:var(--paper);padding:16px}.gruppen b{display:block;font:600 22px var(--mono);color:var(--accent)}.gruppen span{font-size:14px;color:var(--dim)}
.treppe{list-style:none;display:flex;align-items:flex-end;gap:8px;height:220px;margin:34px 0 30px;padding:0}
.treppe li{flex:1;height:var(--h);background:#1D7A4F;border-radius:2px 2px 0 0;position:relative}
.treppe li span{position:absolute;top:-22px;left:0;right:0;text-align:center;font:600 13px var(--mono)}.treppe li em{position:absolute;bottom:-24px;left:0;right:0;text-align:center;font:12.5px var(--mono);color:var(--dim);font-style:normal}
@media(max-width:560px){.treppe li span{font-size:10px}}
.ziele17{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:1px;background:var(--line);border:1px solid var(--line);margin-top:24px}
.ziele17::after{content:"";background:var(--paper)}
.ziele17>div{background:var(--paper);display:grid;grid-template-columns:88px minmax(0,1fr);gap:16px;padding:16px 18px;align-items:start}
.ziele17 .nr{width:88px;height:88px;display:grid;place-items:center;color:#fff;font:700 30px var(--disp)}.ziele17 img.sdg{display:block;width:88px;height:88px}.ziele17 img.sdg+.nr{display:none}
.klapp{margin-top:20px;border-top:1px solid var(--line)}.klapp>summary{cursor:pointer;list-style:none;font:600 15px var(--disp);color:var(--accent);padding:14px 0}
.klapp>summary::-webkit-details-marker{display:none}.klapp>summary::before{content:"▸ "}.klapp[open]>summary::before{content:"▾ "}.klapp>summary:hover{text-decoration:underline}
.sdgzeile{display:flex;flex-wrap:wrap;gap:6px;margin-top:22px;padding-bottom:4px}.sdgk{flex:0 0 64px}.sdgk img{display:block;width:64px;height:64px}
.sdgk b{display:grid;place-items:center;width:64px;height:64px;color:#fff;font:700 22px var(--disp)}.sdgk img+b{display:none}
.ziele17 h3{font:700 16px var(--disp);margin:0 0 4px}.ziele17 p{margin:0;font-size:15px;line-height:1.5}
</style>
</head>"""
ersetze("</head>", NEUCSS)
ersetze('<nav class="titleblock"', '<p class="vorentwurf">Vorentwurf Stand D · ' + VERSION + ' · nicht veröffentlicht · Zahlen aus der geltenden Rechnung</p>\n<nav class="titleblock"')
zwischen('<div class="tb-right">', '<span class="langsel">',
         '<div class="tb-right">\n      <a href="#vorzeichen">Vorzeichenwechsel</a>\n      <a href="#ziele">17 Ziele</a>\n      <a href="#erbe">Großes Erbe</a>\n      <a class="opt" href="#konzept">Konstruktion</a>\n'
         '      <a href="#rechner">Rechner</a>\n      <a class="opt" href="#chancen">Verteilung</a>\n      <a class="opt" href="#sicherungen">International</a>\n'
         '      <a class="opt" href="#offen">Mitmachen</a>\n      <span class="langsel">', inklusiv=True)

# ---------------------------------------------------------------- Hero
zwischen('<p class="sub">Steuern können die Welt verändern!', '<p class="opensrc">',
         '''<p class="sub">Steuern können die Welt verändern! Sie können lenken, dass Menschen sich nach gemeinsamen Zielen verhalten, einfach weil es sich für sie lohnt. Und weil Regeln akzeptiert werden, wenn sie fair sind.</p><p class="sub">Im Zeitalter der Digitalisierung kehrt sich das Vorzeichen um: Immer mehr Wert schaffen Maschinen, Software, Daten und Kapital. Die persönliche Arbeit kann nicht länger die Hauptlast des Staates tragen. Im „Goldenen Drittel“ trägt Arbeit höchstens ein Drittel – Einkünfte aus Kapital, Boden, großem Erbe, Plattformen und Automation tragen deutlich mehr.</p><p class="sub">Was Generationen aufgebaut haben – Wissen, Technik, Infrastruktur, Boden und Natur –, ist unser großes gemeinsames Erbe. Seine Früchte gehen jeden Monat als Dividende an alle.</p>
    ''', inklusiv=False)
zwischen('<p class="opensrc">', '</p>', '')                      # Kürzung (Initiative, 19.12.2026)
zwischen('<div class="stamps">', '</p>\n  </div>\n</header>', '</div>\n</header>')   # Kennzahlen im Kopf entfallen (Initiative, 19.12.2026)

# ---------------------------------------------------------------- Vorzeichenwechsel und großes Erbe (neu, nach „problem“)
hv, nvv = vz["heute_anteil_pct"], vz["neu_anteil_pct"]


def balken(d):
    namen = dict(arbeit=("q-arbeit", "Arbeit"), konsum=("q-konsum", "Konsum"), kapital_boden_vermoegen=("q-kapital", "Kapital, Boden, Erbe, Vermögen"), klima=("q-klima", "Klima"))
    return "".join(f'<i class="{namen[k][0]}" style="width:{v}%" title="{namen[k][1]} {de(v)} %">{de(v) + " %" if v >= 6 else ""}</i>' for k, v in d.items())


vorzeichen = f'''
<section id="vorzeichen">
  <div class="wrap">
    <p class="kicker neu">Der Vorzeichenwechsel:</p>
    <h2>Nicht mehr die Arbeit allein trägt den Staat.</h2>
    <p class="lede">Heute kommen zwei Drittel aller Steuern und Abgaben aus der Arbeit von Menschen. Je mehr Maschinen, Software und Kapital leisten, desto weniger trägt diese Rechnung. Im Goldenen Drittel kehrt sich das Verhältnis um: Arbeit trägt weniger als ein Drittel, Kapital, Unternehmen, Plattformen, Boden, großes Erbe und große Vermögen tragen mehr als doppelt so viel wie heute.</p>
    <div class="vz">
      <div class="zeile"><div class="lbl">Heute<small>Steuern und Sozialbeiträge</small></div><div class="bar">{balken(hv)}</div></div>
      <div class="zeile"><div class="lbl">Goldenes Drittel<small>Steuern 2028</small></div><div class="bar">{balken(nvv)}</div></div>
    </div>
    <div class="vzleg"><span><b class="q-arbeit"></b>Arbeit</span><span><b class="q-konsum"></b>Konsum (Label)</span><span><b class="q-kapital"></b>Kapital, Unternehmen, Plattformen, Boden, Erbe, Vermögen</span><span><b class="q-klima"></b>Klima und Subventionsabbau</span></div>
    <div class="vzzahl">
      <div><div class="num alt">{de(vz["heute_pct_bip"]["arbeit"], 1)} → {de(vz["neu_pct_bip"]["arbeit"], 1)} %</div><p>der Wirtschaftsleistung tragen Arbeitseinkommen. Keine Sozialabgaben mehr auf den Lohn.</p></div>
      <div><div class="num">{de(vz["heute_pct_bip"]["kapital_boden_vermoegen"], 1)} → {de(vz["neu_pct_bip"]["kapital_boden_vermoegen"], 1)} %</div><p>tragen Kapital, Unternehmen, Boden, Erbe und Vermögen. Wer ohne Arbeit verdient, zahlt {de(P["nicht_arbeit_satz"])} %.</p></div>
      <div><div class="num">{de(vz["heute_pct_bip"]["klima"], 1)} → {de(vz["neu_pct_bip"]["klima"], 1)} %</div><p>tragen CO₂-Preis und Abbau klimaschädlicher Subventionen.</p></div>
    </div>
    <p class="fineprint">Deutschland, % der Wirtschaftsleistung; heute 2024 (Eurostat), Goldenes Drittel 2028 (Rechnung der Initiative, Stand D). Als Last auf Arbeit gelten Einkommensteuer und alle Sozialbeiträge (Annahme; die Einkommensteuer enthält auch Renten und Kapitalerträge, soweit sie nicht gesondert erfasst sind). Ohne Gebühren, Kredite und Altlastendienst.</p>
  </div>
</section>

<section id="erbe">
  <div class="wrap">
    <p class="kicker neu">Das große Erbe:</p>
    <h2>Was Generationen aufgebaut haben, gehört allen.</h2>
    <div class="erbe">
      <div>
        <p class="lede" style="margin-top:0">Wissen, Technik, Straßen und Netze, der Boden, die Natur und die Ordnung, in der wir wirtschaften: Darauf ruht alles, was heute erwirtschaftet wird. Immer mehr davon leisten Maschinen und Software. Die Früchte dieses großen Erbes – aus Kapital, Boden, Plattformen, Automation und dem Preis für schädlichen Verbrauch – gehen jeden Monat zu gleichen Teilen an alle.</p>
        <div class="zwei-erbe">
          <div><h3>Das kleine Erbe bleibt frei</h3><p>Was Eltern ihren Kindern hinterlassen, bleibt bis zum doppelten Grundbedarf steuerfrei. Wer Betrieb oder Haus erbt, kann stunden; für das selbst bewohnte Elternhaus gibt es einen Kredit zu 1 %.</p></div>
          <div><h3>Das große Erbe trägt mit</h3><p>Große Erbschaften und Vermögen sind auch Früchte dessen, was alle geschaffen haben. Darüber gilt der Satz für Einkommen ohne Arbeit: {de(P["nicht_arbeit_satz"])} %.</p></div>
        </div>
      </div>
      <div class="konto" aria-label="Dividendenpaket">
        <div class="unit">Ihr Dividendenpaket im Monat · 2028, je Erwachsenem</div>
        <div class="gross">{eur(p28["gesamt_erwachsen"])}</div>
        <div class="st"><i style="width:{p28["bar_erwachsen"] / p28["gesamt_erwachsen"] * 100:.1f}%"></i><i style="width:{p28["netz_x_je_einwohner"] / p28["gesamt_erwachsen"] * 100:.1f}%"></i></div>
        <dl><dt>auf Ihr Konto, ohne Antrag</dt><dd>{eur(p28["bar_erwachsen"])}</dd><dt>Gesundheit, Pflege, Absicherung</dt><dd>{eur(p28["netz_x_je_einwohner"])}</dd><dt>je Kind, davon auf das Konto</dt><dd>{eur(p28["gesamt_kind"])} · {eur(p28["bar_kind"])}</dd></dl>
        <p class="fineprint" style="margin-top:14px">Kaufkraft 2026, {"⟦LAND⟧" if LAND else "Deutschland"}. Gesundheit, Pflege und Absicherung als Wert je Einwohner, keine Auszahlung. Der Baranteil ist ein fester Anteil des Grundbedarfs ({de(g["anteil_fest_pct"], 1)} %): Er sinkt nie und steigt mit dem Fortschritt; Ziel ist ein Drittel.</p>
      </div>
    </div>
  </div>
</section>
'''
ersetze('<section id="konzept">', vorzeichen + '\n<section id="konzept">')

# ---------------------------------------------------------------- Konzept: Regeln von Stand D
ersetze('<div class="pos">Kapital</div><h3>Kapital und Arbeit gleich behandelt</h3><span class="regel">33⅓ % auf alle Erträge</span><p>Auch Veräußerungsgewinne zählen. Lohn in Kapitalertrag umzuwandeln lohnt sich nicht mehr.</p>',
        f'<div class="pos">Kapital</div><h3>Wer ohne Arbeit verdient, trägt mehr</h3><span class="regel">{de(P["nicht_arbeit_satz"])} % auf Zinsen, Dividenden, Kursgewinne und Gewinne</span><p>Ein Satz für alle Einkünfte ohne Arbeit, auch Veräußerungsgewinne. Arbeit wird geschont, denn sie trägt das Land. Lohn in Kapitalertrag umzuwandeln lohnt sich nicht.</p>')
ersetze('<span class="regel">33⅓ % Einkommensteuer auf Erbschaften über 25.100 € (doppelter Grundbedarf)</span><p>Keine Verschonungsausnahmen.',
        f'<span class="regel">kleines Erbe frei bis zum doppelten Grundbedarf · darüber {de(P["nicht_arbeit_satz"])} %</span><p>Keine Verschonungsausnahmen.')
ersetze('<h3>Auch Geerbtes ist Einkommen</h3>', '<h3>Das kleine Erbe bleibt frei, das große trägt mit</h3>')
ersetze('<span class="regel">0,1–1 % auf den Bodenwert</span><p>Nur der Grundstückswert zählt, nicht das Haus. Wer baut oder saniert, zahlt dafür nicht mehr. Nicht auf Mieten umlegbar.</p>',
        f'<span class="regel">{de(P["boden_satz"])} % auf den Bodenwert</span><p>Nur der Grundstückswert zählt, nicht das Haus. Wer baut oder saniert, zahlt dafür nicht mehr. Nicht auf Mieten umlegbar. Eigentümer ab 65 können stunden; eingeführt in drei Schritten bis 2030.</p>')
ersetze('<span class="regel">1,5 % ab 2 Mio. €</span><p>Vermögen bis 2 Mio. € bleibt unberührt. Darüber greift eine Mindeststeuer, anrechenbar auf die Einkommensteuer.</p>',
        '<span class="regel">1,5 % ab 1 Mio. € je Haushalt</span><p>Vermögen bis 1 Mio. € je Haushalt bleibt unberührt. Die Bodenabgabe wird angerechnet.</p>')
ersetze('<span class="regel">33⅓ % am Ort der Nutzung</span><p>Das gilt ausdrücklich für digitale Plattformen.',
        f'<span class="regel">{de(P["nicht_arbeit_satz"])} % am Ort der Nutzung</span><p>Das gilt ausdrücklich für digitale Plattformen und automatisierte Dienste.')
lab = P["label"]
ersetze('<b class="v1">A+ · 5&nbsp;%</b>', f'<b class="v1">A+ · {lab[0]}&nbsp;%</b>')
ersetze('<b class="v2">A · 11&nbsp;%</b>', f'<b class="v2">A · {lab[1]}&nbsp;%</b>')
ersetze('<b class="v3">B · 17&nbsp;%</b>', f'<b class="v3">B · {lab[2]}&nbsp;%</b>')
ersetze('<b class="v4">C · 25&nbsp;%</b>', f'<b class="v4">C · {lab[3]}&nbsp;%</b>')
ersetze('<b class="v5" style="background:#5b1a14">S · 33&nbsp;%</b>', '<b class="v5" style="background:#5b1a14">S · 33⅓&nbsp;%</b>')
ersetze('<span class="regel">Gemeinsamer Preispfad nach dem Pariser Abkommen · Rückgabe über die Transformationsdividende</span>',
        f'<span class="regel">{de(P["co2_preis"])} € je Tonne · Rückgabe über die Dividende</span>')
fs = g["fortschritt"]
pts = " ".join(f"{10 + i * 280 / (len(fs) - 1):.1f},{74 - (v - 20) / 20 * 60:.1f}" for i, (_, v) in enumerate(fs))
zwischen('<div class="pos">Dividende</div>', '</div>\n      <div class="mass"><div class="pos">Das starke Netz</div>',
         f'''<div class="pos">Dividende</div><h3>Dividende aus dem großen Erbe: jeden Monat, für alle</h3><svg class="spark" viewBox="0 0 300 84" role="img" aria-label="Fester Anteil am Grundbedarf, steigend"><polyline points="{pts}" fill="none" stroke="#1D7A4F" stroke-width="2.5"/><text x="10" y="82" font-family="IBM Plex Mono,monospace" font-size="10" fill="#5A7186">2028 · {eur(p28["bar_erwachsen"])}</text><text x="290" y="12" text-anchor="end" font-family="IBM Plex Mono,monospace" font-size="10" fill="#1D7A4F">2060 · {eur(p60["bar_erwachsen"])}</text></svg><p>Ein fester Anteil des Grundbedarfs, der nie sinkt und mit dem Fortschritt steigt. Erwachsene voll, Kinder zu 80 %, ohne Antrag.</p></div>
      <div class="mass"><div class="pos">Das starke Netz</div>''', inklusiv=True)
ersetze("wer die Anpassung unterlässt, zahlt die Differenz in den Altlastenfonds.", "wer die Anpassung unterlässt, zahlt die Differenz an das Gemeinwesen.")

# ---------------------------------------------------------------- Rechner auf Stand D (v5.7.0; Werte aus modell/rechner_d.py)
RD = json.loads((AGG / "rechner_d.json").read_text(encoding="utf-8"))
_k = S.index("Object.assign(D,") + len("Object.assign(D,")
_obj, _end = json.JSONDecoder().raw_decode(S[_k:])
_rr = _obj["rr"]
assert _rr["jahre"] == RD["jahre"], "Jahre des Rechners weichen ab"
_rr.update(div=RD["div"], topf=RD["topf"], zu=[RD["zuschlag_pct"]] * len(RD["jahre"]), zuschlag=RD["zuschlag_pct"],
           co2=dict(dir=RD["co2"]["direkt_je_fuenftel_eur"], gr=RD["co2"]["grenzen_aeq"], ind=RD["co2"]["indirekt_je_euro_konsum"]),
           boden=dict(c=RD["boden"]["eigentuemer_faktor"], mieter=RD["boden"]["mieter_vorteil_eur"]))
if LAND:
    # Rechner des Landes: heutiges System aus dem Raster der Länderseiten, Werte von Stand D aus stand_d_laender.json
    import contextlib, importlib.util, io
    _spec = importlib.util.spec_from_file_location("db_d", W / "seite" / "werkzeuge" / "drittel_bau.py")
    DB = importlib.util.module_from_spec(_spec)
    with contextlib.redirect_stdout(io.StringIO()):
        _spec.loader.exec_module(DB)

    def rr_stand_d(c, in_eur):
        r = DB.rr_de() if c == "DE" else DB.rr_land(c, in_eur=in_eur)
        x = LJ[c]["rechner"]
        f = 1 / LJ[c].get("fx", 1.0) if (in_eur and c == "PL") else 1.0
        r.update(div=[round(v * f, 2) for v in x["div"]], topf=x["topf"], zu=x["zu"], zuschlag=x["zu"][0],
                 co2=dict(dir=[round(v * f, 1) for v in x["co2"]["dir"]], gr=[round(v * f) for v in x["co2"]["gr"]], ind=x["co2"]["ind"]),
                 boden=dict(c=round(x["boden"]["c"] * f ** 0.5, 4), mieter=x["boden"]["mieter"]))
        return r
    if LAND == "EU30":
        _obj["rrs"] = {c: rr_stand_d(c, True) for c in ("DE", "FR", "IT", "ES", "PL")}
        _obj["rr"] = _obj["rrs"]["DE"]
    else:
        _obj["rr"] = rr_stand_d(LAND, False)
S = S[:_k] + json.dumps(_obj, ensure_ascii=False) + S[_k + _end:]
if LAND == "EU30":
    _kn = "".join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-v="{c}">{n}</button>' for i, (c, n) in enumerate(
        (("DE", "Deutschland"), ("FR", "Frankreich"), ("IT", "Italien"), ("ES", "Spanien"), ("PL", "Polen"))))
    ersetze('<label class="lbl" for="brutto">', f'<label class="lbl">Land für den Vergleich</label><div class="seg" id="rland">{_kn}</div><label class="lbl" for="brutto">')
_a = S.index("function neuR(")
_b = S.index("function rset()", _a)
S = S[:_a] + """function neuR(i,b,e,k,j){const t=R.jahre.indexOf(j),DIV=R.div[t]*12*R.topf,EFF=R.eff[t],reg=j>=2035?'2035':'2028';
  const brutto=b+R.weitergabe*R.ag[reg][i],st=estR(brutto+DIV)+(e-1)*estR(DIV),div=DIV*e+k*DIV*R.s,netto=brutto-st+div;
  const konsum=kqR(netto)*netto,mm=konsum*((1+EFF/100)/(1+R.eff_alt/100)-1),mb=konsum*EFF/(100+EFF);
  const ZU=R.zu[t],x=netto-mm-ZU/100*(st+mb),F=R.gb*(1+0.5*(e-1)+R.kw*k),auf=Math.max(0,F-div-R.anr*Math.max(0,x-div));
  return {netto:x+auf-R.vorsorge*b,div:div,auf:auf,konsum:konsum};}
""" + S[_b:]
_a = S.index("function rechner(){")
_b = S.index("if(D.rrs)", _a)
S = S[:_a] + """function rechner(){const i=Math.max(0,Math.min(R.brutto.length-1,Math.round((+$('brutto').value-R.brutto[0])/R.schritt))),br=R.brutto[i],e=+val('erw'),k=+val('kin'),j=+$('rj').value;
  const reg=j>=2035?'2035':'2028',h=R.heute[reg+'|'+e+'|'+k][i],n=neuR(i,br,e,k,j);
  const aeq=h/(1+0.5*(e-1)+0.3*k),q=R.co2.gr.filter(g=>aeq>=g).length,co2=n.auf>0?0:R.co2.dir[q]+R.co2.ind*n.konsum;
  const wohn=val('wohn')==='eigen'?-R.boden.c*Math.sqrt(Math.max(aeq,1)):R.boden.mieter,nn=n.netto-co2+wohn,d=nn-h;
  const sg=x=>(x>=0?'+':'−')+eur(Math.abs(x));
  $('bruttoval').textContent=eur(br);$('rjval').textContent=j;
  $('r-st').textContent=eur(h/12);$('r-satz').textContent=eur(nn/12);$('r-soz').textContent=eur(n.div/12);$('r-cb').textContent=sg((wohn-co2)/12);$('r-mon').textContent=sg(d);
  const hh=fill(e>1?T.js_erw_n:T.js_erw_1,{n:e})+(k?T.js_und+fill(k>1?T.js_kind_n:T.js_kind_1,{n:k}):'');
  $('r-jahr').textContent=sg(d/12);$('r-jahrsub').textContent=fill(T.js_rechner_sub,{j:j,hh:hh});
  const m=Math.max(h,nn,1);$('bi-st').style.width=h/m*100+'%';$('bi-dv').style.width=nn/m*100+'%';
  $('b-st').textContent=eur(h/12);$('b-dv').textContent=eur(nn/12);}
seg('wohn',rechner);
""" + S[_b:]
ersetze('<label class="lbl">Kinder</label>', '<label class="lbl">Wohnen</label>\n        <div class="seg" id="wohn"><button type="button" aria-pressed="true" data-v="miete">zur Miete</button><button type="button" aria-pressed="false" data-v="eigen">im Eigentum</button></div>\n        <label class="lbl">Kinder</label>')
ersetze('darin Transformationsdividende des Haushalts</span><span class="v" id="r-soz"></span></div>',
        'darin Dividende des Haushalts</span><span class="v" id="r-soz"></span></div>\n        <div class="res-row"><span class="k">darin CO₂-Preis und Wohnen (Grundsteuer, Bodenabgabe)</span><span class="v" id="r-cb"></span></div>')
zwischen('<h2>Rechnen Sie selbst nach</h2>', '</p>',
         '<h2>Rechnen Sie selbst nach</h2>\n    <p class="lede">Was Ihrem Haushalt im Goldenen Drittel mehr im Geldbeutel bleibt als heute – ohne Sozialabgaben auf den Lohn, mit Dividende, CO₂-Preis und Bodenabgabe.</p>')
FEIN_LAND = ('<p class="fineprint">Heute: ⟦HEUTE⟧ Goldenes Drittel (Stand D): 80 % der gesparten Arbeitgeberbeiträge im Lohn (bis zum Sechsfachen des Grundbedarfs), '
             'Tarif 0/11/19/25/33⅓ % am Grundbedarf des Landes auf Lohn und Dividende, keine Sozialbeiträge, eigene Vorsorge 10 % des Lohns aufs eigene Konto abgezogen, '
             f'Mehrwertsteuer nach Label, Altlastendienst (ein Zehntel der Steuern, Zuschlag {de(RD["zuschlag_pct"], 1)} %). CO₂-Preis 150 € je Tonne, nach Einkommensfünftel '
             'und Konsum; die deutschen Werte sind mit den Emissionen des Landes skaliert (Eurostat 2022); wer aufgestockt wird, erhält ihn im Grundbedarf ersetzt. '
             'Für Mietende ist kein Vorteil angesetzt, weil die Umlage der heutigen Grundsteuer je Land verschieden geregelt ist; Eigentümer zahlen die Bodenabgabe von 2 % '
             '(Schätzung nach Einkommen wie in Deutschland, Stundung ab 65). Die Dividende ist der Anteil des Grundbedarfs, den das Land trägt, und steigt nach der Fortschrittsregel. '
             'Weitere Erwachsene ohne eigenes Einkommen; Grundauskommen mit Anrechnung des eigenen Einkommens zur Hälfte. Heutige Kaufkraft; 2028 als Maßstab (Start 2035). '
             'Schätzung der Initiative (Länderrechnung, Prüfrechnung).</p>')
zwischen('<p class="fineprint">Heute: Lohnsteuer', '</p>', FEIN_LAND) if LAND else zwischen('<p class="fineprint">Heute: Lohnsteuer', '</p>',
         f'<p class="fineprint">Heute: Lohnsteuer, Solidaritätszuschlag und Sozialbeiträge der Beschäftigten nach Recht 2026, Kindergeld, Bürgergeld (Wohngeld nicht gerechnet); ab 2035 Beitragssätze nach IGES-Projektion (eine Studie, Sekundärquelle). Goldenes Drittel (Stand D): 80 % der gesparten Arbeitgeberbeiträge im Lohn (bis zum Sechsfachen des Grundbedarfs), Tarif 0/11/19/25/33⅓ % auf Lohn und Dividende, keine Sozialbeiträge, eigene Vorsorge 10 % des Lohns aufs eigene Konto abgezogen, Mehrwertsteuer nach Label, Altlastendienst (ein Zehntel der Steuern, Zuschlag {de(RD["zuschlag_pct"], 1)} %). CO₂-Preis 150 € je Tonne: direkt nach Einkommensfünftel, indirekt über den Konsum; wer aufgestockt wird, erhält ihn im Grundbedarf ersetzt. Mietende sparen die heutige Umlage der Grundsteuer ({eur(RD["boden"]["mieter_vorteil_eur"])} im Jahr); Eigentümer zahlen die Bodenabgabe von 2 % (Schätzung nach Einkommen, Stundung ab 65). Die Dividende ist ein fester Anteil des Grundbedarfs und steigt nach der Fortschrittsregel. Weitere Erwachsene ohne eigenes Einkommen; Grundauskommen mit Anrechnung des eigenen Einkommens zur Hälfte. Heutige Kaufkraft; 2028 als Maßstab (Start 2035). Schätzung der Initiative; die Formel entspricht der Haushaltsrechnung auf 0,3 % genau.</p>')

# ---------------------------------------------------------------- Ebenen: Kasten zur Dividende, 100-€-Regler verborgen
zwischen('<h3>Warum eine Transformationsdividende?</h3>', '</div>\n    <div class="effects">',
         '<h3>Warum eine Dividende?</h3>\n      <p>Weil das große Erbe allen gehört. Die Dividende gibt jedem den gleichen Anteil an dem zurück, was Kapital, Boden, Plattformen und Automation einbringen – und an dem, was schädlicher Verbrauch kostet. Sie gleicht aus, was der Umbau von Arbeit, Energie und Wirtschaft jedem Einzelnen abverlangt, und sie ist unbürokratisch: ohne Antrag, ohne Prüfung, für alle.</p>\n    </div>\n    <div class="effects">')
verbergen('<div class="flow" id="fluss">', '<p class="fineprint" id="flusstext" style="margin-top:12px"></p>\n    </div>')

# ---------------------------------------------------------------- Geldfluss mit Daten von Stand D
ein, aus, fo = HP["einnahmen"], HP["ausgaben"], HP["fonds"]
i = S.index('const D={"heute"')
j = S.index(', T={', i)
daten = json.loads(S[i + len("const D="):j])
daten["neu"] = dict(
    quellen=[["ein", round(ein["einkommen"] + ein["kapital"], 2)], ["label", round(ein["konsum"], 2)], ["unt2", round(ein["unternehmen"], 2)],
             ["ueb2", round(ein["uebrige"] + ein["co2"] + ein["boden"] + ein["erbschaft"] + ein["vermoegen"] + ein["subventionen"], 2)],
             ["zus", HP["altlastendienst"]], ["fkred", fo["kredite"]]],
    ziele=[["rente", fo["renten_b2_und_altersausgleich"], "fonds"], ["div", aus["dividende"], "haus"], ["ges", aus["gesundheit"], "haus"], ["netz", aus["netz"], "haus"],
           ["bild", aus["bildung"], "haus"], ["wirt", aus["wirtschaft"], "haus"], ["verw", aus["verwaltung"], "haus"], ["sich", aus["sicherheit"], "haus"],
           ["komm", aus["kommunal"], "haus"], ["zins", fo["zinsen"], "fonds"], ["plus", HP["rest_ruecklage_ausgleich"], "haus"]])
daten["summe"]["neu"] = HP["summe_konsolidiert"]
daten["dividende_eur"] = p28["bar_erwachsen"]
S = S[:i] + "const D=" + json.dumps(daten, ensure_ascii=False) + S[j:]
k = S.index("T={", S.index("const D="))
m = S.index("}, DZ=", k)
T = json.loads(S[k + 2:m + 1])
T.update(neu="Goldenes Drittel (2028)", fonds="Altlastendienst", zus="Altlastendienst (höchstens ein Zehntel)", fkred="Kredite für das Alte",
         div="Dividende", plus="Rücklage und Ausgleich", rente="Renten aus Beiträgen",
         fuss="Quellen: Eurostat (Staatsfinanzen 2024, vorläufig); Rechnung der Initiative 28:28 (Stand D, Deutschland 2028, Bodenabgabe voll eingeführt). Heute einschließlich Gebühren und Entgelte, im Goldenen Drittel sind Kommunen und Staat netto gerechnet; die private Pflichtvorsorge (eigenes Konto) ist nicht enthalten. Kredite sind keine Einnahme, sondern Finanzierung. „Rücklage und Ausgleich“ ist der Rest der deutschen Rechnung; die Dividende ist für alle Teilnehmerstaaten im Durchschnitt gerechnet und bleibt deshalb vorsichtig.")
S = S[:k] + "T=" + json.dumps(T, ensure_ascii=False) + S[m + 1:]
ersetze("jeden Monat: die Transformationsdividende", "jeden Monat: die Dividende")
ersetze("im Goldenen Drittel tragen die Steuern, und ein eigener Fonds trägt die alten Renten und Schulden ab.</p>",
        "im Goldenen Drittel tragen die Steuern aus allen Quellen, und ein eigener, begrenzter Dienst trägt die alten Renten und Schulden ab.</p>")
zwischen('<p class="gf-fuss">', '</p>', f'<p class="gf-fuss">{e(T["fuss"])}</p>')

ersetze('content="Höchstens ein Drittel auf jedes Einkommen, ein starkes Netz ohne Prämie und jeden Monat eine Transformationsdividende. Kommunen und Regionen entscheiden selbst, die Gemeinschaft der Staaten sichert, was nur gemeinsam geht."',
        'content="Höchstens ein Drittel auf jeden Euro aus Arbeit; Einkünfte ohne Arbeit, Boden, großes Erbe und große Vermögen tragen mehr. Jeden Monat eine Dividende aus dem gemeinsamen großen Erbe für alle. Regeln aus den Verträgen der Vereinten Nationen, offen gerechnet."')

# ---------------------------------------------------------------- Kürzung (Initiative, 18.12.2026): Ebenen Staat–Kommune–Einzelner und
# Kommunenrechner bleiben Teil des Konzepts, aber nicht auf der Seite; verborgen, weil die Skripte der Seite ihre Elemente suchen.
verbergen('<section id="ebenen">', '</section>')
verbergen('<section id="gemeinde">', '</section>')

# Geldfluss: Einnahmen- und Ausgabenseite gleich hoch (Initiative, 20.12.2026): Abstände je Seite so, dass beide Säulen gleich lang sind
_g0 = S.index("function zeichne(zustand){")
_g1 = S.index("return svg;}", _g0)
_z = S[_g0:_g1]
_z = _z.replace("const g=el('g',{},svg);",
                "const g=el('g',{},svg);\n  const nq=S.quellen.length,nz=S.ziele.length,sq=S.quellen.reduce((a,q)=>a+q[1],0),sz=S.ziele.reduce((a,q)=>a+q[1],0),"
                "TOT=Math.max(sq,sz)*PX+(Math.max(nq,nz)-1)*PAD,GQ=(TOT-sq*PX)/Math.max(1,nq-1),GZ=(TOT-sz*PX)/Math.max(1,nz-1);", 1)
_i1 = _z.index("y+=h+PAD;});")
_z = _z[:_i1] + "y+=h+GQ;});" + _z[_i1 + len("y+=h+PAD;});"):]
_i2 = _z.index("y+=h+PAD;});")
_z = _z[:_i2] + "y+=h+GZ;});" + _z[_i2 + len("y+=h+PAD;});"):]
S = S[:_g0] + _z + S[_g1:]

# ---------------------------------------------------------------- Chancen: Verteilung nach Zehnteln statt Gini und Tabelle aus Stand C
verbergen('<div class="bess">', 'an einer Stelle der Kommunen und Regionen</span></div></div>')
zwischen('<p class="fineprint">Modellrechnung des Projekts, 2028, heutige Kaufkraft. Heute mit Bürgergeld', '</p>', '')
i = S.index('<h3 class="sub-h">Gerechter verteilt? Der Gini-Koeffizient</h3>')
j = S.index("  </div>\n</section>", i)
dz = fall["dezile"]
LAND_BOX = ""
if LAND and LAND != "EU30":
    _am = LX["anteil_beschaeftigte_mit_mehr"]
    LAND_BOX = (f'<div class="box" style="margin-top:22px"><h3>⟦LAND⟧ nach der Länderrechnung</h3><p>Die Säulen und Anteile oben stammen aus der Mikrosimulation '
                f'für Deutschland. Für ⟦LAND⟧ gibt es bisher eine gröbere Rechnung mit Beschäftigten: Mehr als heute haben {de(_am["alleinstehend"])} % der Alleinstehenden, '
                f'{de(_am["alleinerziehend, 1 Kind"])} % der Alleinerziehenden mit einem Kind und {de(_am["Paar, ein Einkommen, 2 Kinder"])} % der Paare mit zwei Kindern und einem Einkommen. '
                'Die Rechnung überträgt die deutsche Lohnverteilung auf das Land und überschätzt die Anteile eher.</p></div>\n    ')
elif LAND == "EU30":
    LAND_BOX = ('<div class="box" style="margin-top:22px"><h3>Andere Länder</h3><p>Die Säulen und Anteile oben stammen aus der Mikrosimulation für Deutschland. '
                'Für Frankreich, Italien, Spanien und Polen gibt es bisher eine gröbere Rechnung mit Beschäftigten; der Rechner oben zeigt sie für jedes dieser Länder.</p></div>\n    ')
dmax = max(abs(x["mittel_eur"]) for x in dz)
saeulen = "".join(
    f'<div class="d"><span class="w">{"+" if x["mittel_eur"] > 0 else ""}{de(x["mittel_eur"])}<small class="eu">&nbsp;€</small></span><div class="s"><i class="{"neg" if x["mittel_eur"] < 0 else ("null" if abs(x["mittel_eur"]) < 20 else "pos")}" style="height:{max(abs(x["mittel_eur"]) / dmax * 100, 1.5):.0f}%"></i></div><span class="n">{i_ + 1}</span></div>'
    for i_, x in enumerate(dz))
verteilung = f'''<h3 class="sub-h">Mehr Solidarität: Die Lasten werden neu verteilt</h3>
    <p class="lede">Wer viel aus Kapital, Boden und großem Vermögen bezieht, trägt mehr; wer von seiner Arbeit lebt, behält mehr. In allen unteren neun Zehnteln der Einkommen haben die Haushalte im Mittel mehr als heute. Das reichste Zehntel trägt mehr.</p>
    <div class="chart-card">
      <div class="unit">{"Beispiel Deutschland: " if LAND else ""}Mehr oder weniger im Monat gegen heute, im Mittel je Haushalt in € – nach Einkommen geordnet</div>
      <div class="dezil" role="img" aria-label="Mittel je Einkommenszehntel">{saeulen}</div>
      <div class="dezachse"><span>← die 10 % mit den niedrigsten Einkommen</span><span>die 10 % mit den höchsten Einkommen →</span></div>
      <p class="fineprint" style="margin-top:14px">So lesen: Alle Haushalte sind nach ihrem Einkommen in zehn gleich große Gruppen geordnet. Gruppe 1 sind die 10 % mit den niedrigsten Einkommen, Gruppe 10 die 10 % mit den höchsten. Jede Säule zeigt, wie viel ein Haushalt dieser Gruppe im Mittel mehr (grün) oder weniger (rot) im Monat hat als heute. Deutschland, 2028, heutige Kaufkraft, mit CO₂-Preis, Bodenabgabe und Altlastendienst. Der höhere Satz auf Kapitaleinkommen und die Vermögensteuer sind noch nicht je Haushalt eingerechnet; das reichste Zehntel trägt deshalb mehr als gezeigt.</p>
    </div>
    <div class="gruppen">
      <div><b>{de(fall["gesamt"]["mit_mehr_pct"])} %</b><span>aller Haushalte haben mehr</span></div>
      <div><b>{de(fall["erwerbsalter"]["mit_mehr_pct"])} %</b><span>der Haushalte im Erwerbsalter</span></div>
      <div><b>{de(fall["mieter"]["mit_mehr_pct"])} %</b><span>der Mieterhaushalte</span></div>
      <div><b>+{eur_de(fall["erwerbsalter"]["mittel_eur"])}</b><span>im Mittel im Erwerbsalter, im Monat</span></div>
    </div>
    {LAND_BOX}<div class="box" style="margin-top:22px"><h3>Zwei Schichten: was das Grundsystem bewirkt – und was vom Alten bleibt</h3>
      <p>{"Beispiel Deutschland: " if LAND else ""}Das Grundsystem allein – gleich gerechnet in jedem Teilnehmerstaat – gibt <b>{de(ZS["schicht1_grundsystem"]["gesamt"]["mit_mehr_pct"])} von 100 Haushalten</b> mehr als heute, darunter {de(ZS["schicht1_grundsystem"]["rentner"]["mit_mehr_pct"])} von 100 Rentnerhaushalten. Hinzu kommt in jedem Land die eigene Vergangenheit: alte Schulden und Rentenansprüche, begrenzt auf ein Zehntel der Steuern. In Deutschland senkt sie den Anteil der Haushalte mit mehr auf {de(fall["gesamt"]["mit_mehr_pct"])} von 100; sie trifft vor allem die höheren alten Renten. <a href="#gestern">Mehr dazu unten.</a></p>
    </div>
    '''
S = S[:i] + verteilung + '<div hidden class="stand-c-alt">' + S[i:j] + "</div>\n" + S[j:]

# ---------------------------------------------------------------- Zeitpfad: die Dividende wächst
treppe = "".join(f'<li style="--h:{v / 40 * 100:.0f}%"><span>{de(v, 1)} %</span><em>{j_}</em></li>' for j_, v in fs)
zwischen('<h2>Die Transformationsdividende im Wandel</h2>', '<details class="mehr" open>',
         f'''<h2>Die Dividende sinkt nie – sie wächst mit dem Fortschritt</h2>
    <p class="lede">Die Dividende ist ein fester Anteil des Grundbedarfs: zum Start {de(g["anteil_fest_pct"], 1)} %, {eur(p28["bar_erwachsen"])} im Monat. Eine Rücklage gleicht schwache Jahre aus, damit sie nie sinkt. Wenn Automatisierung, weniger Bürokratie und ein Markt ohne Grenzen die Wirtschaft stärken, steigt der Anteil – {f'ein Drittel des Grundbedarfs wird um {g["drittel_erreicht"]} erreicht, 2060 sind es {eur(p60["bar_erwachsen"])}.' if g["drittel_erreicht"] else f'bis 2060 auf {de(g["fortschritt"][-1][1], 1)} % des Grundbedarfs, das sind {eur(p60["bar_erwachsen"])} im Monat.'} Bleibt dieser Fortschritt aus, reicht die Rücklage für den festen Anteil nicht: Nach der Rechnung für Deutschland wären dann {de(SD["grundsystem"]["ohne_ki"]["anteil_tragbar_pct"], 1)} % des Grundbedarfs tragbar statt {de(SD["grundsystem"]["anteil_fest_pct"], 1)} %. Welche Regel für diesen Fall gilt, ist noch offen.</p>
    <div class="chart-card"><div class="unit">Fester Anteil der Dividende am Grundbedarf</div><ol class="treppe" aria-label="Anteil am Grundbedarf je Jahr">{treppe}</ol>
    <p class="fineprint">Rechnung der Initiative (Stand D), Kaufkraft 2026. Der Anteil steigt nach der Fortschrittsregel, wenn die Rücklage drei Jahre über ihrem Ziel liegt. Angenommen ist ein Wachstumsschub durch Automatisierung in der Spanne der Literatur (Acemoglu 2024 bis OECD 2024).</p></div>
    ''', inklusiv=False)
verbergen('<details class="mehr" open><summary>Verlauf der Dividende bis 2060</summary>', '</details>')

# ---------------------------------------------------------------- Spielregeln: Altlasten kurz, Verweis ans Ende
zwischen('<b>Altlasten: halb selbst, halb gemeinsam</b><p>', '</p>',
         '<b>Altlasten: begrenzt und befristet</b><p>Jeder Staat trägt seine eigene Vergangenheit – höchstens mit einem Zehntel seiner Steuern, bis die alte Last auf ein gewöhnliches Maß gesunken ist. Für überschuldete Staaten gibt es ein geordnetes Neustartverfahren. <a href="#gestern">Mehr dazu unten.</a></p>')

# ---------------------------------------------------------------- Vereinte Nationen: zwei Karten angepasst
ersetze('<h3>Kapital und Arbeit gleich besteuert</h3><p>eigene Entwicklung; folgt dem Gleichheitssatz (Zivilpakt Art. 26): gleiches Einkommen, gleiche Steuer, gleich woher es kommt</p>',
        '<h3>Arbeit geschont, andere Einkünfte stärker belastet</h3><p>eigene Entwicklung; folgt dem Recht auf gerechte Arbeitsbedingungen (Sozialpakt Art. 7) und der Besteuerung nach Leistungsfähigkeit (Ziel 10.4)</p>')
ersetze('<h3>Altlasten halb selbst, halb gemeinsam</h3><p>nach dem Vorbild der gemeinsamen, aber unterschiedlichen Verantwortung zum Wohl heutiger und künftiger Generationen (Klimarahmenkonvention Art. 3 Abs. 1)</p>',
        '<h3>Altlasten begrenzt, künftige Generationen geschützt</h3><p>zum Wohl heutiger und künftiger Generationen (Klimarahmenkonvention Art. 3 Abs. 1); Schuldentragfähigkeit und geordnete Umschuldung (Ziel 17.4)</p>')

# ---------------------------------------------------------------- 17 Ziele und „Was von gestern bleibt“ (neu, vor „Mitmachen“)
# Namen wie auf den Symbolen der deutschen Fassung (UNRIC, https://unric.org/de/17ziele/, Symbole am 21.12.2026 einzeln gelesen;
# Ziel 12 nach dem Symbol „Nachhaltige/r“, der Seitentext von UNRIC schreibt „Nachhaltiger“).
ZIELE = [
    ("Keine Armut", "Niemand fällt unter den Grundbedarf: Grundauskommen für alle, die Dividende kommt jeden Monat ohne Antrag."),
    ("Kein Hunger", "Der Grundbedarf bleibt steuerfrei und gesichert; Lebensmittel stehen im günstigsten Label. Teilnehmerstaaten leisten einen Entwicklungsbeitrag (Vorschlag: 0,7 % ihres Einkommens)."),
    ("Gesundheit und Wohlergehen", "Gesundheit und Pflege für alle, aus Steuern bezahlt, ohne Prämie und ohne Lücke."),
    ("Hochwertige Bildung", "Für jedes Kind erhalten Kommunen und Regionen einen festen Betrag – mehr Kinder, mehr Geld für Schulen. Wer lernt oder neu anfängt, verliert nicht den Halt."),
    ("Geschlechtergleichheit", "Jeder Erwachsene erhält seine eigene Dividende und wird einzeln besteuert, ohne Splitting. Zeiten der Kindererziehung zählen beim Rentenanspruch."),
    ("Sauberes Wasser und Sanitäreinrichtungen", "Wasser und Abwasser liegen bei den Kommunen, mit festen Beträgen je Einwohner. Pestizide und Dünger stehen in der teuersten Stufe des Labels."),
    ("Bezahlbare und saubere Energie", "Der CO₂-Preis macht saubere Energie günstiger, das Label belohnt sparsame Geräte – und wer wenig verbraucht, gewinnt mit der Dividende."),
    ("Menschenwürdige Arbeit und Wirtschaftswachstum", "Arbeit trägt höchstens ein Drittel, ohne Sozialabgaben auf den Lohn. Jeder zusätzlich verdiente Euro lohnt sich – in jedem Alter. Eine Tätigkeitsbörse vor Ort und digital vermittelt auch kleine Arbeit für wenige Stunden."),
    ("Industrie, Innovation und Infrastruktur", "Ein gemeinsamer Forschungsraum, Gründen ohne Abgabenhürde; besteuert wird der Boden, nicht das Gebäude – Bauen und Sanieren lohnen sich."),
    ("Weniger Ungleichheiten", "Einkünfte ohne Arbeit, großes Erbe und große Vermögen tragen mehr; die unteren Einkommen haben mehr als heute."),
    ("Nachhaltige Städte und Gemeinden", "Die Bodenabgabe bremst Spekulation und darf nicht auf Mieten umgelegt werden. Starke Kommunen entscheiden selbst."),
    ("Nachhaltige/r Konsum und Produktion", "Das Label zeigt den Fußabdruck jedes Produkts; Schädliches kostet ein Drittel, klimaschädliche Subventionen fallen weg."),
    ("Maßnahmen zum Klimaschutz", "150 € je Tonne CO₂, an alle zurückgegeben. Das Pariser Abkommen ist Voraussetzung der Teilnahme."),
    ("Leben unter Wasser", "Weniger Dünger und Pestizide in Flüssen und Meeren durch die Sonderstufe; das Label erfasst den Ressourcenverbrauch."),
    ("Leben an Land", "Die Bodenabgabe macht brachliegende Grundstücke teuer und schont so neue Flächen; chemischer Pflanzenschutz wird teurer."),
    ("Frieden, Gerechtigkeit und starke Institutionen", "Rechtsstaatlichkeit ist Bedingung der Teilnahme. Ein gemeinsames Gericht steht jedem offen, alle Werte stehen in einem öffentlichen Register."),
    ("Partnerschaften zur Erreichung der Ziele", "Eine offene Gemeinschaft der Staaten, Besteuerung am Ort der Kunden und ein geordneter Umgang mit alten Schulden."),
]
FARBEN = ["#0F3B5C", "#1D7A4F", "#6497B8", "#B8860B"]
# Offizielle Symbole als eigene Dateien in seite/stand-d/sdg/SDG<n><SPRACHE>.jpg, unverändert (Richtlinien der Vereinten Nationen, September 2023).
# Regel (Initiative, 21.12.2026): Die Symbole werden nie verändert. Fehlt in einer Sprache auch nur eines, zeigt diese Sprache alle 17 in der
# englischen Fassung. Liegen auch die englischen nicht vollständig vor, stehen für alle 17 Nummernfelder (kein Gemisch aus Bild und Feld).
SDG_DIR = W / "seite" / "stand-d" / "sdg"
SDG_SPRACHE = {"EU30": "EN"}.get(LAND, LAND) if LAND else "DE"      # Länder-Modus: Sprache der Fassung (EU30 → englisch)


def sdg_fassung(kennung):
    """Kennung der Symbolfassung (DE, EN, …) oder None, wenn weder die eigene noch die englische Fassung vollständig vorliegt."""
    for k in (kennung, "EN"):
        if all((SDG_DIR / f"SDG{n}{k}.jpg").is_file() for n in range(1, 18)):
            return k
    return None


SDG = sdg_fassung(SDG_SPRACHE)


def sdg_bild(n, t, groesse, klasse=""):
    if SDG is None:
        return ""
    k = f' class="{klasse}"' if klasse else ""
    return f'<img{k} src="sdg/SDG{n}{SDG}.jpg" width="{groesse}" height="{groesse}" alt="Ziel {n}: {e(t)}">'


def symbol(i, t):
    feld = f'<div class="nr" style="background:{FARBEN[i % 4]}">{i + 1}</div>'
    return f'<div>{sdg_bild(i + 1, t, 88, "sdg")}{feld}</div>'
ziele_html = "".join(f'<div>{symbol(i, t)}<div><h3>{e(t)}</h3><p>{e(x)}</p></div></div>' for i, (t, x) in enumerate(ZIELE))
# Herkunftsangabe der Symbole; im Länder-Modus immer der Satz, den die Übersetzungsdateien kennen (sie nennen keine Sprachfassung).
SDG_HERKUNFT = ("Symbole der Ziele: Vereinte Nationen, deutsche Fassung des Regionalen Informationszentrums der Vereinten Nationen (UNRIC); "
                if LAND or SDG == "DE" else
                "Symbole der Ziele: Vereinte Nationen, englische Fassung (die deutsche liegt nicht vollständig vor); " if SDG == "EN" else
                "Die Felder zeigen die Nummern der Ziele; die Symbole der Vereinten Nationen liegen noch nicht vor und werden, sobald abgelegt, ")
neu_ende = f'''
<section id="ziele">
  <div class="wrap">
    <h2>Was das Goldene Drittel für die 17 Ziele erreichen kann</h2>
    <p class="lede">Die Vereinten Nationen haben sich 17 Ziele für nachhaltige Entwicklung gesetzt. Jede Regel des Goldenen Drittels zahlt auf mindestens eines davon ein – und jeder Teilnehmerstaat berichtet regelmäßig, wie weit er gekommen ist.</p>
    <div class="ziele17">{ziele_html}</div>
    <p class="fineprint">Was das Konzept erreichen soll; gerechnet sind bisher die Wirkungen auf Armut und die unteren Einkommen (Ziele 1 und 10). {SDG_HERKUNFT}verwendet zur Information nach den <a href="https://www.un.org/sustainabledevelopment/news/communications-material/">Richtlinien der Vereinten Nationen für das SDG-Logo und die 17 Symbole</a>. Der Inhalt dieser Seite wurde von den Vereinten Nationen weder geprüft noch gebilligt und gibt nicht die Auffassung der Vereinten Nationen, ihrer Bediensteten oder ihrer Mitgliedstaaten wieder.</p>
  </div>
</section>

<section id="gestern">
  <div class="wrap">
    <h2>Was von gestern bleibt</h2>
    <p class="lede">Ein Neustart beginnt nicht bei null. Staatsschulden und Rentenansprüche aus eingezahlten Beiträgen werden geachtet – aber begrenzt, damit sie die kommenden Generationen nicht erdrücken.</p>
    <div class="zwei-erbe">
      <div><h3>Höchstens ein Zehntel</h3><p>Für alte Schulden, Rentenansprüche und die Kosten des Übergangs zahlt jede Generation höchstens ein Zehntel ihrer Steuern. So viel braucht es, um in 70 Jahren abzutragen, was in 70 Jahren entstanden ist. {a["unter_60"]} ist die alte Schuld auf ein gewöhnliches Maß gesunken.</p></div>
      <div><h3>Eingezahltes kommt zurück</h3><p>Wer Beiträge gezahlt hat, erhält diesen Anspruch aus dem Zehntel zurück, so weit es reicht. Was früher ohne Beitrag versprochen wurde, ersetzt die Dividende für alle. Kleine Renten schützt ein Besitzstand; wer dazuverdient, behält mindestens die Hälfte. {f'Ein Beispiel: Aus {eur(BSP["rente"])} gesetzlicher Rente werden {eur(BSP["beitrag"])} Rente aus Beiträgen, dazu {eur(BSP["div"])} Dividende und {eur(BSP["r4"])} Altersausgleich – zusammen {eur(BSP["summe"])} vor Steuern.' if BSP["r4"] else f'Ein Beispiel: Aus {eur(BSP["rente"])} Rente werden {eur(BSP["beitrag"])} Rente aus Beiträgen, dazu {eur(BSP["div"])} Dividende – zusammen {eur(BSP["summe"])} vor Steuern; ein Altersausgleich kann hinzukommen.'}</p></div>
      <div><h3>Wenn es nicht reicht</h3><p>Dann verzichten zuerst die Geldgeber auf Gewinne, danach tragen Rentner und Anleihegläubiger gemeinsam. Grundbedarf, Netz und die eigene Vorsorge bleiben immer geschützt.</p></div>
    </div>
    <p class="fineprint">Für viele heutige Rentnerinnen und Rentner bedeutet die Rückgabe nach Beiträgen weniger als heute (Rechnung der Initiative für Deutschland: im Mittel {eur_de(fall["rentner"]["mittel_eur"])} im Monat je Rentnerhaushalt; der Anteil ohne Beitrag ist für alle gleich angesetzt). Wie die Rückgabe im Einzelnen gestaltet wird, entscheidet jedes Land in seiner Altlastenverwaltung, mit wenigen gemeinsamen Stellschrauben und innerhalb des Zehntels. Beispiel: Rente aus Beiträgen = 69 % des heutigen Anspruchs (der Teil ohne Beitrag, pauschal 31 %, entfällt) × {de(a['anteilsrente_q'] * 100)} % (Anteil, den das Zehntel trägt).</p>
  </div>
</section>

<section id="offen">'''
ersetze('<section id="offen">', neu_ende)

# ---------------------------------------------------------------- Mitmachen: Einladung an alle
zwischen('<h2>Offen entwickelt – machen Sie mit</h2>', '<div class="anl">',
         '<h2>Offen entwickelt – machen Sie mit</h2>\n    <p class="lede">Das Goldene Drittel wird unabhängig von Parteien und Interessengruppen entwickelt, und es lebt davon, dass viele mitdenken. Ob Pflegerin oder Unternehmer, Schülerin oder Rentner, Mieterin oder Bäuerin: Sagen Sie uns, was Ihnen fehlt, was Sie überzeugt und wo Sie zweifeln. Jede Frage wird beantwortet, jeder Einwand geprüft, jeder Fehler offen korrigiert. Unsere Zahlen stammen aus amtlichen Statistiken, und jede Rechnung lässt sich nachrechnen. Der Zeitplan: Bis 2032 diskutieren wir das Konzept offen, bis 2035 werden Register, Konten und Gesetze vorbereitet; dann kann es starten.</p>\n    <div class="anl">', inklusiv=True)
ersetze('<span class="t">Mitarbeiten</span><span class="d">Rechnungen, Daten und Logbuch für Fachleute.</span>',
        '<span class="t">Mitdenken</span><span class="d">Ihre Frage, Ihre Idee, Ihre Erfahrung – für alle, ohne Vorwissen.</span>')

# ---------------------------------------------------------------- Fuß: Stand, ohne Impressum
zwischen('<div><h4>Impressum und Datenschutz</h4><p>', '</p></div>',
         '<div><h4>Impressum und Datenschutz</h4><p>Im Vorentwurf ausgelassen; auf der veröffentlichten Seite wie bisher. Diese Seite verwendet keine Cookies und keine Tracker. Alle Modellrechnungen sind Illustrationen ohne Gewähr und ersetzen keine Steuer- oder Rechtsberatung.</p></div>')
zwischen('<p class="verstamp">', '</p>', '<p class="verstamp">Modellstand <b>Stand D · ' + VERSION + ' · Vorentwurf</b></p>')
ersetze("Die internen Prüfungen erfassen den Modellstand bis v4.42; die Änderungen seither werden nachgeprüft.",
        "Die internen Prüfungen erfassen den Modellstand bis v4.42; Stand D wird vor der Veröffentlichung geprüft.")

# ---------------------------------------------------------------- Anhänge: Dokumente Stand D (v5.12.0; vorher Stand C)
import subprocess as _sp
_wp = W / "dokumente" / "stand-d" / "Golden-Third-Working-Paper-Stand-D.pdf"
_wp_seiten = int(next(z.split()[-1] for z in _sp.run(["pdfinfo", str(_wp)], capture_output=True, text=True).stdout.splitlines() if z.startswith("Pages:")))
for _alt, _neu in (('href="dokumente/TAX-Drittel-Kurzfassung.pdf"', 'href="dokumente/Goldenes-Drittel-Kurzfassung-Stand-D.pdf"'),
                   ('href="dokumente/TAX-Drittel-Konzept.pdf"', 'href="dokumente/Goldenes-Drittel-Konzept-Stand-D.pdf"'),
                   ('href="https://archicrowd.github.io/goldenes-drittel/downloads/Golden-Third-Working-Paper.pdf"', 'href="dokumente/Golden-Third-Working-Paper-Stand-D.pdf"'),
                   ('Ziele, Modell, Ergebnisse und Zielkonflikte, 14 Seiten (englisch).', f'Regeln, Modell, Ergebnisse und offene Fragen, {_wp_seiten} Seiten (englisch).')):
    ersetze(_alt, _neu)

# ---------------------------------------------------------------- Grundlagen und 17 Ziele nach vorn (Initiative, 20.12.2026): vor „Das große Erbe“
_a = S.index('<h3 class="sub-h">Abgeleitet aus den Verträgen der Vereinten Nationen</h3>')
_e = S.index('\n  </div>\n</section>', _a)
_block = S[_a:_e]
S = S[:_a] + S[_e:]
_block = _block.replace('<h3 class="sub-h">', '<h2>', 1).replace('</h3>', '</h2>', 1)
_grund = '<section id="grundlagen">\n  <div class="wrap">\n    ' + _block + '\n  </div>\n</section>\n\n'
_z0 = S.index('<section id="ziele">')
_z1 = S.index('</section>', _z0) + len('</section>')
_ziele = S[_z0:_z1]
S = S[:_z0] + S[_z1:]
S = S.replace('<section id="erbe">', _grund + _ziele + '\n\n<section id="erbe">', 1)
assert S.count('<section id="ziele">') == 1 and S.count('<section id="grundlagen">') == 1

# ---------------------------------------------------------------- Aufklappbare Nebeninhalte und Reihenfolge (Initiative, 20.12.2026)
def div_ende(text, start):
    """Index hinter dem zum <div …> bei start gehörenden </div>."""
    tiefe, i = 0, start
    while True:
        a_, b_ = text.find("<div", i), text.find("</div>", i)
        if a_ != -1 and a_ < b_:
            tiefe += 1; i = a_ + 4
        else:
            tiefe -= 1; i = b_ + 6
            if tiefe == 0:
                return i


def klapp(abschnitt, anfang, hinweis, bis=None, inklusiv_bis=False):
    """Packt im Abschnitt den Bereich ab `anfang` (ein <div …> oder bis zu `bis`) in ein aufklappbares Feld mit Hinweis."""
    global S
    a0 = S.index(f'<section id="{abschnitt}"')
    i = S.index(anfang, a0)
    if bis is None:
        j = div_ende(S, i)
    else:
        j = S.index(bis, i) + (len(bis) if inklusiv_bis else 0)
    S = S[:i] + f'<details class="klapp"><summary>{hinweis}</summary>' + S[i:j] + "</details>" + S[j:]


klapp("grundlagen", '<div class="effects">', "Aufklappen: die neun Grundlagen im Einzelnen")
klapp("ziele", '<div class="ziele17">', "Aufklappen: was das Konzept für jedes der 17 Ziele erreichen kann")
klapp("chancen", '<div class="mass-grid">', "Aufklappen: Netz, Bildung, Forschung und Kommunen im Einzelnen")
klapp("klub", '<h3 class="sub-h">Was die Gemeinschaft verbindet</h3>', "Aufklappen: was die Gemeinschaft verbindet", bis='\n  </div>\n</section>')
klapp("erfahrung", '<div class="reg-grid"', "Aufklappen: sechs Beispiele aus anderen Ländern")
klapp("gestern", '<div class="zwei-erbe">', "Aufklappen: ein Zehntel, Rückgabe der Beiträge, Rangfolge bei Knappheit", bis='\n  </div>\n</section>')
# Zeile der 17 Symbole (eine Reihe, wie die Richtlinien es erlauben) über dem aufklappbaren Feld
_zeile = '<div class="sdgzeile" role="list" aria-label="Die 17 Ziele">' + "".join(
    f'<span class="sdgk" role="listitem">{sdg_bild(n, t, 64)}<b style="background:{FARBEN[(n - 1) % 4]}">{n}</b></span>'
    for n, (t, _) in enumerate(ZIELE, 1)) + "</div>"
S = S.replace('<details class="klapp"><summary>Aufklappen: was das Konzept', _zeile + '<details class="klapp"><summary>Aufklappen: was das Konzept', 1)

REIHE = ["problem", "vorzeichen", "grundlagen", "ziele", "erbe", "konzept", "rechner", "chancen", "geldfluss", "zeitpfad",
         "sicherungen", "klub", "erfahrung", "gestern", "offen"]
_vers = []
for _h in ("ebenen", "gemeinde"):
    _a0 = S.index(f'<div hidden class="stand-c-alt"><section id="{_h}"')
    _a1 = S.index("</section></div>", _a0) + len("</section></div>")
    _vers.append(S[_a0:_a1]); S = S[:_a0] + S[_a1:]
_teile = {}
_pos = S.index('<section id="problem"')
for _id in REIHE:
    _a0 = S.index(f'<section id="{_id}"')
    _a1 = S.index("</section>", _a0) + len("</section>")
    _teile[_id] = S[_a0:_a1]; S = S[:_a0] + S[_a1:]
    if _a0 < _pos:
        _pos -= _a1 - _a0
S = S[:_pos] + "\n\n".join(_teile[_id] for _id in REIHE) + "\n" + "".join(_vers) + S[_pos:]
assert all(S.count(f'<section id="{_id}"') == 1 for _id in REIHE)

AUS.parent.mkdir(parents=True, exist_ok=True)
AUS.write_text(S, encoding="utf-8")

if LAND and not os.environ.get("STAND_D_AUS_UPLOAD"):
    print(AUS, len(S))
    raise SystemExit(0)
if LAND:
    AUS_UPLOAD = Path(os.environ["STAND_D_AUS_UPLOAD"])
# ---------------------------------------------------------------- Fassung zum Hochladen: ohne Vorentwurf-Hinweis, Schriften vom Server, Impressum wie bisher
U = S
for alt, neu in (
        (U[U.index('<p class="vorentwurf">'):U.index('</p>', U.index('<p class="vorentwurf">')) + 4], ""),
        ("<title>Das Goldene Drittel – Vorentwurf Stand D</title>", "<title>Das Goldene Drittel</title>"),
        (U[U.index('<meta name="claude:search"'):U.index('>', U.index('<meta name="claude:search"')) + 1], ""),
        (U[U.index('<link rel="preconnect" href="https://fonts.googleapis.com">'):U.index('rel="stylesheet">', U.index('fonts.googleapis.com/css2')) + len('rel="stylesheet">')], ""),
        (U[U.index('<div><h4>Impressum und Datenschutz</h4><p>'):U.index('</p></div>', U.index('<div><h4>Impressum und Datenschutz</h4><p>')) + len('</p></div>')], IMPRESSUM),
        ("Stand D · " + VERSION + " · Vorentwurf", "Stand D · " + VERSION),
        ("Stand D wird vor der Veröffentlichung geprüft.", "Stand D (seit v5.0) ist intern noch nicht geprüft."),
):
    assert alt in U, alt[:60]
    U = U.replace(alt, neu, 1)
assert "fonts.googleapis" not in U and "vorentwurf" not in U.lower().split("<style>")[0]
AUS_UPLOAD.write_text(U, encoding="utf-8")
print(AUS, len(S))
