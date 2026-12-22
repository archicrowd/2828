// Baut die Dokumente zu Stand D (v5.10.0): Kurzfassung (--kurz) und Konzept (ab v5.11.0).
// Jede Zahl kommt aus daten/aggregate/*.json (stand_d.json, zwei_schichten.json, haushaltsplan_d.json, stand_d_laender.json).
// Aufruf aus dem Repository-Wurzelordner: NODE_PATH=/opt/npm-tools/node_modules node dokumente/werkzeuge/konzept_d_bau.js --kurz
// Danach: soffice --headless --convert-to pdf --outdir dokumente/stand-d dokumente/stand-d/<datei>.docx
// Vorgänger Stand C: konzept33-bau.js (Fassung 4.68, archiviert in dokumente/entwurf/).
const VERSION = KURZ_VERSION(), DATUM = '22. Dezember 2026';
function KURZ_VERSION() { return process.argv.includes('--kurz') ? 'v5.12.0' : 'v5.12.0'; }   // Kurzfassung unverändert seit v5.10.0
const KURZ = process.argv.includes('--kurz');
const d = require('docx');
const {Document, Packer, Paragraph, TextRun, HeadingLevel, Table, TableRow, TableCell, WidthType, ShadingType, AlignmentType, Footer, PageNumber, LevelFormat} = d;
const fs = require('fs'), path = require('path');
const WURZEL = path.resolve(__dirname, '..', '..');
const lies = n => JSON.parse(fs.readFileSync(path.join(WURZEL, 'daten', 'aggregate', n), 'utf8'));
const SD = lies('stand_d.json'), ZS = lies('zwei_schichten.json'), HP = lies('haushaltsplan_d.json'), LD = lies('stand_d_laender.json');

// ---- Zahlen (wie seite/werkzeuge/stand_d_bau.py)
const g = SD.grundsystem, a = SD.altlastendienst, p28 = g.paket['2028'], p60 = g.paket['2060'];
const q = a.anteilsrente_q, pol = SD.parameter.altlastendienst.politischer_anteil;
const BSP = {rente: 1500, beitrag: Math.round(1500 * (1 - pol) * q), div: p28.bar_erwachsen, r4: 55};   // R4: 55 € je Person (co2_boden_haushalte.toml)
BSP.summe = BSP.beitrag + BSP.div + BSP.r4;
const s1 = ZS.schicht1_grundsystem, ges = ZS.gesamt, vz = HP.vorzeichen, GL = SD.gesamtlast_pct_bip;
const de = (x, nk = 0) => Number(x).toLocaleString('de-DE', {minimumFractionDigits: nk, maximumFractionDigits: nk});
const eu = x => de(x) + ' €', pr = (x, nk = 1) => de(x, nk) + ' %';
const vzeu = x => (x >= 0 ? '+' : '−') + de(Math.abs(x)) + ' €';
const von100 = x => pr(x);   // Anteil mit einer Nachkommastelle (eindeutiger als „von 100“)

// ---- Bausteine
const W = 9026, grau = 'F2F2F2', akz = 'E8EEF7', F = 'Calibri';
const run = (t, o = {}) => new TextRun({text: t, bold: !!o.b, italics: !!o.i, size: o.sz || 21, font: F, color: o.color});
const P = (t, o = {}) => new Paragraph({alignment: o.al, spacing: {after: o.sp ?? 120}, children: (Array.isArray(t) ? t : [[t]]).map(x => run(x[0], {b: x[1], i: x[2], sz: o.sz}))});
const H1 = t => new Paragraph({heading: HeadingLevel.HEADING_1, children: [run(t, {b: true, sz: 28, color: '1F3864'})]});
const H2 = t => new Paragraph({heading: HeadingLevel.HEADING_2, children: [run(t, {b: true, sz: 23, color: '1F3864'})]});
const L = (t, lvl = 0) => new Paragraph({numbering: {reference: 'punkte', level: lvl}, spacing: {after: 60}, children: (Array.isArray(t) ? t : [[t]]).map(x => run(x[0], {b: x[1]}))});
const zelle = (t, {w, b, fill, al} = {}) => new TableCell({width: {size: w, type: WidthType.DXA}, shading: fill ? {type: ShadingType.CLEAR, fill, color: 'auto'} : undefined,
  margins: {top: 60, bottom: 60, left: 100, right: 100}, children: [new Paragraph({alignment: al, spacing: {after: 0}, children: [run(String(t), {b, sz: 19})]})]});
const tab = (cols, rows, {hl = {}} = {}) => {
  const ws = cols.map(x => x.w), s = ws.reduce((x, y) => x + y, 0);
  return new Table({columnWidths: ws, width: {size: s, type: WidthType.DXA}, rows: [
    new TableRow({tableHeader: true, children: cols.map(x => zelle(x.t, {w: x.w, b: true, fill: grau, al: x.al}))}),
    ...rows.map((r, i) => new TableRow({cantSplit: true, children: r.map((t, j) => zelle(t, {w: ws[j], b: !!hl[i], fill: hl[i] ? akz : undefined, al: cols[j].al}))}))]});
};
const Q = t => P([[t, false, true]], {sz: 18, sp: 200});
const RT = AlignmentType.RIGHT;

// ---- Kurzfassung
const kurz = [
  new Paragraph({spacing: {after: 80}, children: [run('Das Goldene Drittel', {b: true, sz: 40, color: '1F3864'})]}),
  P('Ein einfaches Steuer- und Sozialsystem für das digitale Zeitalter: Arbeit trägt höchstens ein Drittel, das große gemeinsame Erbe trägt mehr, und jeder erhält jeden Monat eine Dividende.', {sz: 23, sp: 80}),
  P(`Initiative 28:28 · Kurzfassung · Stand D · ${VERSION} · ${DATUM}`, {sz: 18, sp: 60}),
  Q(`Alle Zahlen stammen aus offenen Prüfrechnungen (Repository archicrowd/2828, Ordner modell/ und daten/aggregate/). Beträge je Monat, 2028 als Maßstab, Kaufkraft 2026, Deutschland, soweit nicht anders genannt. Stand D ist intern noch nicht geprüft; die Nachprüfung läuft.`),

  H2('Worum es geht'),
  P(`Im Zeitalter der Digitalisierung schaffen Maschinen, Software, Daten und Kapital einen wachsenden Teil des Wohlstands. Die persönliche Arbeit kann nicht länger die Hauptlast des Staates tragen. Heute kommen in Deutschland ${pr(vz.heute_anteil_pct.arbeit, 0)} aller Steuern und Abgaben aus Arbeit. Im Goldenen Drittel trägt Arbeit höchstens ein Drittel jedes verdienten Euros, insgesamt ${pr(vz.neu_anteil_pct.arbeit, 0)} des Aufkommens. Kapital, Unternehmen, Plattformen, Boden, großes Erbe und große Vermögen tragen ${pr(vz.neu_anteil_pct.kapital_boden_vermoegen, 0)} statt ${pr(vz.heute_anteil_pct.kapital_boden_vermoegen, 0)}.`),
  P('Was Generationen aufgebaut haben – Wissen, Technik, Infrastruktur, Boden, Natur –, ist ein gemeinsames großes Erbe. Seine Früchte gehen als Dividende an alle. Das kleine persönliche Erbe bleibt bis zum doppelten Grundbedarf steuerfrei.'),

  H2('Zeitplan'),
  tab([{t: 'bis 2032', w: 3008}, {t: '2032 bis 2035', w: 3009}, {t: 'ab 2035', w: 3009}],
      [['offene Diskussion des Konzepts', 'Vorbereitung: Register, Konten, Übergangsfonds, Gesetze', 'Start']]),
  Q('Die Rechnung nutzt noch 2028 als Maßstab; die Umstellung auf den Start 2035 ist offen (R39).'),

  H2('Zwei Ebenen'),
  P([['1. Das Grundsystem, gleich in jedem Teilnehmerstaat', true]], {sp: 60}),
  L([['Steuern: ', true], ['Arbeit höchstens ⅓; Einkünfte ohne Arbeit 40 %; Boden 2 % des Bodenwerts, nicht auf Mieten umlegbar, Stundung ab 65; Vermögen 1,5 % ab 1 Mio. € je Haushalt; Konsum nach Label 7 / 13 / 19 / 27 %, Schädliches ⅓; CO₂ 150 € je Tonne.']]),
  L([['Dividende: ', true], [`jeden Monat ohne Antrag, ${eu(p28.bar_erwachsen)} je Erwachsenem und ${eu(p28.bar_kind)} je Kind. Zusammen mit Gesundheit, Pflege und Absicherung ergibt das ein Paket von ${eu(p28.gesamt_erwachsen)} (Kind ${eu(p28.gesamt_kind)}). Sie ist ein fester Anteil des Grundbedarfs (${pr(g.anteil_fest_pct)}), sinkt nie und steigt mit dem Fortschritt: ein Drittel um ${g.drittel_erreicht}, dann ${eu(p60.bar_erwachsen)}. Das setzt einen Wachstumsschub durch Automatisierung voraus; ohne ihn wären nach der Rechnung nur ${pr(g.ohne_ki.anteil_tragbar_pct)} tragbar, und die Regel für diesen Fall ist offen.`]]),
  L([['Grundauskommen für alle mit denselben Regeln: ', true], ['Von jedem selbst verdienten Euro bleibt mindestens die Hälfte, in jedem Alter. Der Grundbedarf schließt die Mehrkosten durch den CO₂-Preis ein. Hohe Wohnkosten tragen die Kommunen.']]),
  L([['Keine Sonderregeln nach Alter oder Status: ', true], ['keine Sozialabgaben auf den Lohn, keine Minijob-Grenzen, Einzelbesteuerung.']]),
  P([['2. Die Altlast, in jedem Land eigens und begrenzt', true]], {sp: 60}),
  L(`Alte Staatsschulden, Rentenansprüche aus eingezahlten Beiträgen und die Kosten des Übergangs kosten höchstens ein Zehntel der Steuern (Deutschland ${pr(a.deckel_pct_bip, 2)} BIP). Bis ${a.unter_60} ist die alte Schuld auf ein gewöhnliches Maß gesunken (60 % BIP).`),
  L('Eingezahltes kommt zurück, so weit das Zehntel reicht. Was ohne Beitrag versprochen wurde, ersetzt die Dividende.'),
  L(`Beispiel: Aus ${eu(BSP.rente)} gesetzlicher Rente werden ${eu(BSP.beitrag)} Rente aus Beiträgen, dazu ${eu(BSP.div)} Dividende und ${eu(BSP.r4)} Altersausgleich, zusammen ${eu(BSP.summe)} vor Steuern.`),
  L('Kleine Renten schützt ein Besitzstand, bezahlt vorrangig aus nicht mehr benötigtem Staatsvermögen (Zielbudget 150 Mrd. € für eine sanfte Landung). Jedes Land wählt aus einem gemeinsamen Baukasten mit wenigen Stellschrauben und berichtet öffentlich, was die Wahl kostet.'),

  H2('Wer gewinnt'),
  tab([{t: '', w: 3200}, {t: 'Grundsystem allein', w: 2913}, {t: 'mit der deutschen Altlast', w: 2913}],
      [['Anteil der Haushalte mit mehr als heute', von100(s1.gesamt.mit_mehr_pct), von100(ges.gesamt.mit_mehr_pct)],
       ['davon Haushalte im Erwerbsalter', `${von100(s1.erwerbsalter.mit_mehr_pct)}, im Mittel ${vzeu(s1.erwerbsalter.mittel_eur)}`, `${von100(ges.erwerbsalter.mit_mehr_pct)}, im Mittel ${vzeu(ges.erwerbsalter.mittel_eur)}`],
       ['davon Rentnerhaushalte', `${von100(s1.rentner.mit_mehr_pct)}, im Mittel ${vzeu(s1.rentner.mittel_eur)}`, `${von100(ges.rentner.mit_mehr_pct)}, im Mittel ${vzeu(ges.rentner.mittel_eur)}`]], {hl: {0: 1}}),
  new Paragraph({spacing: {before: 120, after: 60}, children: [run('In allen unteren neun Einkommenszehnteln haben die Haushalte im Mittel mehr als heute; das reichste Zehntel trägt mehr. Die Verluste der Rentner stammen aus der Altlast, nicht aus dem Grundsystem, und treffen vor allem die höheren alten Renten.')]}),
  Q('Unsicherheiten: Satz auf Kapitaleinkommen und Vermögensteuer sind je Haushalt noch nicht eingerechnet; die Altersrenten sind in der Mikrosimulation vereinfacht zusammengesetzt (R38); Mikrosimulation synthetisch, nur Deutschland.'),

  H2('Andere Länder'),
  tab([{t: '2028, Kaufkraft 2026', w: 2626}, {t: 'Anteil am Grundbedarf', w: 1600, al: RT}, {t: 'Dividende bar', w: 1600, al: RT}, {t: 'Paket', w: 1600, al: RT}, {t: 'Rente aus Beiträgen (q)', w: 1600, al: RT}],
      ['FR', 'IT', 'ES', 'PL', 'EU30'].map(c => {
        const x = LD.staaten[c], al = x.altlastendienst;
        return [x.name, pr(x.anteil_pct['2028']), eu(x.dividende_bar_erwachsen_eur['2028']), eu(x.paket_erwachsen_eur['2028']),
                pr((al.anteilsrente_q ?? al.anteilsrente_q_bip_gewichtet) * 100, 0)];
      })),
  Q('Prüfrechnung (stand_d_laender.json): Die Tragfähigkeit je Land ist aus dem Modell des Möglichkeitsraums übertragen (Annahme); Polen in Euro umgerechnet; Mittel der 30 Staaten nach BIP gewichtet. Eine eigene Deckungsrechnung je Land fehlt (R46).'),

  H2('Gesamtlast'),
  P(`Steuern des Grundsystems ${pr(GL.steuern_grundsystem, 2)}, Altlastendienst ${pr(GL.altlastendienst, 2)}, eigene Vorsorge ${pr(GL.vorsorge)}: zusammen ${pr(GL.zusammen)} des BIP.`),

  H2('Was das Konzept für die 17 Ziele der Vereinten Nationen leisten soll'),
  P('Kein Mensch unter dem Grundbedarf (Ziel 1); weniger Ungleichheit (Ziel 10); Klimaschutz mit Rückgabe an alle (Ziel 13); gute Arbeit in jedem Alter, mit einer Tätigkeitsbörse vor Ort und digital (Ziel 8); eine offene Gemeinschaft der Staaten (Ziel 17). Gerechnet sind bisher die Wirkungen auf Armut und Ungleichheit.'),

  H2('Mitdenken'),
  P('Das Konzept wird offen entwickelt. Jede Rechnung ist nachprüfbar (Skripte MIT, Texte und Ergebnisse CC BY 4.0), jeder Fehler wird im Logbuch geführt. Eingeladen sind alle, nicht nur Fachleute.'),
];

const inhalt = KURZ ? kurz : require('./konzept_d_text.js')({SD, ZS, HP, LD, lies, de, eu, pr, vzeu, BSP, P, H1, H2, L, tab, Q, RT, run, W, Paragraph, Table, TableRow, TableCell, WidthType, ShadingType, VERSION, DATUM});
const doc = new Document({
  creator: 'Initiative 28:28', title: `Das Goldene Drittel – ${KURZ ? 'Kurzfassung' : 'Konzept'} (Stand D, ${VERSION})`,
  styles: {default: {document: {run: {font: F, size: 21}}},
    paragraphStyles: [
      {id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: {size: 28, bold: true, font: F, color: '1F3864'}, paragraph: {spacing: {before: 340, after: 140}, keepNext: true, outlineLevel: 0}},
      {id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: {size: 23, bold: true, font: F, color: '1F3864'}, paragraph: {spacing: {before: 220, after: 100}, keepNext: true, outlineLevel: 1}}]},
  numbering: {config: [{reference: 'punkte', levels: [
    {level: 0, format: LevelFormat.BULLET, text: '–', alignment: AlignmentType.LEFT, style: {paragraph: {indent: {left: 440, hanging: 260}}}},
    {level: 1, format: LevelFormat.BULLET, text: '·', alignment: AlignmentType.LEFT, style: {paragraph: {indent: {left: 880, hanging: 260}}}}]}]},
  sections: [{properties: {page: {size: {width: 11906, height: 16838}, margin: {top: 1200, bottom: 1200, left: 1440, right: 1440}}},
    footers: {default: new Footer({children: [new Paragraph({alignment: AlignmentType.CENTER, children: [
      run(`Das Goldene Drittel · ${KURZ ? 'Kurzfassung' : 'Konzept'} · Stand D · ${VERSION} · Seite `, {sz: 16, color: '808080'}),
      new TextRun({children: [PageNumber.CURRENT], size: 16, font: F, color: '808080'})]})]})},
    children: inhalt}]});
const ziel = path.join(WURZEL, 'dokumente', 'stand-d', KURZ ? 'Goldenes-Drittel-Kurzfassung-Stand-D.docx' : 'Goldenes-Drittel-Konzept-Stand-D.docx');
fs.mkdirSync(path.dirname(ziel), {recursive: true});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(ziel, b); console.log('geschrieben:', path.relative(WURZEL, ziel), b.length, 'Bytes'); });
