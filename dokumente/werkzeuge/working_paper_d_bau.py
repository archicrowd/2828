#!/usr/bin/env python3
"""Working Paper Stand D (englisch) aus den Ergebnisdateien, Logbuch v5.12.0.

Jede Zahl kommt aus daten/aggregate/*.json (stand_d, zwei_schichten, haushaltsplan_d, stand_d_laender, altvermoegen,
arbeit_im_alter, grundsystem_regeln, treffgenauigkeit); keine Zahl von Hand. Ausgabe:
dokumente/stand-d/Golden-Third-Working-Paper-Stand-D.html und .pdf (Chromium über Playwright).
Prüfung in der Kette wie beim Working Paper Stand C: ohne --pdf schlägt die Stufe fehl, wenn sich der Text (ohne Datum)
seit dem letzten PDF geändert hat. Das Working Paper Stand C (working_paper_bau.py, DOI, Forschungsseite) bleibt bis zum
Abschluss der Nachprüfung unverändert (B31, R6).
"""
import hashlib, html, json, re, sys
from pathlib import Path

W = Path(__file__).resolve().parents[2]
AGG = W / "daten" / "aggregate"
OUT = W / "dokumente" / "stand-d"
VERSION = "v5.12.0"
DATUM = "22 December 2026"
REPO = "https://github.com/archicrowd/2828"


def J(n):
    return json.loads((AGG / n).read_text(encoding="utf-8"))


SD, ZS, HP, LD = J("stand_d.json"), J("zwei_schichten.json"), J("haushaltsplan_d.json"), J("stand_d_laender.json")
AV, AA, GR, TG = J("altvermoegen.json"), J("arbeit_im_alter.json"), J("grundsystem_regeln.json"), J("treffgenauigkeit.json")
g, a = SD["grundsystem"], SD["altlastendienst"]
GP, AP = SD["parameter"]["grundsystem"], SD["parameter"]["altlastendienst"]
p28, p60, GL = g["paket"]["2028"], g["paket"]["2060"], SD["gesamtlast_pct_bip"]
s1, s2, ges = ZS["schicht1_grundsystem"], ZS["schicht2_altlast_deutschland"], ZS["gesamt"]
ST = LD["staaten"]
POL, Q = AP["politischer_anteil"], a["anteilsrente_q"]
BSP = {"rente": 1500, "beitrag": round(1500 * (1 - POL) * Q), "div": p28["bar_erwachsen"], "r4": 55}   # R4: 55 € je Person wie konzept_d_bau.js
BSP["summe"] = BSP["beitrag"] + BSP["div"] + BSP["r4"]


def korrekturen():
    """Höchste vergebene Korrekturnummer (wie forschung_bau._korrekturen, nur Abschnitte „## 4 | Korrekturen“; Korrektur 102)."""
    n = []
    for f in ("Versionsgeschichte-TAX-2828-BandII.md", "Versionsgeschichte-TAX-2828-BandIII.md"):
        t = (W / "logbuch" / f).read_text(encoding="utf-8")
        for m in re.finditer(r"^## 4 \| Korrekturen.*?(?=^## |\Z)", t, re.M | re.S):
            n += [int(x) for x in re.findall(r"^\| (\d+) \|", m.group(0), re.M)]
    return max(n)


def stufen():
    t = (W / "modell" / "alles.py").read_text(encoding="utf-8")
    return len(re.findall(r'^    \("', t, re.M))


KORR, STUF = korrekturen(), stufen()


def en(x, nk=0):
    return f"{x:,.{nk}f}".replace("-", "−")


def pc(x, nk=1):
    return f"{en(x, nk)} %"


def eur(x):
    return f"{en(x)} €"


def sg(x):
    return ("+" if x >= 0 else "−") + en(abs(x)) + " €"


def tab(kopf, zeilen, rechts=(), notiz="", fett=()):
    th = "".join(f'<th class="{"z" if i in rechts else ""}">{k}</th>' for i, k in enumerate(kopf))
    tr = "".join("<tr" + (' class="f"' if j in fett else "") + ">" + "".join(f'<td class="{"z" if i in rechts else ""}">{c}</td>' for i, c in enumerate(z)) + "</tr>"
                 for j, z in enumerate(zeilen))
    return f'<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>' + (f'<p class="note">{notiz}</p>' if notiz else "")


def cap(t):
    return f'<p class="cap">{t}</p>'


# Tabellen ---------------------------------------------------------------------------------------------------------------

def t_rules():
    return cap("Table 1. Rules of the basic system (identical in every participating state, measured in multiples of its own basic need)") + tab(
        ["Base", "Rule", "Rationale"],
        [["Labour", "Rates 0 / 11 / 19 / 25 / 33⅓ % in steps of the basic need; at most one third of each euro; no social contributions on wages; "
                    "80 % of the employer contributions saved pass into wages by law (up to six times the basic need)", "relieve labour; basic need tax-free"],
         ["Income without labour", f"{en(GP['nicht_arbeit_satz'])} % on interest, dividends, capital gains and profits", "one rate, no avoidance via capital income"],
         ["Inheritance", f"tax-free up to twice the basic need, {en(GP['nicht_arbeit_satz'])} % above; deferral for firms and homes", "large estates as a fruit of the common heritage"],
         ["Land", f"{en(GP['boden_satz'])} % of land value, not to be passed on to rents; deferral from age 65; phased in over three steps", "land value is created by the community"],
         ["Wealth", f"{en(GP['vermoegen']['satz'], 1)} % above {en(GP['vermoegen']['schwelle_eur'] / 1e6)} million € per household; land levy credited", "large fortunes contribute"],
         ["Consumption", f"VAT by label {' / '.join(str(x) for x in GP['label'])} %, harmful goods one third, food in the lowest label", "the price shows the footprint"],
         ["Climate", f"CO₂ price {en(GP['co2_preis'])} € per tonne; climate-harmful subsidies removed; revenue returned through the dividend", "polluters pay, everyone receives"],
         ["Firms and platforms", "profits taxed where customers are, explicitly including digital platforms and automated services", "profits can be shifted, customers cannot"]],
        notiz="Source: stand_d.json (parameter.grundsystem).")


def t_budget():
    E, A = HP["einnahmen"], HP["ausgaben"]
    ne = {"einkommen": "Labour (wage and income tax)", "kapital": "Capital income", "unternehmen": "Firms and platforms", "erbschaft": "Inheritance",
          "konsum": "Consumption (label VAT)", "uebrige": "Other taxes", "co2": "CO₂ price", "boden": "Land", "vermoegen": "Wealth",
          "subventionen": "Subsidies removed"}
    na = {"dividende": "Dividend", "gesundheit": "Health and long-term care", "netz": "Safety net (minimum income, unemployment, disability)",
          "bildung": "Education", "wirtschaft": "Economy, transport, environment", "verwaltung": "Administration", "sicherheit": "Security and defence",
          "kommunal": "Municipal tasks"}
    le, la = list(ne), list(na)
    z = []
    for i in range(max(len(le), len(la))):
        z.append([ne[le[i]] if i < len(le) else "", pc(E[le[i]], 2) if i < len(le) else "",
                  na[la[i]] if i < len(la) else ("Reserve and adjustment" if i == len(la) else ""),
                  pc(A[la[i]], 2) if i < len(la) else (pc(HP["rest_ruecklage_ausgleich"], 2) if i == len(la) else "")])
    z.append(["<b>Taxes of the basic system</b>", f"<b>{pc(HP['steuern'], 2)}</b>", "<b>Legacy service (separate line)</b>", f"<b>{pc(HP['altlastendienst'], 2)}</b>"])
    return cap("Table 2. Germany 2028: revenue and spending of the general government, % of GDP") + tab(
        ["Revenue", "% GDP", "Spending", "% GDP"], z, rechts=(1, 3),
        notiz="Source: haushaltsplan_d.json (land levy fully phased in; general government consolidated; personal pension saving not included). "
              "The dividend is set at the mean of the participating states and is therefore cautious for Germany; the German surplus appears as reserve and adjustment (open point R36).")


def t_dividend():
    j = [x[0] for x in g["fortschritt"]]
    return (cap("Table 3. Dividend package 2028, per month, purchasing power 2026") +
            tab(["", "Adults", "Children"],
                [["Cash dividend, paid to a personal account without application", eur(p28["bar_erwachsen"]), eur(p28["bar_kind"])],
                 ["Health, care, protection (value per inhabitant)", eur(p28["netz_x_je_einwohner"]), eur(p28["netz_x_je_einwohner"])],
                 ["<b>Package</b>", f"<b>{eur(p28['gesamt_erwachsen'])}</b>", f"<b>{eur(p28['gesamt_kind'])}</b>"]], rechts=(1, 2)) +
            cap("Table 4. Dividend as a share of the basic need (progress rule)") +
            tab(["Year"] + [str(x) for x in j], [["Share"] + [pc(v) for _, v in g["fortschritt"]]], rechts=tuple(range(1, len(j) + 1)),
                notiz="Source: stand_d.json (grundsystem.paket, fortschritt). The share rises only if the reserve stays above its target for three years; "
                      "the path assumes the automation scenario of section 5.4."))


def t_legacy():
    fs = a["fondsschuld"]
    return cap("Table 5. Germany: debt of the legacy service, % of GDP") + tab(
        ["Year"] + list(fs), [["Debt"] + [en(v) for v in fs.values()]], rechts=tuple(range(1, len(fs) + 1)),
        notiz=f"Source: stand_d.json (altlastendienst.fondsschuld). Cap {pc(a['deckel_pct_bip'], 2)} of GDP = one tenth of taxes; fund interest rate {pc(AP['fondszins'], 2)} (mean 2006–2025).")


def t_households():
    gr = [("All households", "gesamt"), ("Working-age households", "erwerbsalter"), ("Pensioner households", "rentner"), ("Tenant households", "mieter"),
          ("Owner households", "eigentuemer")]
    return cap("Table 6. Germany 2028: share of households better off than under 2026 law; mean change per month") + tab(
        ["Group", "Basic system only (layer 1)", "With German legacy (layers 1 + 2)"],
        [[n, f"{pc(s1[k]['mit_mehr_pct'])}; {sg(s1[k]['mittel_eur'])}", f"{pc(ges[k]['mit_mehr_pct'])}; {sg(ges[k]['mittel_eur'])}"] for n, k in gr],
        rechts=(1, 2), fett=(0,),
        notiz="Source: zwei_schichten.json (synthetic microsimulation, purchasing power 2026, with CO₂ price, land levy with deferral from 65, legacy service). "
              "Layer 1 keeps old pensions unchanged and applies the uniform minimum income; layer 2 applies the German legacy service.")


def t_deciles():
    d = ZS["dezile"]
    return cap("Table 7. Germany 2028: mean change per month by income decile, both layers") + tab(
        ["Decile"] + [str(x["dezil"]) for x in d], [["€"] + [sg(x["gesamt_eur"]).replace(" €", "") for x in d]], rechts=tuple(range(1, len(d) + 1)),
        notiz="Source: zwei_schichten.json (dezile). Capital-income tax and wealth tax are not yet assigned to households, so the top decile bears more than shown (R38).")


def t_countries():
    z = []
    for c in ("FR", "IT", "ES", "PL", "EU30"):
        x = ST[c]
        al, am = x["altlastendienst"], x.get("anteil_beschaeftigte_mit_mehr")
        qv = al.get("anteilsrente_q", al.get("anteilsrente_q_bip_gewichtet"))
        z.append([{"FR": "France", "IT": "Italy", "ES": "Spain", "PL": "Poland", "EU30": "Mean of 30 states"}[c],
                  pc(x["anteil_pct"]["2028"]), eur(x["dividende_bar_erwachsen_eur"]["2028"]), eur(x["paket_erwachsen_eur"]["2028"]),
                  pc(al["deckel_pct_bip"], 2) if "deckel_pct_bip" in al else "–", pc(qv * 100, 0),
                  f"{pc(am['alleinstehend'], 0)} / {pc(am['Paar, ein Einkommen, 2 Kinder'], 0)}" if am else "–"])
    z.append(["Germany", pc(g["anteil_fest_pct"]), eur(p28["bar_erwachsen"]), eur(p28["gesamt_erwachsen"]), pc(a["deckel_pct_bip"], 2), pc(Q * 100, 0), "–"])
    return cap("Table 8. Other countries 2028, purchasing power 2026") + tab(
        ["Country", "Share of basic need", "Cash", "Package", "Cap, % GDP", "q", "Employees better off (single / family)"], z, rechts=(1, 2, 3, 4, 5, 6),
        notiz="Source: stand_d_laender.json (check calculation v5.8.0). Assumptions: fiscal capacity transferred from the model of the possibility space; "
              "transition costs as in Germany; household CO₂ scaled with Eurostat emissions 2022; shares better off from a coarse transferred wage distribution "
              "(rather overstated). Poland converted to euro. Mean of 30: q weighted by GDP; all 30 states bring legacy debt below 60 % of GDP by 2098. "
              "No own coverage calculation per country yet (R46). With its own pension claims instead of the ten-state mean, Germany would reach q = 99.8 %.")


def t_figures():
    z = [("Cash dividend 2028, adult / child", f"{eur(p28['bar_erwachsen'])} / {eur(p28['bar_kind'])}", "stand_d.json: grundsystem.paket.2028"),
         ("Dividend package 2028, adult / child", f"{eur(p28['gesamt_erwachsen'])} / {eur(p28['gesamt_kind'])}", "stand_d.json: grundsystem.paket.2028"),
         ("Fixed share of basic need at start", pc(g["anteil_fest_pct"]), "stand_d.json: grundsystem.anteil_fest_pct"),
         ("One third of basic need reached", str(g["drittel_erreicht"]), "stand_d.json: grundsystem.drittel_erreicht"),
         ("Cash dividend 2060, adult", eur(p60["bar_erwachsen"]), "stand_d.json: grundsystem.paket.2060"),
         ("Taxes of the basic system, Germany", f"{pc(GL['steuern_grundsystem'], 2)} of GDP", "stand_d.json: gesamtlast_pct_bip"),
         ("Legacy-service cap, Germany", f"{pc(a['deckel_pct_bip'], 2)} of GDP", "stand_d.json: altlastendienst.deckel_pct_bip"),
         ("Total burden incl. personal saving", f"{pc(GL['zusammen'])} of GDP", "stand_d.json: gesamtlast_pct_bip.zusammen"),
         ("Pension-from-contributions share q, Germany", pc(Q * 100, 0), "stand_d.json: altlastendienst.anteilsrente_q"),
         ("Legacy debt peak / below 60 % / repaid", f"{en(a['spitze'])} % ({a['spitze_jahr']}) / {a['unter_60']} / {a['getilgt']}", "stand_d.json: altlastendienst"),
         ("Households better off, layer 1 / both layers", f"{pc(s1['gesamt']['mit_mehr_pct'])} / {pc(ges['gesamt']['mit_mehr_pct'])}", "zwei_schichten.json"),
         ("Pensioner households better off, layer 1 / both", f"{pc(s1['rentner']['mit_mehr_pct'])} / {pc(ges['rentner']['mit_mehr_pct'])}", "zwei_schichten.json"),
         ("Usable legacy assets of the state, Germany", f"{en(AV['potenzial']['summe_mrd'])} bn € ({en(AV['potenzial']['spanne_mrd']['niedrig'])}–{en(AV['potenzial']['spanne_mrd']['hoch'])})", "altvermoegen.json: potenzial"),
         ("Package 2028: FR / IT / ES / PL / mean of 30", " / ".join(eur(ST[c]["paket_erwachsen_eur"]["2028"]) for c in ("FR", "IT", "ES", "PL", "EU30")), "stand_d_laender.json")]
    return cap("Table A1. Figures to cite (model version " + VERSION + ")") + tab(["Figure", "Value", "Result file and key"], [list(x) for x in z], rechts=(1,))


REFS = [
    "Acemoglu, D. (2024). The Simple Macroeconomics of AI. NBER Working Paper 32487; published in Economic Policy (2024), doi:10.1093/epolic/eiae042.",
    "Arendt, H. (1958). The Human Condition. Chicago: University of Chicago Press.",
    "Aristotle. Nicomachean Ethics, Book V (Bekker 1129a–1138b).",
    "Eurostat (2025–2026). Government finance statistics (2025, provisional); pension entitlements nasa_10_pens1 (Table 29); income distribution ilc_di01 (EU-SILC 2025); air emissions env_ac_ainah_r2 (2022). Retrieval details in data/quellen.csv of the repository.",
    "Filippucci, F., Gal, P., Schief, M. (2024). Miracle or Myth? Assessing the macroeconomic productivity gains from Artificial Intelligence. OECD Artificial Intelligence Papers 29. doi:10.1787/b524a072-en.",
    "George, H. (1879). Progress and Poverty. New York.",
    "Jonas, H. (1979). Das Prinzip Verantwortung. Frankfurt am Main: Insel (Engl. The Imperative of Responsibility, 1984).",
    "Kant, I. (1795). Zum ewigen Frieden. Königsberg.",
    "OECD (2026). Taxing Wages 2026. Paris: OECD Publishing.",
    "Ostrom, E. (1990). Governing the Commons. Cambridge: Cambridge University Press.",
    "Paine, T. (1797). Agrarian Justice. London.",
    "Pius XI (1931). Quadragesimo anno, no. 79.",
    "Popper, K. R. (1957). The Poverty of Historicism. London: Routledge.",
    "Rawls, J. (1971). A Theory of Justice. Cambridge, MA: Harvard University Press.",
    "Sen, A. (1983). Poor, Relatively Speaking. Oxford Economic Papers 35, 153–169.",
    "Simon, H. A. (2000). UBI and the Flat Tax. Boston Review, October/November 2000 (forum on Van Parijs, A Basic Income for All).",
    "Smith, A. (1776). An Inquiry into the Nature and Causes of the Wealth of Nations, Book V, Chapter 2. London.",
    "United Nations (2015). Transforming our world: the 2030 Agenda for Sustainable Development (A/RES/70/1); International Covenant on Economic, Social and Cultural Rights (1966); Paris Agreement (2015).",
]


def text():
    E = HP["einnahmen"]
    vz = HP["vorzeichen"]
    fr, it_, es, pl, e30 = (ST[c] for c in ("FR", "IT", "ES", "PL", "EU30"))
    s2r = s2["rentner"]["mittel_eur"]
    return f"""
<header class="titel">
<p class="kicker">Working paper · for discussion · state D</p>
<h1>The Golden Third</h1>
<p class="sub">A common basic tax and social-protection system for participating states, with a capped and time-limited national administration of legacy obligations: a static costing and distributional model</p>
<p class="autor">Initiative 28:28</p>
<p class="meta">Model version {VERSION} · {DATUM} · Licence CC BY 4.0 (texts and results), MIT (scripts) · Repository: <a href="{REPO}">{REPO.replace("https://", "")}</a>
· This paper supersedes the working paper on state C (model version v4.104) for the current calculation; the archived research kit for state C remains citable.</p>
</header>

<section class="abstract"><h2>Abstract</h2>
<p>We document a proposal under which participating states adopt one common basic system of taxation and social protection, while each state
administers the obligations it inherited from the past – public debt, pension claims from contributions and the cost of transition – separately,
with a cap of one tenth of its taxes and a fixed end date. The basic system taxes income of every kind at rates of 0 to 33⅓ per cent in steps of the
national basic need, abolishes social contributions on wages, finances health, care and a minimum income from taxes, and pays every adult a monthly
dividend set as a fixed share of the basic need. For Germany in 2028, in purchasing power of 2026, the cash dividend is {eur(p28['bar_erwachsen'])}
per adult ({eur(p28['bar_kind'])} per child) and the package including health and protection {eur(p28['gesamt_erwachsen'])}. Taxes of the basic system
amount to {pc(GL['steuern_grundsystem'], 2)} of GDP; the legacy service is capped at {pc(a['deckel_pct_bip'], 2)} of GDP. Former contributors receive
{pc(Q * 100, 0)} of the contribution-based part of their pension claims; legacy debt falls below 60 per cent of GDP in {a['unter_60']} and is repaid by
{a['getilgt']}. In a synthetic microsimulation, {pc(s1['gesamt']['mit_mehr_pct'])} of German households are better off under the basic system alone and
{pc(ges['gesamt']['mit_mehr_pct'])} once the German legacy is included; pensioner households fall from {pc(s1['rentner']['mit_mehr_pct'])} to
{pc(ges['rentner']['mit_mehr_pct'])}. Transferred to other states, the package is {eur(fr['paket_erwachsen_eur']['2028'])} in France,
{eur(it_['paket_erwachsen_eur']['2028'])} in Italy, {eur(es['paket_erwachsen_eur']['2028'])} in Spain and {eur(pl['paket_erwachsen_eur']['2028'])}
in Poland. The model is static and has not yet been reviewed in its state D.</p>
<p class="kw"><b>Keywords:</b> tax reform, social protection, basic income, social dividend, legacy debt, pension reform, intergenerational fairness.
<b>JEL:</b> H20, H24, H55, H63, I38.</p>
</section>

<h2>1 Introduction</h2>
<p>In Germany today, labour income carries {pc(vz['heute_anteil_pct']['arbeit'])} of all taxes and social contributions ({pc(vz['heute_pct_bip']['arbeit'], 2)} of GDP),
while capital, land, inheritance and wealth carry {pc(vz['heute_anteil_pct']['kapital_boden_vermoegen'])} ({pc(vz['heute_pct_bip']['kapital_boden_vermoegen'], 2)} of GDP).
The more value is created by machines, software, data and capital, the less this division of the burden holds. In the proposal examined here the
relation is reversed: labour carries {pc(vz['neu_anteil_pct']['arbeit'])}, capital, firms, platforms, land, large estates and large fortunes
{pc(vz['neu_anteil_pct']['kapital_boden_vermoegen'])}, consumption {pc(vz['neu_anteil_pct']['konsum'])} and the climate levy {pc(vz['neu_anteil_pct']['klima'])}.
Labour is counted as wage and income tax plus all social contributions; income tax also contains pensions and capital income where these are not
recorded separately (assumption).</p>
<p>The earlier version of the proposal (state C) moved public debt and unfunded pension promises into a common fund of all participating states.
State D, the current calculation since model version v5.0.0, separates two levels instead: a <i>basic system</i> that is identical in every state and
permanent, and a <i>national administration of legacy obligations</i> that each state carries itself, capped at one tenth of its taxes and limited in time.
The separation makes visible what the present costs and what the past costs, and it allows new states to join on equal terms.</p>
<p>This paper is a costing and distributional accounting exercise, not a derivation of an optimal tax system. All figures come from one calculation
chain of {STUF} stages based on official statistics; every change is recorded in a public log, and every error found is numbered as a correction
({KORR} so far). Section 2 sets out the normative background, section 3 the rules, section 4 the model and data, section 5 the results for Germany,
section 6 the transfer to other states, section 7 limitations and open questions, section 8 the review status.</p>

<h2>2 Normative background</h2>
<p>The rules rest on treaties the participating states have already signed: the International Covenant on Economic, Social and Cultural Rights
(right to social security, art. 9; just conditions of work, art. 7), the UN Framework Convention on Climate Change with the Paris Agreement, and the
2030 Agenda (domestic revenue mobilisation, target 17.1; debt sustainability, target 17.4). Beyond these, the proposal draws on a small set of
philosophical positions. They are reported in paraphrase; they frame the design and are no evidence for any figure.</p>
<ul>
<li><b>Work and its value.</b> Arendt (1958) described the prospect of a society built around paid work that runs out of it. Simon (2000) estimated
that at least about 90 per cent of income in rich societies stems from social capital – knowledge and institutions inherited from earlier generations –
a rough calculation. Together they motivate not placing the common burden mainly on labour.</li>
<li><b>Subsidiarity and piecemeal reform.</b> What a smaller unit can do, the larger one should not take over (Pius XI 1931, no. 79); reforms should
proceed in steps whose errors can be recognised and corrected (Popper 1957, section 21). Hence common rules only where they must be equal, national
responsibility for the past, and a timetable that places discussion and preparation before the start.</li>
<li><b>Good taxes.</b> Smith's four maxims (1776, Book V, ch. 2) – ability, certainty, convenience, economy – and George's (1879) argument that land value is
created by the community and its taxation penalises neither work nor building.</li>
<li><b>A claim, not charity.</b> Paine (1797) proposed a fund financed from landed property, paying every person a sum at adulthood and an annual
amount in old age, as a right to a share of the common inheritance. The dividend follows this idea.</li>
<li><b>Responsibility for the future.</b> Jonas (1979) asked that the effects of action be compatible with the permanence of human life; the cap of one
tenth is an attempt to put a number on the duty towards generations that cannot take part in today's decisions.</li>
<li><b>Distributive justice and the least advantaged.</b> Aristotle's distinction of distributive and corrective justice (Nicomachean Ethics V) and Rawls's
(1971) difference principle serve as yardsticks for the budget and the decile results.</li>
<li><b>Relative need and a league of states.</b> Smith's linen shirt and Sen's (1983) notion of poverty as a lack of capabilities in one's own society
justify measuring everything in each country's own basic need; Kant's (1795) federation of free states and Ostrom's (1990) principles for governing
commons describe the intended community: common rules, own implementation, open registers, free entry and exit.</li>
</ul>

<h2>3 Rules</h2>
<h3>3.1 Basic system</h3>
{t_rules()}
<p>No one falls below the basic need (Germany {eur(GP['regeln']['boden_einheitlich_monat'][0])} single, {eur(GP['regeln']['boden_einheitlich_monat'][1])} couple).
People with less are topped up without a test of age or status; of every euro earned at least half is kept (half withdrawal), at every age, including
pensioners. In Germany this costs {en(GR['e32']['a_halbanrechnung_alle']['kosten_mrd_jahr'], 2)} bn € a year. The basic need includes the additional cost of the
CO₂ price ({en(GP['regeln']['kosten_mrd']['co2_grundbedarf'], 1)} bn €). There are no contributions on wages, no thresholds for marginal jobs, no earnings
limits for pensioners, and individual taxation without income splitting; 10 per cent of wages go into a personal, inheritable pension account.</p>
<h3>3.2 Dividend rule</h3>
<p>The dividend is a fixed share of the basic need, {pc(g['anteil_fest_pct'])} at the start, which never falls. A reserve absorbs weak years (between
{pc(g['ruecklage_min_pct_bip'], 2)} and {pc(g['ruecklage_max_pct_bip'], 2)} of GDP along the path). If the reserve stays above its target for three years,
the share rises in steps of {en(GP['schritt_anteil'], 1)} points. Children receive 80 per cent of the adult amount.</p>
<h3>3.3 National administration of legacy obligations</h3>
<p>Legacy obligations are all payment obligations from before the restart: public debt, pension claims from contributions paid and the cost of the
transition; guarantees falling due are added. Each generation pays at most one tenth of its taxes for them: in Germany {pc(a['deckel_pct_bip'], 2)} of
{pc(a['steuern_pct_bip'], 2)} of GDP. The part of pension claims that was promised without contributions, set at a flat {pc(POL * 100, 0)}, lapses and is
replaced by the dividend for all. Of the contribution-based part, former contributors receive the share q: the largest share with which legacy
debt falls below {en(AP['ziel_quote'])} per cent of GDP by {AP['ziel_jahr']}. A transition credit of {pc(a['uebergangskredit']['kredit_pct_bip'], 2)} of GDP
bridges the start (repayment {a['uebergangskredit']['rueckzahlung']}). Small pensions are protected by a vested amount; temporary tasks are paid primarily from
state assets no longer needed. Each state chooses from a common toolkit with few parameters (q, vested amount, allowance on old pensions, distance to the
minimum income, use of legacy assets) and reports the cost of its choice.</p>

<h2>4 Model and data</h2>
<p>The model is static: it applies the rules to the economy and population of the benchmark year 2028 without behavioural responses, and expresses
amounts per month in purchasing power of 2026 and shares in per cent of the GDP of the respective year. Public finances follow Eurostat government
finance statistics (2025, provisional); pension entitlements Eurostat national accounts (Table 29); the income distribution EU-SILC 2025 (aggregates
only); current tax-benefit systems are validated against OECD Taxing Wages 2026. Household effects for Germany come from a synthetic microsimulation
in two layers: layer 1 applies the basic system with old pensions unchanged; layer 2 applies the German legacy service. The path to 2117 projects the legacy
debt with the cap, the fund interest rate and survival rates of today's pensioners. The rise of the dividend share assumes additional growth from
automation (GDP above the baseline: {pc(g['dynamik']['2045'], 2)} in 2045), within the range of the literature from Acemoglu (2024) to Filippucci, Gal and
Schief (2024). Other states are calculated by transferring fiscal capacity and transition costs from the German calculation (section 6).</p>

<h2>5 Results for Germany</h2>
<h3>5.1 Budget</h3>
{t_budget()}
<p>Taxes of the basic system ({pc(GL['steuern_grundsystem'], 2)}), legacy service ({pc(GL['altlastendienst'], 2)}) and personal pension saving
({pc(GL['vorsorge'])}) add up to {pc(GL['zusammen'])} of GDP. Today general government spending in Germany amounts to {pc(HP['heute']['summe_ausgaben'], 2)} of GDP
(Eurostat, including social security). Personal saving is not government revenue but wealth of the insured.</p>
<h3>5.2 Dividend</h3>
{t_dividend()}
<p>One third of the basic need is reached around {g['drittel_erreicht']}; in 2060 the cash dividend is {eur(p60['bar_erwachsen'])} per adult (purchasing power 2026).</p>
<h3>5.3 Legacy service</h3>
{t_legacy()}
<p>The debt of the legacy service first rises, because pensions in the early years are high, peaks at {en(a['spitze'])} per cent of GDP around {a['spitze_jahr']},
falls below {en(AP['ziel_quote'])} per cent in {a['unter_60']} and is repaid in {a['getilgt']}. With q = {pc(Q * 100, 0)}, a statutory pension of {eur(BSP['rente'])}
becomes {eur(BSP['beitrag'])} pension from contributions ({eur(BSP['rente'])} × {pc((1 - POL) * 100, 0)} × {pc(Q * 100, 0)}), plus {eur(BSP['div'])} dividend and
{eur(BSP['r4'])} age compensation – {eur(BSP['summe'])} before tax. Germany's usable legacy assets are estimated at {en(AV['potenzial']['summe_mrd'])} bn €
(range {en(AV['potenzial']['spanne_mrd']['niedrig'])} to {en(AV['potenzial']['spanne_mrd']['hoch'])} bn €); full repayment of claims (q = 100 %) would require a one-off
{en(AV['altlastendienst']['einmalbetrag_fuer_q100_mrd'])} bn € ({pc(AV['altlastendienst']['einmalbetrag_fuer_q100_pct_bip'])} of GDP) and cannot be financed from them.</p>
<h3>5.4 Households</h3>
{t_households()}
{t_deciles()}
<p>In all lower nine deciles households are better off on average; the richest decile bears more. In the lowest decile {pc(TG['zehntel1']['gesamt']['mit_mehr_pct'])}
are better off, on average {sg(TG['zehntel1']['gesamt']['mittel_eur'])}: many are already topped up today ({pc(TG['zehntel1']['aufstockung_heute_pct'])}), and their
basic need stays the same. The losses of pensioners stem from the legacy, not from the basic system: the German legacy reduces their income by
{eur(-s2r)} per month on average, mostly for higher old pensions.</p>
<h3>5.5 Sensitivity</h3>
<ul>
<li>Fund interest rate 3 per cent instead of {pc(AP['fondszins'], 2)}: q = {pc(a['anteilsrente_q_zins_3'] * 100, 1)}.</li>
<li>Legacy debt 5 or 10 points of GDP higher: q = {pc(a['anteilsrente_q_bei_hoeherer_altschuld']['plus_5_punkte'] * 100, 1)} or {pc(a['anteilsrente_q_bei_hoeherer_altschuld']['plus_10_punkte'] * 100, 1)}.</li>
<li>German pension claims instead of the mean of ten states (used in stand_d.py): q = 99.8 % (country calculation v5.8.0, open point R46).</li>
<li>Without the automation scenario the sustainable share is {pc(g['ohne_ki']['anteil_tragbar_pct'])} instead of {pc(g['anteil_fest_pct'])}: if the fixed share were kept, the reserve
would fall to {pc(g['ohne_ki']['ruecklage_min_pct_bip'], 2)} of GDP along the path. The fixed share therefore depends on the growth assumption; which rule applies
if growth falls short (a lower starting share, compensation from other revenue, or allowing the share to fall) is an open decision (E38).</li>
<li>Working in old age (scenarios, not forecasts): Germany's employment rate at age 70–74 is {pc(AA['quote_70_74_heute_pct'])}; at the level of Estonia and the Nordic
countries, labour income would rise by {en(AA['szenarien']['S2_estland']['arbeitseinkommen_mrd'], 1)} bn € ({pc(AA['szenarien']['S2_estland']['pct_bip'], 2)} of GDP).</li>
</ul>

<h2>6 Other states</h2>
<p>The basic system has the same rules in every state, measured in its own basic need. How much of it a state can pay as a dividend depends on its tax
base and its tasks; the legacy depends on its public debt and pension promises.</p>
{t_countries()}
<p>France and Italy carry high pension promises and public debt: their pension from contributions would be {pc(fr['altlastendienst']['anteilsrente_q'] * 100, 0)}
and {pc(it_['altlastendienst']['anteilsrente_q'] * 100, 0)} of claims. Poland can serve its claims in full. The French dividend is the smallest because health and
care absorb a larger part of taxes there. Across the 30 states of the possibility space, the GDP-weighted q is {pc(e30['altlastendienst']['anteilsrente_q_bip_gewichtet'] * 100, 1)};
{len(e30['altlastendienst']['staaten_q_voll'])} states serve their claims in full.</p>

<h2>7 Limitations and open questions</h2>
<ul>
<li>The model is static; behavioural responses (labour supply, avoidance, migration of capital, incidence of the land levy) are discussed qualitatively only.</li>
<li>The benchmark year is still 2028; the proposed timetable foresees open discussion until {GR['zeitplan']['diskussion_bis']}, preparation until {GR['zeitplan']['vorbereitung_bis']} and a start in {GR['zeitplan']['start']} (R39).</li>
<li>Capital-income tax and wealth tax are not yet assigned to households; old-age pensions in the microsimulation are composed in simplified form (R38).</li>
<li>The German budget surplus is shown as reserve and adjustment and not yet assigned (R36).</li>
<li>Other states are calculated by transfer; an own coverage calculation, age compensation and vested amounts per state are missing (R46).</li>
<li>The base of the inheritance and firm positions, the upper band of avoidance on wealth, and a legal opinion on taxing profits where customers are remain conditions from the internal review of October 2026.</li>
<li>Compatibility with EU law and national constitutions has not been assessed.</li>
</ul>

<h2>8 Review status, corrections and access</h2>
<p>The internal reviews (carried out with a different AI model from the one used to build the calculation, on behalf of the initiative; not independent)
confirmed the core of state C up to model version v4.42 and recalculated parts up to v4.63. The follow-up review was switched to state D in December 2026;
state D has not yet been reviewed. Independent review is invited. Every version is logged with date, change, data source, moved figure and how it was
noticed; {KORR} corrections have been numbered so far. Scripts, parameters, result files and the full log are public at
<a href="{REPO}">{REPO.replace("https://", "")}</a>. A DOI for state D will be registered once the review is complete.</p>

<h2>References</h2>
<ol class="refs">{''.join(f'<li>{html.escape(r)}</li>' for r in REFS)}</ol>
<p class="note">Philosophical works are paraphrased, not quoted. Locations for Pius XI (no. 79), Simon (2000), Aristotle (Bekker numbering), Jonas and Rawls were checked
in December 2026 against text editions and secondary sources online; the others follow usual citation practice.</p>

<h2 class="neu">Appendix: Figures to cite</h2>
{t_figures()}
"""


CSS = """
@page{size:A4;margin:22mm 20mm 20mm 20mm}
body{font:10.3pt/1.5 Georgia,'Times New Roman',serif;color:#1d2a33;margin:0}
h1{font:700 24pt/1.15 Arial,Helvetica,sans-serif;color:#0f3b5c;margin:0 0 4pt}
h2{font:700 13pt/1.3 Arial,Helvetica,sans-serif;color:#0f3b5c;margin:18pt 0 5pt;break-after:avoid}
h3{font:700 11pt/1.3 Arial,Helvetica,sans-serif;color:#0f3b5c;margin:12pt 0 4pt;break-after:avoid}
h2.neu{break-before:page}
p{margin:0 0 7pt;text-align:justify;hyphens:auto}
a{color:#0f3b5c}
.titel{border-bottom:1.2pt solid #0f3b5c;padding-bottom:10pt;margin-bottom:12pt}
.kicker{font:700 9pt Arial,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#5a7186;margin:0 0 6pt}
.sub{font:13pt/1.35 Georgia,serif;color:#0f3b5c;margin:0 0 8pt;text-align:left}
.autor{font:700 11pt Arial,sans-serif;margin:0 0 4pt}
.meta,.note,.cap{font:8.3pt/1.4 Arial,Helvetica,sans-serif;color:#5a7186;text-align:left}
.cap{font-weight:700;color:#1d2a33;margin:10pt 0 3pt;break-after:avoid}
.abstract{background:#f3f6f8;padding:8pt 11pt;margin:6pt 0 10pt}
.abstract h2{margin-top:2pt}
.kw{font:8.8pt/1.4 Arial,sans-serif;text-align:left}
table{border-collapse:collapse;width:100%;font:8.4pt/1.35 Arial,Helvetica,sans-serif;margin:2pt 0 4pt;break-inside:avoid}
tr{break-inside:avoid}
tr.f td{font-weight:700}
th,td{border-bottom:.5pt solid #d8e1e8;padding:2.6pt 4pt;text-align:left;vertical-align:top}
th{color:#5a7186;font-weight:700}
td.z,th.z{text-align:right;white-space:nowrap}
ul{margin:0 0 7pt;padding-left:15pt}li{margin:0 0 3pt;text-align:justify}
.refs{font-size:9pt;padding-left:18pt}.refs li{margin-bottom:3pt;text-align:left}
"""


def seite():
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>The Golden Third – working paper, state D ({VERSION})</title>'
            f'<style>{CSS}</style></head><body>{text()}</body></html>')


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    h = seite()
    (OUT / "Golden-Third-Working-Paper-Stand-D.html").write_text(h, encoding="utf-8")
    summe = hashlib.sha256(re.sub(r"\b\d+ stages\b|\(\d+ so far\)|\d+ corrections", "", h.replace(DATUM, "")).encode("utf-8")).hexdigest()
    marke = OUT / "working_paper_d.sha256"
    if "--pdf" in sys.argv:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b = pw.chromium.launch()
            s = b.new_page()
            s.set_content(h, wait_until="load")
            fuss = ('<div style="font:7.5pt Arial,sans-serif;color:#5a7186;width:100%;padding:0 20mm;display:flex;justify-content:space-between">'
                    f'<span>The Golden Third · working paper · state D · model version {VERSION}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
            s.pdf(path=str(OUT / "Golden-Third-Working-Paper-Stand-D.pdf"), format="A4", display_header_footer=True, header_template="<span></span>",
                  footer_template=fuss, margin=dict(top="20mm", bottom="20mm", left="20mm", right="20mm"))
            b.close()
        marke.write_text(summe + "\n", encoding="utf-8")
    elif not marke.exists() or marke.read_text(encoding="utf-8").strip() != summe:
        print("Working Paper Stand D: PDF veraltet – neu bauen mit: python3 dokumente/werkzeuge/working_paper_d_bau.py --pdf")
        return 1
    print(f"Working Paper Stand D {VERSION}: {len(REFS)} Quellen, {STUF} Stufen, {KORR} Korrekturen")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
