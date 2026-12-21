#!/usr/bin/env python3
"""Sprachfassungen der Webseite Stand D (en, fr, it, es, pl), Logbuch v5.9.0.

Ablauf je Sprache:
  1. stand_d_bau.py im Länder-Modus (STAND_D_LAND) baut die deutsche Zwischenfassung mit den Zahlen des Landes (stand_d_laender.json);
     en zeigt das Mittel der 30 Staaten und einen Rechner mit Länderwahl.
  2. Übersetzung Token für Token:
     - unveränderte Teile aus Stand C (gleich in seite/stand-c/de.html) werden aus der vorhandenen Sprachfassung von Stand C übernommen
       (Seiten strukturgleich; Zahlen des Landes von Stand C, wo Stand D sie nicht geändert hat);
     - neue Texte aus sprachen_d/<sprache>.json; Zahlen werden beim Nachschlagen durch {0}, {1} … ersetzt und im Format der Sprache
       wieder eingesetzt; ⟦LAND⟧ → {land}, ⟦HEUTE⟧ → {heute} (heutiges System des Landes aus dem Rechnerhinweis von Stand C);
     - Skripte: Datenobjekte gleich wie in Stand C → aus der Sprachfassung von Stand C; neue Texte (T) aus der Übersetzungsdatei.
  3. Fassung zum Hochladen (ohne Vorentwurf-Hinweis, Schriften vom Server, Impressum der Sprachfassung von Stand C).
Fehlt eine Übersetzung, bricht das Skript mit der Liste ab (--fehlende schreibt sie nach /tmp).
Ausgabe: seite/stand-d/<sprache>.html und <sprache>-hochladen.html.
Übersetzungen: seite/werkzeuge/sprachen_d/<sprache>.json, maschinell (Claude, 20.12.2026), muttersprachlich gegenzulesen. Namen der 17 Ziele nach
den Aufschriften der offiziellen Symbole der Vereinten Nationen bzw. ihrer Informationszentren (am 21.12.2026 an der Quelle
geprüft, Logbuch v5.9.1).
"""
import json, os, re, subprocess, sys, difflib
from pathlib import Path

HIER = Path(__file__).resolve().parent
W = Path(os.environ.get("TAX2828", HIER.parents[1]))
AGG = W / "daten" / "aggregate"
BAU = Path(os.environ.get("STAND_D_BAU", HIER / "stand_d_bau.py"))
UEB = Path(os.environ.get("STAND_D_UEB", HIER / "sprachen_d"))
AUSDIR = Path(os.environ.get("STAND_D_AUSDIR", W / "seite" / "stand-d"))
SPRACHEN = {"en": "EU30", "fr": "FR", "it": "IT", "es": "ES", "pl": "PL"}
TOKEN = re.compile(r'(<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|<[^>]+>|[^<]+)', re.S)
ATTR_TXT = ("alt", "title", "aria-label", "placeholder", "content")
NUM = re.compile(r"(?<![\w.,])[+−-]?\d{1,3}(?:\.\d{3})+(?:,\d+)?(?!\d)|(?<![\w,])[+−-]?\d+(?:,\d+)?(?!\d)")
VER = re.compile(r"v\d+\.\d+\.\d+")
BUCHST = re.compile(r"[A-Za-zÀ-žẞß]")
HEUTE_MARKE = {"en": "Golden Third:", "fr": "Tiers d'or :", "it": "Terzo d'oro:", "es": "Tercio de Oro:", "pl": "Złota Trzecia:"}


def tokens(s):
    return TOKEN.findall(s)


def sig(t):
    if t.startswith("<script"):
        return "S"
    if t.startswith("<style"):
        return "Y"
    if t.startswith("<!--"):
        return "C"
    if t.startswith("<"):
        m = re.match(r"</?\s*([\w:-]+)", t)
        cls = re.search(r'\bclass="([^"]*)"', t)
        idm = re.search(r'\bid="([^"]*)"', t)
        return ("/" if t[1:2] == "/" else "") + (m.group(1) if m else t) + "." + (cls.group(1).replace("active", "").strip() if cls else "") + "#" + (idm.group(1) if idm else "")
    return "T" if t.strip() else "W"


def karte(a, b, ka, kb):
    sm = difflib.SequenceMatcher(None, [ka(x) for x in a], [kb(x) for x in b], autojunk=False)
    m = {}
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            m.update({i1 + k: j1 + k for k in range(i2 - i1)})
    return m


VOID = {"br", "img", "input", "meta", "link", "wbr", "hr", "source", "path", "rect", "circle", "line", "polyline", "polygon", "ellipse", "use", "stop"}


def versteckt(toks):
    out, stack = set(), []
    for i, t in enumerate(toks):
        if stack:
            out.add(i)
        if t.startswith("<") and not t.startswith(("<!--", "<script", "<style")):
            m = re.match(r"<(/?)\s*([\w:-]+)", t)
            if not m:
                continue
            close, name = m.group(1) == "/", m.group(2).lower()
            if name in VOID or t.endswith("/>"):
                continue
            if stack:
                if name == stack[-1][0]:
                    stack[-1][1] += -1 if close else 1
                    if stack[-1][1] == 0:
                        stack.pop()
            elif not close and re.search(r"\shidden(\s|>|=)", t):
                stack.append([name, 1]); out.add(i)
    return out


class Sprache:
    def __init__(self, sp, cde, cl):
        self.sp = sp
        self.U = json.loads((UEB / f"{sp}.json").read_text(encoding="utf-8")) if (UEB / f"{sp}.json").exists() else {}
        self.texte = self.U.get("texte", {})
        i = cl.index('const D={"lang"')
        fmt = json.JSONDecoder().raw_decode(cl[i + 8:])[0]["fmt"]
        self.tsd, self.dez, self.eurpos, self.pct = fmt[0], fmt[1], fmt[2], fmt[3]
        self.fehlend = []
        self.named = {}

    def zahl(self, z):
        neg = z[0] in "+−-"
        vz, z = (z[0], z[1:]) if neg else ("", z)
        ganz, _, dez = z.partition(",")
        if "." in ganz:
            ganz = ganz.replace(".", self.tsd.replace(" ", "\u202f") if self.tsd == " " else self.tsd)
        return vz + ganz + (self.dez + dez if dez else "")

    def schluessel(self, t):
        nums = []
        k = VER.sub("{V}", t)
        def f(m):
            nums.append(m.group(0)); return "{" + str(len(nums) - 1) + "}"
        k = NUM.sub(f, k)
        return k, nums

    def einsetzen(self, tpl, nums, ver):
        out = tpl.replace("{V}", ver)
        for n, v in self.named.items():
            out = out.replace("{" + n + "}", v)
        return re.sub(r"\{(\d+)\}", lambda m: self.zahl(nums[int(m.group(1))]), out)

    def einheiten(self, t):
        """Zahlen-Token ohne Wörter: Format der Sprache, Euro-Zeichen und Prozent."""
        k, nums = self.schluessel(t)
        if k in self.texte:
            return self.einsetzen(self.texte[k], nums, "")
        x = re.sub(r"\{(\d+)\}", lambda m: self.zahl(nums[int(m.group(1))]), k)
        if self.eurpos == "vor":
            x = re.sub(r"([+−-]?)([\d][\d.,\u202f\u00a0 ]*?)(?:\s|\u00a0|&nbsp;)?€", r"\1€\2", x)
        x = re.sub(r"(\d)(?:\s|\u00a0|&nbsp;)?%", lambda m: m.group(1) + ("\u00a0" if self.pct else "") + "%", x)
        return x

    def text(self, t, wo=""):
        s = t.strip()
        if not s:
            return t
        lead, trail = t[:len(t) - len(t.lstrip())], t[len(t.rstrip()):]
        if not BUCHST.search(s.replace("€", "").replace("zł", "")):
            return lead + self.einheiten(s) + trail
        if s in getattr(self, "tm", {}) and s not in self.texte:
            return lead + self.tm[s] + trail
        k, nums = self.schluessel(s)
        ver = (VER.findall(s) or [""])[0]
        if k in self.texte:
            return lead + self.einsetzen(self.texte[k], nums, ver) + trail
        self.fehlend.append((wo, k))
        return t

    def tag(self, t):
        def f(m):
            a, v = m.group(1), m.group(2)
            if not BUCHST.search(v):
                return m.group(0)
            return f'{a}="{self.text(v, "attr").replace(chr(34), "&quot;")}"'
        # Symbole der 17 Ziele: die Fassung (eigene Sprache oder ersatzweise englisch) wählt stand_d_bau.py im Länder-Modus
        return re.sub(r'\b(' + "|".join(ATTR_TXT) + r')="([^"]*)"', f, t)


def objekte(js):
    """JSON-Literale nach 'const D=' / ', T=' / 'Object.assign(D,' in einem Skript: Liste (start, ende, objekt)."""
    out = []
    for m in re.finditer(r"(?:const D=|Object\.assign\(D,|,\s*T=|const T=)", js):
        try:
            o, e = json.JSONDecoder().raw_decode(js[m.end():])
        except Exception:
            continue
        out.append((m.end(), m.end() + e, o))
    return out


def skript(sp, p1, cde_skripte, cl_skripte, S):
    """Skript der Zwischenfassung übersetzen."""
    if p1 in cde_skripte:
        return cl_skripte[cde_skripte.index(p1)]
    po = objekte(p1)
    if not po:
        return p1
    # passendes Skript in Stand C: gleiche Folge der obersten Schlüssel
    def keys(js):
        return [tuple(sorted(o.keys())) if isinstance(o, dict) else () for _, _, o in objekte(js)]
    kp = keys(p1)
    kand = [i for i, x in enumerate(cde_skripte) if objekte(x) and keys(x)[0] == kp[0]] or [i for i, x in enumerate(cde_skripte) if objekte(x) and set(keys(x)[0]) & set(kp[0])]
    if not kand:
        return p1
    ci = kand[0]
    co, lo = objekte(cde_skripte[ci]), objekte(cl_skripte[ci])
    neu = p1
    for (a, e, o), cobj, lobj in sorted(zip(po, co + [None] * len(po), lo + [None] * len(po)), key=lambda x: -x[0][0]):
        if not isinstance(o, dict):
            continue
        cd = cobj[2] if cobj else {}
        ld = lobj[2] if lobj else {}
        r = {}
        for k, v in o.items():
            if k in cd and cd[k] == v and k in ld:
                r[k] = ld[k]
            elif k == "T" or (isinstance(v, str) and BUCHST.search(v)) or k in ("fuss",):
                r[k] = uebersetze_wert(S, v, cd.get(k), ld.get(k), k)
            else:
                r[k] = v
        if "lang" in r:
            r["lang"] = sp
            r["fmt"] = ld.get("fmt", r.get("fmt"))
        neu = neu[:a] + json.dumps(r, ensure_ascii=False) + neu[e:]
    # Code außerhalb der Daten: deutsche Zeichenketten aus der Übersetzungsdatei
    for de_, x in S.U.get("code", {}).items():
        neu = neu.replace(de_, x)
    return neu


def uebersetze_wert(S, v, c, l, k):
    if isinstance(v, dict):
        return {kk: (l[kk] if isinstance(c, dict) and isinstance(l, dict) and c.get(kk) == vv and kk in l else uebersetze_wert(S, vv, (c or {}).get(kk) if isinstance(c, dict) else None, (l or {}).get(kk) if isinstance(l, dict) else None, kk)) for kk, vv in v.items()}
    if isinstance(v, list):
        return [uebersetze_wert(S, x, None, None, k) for x in v]
    if isinstance(v, str) and BUCHST.search(v):
        js = S.U.get("js", {})
        if k in js and isinstance(js[k], str) and js[k].startswith("="):
            return js[k][1:]
        return S.text(v, f"js:{k}")
    return v


def heute_satz(sp, cl):
    i = cl.index('<section id="rechner"')
    sec = cl[i:cl.index("</section>", i)]
    fp = re.findall(r'<p class="fineprint"[^>]*>(.*?)</p>', sec, flags=re.S)[-1]
    m = HEUTE_MARKE[sp]
    return fp[:fp.index(m)].strip() if m in fp else fp.split(". ")[0] + "."


def zwischen(sp):
    """Deutsche Zwischenfassungen (Vorentwurf und Fassung zum Hochladen) mit den Zahlen des Landes."""
    zw, zu = Path(f"/tmp/stand_d_zwischen_{sp}.html"), Path(f"/tmp/stand_d_zwischen_{sp}-hochladen.html")
    env = dict(os.environ, STAND_D_LAND=SPRACHEN[sp], STAND_D_AUS=str(zw), STAND_D_AUS_UPLOAD=str(zu), TAX2828=str(W))
    subprocess.run([sys.executable, str(BAU)], env=env, check=True, capture_output=True)
    return zw.read_text(encoding="utf-8"), zu.read_text(encoding="utf-8")


def baue(sp, p1, fehl_aus=None):
    land = SPRACHEN[sp]
    cde = (W / "seite" / "stand-c" / "de.html").read_text(encoding="utf-8")
    cl = (W / "seite" / "stand-c" / f"{sp}.html").read_text(encoding="utf-8")
    S = Sprache(sp, cde, cl)
    S.named = dict(land=S.U.get("land", land), heute=heute_satz(sp, cl))
    # Währungs- und Zahlenformat der Skripte wie in der Sprachfassung von Stand C (Polen: Złoty)
    _e_de = re.search(r"const eur=[^;]*;", cde).group(0)
    _e_l = re.search(r"const eur=[^;]*;", cl).group(0)
    S.U.setdefault("code", {})[_e_de] = _e_l
    A, B, P = tokens(cde), tokens(cl), tokens(p1)
    AB = karte(A, B, sig, sig)
    AP = karte(A, P, lambda x: x, lambda x: x)
    PA = {v: k for k, v in AP.items()}
    hid = versteckt(P)
    # Übersetzungsgedächtnis aus Stand C (für verschobene Blöcke): deutscher Text → Text der Sprache, nur eindeutige Paare
    tm, mehrdeutig = {}, set()
    for ia, jb in AB.items():
        ta, tb = A[ia], B[jb]
        if ta.startswith("<") or not ta.strip() or not BUCHST.search(ta):
            continue
        if ta.strip() in tm and tm[ta.strip()] != tb.strip():
            mehrdeutig.add(ta.strip())
        tm.setdefault(ta.strip(), tb.strip())
    for k in mehrdeutig:
        tm.pop(k, None)
    S.tm = tm
    cde_s = [t for t in A if t.startswith("<script")]
    cl_s = [t for t in B if t.startswith("<script")]
    out = []
    for i, t in enumerate(P):
        j = AB.get(PA.get(i, -1))
        if t.startswith("<script"):
            out.append(skript(sp, t, cde_s, cl_s, S) if len(cde_s) == len(cl_s) else t)
        elif j is not None and not t.startswith("<style"):
            out.append(B[j])
        elif t.startswith(("<style", "<!--")):
            out.append(t)
        elif i in hid:
            out.append(t)
        elif t.startswith("<"):
            out.append(S.tag(t))
        else:
            out.append(S.text(t, f"#{i}"))
    html = "".join(out).replace("⟦LAND⟧", S.named["land"])
    if S.fehlend:
        u = list(dict.fromkeys(k for _, k in S.fehlend))
        if fehl_aus:
            Path(fehl_aus).write_text(json.dumps(u, ensure_ascii=False, indent=0), encoding="utf-8")
        return None, u
    return html, []


def main():
    fehl = "--fehlende" in sys.argv
    sprachen = [a for a in sys.argv[1:] if a in SPRACHEN] or list(SPRACHEN)
    rc = 0
    for sp in sprachen:
        p1, pu = zwischen(sp)
        for name, quelle in ((f"{sp}.html", p1), (f"{sp}-hochladen.html", pu)):
            html, u = baue(sp, quelle, f"/tmp/stand_d_fehlend_{name}.json" if fehl else None)
            if u:
                print(f"{name}: {len(u)} Übersetzungen fehlen" + (f" (Liste: /tmp/stand_d_fehlend_{name}.json)" if fehl else ""))
                rc = 1
                continue
            if name.endswith("-hochladen.html") and ("fonts.googleapis" in html or 'class="vorentwurf"' in html):
                print(f"{name}: Fassung zum Hochladen enthält noch Vorentwurf-Bestandteile"); rc = 1; continue
            AUSDIR.mkdir(parents=True, exist_ok=True)
            (AUSDIR / name).write_text(html, encoding="utf-8")
            print(f"{name}: {len(html)} Zeichen")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
