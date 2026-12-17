#!/usr/bin/env python3
"""Webseite Stand D, deutscher Vorentwurf (v5.0.0). Liest daten/aggregate/stand_d.json, zehntel_herleitung.json, gesamtlast33.json
und schreibt seite/stand-d/de.html. Alle Zahlen kommen aus den Ergebnisdateien; Texte stehen hier. Nicht veröffentlicht, ohne Impressum.
Farben und Schriften wie die Seite Stand C (Space Grotesk, Source Serif 4, IBM Plex Mono); im Vorentwurf über Google Fonts geladen."""
import html
import json
from pathlib import Path

W = Path(__file__).resolve().parents[2]
AGG = W / "daten" / "aggregate"
D = json.loads((AGG / "stand_d.json").read_text(encoding="utf-8"))
Z = json.loads((AGG / "zehntel_herleitung.json").read_text(encoding="utf-8"))
GL = json.loads((AGG / "gesamtlast33.json").read_text(encoding="utf-8"))
AUS = W / "seite" / "stand-d" / "de.html"

g, a, h, L = D["grundsystem"], D["altlastendienst"], D["haushalte"], D["gesamtlast_pct_bip"]
P = D["parameter"]["grundsystem"]
p28, p60 = g["paket"]["2028"], g["paket"]["2060"]
fall = h["faelle"]["E mit CO₂ und Boden (Stundung ab 65, keine Umlage)"]
heute = GL["heute"]
zentral = {(r["zins"], r["frist"]): r["anteil_steuern_pct"] for r in Z["noetiger_anteil"] if r["politischer_anteil"] == 0.31}
anker = Z["anker"]
e = html.escape


def de(x, n=0):
    """Zahl deutsch formatiert."""
    s = f"{x:,.{n}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def eur(x):
    return de(x) + " €"


# ---------------------------------------------------------------- Bausteine
regeln = [
    ("Arbeit", "Stufentarif mit harter Obergrenze", "höchstens ⅓",
     "0 % bis zum Grundbedarf, dann 11, 19 und 25 % bis zum Eineinhalb-, Zwei- und Dreifachen, darüber 33⅓ %. Besteuert wird das Brutto, ohne Abzüge und ohne Splitting."),
    ("Arbeit", "Keine Sozialabgaben mehr", "0 % auf den Lohn",
     "Gesundheit, Pflege und Absicherung werden aus Steuern bezahlt. Betriebe geben mindestens 80 % der gesparten Arbeitgeberbeiträge in den Lohn."),
    ("Einkommen ohne Arbeit", "Wer ohne Arbeit verdient, trägt mehr", f"{de(P['nicht_arbeit_satz'])} %",
     "Ein Satz für Zinsen, Dividenden, Kursgewinne, Unternehmensgewinne und Plattformen. Arbeit wird geschont, denn sie trägt das Land."),
    ("Erbschaft", "Auch Geerbtes ist Einkommen", f"{de(P['nicht_arbeit_satz'])} %",
     "Über dem doppelten Grundbedarf, ohne Verschonungsausnahmen. Wer Betrieb oder Haus erbt, kann stunden; für das selbst bewohnte Elternhaus gibt es einen Kredit zu 1 %."),
    ("Boden", "Kommunen und Regionen besteuern den Boden", f"{de(P['boden_satz'])} % des Bodenwerts",
     "Nur das Grundstück zählt, nicht das Haus. Nicht auf Mieten umlegbar. Eigentümer ab 65 können stunden. Eingeführt in drei Schritten bis 2030."),
    ("Vermögen", "Große Vermögen tragen mit", f"{de(P['vermoegen']['satz'], 1)} % ab 1 Mio. €",
     "Je Haushalt; die Bodenabgabe wird angerechnet. Vermögen darunter bleibt unberührt."),
    ("Konzerne und Plattformen", "Besteuert wird, wo die Kunden sitzen", f"{de(P['nicht_arbeit_satz'])} % am Ort der Nutzung",
     "Das gilt ausdrücklich für digitale Plattformen. Gewinne lassen sich verschieben, Kundschaft nicht."),
    ("Konsum", "Die Mehrwertsteuer wird zum Label", " · ".join(f"{x} %" for x in P["label"]) + " · S 33⅓ %",
     "Wie beim Energielabel: Grundbedarf und Reparatur günstig, Standardgüter in der Mitte, Schädliches (Tabak, Alkohol, Kraftstoffe, Verbrenner) zu einem Drittel."),
    ("Klima", "CO₂-Preis mit Rückgabe an alle", f"{de(P['co2_preis'])} € je Tonne",
     "Die Einnahmen gehen an den Fonds; die Dividende erhält dafür einen festen Betrag. Wer wenig verbraucht, gewinnt."),
]
regeln_html = "".join(f'<article class="regel"><p class="art">{e(t)}</p><h3>{e(h_)}</h3><p class="wert">{e(w)}</p><p>{e(x)}</p></article>' for t, h_, w, x in regeln)

jahre = [("2028", p28), ("2035", g["paket"]["2035"]), ("2045", g["paket"]["2045"]), ("2060", p60)]
gmax = max(p["gesamt_erwachsen"] for _, p in jahre)
div_rows = "".join(
    f'<div class="zeile"><span class="j">{j}</span><div class="spur"><i class="bar" style="width:{p["bar_erwachsen"] / gmax * 100:.1f}%"></i>'
    f'<i class="netz" style="width:{p["netz_x_je_einwohner"] / gmax * 100:.1f}%"></i></div>'
    f'<span class="z"><b>{eur(p["gesamt_erwachsen"])}</b> · bar {eur(p["bar_erwachsen"])} · {de(p["anteil_grundbedarf_pct"], 1)} %</span></div>' for j, p in jahre)
treppe = "".join(f'<li style="--h:{v / 40 * 100:.0f}%"><span>{de(v, 1)} %</span><em>{j}</em></li>' for j, v in g["fortschritt"])

fs = a["fondsschuld"]
fmax = max(fs.values())
fonds_rows = "".join(f'<div class="zeile"><span class="j">{j}</span><div class="spur"><i class="schuld{" unter" if v <= 60 else ""}" style="width:{v / fmax * 100:.1f}%"></i>'
                     f'<b class="linie" style="left:{60 / fmax * 100:.1f}%"></b></div><span class="z">{de(v)} % BIP</span></div>' for j, v in fs.items())

anker_rows = [
    ("Altlast gleichmäßig über 70 Jahre, Fondszins 2,0 %", zentral[(2.0, 2098)]),
    ("dito, Fondszins 2,45 %", zentral[(2.45, 2098)]),
    ("Stabilitätsrat: Schwelle der Zins-Steuer-Quote des Bundes (2022)", anker["stabilitaetsrat_bund_zsq_schwelle_pct"][-1]),
    ("Bundesmittel an die Rentenversicherung heute (2024)", anker["bundesmittel_rente_anteil_steuern_pct"]),
    ("IWF und Weltbank: strengste Schwelle für arme Länder", anker["lic_dsf_schuldendienst_zu_einnahmen_pct"][0]),
]
amax = 15
anker_html = "".join(f'<div class="zeile anker"><span class="t">{e(t)}</span><div class="spur"><i class="{"gold" if "70 Jahre" in t or "2,45" in t else "grau"}" style="width:{v / amax * 100:.1f}%"></i>'
                     f'<b class="linie" style="left:{10 / amax * 100:.1f}%"></b></div><span class="z">{de(v, 1)} %</span></div>' for t, v in anker_rows)

gruppen = [("Alle Haushalte", fall["gesamt"]), ("Erwerbsalter", fall["erwerbsalter"]), ("Mieter", fall["mieter"]), ("Eigentümer", fall["eigentuemer"]),
           ("Rentner zur Miete", fall["rentner_mieter"]), ("Rentner mit Eigentum", fall["rentner_eigentuemer"])]
gruppen_html = "".join(f'<tr><td>{e(n)}</td><td>{de(x["mit_mehr_pct"], 0)} %</td><td class="{"neg" if x["mittel_eur"] < 0 else "pos"}">{"+" if x["mittel_eur"] > 0 else ""}{eur(x["mittel_eur"])}</td></tr>' for n, x in gruppen)
dz = fall["dezile"]
dmax = max(abs(x["mittel_eur"]) for x in dz)
dezil_html = "".join(f'<div class="dz"><div class="saeule"><i class="{"neg" if x["mittel_eur"] < 0 else "pos"}" style="height:{abs(x["mittel_eur"]) / dmax * 100:.0f}%"></i></div>'
                     f'<span class="w">{"+" if x["mittel_eur"] > 0 else ""}{de(x["mittel_eur"])}</span><span class="n">{i + 1}</span></div>' for i, x in enumerate(dz))

sdg = [("Dividende, starkes Netz", "1 Armut · 3 Gesundheit", "1.2.1 Armutsquote · 1.3.1 Sozialschutz · 3.8.1 Gesundheitsversorgung"),
       ("Arbeit höchstens ein Drittel", "8 Arbeit", "8.5.2 Arbeitslosigkeit · 10.4.1 Lohnquote"),
       ("Einkommen ohne Arbeit, Vermögen, Boden", "10 Ungleichheit · 11 Städte", "10.1.1 Einkommen der unteren 40 % · 10.4.2 Umverteilung"),
       ("CO₂, Label, Subventionsabbau", "12 Konsum · 13 Klima", "12.c.1 fossile Subventionen · 13.2.2 Treibhausgase"),
       ("Steuern statt Beiträge, digitale Verwaltung", "16 Institutionen · 17 Mittel", "17.1.1 Einnahmen nach Quelle · 16.6.1 Haushaltsvollzug"),
       ("Ein Zehntel für das Alte", "17 Partnerschaft", "17.4 Schuldentragfähigkeit · 17.4.1 Schuldendienst")]
sdg_html = "".join(f"<tr><td>{e(r)}</td><td>{e(z)}</td><td>{e(i)}</td></tr>" for r, z, i in sdg)

summe_neu = L["steuern_grundsystem"] + L["altlastendienst"]
fluss_max = max(heute, summe_neu + L["vorsorge"])

seite = f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Goldenes Drittel Stand D</title>
<meta name="claude:search" content="Vorentwurf der deutschen Webseite des Steuerkonzepts Das Goldene Drittel, Stand D. Erklärt die Regeln, das Dividendenpaket, die Rückgabe eingezahlter Rentenbeiträge und das Zehntel für Altlasten mit Balkengrafiken und Tabellen. Eine lange Informationsseite mit Abschnittsnavigation.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&family=Space+Grotesk:wght@400;500;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--paper:light-dark(#F6F7F4,#0c1a26);--ink:light-dark(#0F3B5C,#e6eef4);--dim:light-dark(#5A7186,#9fb3c4);--line:light-dark(#B9C9D6,#2b4357);--soft:light-dark(#E7EDF1,#132636);--accent:light-dark(#1D7A4F,#5cc28f);--accentbg:light-dark(#E7F2EC,#123426);--gold:light-dark(#B8860B,#e0b34a);--warn:light-dark(#B4452F,#ef8a74);--deep:#0F3B5C;--disp:'Space Grotesk',system-ui,sans-serif;--body:'Source Serif 4',Georgia,serif;--mono:'IBM Plex Mono',ui-monospace,monospace}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--paper);color:var(--ink);font:17px/1.55 var(--body);overflow-x:clip}}
h1,h2,h3{{font-family:var(--disp);line-height:1.08;margin:0 0 .4em}}h2{{font-size:clamp(28px,4vw,42px)}}h3{{font-size:20px}}
.band{{padding-block:clamp(32px,5vw,72px);padding-inline:max(5vw,16px)}}.in{{max-width:1240px;margin:0 auto}}
.lead{{font-size:19px;max-width:62ch}}.klein{{font-size:14px;color:var(--dim)}}a{{color:inherit}}
.scroll{{overflow-x:auto}}html{{scroll-padding-top:72px}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
@media(max-width:600px){{table{{font-size:14px}}}}
</style>
</head>
<body>

<style>
.hinweis{{background:var(--gold);color:#1b1300;font:500 14px/1.4 var(--disp);padding:8px max(5vw,16px)}}
nav{{position:sticky;top:0;z-index:5;background:var(--paper);border-bottom:1px solid var(--line);padding:10px max(5vw,16px);display:flex;gap:18px;white-space:nowrap;font:500 15px var(--disp)}}
nav a{{text-decoration:none;flex:none}}nav a:hover{{color:var(--accent)}}
</style>
<p class="hinweis">Vorentwurf Stand D · Version {e(D["version"])} · nicht veröffentlicht · Zahlen aus der geltenden Rechnung (stand_d.json)</p>
<nav class="scroll" aria-label="Abschnitte"><a href="#regeln">Regeln</a><a href="#dividende">Dividendenpaket</a><a href="#rente">Rente</a><a href="#zehntel">Ein Zehntel</a><a href="#fluss">Geldfluss</a><a href="#wirkung">Wer trägt</a><a href="#ziele">17 Ziele</a><a href="#offen">Mitmachen</a></nav>

<style>
.kopf{{background:var(--deep);color:#F6F7F4}}.kopf .in{{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:center}}
.kopf h1{{font-size:clamp(36px,5.4vw,58px);color:#F6F7F4}}.drei{{list-style:none;padding:0;margin:24px 0 0;display:grid;grid-template-columns:auto minmax(0,1fr);gap:12px 16px;align-items:baseline}}
.drei li{{display:contents;font:500 19px/1.3 var(--disp)}}.drei span{{font:500 19px/1.3 var(--disp)}}.drei b{{font-size:30px;white-space:nowrap;min-width:2.2em;color:#e0b34a;font-weight:700}}
.konto{{background:#F6F7F4;color:#0F3B5C;border-radius:14px;padding:22px;box-shadow:0 18px 40px #0006}}
.konto p{{margin:0}}.konto .gross{{font:700 clamp(44px,6vw,64px)/1 var(--disp);margin:6px 0 14px}}
.stapel{{display:flex;height:22px;border-radius:6px;overflow:hidden}}.stapel i:first-child{{background:#1D7A4F}}.stapel i:last-child{{background:#B9C9D6}}
.posten{{display:grid;grid-template-columns:1fr auto;gap:6px 12px;margin-top:14px;font:15px var(--disp)}}.posten span:nth-child(even){{text-align:right;font-weight:500}}
@media(max-width:820px){{.kopf .in{{grid-template-columns:minmax(0,1fr)}}}}
</style>
<header class="band kopf"><div class="in">
<div>
<h1>Das einfache Steuersystem für das 21. Jahrhundert.</h1>
<p class="lead">Arbeit trägt höchstens ein Drittel. Wer ohne Arbeit verdient – an Kapital, Erbe, Boden oder Plattformen – trägt mehr. Dafür erhält jeder jeden Monat ein Dividendenpaket, und für die Lasten von gestern zahlt jede Generation höchstens ein Zehntel.</p>
<ul class="drei">
<li><b>⅓</b><span>höchstens auf jeden Euro Arbeit</span></li>
<li><b>{de(g["anteil_fest_pct"], 1)} %</b><span>des Grundbedarfs als Dividende in bar – sinkt nie, Ziel ein Drittel</span></li>
<li><b>1/10</b><span>der Steuern höchstens für das Alte, bis die Last getragen ist</span></li>
</ul>
</div>
<div class="konto" aria-label="Beispiel Dividendenpaket">
<p class="klein">Ihr Dividendenpaket im Monat · 2028, je Erwachsenem</p>
<p class="gross">{eur(p28["gesamt_erwachsen"])}</p>
<div class="stapel"><i style="width:{p28["bar_erwachsen"] / p28["gesamt_erwachsen"] * 100:.1f}%"></i><i style="width:{p28["netz_x_je_einwohner"] / p28["gesamt_erwachsen"] * 100:.1f}%"></i></div>
<div class="posten"><span>auf Ihr Konto</span><span>{eur(p28["bar_erwachsen"])}</span><span>Gesundheit, Pflege, Absicherung</span><span>{eur(p28["netz_x_je_einwohner"])}</span><span>je Kind, davon bar</span><span>{eur(p28["gesamt_kind"])} · {eur(p28["bar_kind"])}</span></div>
<p class="klein" style="margin-top:12px">Kaufkraft 2026, Deutschland. Gesundheit und Absicherung als Wert je Einwohner, keine Auszahlung.</p>
</div>
</div></header>

<style>
.regeln{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,290px),1fr));gap:18px;margin-top:28px}}
.regel{{background:var(--soft);border-radius:12px;padding:18px 20px}}.regel .art{{font:500 14px var(--disp);color:var(--dim);margin:0 0 6px}}
.regel .wert{{font:700 24px/1.2 var(--disp);color:var(--accent);margin:0 0 8px}}.regel p{{margin:0}}
</style>
<section class="band" id="regeln"><div class="in">
<h2>Wenige Regeln, ein Prinzip</h2>
<p class="lead">Jede Stufe misst sich am Grundbedarf des eigenen Landes. Der Grundbedarf bleibt steuerfrei; darüber lohnt sich Arbeit auf jeder Stufe.</p>
<div class="regeln">{regeln_html}</div>
</div></section>

<style>
.dividende{{background:var(--accentbg)}}.zwei{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,4vw,56px)}}
.zeile{{display:grid;grid-template-columns:3.2em minmax(0,1fr) auto;gap:12px;align-items:center;margin:10px 0}}.zeile .t{{grid-column:1/-1;font-size:15px}}.zeile.anker{{grid-template-columns:minmax(0,1fr) 4em;row-gap:4px}}
.spur{{position:relative;display:flex;height:20px;background:var(--soft);border-radius:5px;overflow:hidden}}.spur i{{display:block;height:100%}}
.bar{{background:var(--accent)}}.netz{{background:var(--line)}}.schuld{{background:var(--warn)}}.schuld.unter{{background:var(--accent)}}.gold{{background:var(--gold)}}.grau{{background:var(--line)}}
.linie{{position:absolute;top:-3px;bottom:-3px;width:2px;background:var(--ink)}}.z{{font:15px var(--disp);white-space:nowrap}}
.treppe{{list-style:none;padding:0;margin:20px 0 0;display:flex;align-items:flex-end;gap:6px;height:180px}}
.treppe li{{flex:1;height:var(--h);background:var(--accent);border-radius:4px 4px 0 0;position:relative}}
.treppe span{{position:absolute;top:-22px;left:0;right:0;text-align:center;font:500 13px var(--disp)}}.treppe em{{position:absolute;bottom:-22px;left:0;right:0;text-align:center;font:13px var(--disp);font-style:normal;color:var(--dim)}}
@media(max-width:820px){{.zwei{{grid-template-columns:minmax(0,1fr)}}.zeile .z{{grid-column:1/-1}}}}
</style>
<section class="band dividende" id="dividende"><div class="in">
<h2>Das Dividendenpaket sinkt nie – es steigt mit dem Fortschritt</h2>
<div class="zwei">
<div>
<p class="lead">Die Dividende ist ein fester Anteil des Grundbedarfs: zum Start {de(g["anteil_fest_pct"], 1)} %, {eur(p28["bar_erwachsen"])} je Erwachsenem und {eur(p28["bar_kind"])} je Kind auf das Konto. Dazu kommen Gesundheit, Pflege und Absicherung ohne Prämie. Erst wenn die Rücklage es erlaubt, steigt der Anteil – Ziel ist ein Drittel des Grundbedarfs.</p>
<div aria-label="Dividendenpaket je Erwachsenem">{div_rows}</div>
<p class="klein"><span style="color:var(--accent)">■</span> bar · <span style="color:var(--line)">■</span> Gesundheit, Pflege, Absicherung · Euro je Monat in heutiger Kaufkraft, Anteil am Grundbedarf</p>
</div>
<div>
<h3>Fester Anteil am Grundbedarf</h3>
<ol class="treppe" aria-label="Anteil am Grundbedarf je Jahr">{treppe}</ol>
<p class="klein" style="margin-top:34px">Die Fortschrittsregel hebt den Anteil, wenn die Rücklage drei Jahre über ihrem Ziel liegt. Ein Drittel wird um {g["drittel_erreicht"]} erreicht. Die Rechnung nimmt dabei an, dass Automatisierung die Wirtschaft stärkt; ohne diesen Trend bleibt der Anteil bei {de(g["ohne_ki"]["anteil_2060"], 1)} % – gesichert, aber ohne Anstieg.</p>
</div>
</div>
</div></section>

<style>
.schritte{{list-style:none;counter-reset:s;padding:0;margin:24px 0 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:18px}}
.schritte li{{counter-increment:s;background:var(--soft);border-radius:12px;padding:18px 20px}}.schritte li::before{{content:counter(s);display:inline-grid;place-items:center;width:32px;height:32px;border-radius:50%;background:var(--ink);color:var(--paper);font:700 16px var(--disp);margin-bottom:8px}}
.schritte h3{{font-size:18px}}.schritte p{{margin:0}}
</style>
<section class="band" id="rente"><div class="in">
<h2>Was Sie eingezahlt haben, bekommen Sie zurück</h2>
<p class="lead">Rentnerinnen und Rentner sind Kreditgeber: Sie haben Beiträge eingezahlt. Dieser Anspruch wird zurückgegeben. Was die Politik früher ohne Beitrag versprochen hat, ersetzt die Dividende, die jeder erhält.</p>
<ol class="schritte">
<li><h3>Beitragsanspruch</h3><p>Ihr Rentenkonto zeigt jeden Punkt, den Sie mit Beiträgen erworben haben – auch solche, die Arbeitsagentur oder Bund für Sie gezahlt haben. Für Beamte gilt der Wert der Nachversicherung.</p></li>
<li><h3>Dividende statt Zusage</h3><p>Leistungen ohne Beitrag übernimmt der Neustart nicht. An ihre Stelle tritt die Dividende von {eur(p28["bar_erwachsen"])} im Monat, die jeder Erwachsene erhält.</p></li>
<li><h3>Anteilsrente</h3><p>Der Beitragsanspruch wird aus dem Zehntel für das Alte gezahlt. Zum Start sind das {de(a["anteilsrente_q"] * 100)} %; der Anteil steigt, sobald die Last sinkt oder die Zinsen fallen.</p></li>
<li><h3>Niemand fällt durch</h3><p>Wer mit Rente und Dividende unter dem Grundauskommen bleibt, wird aufgestockt. Wohneigentum ab 65 bleibt durch die Stundung der Bodenabgabe geschützt.</p></li>
</ol>
</div></section>

<style>
.zehntel{{background:var(--deep);color:#F6F7F4}}.zehntel h2,.zehntel h3{{color:#F6F7F4}}.zehntel .klein{{color:#b9c9d6}}
.zehntel .spur{{background:#ffffff1f}}.zehntel .linie{{background:#F6F7F4}}.zehntel .grau{{background:#8aa3b8}}.zehntel .gold{{background:#e0b34a}}
.zehntel .schuld{{background:#ef8a74}}.zehntel .schuld.unter{{background:#5cc28f}}
.begriff{{font:500 19px/1.45 var(--disp);border-left:4px solid #e0b34a;padding-left:16px;max-width:70ch}}
.reihe{{list-style:none;padding:0;margin:12px 0 0;display:grid;gap:8px}}.reihe li{{display:grid;grid-template-columns:2em 1fr;gap:10px}}.reihe b{{font:700 20px var(--disp);color:#e0b34a}}
</style>
<section class="band zehntel" id="zehntel"><div class="in">
<h2>Für das Alte höchstens ein Zehntel</h2>
<p class="begriff">{e(a["begriff"])}</p>
<div class="zwei" style="margin-top:28px">
<div>
<h3>Warum ein Zehntel</h3>
<p>Die Altlast hat heute einen Wert von {de(Z["barwert_2028_pct_bip"]["summe"])} % der Wirtschaftsleistung – {de(Z["barwert_2028_pct_bip"]["in_jahressteuern"], 1)} Jahressteuern. Gleichmäßig über 70 Jahre verteilt, braucht sie rund ein Zehntel der Steuern. Was in 70 Jahren entstanden ist, wird in 70 Jahren getragen.</p>
<div aria-label="Maßstäbe für das Zehntel">{anker_html}</div>
<p class="klein">Anteil der Steuern in %; Strich bei 10 %. Die Maßstäbe messen Verschiedenes und stützen die Größenordnung. Quellen unten.</p>
</div>
<div>
<h3>So sinkt die alte Schuld</h3>
<p>Der Fonds übernimmt Staatsschuld ({de(a["staatsschuld_2028_pct_bip"])} % der Wirtschaftsleistung), Beitragsansprüche und die Kosten des Übergangs. Höchstens bis {a["spitze_jahr"]} steigt die Schuld auf {de(a["spitze"])} %, {a["unter_60"]} liegt sie unter 60 %, dem gewöhnlichen Maß.</p>
<div aria-label="Schuld des Fonds">{fonds_rows}</div>
<p class="klein">In % der Wirtschaftsleistung; Strich bei 60 %. Fondszins 2,45 %.</p>
<h3 style="margin-top:20px">Wenn es nicht reicht</h3>
<ol class="reihe"><li><b>1</b><span>Die Geldgeber verzichten auf Gewinne: Der Zins des Fonds liegt höchstens einen Punkt unter dem Wachstum.</span></li>
<li><b>2</b><span>Rentner und Anleihegläubiger tragen gemeinsam, im gleichen Verhältnis.</span></li>
<li><b>3</b><span>Geschützt bleiben immer: Grundbedarf, Netz und die eigene Vorsorge.</span></li></ol>
</div>
</div>
</div></section>

<style>
.fluss .zeile{{grid-template-columns:7em minmax(0,1fr) auto}}.stapel2{{display:flex;height:34px;border-radius:6px;overflow:hidden}}.stapel2 i{{display:grid;place-items:center;color:#fff;font:500 13px var(--disp);white-space:nowrap;overflow:hidden}}
.s1{{background:#0F3B5C}}.s2{{background:#b8860b}}.s3{{background:#1D7A4F}}.s0{{background:#5A7186}}
</style>
<section class="band fluss" id="fluss"><div class="in">
<h2>Wohin das Geld fließt</h2>
<p class="lead">Heute tragen Steuern und Sozialbeiträge {de(heute, 1)} % der Wirtschaftsleistung. Im Goldenen Drittel sind es {de(summe_neu, 1)} %: das Grundsystem und das Zehntel für das Alte. Dazu kommen {de(L["vorsorge"], 1)} % auf das eigene Vorsorgekonto – Geld, das Ihnen gehört.</p>
<div class="zeile"><span class="j">heute</span><div class="stapel2" style="width:{heute / fluss_max * 100:.1f}%"><i class="s0" style="width:100%">Steuern und Sozialbeiträge {de(heute, 1)} %</i></div><span></span></div>
<div class="zeile"><span class="j">Stand D</span><div class="stapel2" style="width:{(summe_neu + L["vorsorge"]) / fluss_max * 100:.1f}%"><i class="s1" style="width:{L["steuern_grundsystem"] / (summe_neu + L["vorsorge"]) * 100:.1f}%">Grundsystem {de(L["steuern_grundsystem"], 1)} %</i><i class="s2" style="width:{L["altlastendienst"] / (summe_neu + L["vorsorge"]) * 100:.1f}%">{de(L["altlastendienst"], 1)}</i><i class="s3" style="width:{L["vorsorge"] / (summe_neu + L["vorsorge"]) * 100:.1f}%">{de(L["vorsorge"], 1)}</i></div><span></span></div>
<p class="klein">% der Wirtschaftsleistung 2028, Durchschnitt der zehn Staaten. Blau: Grundsystem (Gemeinwesen, Netz, Dividende) · Gold: Altlastendienst · Grün: eigenes Vorsorgekonto. Heute: Rechnung der Initiative (gesamtlast33).</p>
</div></section>

<style>
table{{border-collapse:collapse;width:100%}}th,td{{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line)}}th{{font:500 15px var(--disp);color:var(--dim)}}
td.pos{{color:var(--accent);font-weight:600}}td.neg{{color:var(--warn);font-weight:600}}
.dezile{{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:6px;height:220px;align-items:end;margin-top:12px}}
.dz{{display:grid;grid-template-rows:1fr auto auto;height:100%;text-align:center;font:13px var(--disp)}}.saeule{{display:flex;align-items:flex-end}}.saeule i{{display:block;width:100%;border-radius:4px 4px 0 0}}
.saeule .pos{{background:var(--accent)}}.saeule .neg{{background:var(--warn)}}.dz .n{{color:var(--dim)}}
.ehrlich{{background:var(--soft);border-radius:12px;padding:18px 20px;margin-top:22px}}
</style>
<section class="band" id="wirkung"><div class="in">
<h2>Wer gewinnt, wer trägt</h2>
<div class="zwei">
<div>
<p class="lead">{de(fall["gesamt"]["mit_mehr_pct"])} % der Haushalte haben mehr als heute, im Mittel {eur(fall["gesamt"]["mittel_eur"])} im Monat. Im Erwerbsalter sind es {de(fall["erwerbsalter"]["mit_mehr_pct"])} %.</p>
<div class="scroll"><table><thead><tr><th>Haushalte</th><th>mit mehr</th><th>im Mittel je Monat</th></tr></thead><tbody>{gruppen_html}</tbody></table></div>
<p class="klein">Mit CO₂-Preis ({eur(h["co2_je_haushalt_monat"])} je Haushalt), Bodenabgabe (Eigentümer {eur(h["boden_mehr_je_eigentuemer_monat"])}, Stundung ab 65, keine Umlage) und Rückgabe der Beitragsansprüche. 2028, Kaufkraft 2026, Deutschland.</p>
</div>
<div>
<h3>Nach Einkommen (Zehntel der Haushalte)</h3>
<div class="dezile" aria-label="Mittel je Einkommenszehntel in Euro je Monat">{dezil_html}</div>
<p class="klein">Euro je Monat gegen heute; 1 = niedrigste, 10 = höchste Einkommen. Der höhere Satz auf Kapitaleinkommen und die Vermögensteuer sind hier noch nicht eingerechnet; das oberste Zehntel trägt deshalb mehr als gezeigt.</p>
</div>
</div>
<div class="ehrlich"><h3>Was dazugehört</h3>
<p>Rentnerhaushalte haben im Mittel weniger als heute ({eur(fall["rentner"]["mittel_eur"])} im Monat); nur {de(fall["rentner"]["mit_mehr_pct"])} % haben mehr. Das ist die Folge der Rückgabe nach Beiträgen: Zusagen ohne Beitrag werden durch die Dividende ersetzt, und der Beitragsanspruch wird zum Start zu {de(a["anteilsrente_q"] * 100)} % gezahlt. Die Rechnung setzt den Anteil ohne Beitrag für alle gleich an; je Person aus dem Rentenkonto gerechnet, verteilt sich die Last anders. Daran arbeitet die Initiative weiter.</p>
<p>Die Bodenabgabe senkt den Wert von Grundstücken um gut ein Drittel ({de(h["wertverlust_pct"])} %). Alle Zahlen sind Rechnungen der Initiative mit offen gelegten Annahmen, keine Prognosen.</p></div>
</div></section>

<style>.ziele{{background:var(--soft)}}</style>
<section class="band ziele" id="ziele"><div class="in">
<h2>Jede Regel an den 17 Zielen gemessen</h2>
<p class="lead">„Jeder Mensch hat seinen Grundbedarf sicher, Arbeit lohnt sich, die Erde wird geschont, und die Lasten von gestern erdrücken niemanden.“ Jede Regel erhält einen Indikator der Vereinten Nationen und bleibt nur, wenn sie ihn verbessert.</p>
<div class="scroll"><table><thead><tr><th>Regel</th><th>Ziel</th><th>Indikator</th></tr></thead><tbody>{sdg_html}</tbody></table></div>
</div></section>

<section class="band" id="offen"><div class="in zwei">
<div>
<h2>Für jeden Staat gleich</h2>
<p>Das Grundsystem gilt in jedem teilnehmenden Staat nach denselben Regeln, gemessen am eigenen Grundbedarf. Nur der Altlastendienst ist national: Jeder Staat trägt seine eigene Vergangenheit, höchstens mit einem Zehntel, und der Dienst endet.</p>
</div>
<div>
<h2>Offen entwickelt – machen Sie mit</h2>
<p>Das Goldene Drittel wird unabhängig von Parteien und Interessengruppen entwickelt. Die Zahlen stammen aus amtlichen Statistiken, jede Rechnung lässt sich nachrechnen, jeder Fehler wird offen korrigiert. Fachleute aus Finanzwissenschaft, Verwaltung, Kommunalpraxis, Recht und Statistik sind eingeladen.</p>
<p class="klein">Konzept, Kurzfassung und Working Paper werden auf Stand D umgestellt.</p>
</div>
</div></section>

<style>footer{{background:var(--deep);color:#d8e1e8;font-size:14px}}footer .in{{display:grid;gap:10px}}footer p{{margin:0}}</style>
<footer class="band"><div class="in">
<p><b>Initiative 28:28</b> · Stand D, Version {e(D["version"])} · Vorentwurf, nicht veröffentlicht</p>
<p>Quellen der Maßstäbe für das Zehntel: Stabilitätsrat, Kennziffern des Bundes (BMF-Monatsbericht Januar 2023); Bundeszentrale für politische Bildung und IMK Policy Brief 219 (Zins-Steuer-Quote des Bundes); IWF und Weltbank, LIC-DSF; Galofré-Vilà u. a., NBER Working Paper 22557 (Londoner Schuldenabkommen); Deutsche Rentenversicherung über IG Metall (Bundesmittel 2024, Sekundärquelle). Nicht beitragsgedeckte Leistungen: Deutsche Rentenversicherung Bund 2025 (Sekundärquellen).</p>
<p>Rechnung: modell/stand_d.py → daten/aggregate/stand_d.json. Texte CC BY 4.0, Skripte MIT. Impressum auf der veröffentlichten Seite.</p>
</div></footer>
</body>
</html>
"""
AUS.parent.mkdir(parents=True, exist_ok=True)
AUS.write_text(seite, encoding="utf-8")
print(AUS, len(seite))
