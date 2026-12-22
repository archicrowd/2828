// Text des Konzepts Stand D (v5.11.0), aufgerufen von konzept_d_bau.js. Jede Zahl aus daten/aggregate/*.json.
// Philosophische Beiträge: je Abschnitt ein kurzer Kasten „Gedanke“; Gedanken sind sinngemäß wiedergegeben, mit Werk und Jahr
// (keine wörtlichen Zitate, soweit nicht ausdrücklich so gekennzeichnet); sie begründen nichts, sie ordnen ein.
module.exports = function (X) {
  const {SD, ZS, HP, LD, lies, de, eu, pr, vzeu, BSP, P, H1, H2, L, tab, Q, RT, run, W, Paragraph, Table, TableRow, TableCell, WidthType, ShadingType, VERSION, DATUM} = X;
  const g = SD.grundsystem, a = SD.altlastendienst, GP = SD.parameter.grundsystem, AP = SD.parameter.altlastendienst;
  const p28 = g.paket['2028'], p60 = g.paket['2060'], GL = SD.gesamtlast_pct_bip;
  const vz = HP.vorzeichen, E = HP.einnahmen, A = HP.ausgaben, FO = HP.fonds;
  const s1 = ZS.schicht1_grundsystem, s2 = ZS.schicht2_altlast_deutschland, ges = ZS.gesamt;
  const AV = lies('altvermoegen.json'), AA = lies('arbeit_im_alter.json'), GR = lies('grundsystem_regeln.json'), TG = lies('treffgenauigkeit.json');
  const ST = LD.staaten;
  const pr2 = x => pr(x, 2);

  const gedanke = (titel, text, quelle) => new Table({columnWidths: [W], width: {size: W, type: WidthType.DXA}, rows: [new TableRow({cantSplit: true, children: [new TableCell({
    width: {size: W, type: WidthType.DXA}, shading: {type: ShadingType.CLEAR, fill: 'FFF4D6', color: 'auto'}, margins: {top: 120, bottom: 120, left: 160, right: 160},
    children: [new Paragraph({spacing: {after: 60}, children: [run('Gedanke: ' + titel, {b: true, sz: 20, color: '7F6000'})]}),
               new Paragraph({spacing: {after: 60}, children: [run(text, {sz: 20})]}),
               new Paragraph({spacing: {after: 0}, children: [run(quelle, {i: true, sz: 17, color: '595959'})]})]})]})]});
  const luft = () => new Paragraph({spacing: {after: 80}, children: []});

  return [
    new Paragraph({spacing: {after: 80}, children: [run('Das Goldene Drittel', {b: true, sz: 44, color: '1F3864'})]}),
    P('Konzept für ein einfaches Steuer- und Sozialsystem im digitalen Zeitalter: ein gemeinsames Grundsystem für alle Teilnehmerstaaten und eine begrenzte, befristete Verwaltung der Altlasten in jedem Land.', {sz: 23, sp: 80}),
    P(`Initiative 28:28 · Konzept · Stand D · ${VERSION} · ${DATUM} · von der Initiative freigegeben am 22.12.2026, Korrektur 103 danach eingearbeitet`, {sz: 18, sp: 60}),
    Q('Alle Zahlen stammen aus offenen Prüfrechnungen (Repository archicrowd/2828: modell/stand_d.py und weitere Skripte, Ergebnisse in daten/aggregate/). Beträge je Monat, 2028 als Maßstab, Kaufkraft 2026, Deutschland, soweit nicht anders genannt. Anteile in Prozent des Bruttoinlandsprodukts (BIP) des jeweiligen Jahres. Stand D ist intern noch nicht geprüft; die Nachprüfung läuft. Die Kästen „Gedanke“ geben philosophische Positionen sinngemäß wieder; sie ordnen ein und sind keine Belege für Zahlen. Die Rechnung ist statisch (ohne Verhaltenswirkungen).'),

    // 1
    H1('1 Warum ein neues System'),
    H2('1.1 Der Vorzeichenwechsel'),
    P(`Heute tragen in Deutschland Arbeitseinkommen ${pr(vz.heute_anteil_pct.arbeit)} aller Steuern und Sozialabgaben (${pr(vz.heute_pct_bip.arbeit, 2)} BIP), Kapital, Boden, Erbe und Vermögen nur ${pr(vz.heute_anteil_pct.kapital_boden_vermoegen)} (${pr(vz.heute_pct_bip.kapital_boden_vermoegen, 2)} BIP). Je mehr Wertschöpfung von Maschinen, Software, Daten und Kapital kommt, desto weniger trägt diese Aufteilung. Im Goldenen Drittel kehrt sich das Verhältnis um: Arbeit trägt ${pr(vz.neu_anteil_pct.arbeit)} (${pr(vz.neu_pct_bip.arbeit, 2)} BIP), Kapital, Unternehmen, Plattformen, Boden, großes Erbe und große Vermögen ${pr(vz.neu_anteil_pct.kapital_boden_vermoegen)} (${pr(vz.neu_pct_bip.kapital_boden_vermoegen, 2)} BIP), Konsum ${pr(vz.neu_anteil_pct.konsum)}, Klima ${pr(vz.neu_anteil_pct.klima)}.`),
    Q('Quelle: haushaltsplan_d.json; heute nach Eurostat (Staatsfinanzen 2025, vorläufig). Als Last auf Arbeit zählen Lohn- und Einkommensteuer und alle Sozialbeiträge (Annahme; die Einkommensteuer enthält auch Renten und Kapitalerträge, soweit nicht getrennt erfasst).'),
    H2('1.2 Das große Erbe'),
    P('Was Generationen aufgebaut haben – Wissen, Technik, Straßen und Netze, Boden, Natur und die Ordnung, in der wir wirtschaften –, ist ein gemeinsames großes Erbe. Seine Früchte aus Kapital, Boden, Plattformen, Automatisierung und dem Preis schädlichen Verbrauchs gehen jeden Monat zu gleichen Teilen an alle. Das kleine persönliche Erbe bleibt bis zum doppelten Grundbedarf steuerfrei; das große trägt bei.'),
    H2('1.3 Grundlagen in den Verträgen der Vereinten Nationen'),
    P('Die Regeln leiten sich aus Verträgen ab, die die Teilnehmerstaaten bereits gezeichnet haben: dem Pakt über wirtschaftliche, soziale und kulturelle Rechte (Recht auf soziale Sicherheit, Art. 9; auf gerechte Arbeitsbedingungen, Art. 7), dem Pakt über bürgerliche und politische Rechte, der Klimarahmenkonvention (Schutz für heutige und künftige Generationen, Art. 3 Abs. 1) mit dem Übereinkommen von Paris und der Agenda 2030 mit ihren 17 Zielen (Besteuerung nach Leistungsfähigkeit, Unterziel 17.1; tragfähige Schulden, Unterziel 17.4). Die Herleitung je Regel steht auf der Webseite im Abschnitt „Grundlagen“.'),
    gedanke('Eine Arbeitsgesellschaft, der die Arbeit ausgeht',
      'Hannah Arendt beschrieb schon 1958 die Aussicht einer Gesellschaft, die ganz um die Erwerbsarbeit gebaut ist und der diese Arbeit ausgeht – und die kaum noch andere Tätigkeiten kennt, um derentwillen es sich lohnte, befreit zu werden. Der Ökonom Herbert Simon schätzte, dass in reichen Gesellschaften wie den USA oder Nordwesteuropa mindestens etwa 90 Prozent des Einkommens auf das gesellschaftliche Kapital zurückgehen, auf Wissen und Einrichtungen früherer Generationen, und nur der kleinere Teil auf eigene Leistung; die Schätzung ist eine grobe Überschlagsrechnung. Beide Beobachtungen zusammen begründen das Anliegen dieses Konzepts: Wenn Wert zunehmend ohne Arbeit entsteht, sollte die gemeinsame Last nicht vor allem auf Arbeit liegen.',
      'Hannah Arendt: The Human Condition (1958; dt. Vita activa, 1960), Prolog. Herbert A. Simon: UBI and the Flat Tax, Boston Review 2000 (auch in Van Parijs, Hg., What’s Wrong with a Free Lunch?, 2001). Sinngemäß wiedergegeben.'),

    // 2
    H1('2 Zeitplan und zwei Ebenen'),
    H2('2.1 Zeitplan (Entscheidung E36)'),
    tab([{t: `bis ${GR.zeitplan.diskussion_bis}`, w: 3008}, {t: `${GR.zeitplan.diskussion_bis} bis ${GR.zeitplan.vorbereitung_bis}`, w: 3009}, {t: `ab ${GR.zeitplan.start}`, w: 3009}],
        [['offene Diskussion des Konzepts in allen Teilnehmerstaaten', 'Vorbereitung: Register, Konten, Übergangsfonds, Gesetze, Anpassung der Arbeitsverträge', 'Start des Grundsystems; die Altlastenverwaltung beginnt']]),
    Q('Die Rechnung nutzt noch 2028 als Maßstab; die Umstellung auf den Start 2035 ist offen (R39). Die Lesart „Start 2035“ ist von der Initiative zu bestätigen.'),
    H2('2.2 Zwei Ebenen (Entscheidung E37)'),
    tab([{t: '', w: 1900}, {t: 'Grundsystem', w: 3563}, {t: 'nationale Altlastenverwaltung', w: 3563}],
        [['Zweck', 'Gemeinwesen, starkes Netz, Dividende', 'alles, was nur wegen der Vergangenheit anfällt: Staatsschuld, Renten aus Beiträgen, Übergang, Besitzstände'],
         ['Regeln', 'in jedem Teilnehmerstaat gleich, gemessen am eigenen Grundbedarf', 'je Land eigens, aus einem gemeinsamen Baukasten'],
         ['Grenze', 'Arbeit höchstens ein Drittel jedes Euros', `höchstens ein Zehntel der Steuern (Deutschland ${pr2(a.deckel_pct_bip)} BIP)`],
         ['Dauer', 'auf Dauer', `befristet, bis die alte Schuld unter ${de(AP.ziel_quote)} % BIP liegt (Deutschland ${a.unter_60})`],
         ['Ausweis', 'auf Bescheid und Kassenbon „Grundsystem“', 'eigene Zeile „für das Alte“, mit Enddatum']]),
    P('Die Trennung macht sichtbar, was die Gegenwart kostet und was die Vergangenheit. Das Grundsystem ist für jeden neuen Teilnehmer gleich; die Altlast bleibt bei dem Land, das sie eingegangen ist.', {sp: 120}),
    gedanke('Was die kleinere Einheit kann, soll sie tun',
      'Das Prinzip der Subsidiarität sagt: Was eine kleinere Gemeinschaft aus eigener Kraft leisten kann, soll ihr die größere nicht abnehmen; die größere hilft, wo die kleinere nicht genügt. Karl Popper riet, die Gesellschaft nicht nach einem fertigen Gesamtplan umzubauen, sondern in überschaubaren Schritten, deren Fehler man erkennen und beheben kann. Das Konzept folgt beidem: gemeinsame Regeln nur, wo sie gleich sein müssen, und eigene Verantwortung jedes Landes für seine Vergangenheit; dazu ein Zeitplan, der Diskussion und Vorbereitung vor den Start stellt.',
      'Pius XI.: Quadragesimo anno (1931), Nr. 79 (Subsidiarität). Karl R. Popper: The Poverty of Historicism (1957; dt. Das Elend des Historizismus, 1965), Abschnitt 21 (Stückwerk-Technik). Sinngemäß wiedergegeben.'),

    // 3
    H1('3 Das Grundsystem'),
    H2('3.1 Die Regeln'),
    tab([{t: 'Bereich', w: 2300}, {t: 'Regel', w: 4026}, {t: 'Begründung', w: 2700}],
        [['Arbeit', `Tarif 0 / 11 / 19 / 25 / 33⅓ % in Stufen des Grundbedarfs; höchstens ⅓ jedes Euros; keine Sozialbeiträge auf den Lohn; ${de(80)} % der gesparten Arbeitgeberbeiträge gehen per Gesetz in den Lohn (bis zum Sechsfachen des Grundbedarfs)`, 'Arbeit entlasten; Grundbedarf steuerfrei'],
         ['Einkünfte ohne Arbeit', `${de(GP.nicht_arbeit_satz)} % auf Zinsen, Dividenden, Veräußerungsgewinne und Gewinne`, 'ein Satz, keine Umgehung über Kapitalerträge'],
         ['Erbe', `steuerfrei bis zum doppelten Grundbedarf, darüber ${de(GP.nicht_arbeit_satz)} %; Stundung für Betriebe und Häuser, Kredit für das bewohnte Elternhaus`, 'großes Erbe als Frucht des Gemeinsamen'],
         ['Boden', `${de(GP.boden_satz)} % des Bodenwerts, nicht auf Mieten umlegbar; Stundung ab 65; Einführung in drei Schritten`, 'Bodenwert entsteht durch die Gemeinschaft'],
         ['Vermögen', `${de(GP.vermoegen.satz, 1)} % ab ${de(GP.vermoegen.schwelle_eur / 1e6)} Mio. € je Haushalt; Bodenabgabe angerechnet`, 'große Vermögen tragen bei'],
         ['Konsum', `Mehrwertsteuer nach Label ${GP.label.join(' / ')} %, Schädliches ⅓, Lebensmittel im günstigsten Label`, 'Preis zeigt den Fußabdruck'],
         ['Klima', `CO₂-Preis ${de(GP.co2_preis)} € je Tonne; Abbau klimaschädlicher Subventionen; Rückgabe über die Dividende`, 'Verursacher zahlen, alle erhalten zurück'],
         ['Unternehmen, Plattformen', 'Besteuerung am Ort der Nutzung, ausdrücklich auch für digitale Plattformen und automatisierte Dienste', 'Gewinne lassen sich verschieben, Kunden nicht']]),
    Q('Quelle: stand_d.json (parameter.grundsystem). Die Einnahmen je Position stehen in Abschnitt 6.'),
    H2('3.2 Grundauskommen mit denselben Regeln für alle (E31, E32a)'),
    P(`Niemand fällt unter den Grundbedarf (Deutschland ${eu(GP.regeln.boden_einheitlich_monat[0])} allein, ${eu(GP.regeln.boden_einheitlich_monat[1])} zu zweit). Wer weniger hat, wird ohne Prüfung des Alters oder Status aufgestockt. Von jedem selbst verdienten Euro bleibt mindestens die Hälfte (Halbanrechnung), in jedem Alter, auch für Rentnerinnen und Rentner; das kostet in Deutschland ${de(GR.e32.a_halbanrechnung_alle.kosten_mrd_jahr, 2)} Mrd. € im Jahr. Der Grundbedarf schließt die Mehrkosten durch den CO₂-Preis ein (${de(GP.regeln.kosten_mrd.co2_grundbedarf, 1)} Mrd. €). Hohe Wohnkosten tragen die Kommunen. Die Aufstockung kommt auf vorausgefüllten Antrag mit Hinweis von Amts wegen.`),
    H2('3.3 Keine Sonderregeln nach Alter oder Status'),
    L('keine Sozialabgaben auf den Lohn, keine Minijob- und Midijob-Grenzen, keine Hinzuverdienstgrenzen;'),
    L('Einzelbesteuerung ohne Splitting, jede erwachsene Person erhält ihre eigene Dividende;'),
    L('eigene Vorsorge: 10 % des Lohns auf ein eigenes, vererbbares Konto (Pflichtvorsorge mit Standardfonds); Pausen sind erlaubt und können nachgeholt werden; kein staatliches Zeitkonto (E35).'),
    H2('3.4 Arbeit in jedem Alter und die Tätigkeitsbörse (E34)'),
    P(`Heute arbeiten in Deutschland ${pr(AA.quote_70_74_heute_pct)} der 70- bis 74-Jährigen. Im Grundsystem lohnt jeder zusätzlich verdiente Euro, weil höchstens die Hälfte angerechnet wird. Szenarien (keine Prognose): Erleichtert man das Arbeiten im Alter um wenige Prozentpunkte, kommen ${de(AA.szenarien.S1_erleichtert.arbeitseinkommen_mrd, 1)} Mrd. € Arbeitseinkommen im Jahr hinzu; auf dem Niveau Estlands und der nordischen Länder ${de(AA.szenarien.S2_estland.arbeitseinkommen_mrd, 1)} Mrd. € (${pr(AA.szenarien.S2_estland.pct_bip, 2)} BIP). Eine Tätigkeitsbörse vor Ort, verbunden über eine gemeinsame digitale Plattform, vermittelt auch kleine Tätigkeiten von wenigen Stunden.`),
    Q('Quelle: arbeit_im_alter.json (Szenarien mit Annahmen).'),
    gedanke('Vier Grundsätze guter Steuern',
      'Adam Smith nannte vier Grundsätze: Jeder soll nach seinem Vermögen beitragen; die Steuer soll bestimmt sein und nicht willkürlich; sie soll zu einer Zeit und in einer Weise erhoben werden, die dem Zahlenden gelegen ist; und sie soll den Menschen so wenig wie möglich über das hinaus abnehmen, was sie dem Staat einbringt. Henry George fügte hinzu, dass der Wert des Bodens durch die Gemeinschaft entsteht und deshalb der beste Gegenstand einer Steuer ist, weil sie weder Arbeit noch Bauen bestraft. Das Grundsystem versucht, diesen Grundsätzen mit wenigen, gleichen Regeln zu folgen.',
      'Adam Smith: An Inquiry into the Nature and Causes of the Wealth of Nations (1776), Buch V, Kap. 2, Teil 2 (vier Grundsätze). Henry George: Progress and Poverty (1879). Sinngemäß wiedergegeben.'),

    // 4
    H1('4 Das Dividendenpaket'),
    H2('4.1 Was jeder erhält'),
    tab([{t: '2028, je Monat', w: 3526}, {t: 'Erwachsene', w: 2750, al: RT}, {t: 'Kinder', w: 2750, al: RT}],
        [['Dividende bar, auf das eigene Konto, ohne Antrag', eu(p28.bar_erwachsen), eu(p28.bar_kind)],
         ['Gesundheit, Pflege, Absicherung (Wert je Einwohner)', eu(p28.netz_x_je_einwohner), eu(p28.netz_x_je_einwohner)],
         ['Paket zusammen', eu(p28.gesamt_erwachsen), eu(p28.gesamt_kind)]], {hl: {2: 1}}),
    H2('4.2 Die Regel: ein fester Anteil, der nie sinkt'),
    P(`Die Dividende ist ein fester Anteil des Grundbedarfs: zum Start ${pr(g.anteil_fest_pct)}. Eine Rücklage gleicht schwache Jahre aus (Rücklage zwischen ${pr2(g.ruecklage_min_pct_bip)} und ${pr2(g.ruecklage_max_pct_bip)} BIP im Pfad). Liegt die Rücklage drei Jahre über ihrem Ziel, steigt der Anteil in Schritten von ${de(GP.schritt_anteil, 1)} Punkten (Fortschrittsregel). Kinder erhalten ${de(80)} % des Betrags der Erwachsenen.`),
    tab([{t: 'Jahr', w: 1786}, ...g.fortschritt.map(([j]) => ({t: String(j), w: 905, al: RT}))],
        [['Anteil am Grundbedarf', ...g.fortschritt.map(([, v]) => pr(v))]]),
    P(`Ein Drittel des Grundbedarfs wird um ${g.drittel_erreicht} erreicht; 2060 beträgt der Baranteil ${eu(p60.bar_erwachsen)} je Erwachsenem (Kaufkraft 2026). Der Anstieg setzt einen Wachstumsschub durch Automatisierung voraus (BIP-Mehr gegenüber dem Grundpfad 2045: ${pr2(g.dynamik['2045'])}; Spanne der Literatur von Acemoglu bis OECD). Bleibt er aus, reicht die Rücklage für den festen Anteil nicht: Sie fiele im Pfad auf ${pr2(g.ohne_ki.ruecklage_min_pct_bip)} BIP, tragbar wären ${pr(g.ohne_ki.anteil_tragbar_pct)} statt ${pr(g.anteil_fest_pct)} des Grundbedarfs. Welche Regel dann gilt – niedrigerer Startanteil, Ausgleich aus anderen Einnahmen oder ein Anteil, der in diesem Fall doch sinken darf –, ist von der Initiative zu entscheiden (E38).`, {sp: 120}),
    Q('Quelle: stand_d.json (grundsystem.paket, fortschritt, dynamik).'),
    gedanke('Ein Anspruch, kein Almosen',
      'Thomas Paine schlug 1797 vor, aus einer Abgabe auf den Grundbesitz einen Fonds zu bilden, aus dem jede Person beim Erwachsenwerden einen Betrag und im Alter eine jährliche Zahlung erhält. Er begründete das nicht mit Mildtätigkeit, sondern mit einem Recht: Die Erde sei ursprünglich gemeinsames Eigentum gewesen, und wer sie nutze, schulde der Gemeinschaft eine Rente dafür. Die Dividende des Goldenen Drittels folgt diesem Gedanken: Sie ist ein Anteil am gemeinsamen Erbe, für alle gleich und ohne Antrag.',
      'Thomas Paine: Agrarian Justice (1797). Sinngemäß wiedergegeben.'),

    // 5
    H1('5 Die nationale Altlastenverwaltung'),
    H2('5.1 Was zur Altlast gehört'),
    P(AP.begriff),
    P(`Deutschland 2028: Staatsschuld ${pr(a.staatsschuld_2028_pct_bip)} BIP; Rentenansprüche aus Beiträgen nach Regel B2 ${pr2(a.altrenten_b2_2028_pct_bip)} BIP im Jahr 2028, ${pr2(a.altrenten_b2_2045_pct_bip)} im Jahr 2045 und ${pr2(a.altrenten_b2_2060_pct_bip)} im Jahr 2060. Den Übergang überbrückt ein Kredit von ${pr2(a.uebergangskredit.kredit_pct_bip)} BIP (Rückzahlung ${a.uebergangskredit.rueckzahlung}).`),
    H2('5.2 Ein Zehntel der Steuern'),
    P(`Für die Altlast zahlt jede Generation höchstens ein Zehntel ihrer Steuern: in Deutschland ${pr2(a.deckel_pct_bip)} von ${pr2(a.steuern_pct_bip)} BIP. Die Schuld des Altlastendienstes steigt zunächst (Spitze ${de(a.spitze)} % BIP um ${a.spitze_jahr}), weil die Renten der ersten Jahre hoch sind, und sinkt dann; ${a.unter_60} liegt sie unter ${de(AP.ziel_quote)} % BIP, ${a.getilgt} ist sie getilgt. Fondszins ${pr2(AP.fondszins)} (Mittel 2006–2025).`),
    tab([{t: 'Jahr', w: 1426}, ...Object.keys(a.fondsschuld).map(j => ({t: j, w: 950, al: RT}))], [['Schuld, % BIP', ...Object.values(a.fondsschuld).map(v => de(v))]]),
    H2('5.3 Eingezahltes kommt zurück: die Anteilsrente'),
    P(`Wer Beiträge gezahlt hat, erhält diesen Anspruch aus dem Zehntel zurück, so weit es reicht. Der Teil, der ohne Beitrag versprochen war, pauschal ${pr(AP.politischer_anteil * 100, 0)}, entfällt; ihn ersetzt die Dividende für alle. Der Anteil q ist der größte, mit dem die alte Schuld bis ${AP.ziel_jahr} unter ${de(AP.ziel_quote)} % BIP sinkt: Deutschland q = ${pr(a.anteilsrente_q * 100, 0)}. Bei einem Fondszins von 3 % wären es ${pr(a.anteilsrente_q_zins_3 * 100, 1)}; bei einer um 5 bzw. 10 Punkte höheren Altschuld ${pr(a.anteilsrente_q_bei_hoeherer_altschuld.plus_5_punkte * 100, 1)} bzw. ${pr(a.anteilsrente_q_bei_hoeherer_altschuld.plus_10_punkte * 100, 1)}.`),
    P(`Beispiel: Aus ${eu(BSP.rente)} gesetzlicher Rente werden ${eu(BSP.beitrag)} Rente aus Beiträgen (${eu(BSP.rente)} × ${pr((1 - AP.politischer_anteil) * 100, 0)} × ${pr(a.anteilsrente_q * 100, 0)}), dazu ${eu(BSP.div)} Dividende und ${eu(BSP.r4)} Altersausgleich – zusammen ${eu(BSP.summe)} vor Steuern.`),
    Q('Mit den deutschen Rentenansprüchen statt dem Mittel der zehn Staaten, das stand_d.py verwendet, ergäbe sich q = 99,8 % (Länderrechnung v5.8.0, R46). Welche Rechnung gilt, ist zu entscheiden.'),
    H2('5.4 Besitzstand, Altvermögen und Baukasten'),
    P(`Kleine Renten schützt ein Besitzstand (am Boden: Abstand zur heutigen Grundsicherung, im Mittel ${eu(GR.e32.b_boden_besitzstand.mittel_eur_monat)} je Monat, ${de(GR.e32.b_boden_besitzstand.kosten_mrd_jahr, 2)} Mrd. € im Jahr, ${de(GR.e32.b_boden_besitzstand.q_punkte, 2)} Punkte von q). Bezahlt werden befristete Aufgaben vorrangig aus nicht mehr benötigtem Staatsvermögen: Das verwertbare Altvermögen liegt bei ${de(AV.potenzial.summe_mrd)} Mrd. € (Spanne ${de(AV.potenzial.spanne_mrd.niedrig)} bis ${de(AV.potenzial.spanne_mrd.hoch)} Mrd. €); vorgeschlagen ist ein Zielbudget von 150 Mrd. € für eine sanfte Landung. Eine volle Rückgabe (q = 100 %) bräuchte einmalig ${de(AV.altlastendienst.einmalbetrag_fuer_q100_mrd)} Mrd. € (${pr(AV.altlastendienst.einmalbetrag_fuer_q100_pct_bip)} BIP) und ist daraus nicht zu bezahlen.`),
    P('Jedes Land wählt aus einem gemeinsamen Baukasten mit wenigen Stellschrauben und berichtet öffentlich, was die Wahl kostet:'),
    ...Object.values(ZS.baukasten).map(b => L([[b.name + ': ', true], [(b.regel || b.spanne || '') + (b.finanzierung ? ` (Finanzierung: ${b.finanzierung})` : '')]])),
    H2('5.5 Neustartverfahren und Rangfolge bei Knappheit'),
    P('Reicht das Zehntel nicht, verzichten zuerst die Geldgeber auf Gewinne, danach tragen Rentnerinnen, Rentner und Gläubiger gemeinsam. Grundbedarf, Netz und eigene Vorsorge bleiben immer geschützt. Für überschuldete Staaten gibt es ein geordnetes Neustartverfahren mit fester Reihenfolge.'),
    gedanke('Verantwortung für die, die noch nicht da sind',
      'Hans Jonas forderte, so zu handeln, dass die Wirkungen des eigenen Handelns mit dem dauerhaften Fortbestehen menschlichen Lebens verträglich sind. Daraus folgt eine Pflicht gegenüber künftigen Generationen, die selbst nicht mitreden können. Die Begrenzung auf ein Zehntel ist ein Versuch, diese Pflicht in eine Zahl zu fassen: Die Vergangenheit wird geachtet, aber sie darf die Zukunft nicht unbegrenzt binden.',
      'Hans Jonas: Das Prinzip Verantwortung (1979), Kap. 1; Imperativ in der Ausgabe Frankfurt am Main 1984, S. 36. Sinngemäß wiedergegeben.'),

    // 6
    H1('6 Finanzierung'),
    H2('6.1 Einnahmen und Ausgaben des Staates in Deutschland'),
    tab([{t: 'Einnahmen des Grundsystems', w: 3013}, {t: '% BIP', w: 1500, al: RT}, {t: 'Ausgaben', w: 3013}, {t: '% BIP', w: 1500, al: RT}],
        (() => {
          const ne = {einkommen: 'Arbeit (Lohn- und Einkommensteuer)', kapital: 'Kapitalerträge', unternehmen: 'Unternehmen und Plattformen', erbschaft: 'Erbschaften', konsum: 'Konsum (Label)', uebrige: 'Übrige Steuern', co2: 'CO₂-Preis', boden: 'Boden', vermoegen: 'Vermögen', subventionen: 'Abbau von Subventionen'};
          const na = {dividende: 'Dividende', gesundheit: 'Gesundheit und Pflege', netz: 'Netz (Grundauskommen, Arbeitslosigkeit, Invalidität)', bildung: 'Bildung', wirtschaft: 'Wirtschaft, Verkehr, Umwelt', verwaltung: 'Verwaltung', sicherheit: 'Sicherheit und Verteidigung', kommunal: 'Kommunale Aufgaben'};
          const le = Object.keys(ne), la = Object.keys(na), n = Math.max(le.length, la.length), r = [];
          for (let i = 0; i < n; i++) r.push([le[i] ? ne[le[i]] : '', le[i] ? pr2(E[le[i]]) : '', la[i] ? na[la[i]] : (i === la.length ? 'Rücklage und Ausgleich' : ''), la[i] ? pr2(A[la[i]]) : (i === la.length ? pr2(HP.rest_ruecklage_ausgleich) : '')]);
          r.push(['Steuern zusammen', pr2(HP.steuern), 'Altlastendienst (eigene Zeile)', pr2(HP.altlastendienst)]);
          return r;
        })(), {hl: {10: 1}}),
    Q('Quelle: haushaltsplan_d.json (Deutschland, 2028, Bodenabgabe voll eingeführt). Gemeinden und Staat netto; die eigene Vorsorge ist nicht enthalten. Die Dividende ist als Mittel aller Teilnehmerstaaten gerechnet und deshalb vorsichtig; der Rest der deutschen Rechnung erscheint als Rücklage und Ausgleich (R36).'),
    H2('6.2 Gesamtlast'),
    P(`Steuern des Grundsystems ${pr2(GL.steuern_grundsystem)}, Altlastendienst ${pr2(GL.altlastendienst)}, eigene Vorsorge ${pr(GL.vorsorge)}: zusammen ${pr(GL.zusammen)} des BIP. Heute summieren sich die Staatsausgaben in Deutschland auf ${pr2(HP.heute.summe_ausgaben)} BIP (Eurostat, einschließlich Sozialversicherung). Die eigene Vorsorge ist kein Staatseinkommen, sondern Vermögen der Versicherten.`),
    gedanke('Gleiches gleich, Ungleiches nach seinem Maß',
      'Aristoteles unterschied die ausgleichende Gerechtigkeit, die im Tausch Gleiches gegen Gleiches setzt, von der austeilenden, die Güter und Lasten nach einem Maß verteilt, das der Sache angemessen ist. Ein Haushaltsplan ist austeilende Gerechtigkeit in Zahlen: Er sagt, wer was trägt und wer was erhält. Das Konzept macht dieses Maß sichtbar, indem es jede Einnahme und Ausgabe in Prozent der gemeinsamen Wirtschaftsleistung ausweist und das Alte vom Neuen trennt.',
      'Aristoteles: Nikomachische Ethik, Buch V, 1130b30–1132b20 (Bekker-Zählung). Sinngemäß wiedergegeben.'),

    // 7
    H1('7 Was bei den Menschen ankommt'),
    H2('7.1 Haushalte in Deutschland'),
    tab([{t: 'Anteil mit mehr als heute; Mittel je Monat', w: 3626}, {t: 'Grundsystem allein', w: 2700}, {t: 'mit der deutschen Altlast', w: 2700}],
        [['alle Haushalte', `${pr(s1.gesamt.mit_mehr_pct)}; ${vzeu(s1.gesamt.mittel_eur)}`, `${pr(ges.gesamt.mit_mehr_pct)}; ${vzeu(ges.gesamt.mittel_eur)}`],
         ['Haushalte im Erwerbsalter', `${pr(s1.erwerbsalter.mit_mehr_pct)}; ${vzeu(s1.erwerbsalter.mittel_eur)}`, `${pr(ges.erwerbsalter.mit_mehr_pct)}; ${vzeu(ges.erwerbsalter.mittel_eur)}`],
         ['Rentnerhaushalte', `${pr(s1.rentner.mit_mehr_pct)}; ${vzeu(s1.rentner.mittel_eur)}`, `${pr(ges.rentner.mit_mehr_pct)}; ${vzeu(ges.rentner.mittel_eur)}`],
         ['Mieterhaushalte', `${pr(s1.mieter.mit_mehr_pct)}; ${vzeu(s1.mieter.mittel_eur)}`, `${pr(ges.mieter.mit_mehr_pct)}; ${vzeu(ges.mieter.mittel_eur)}`],
         ['Eigentümerhaushalte', `${pr(s1.eigentuemer.mit_mehr_pct)}; ${vzeu(s1.eigentuemer.mittel_eur)}`, `${pr(ges.eigentuemer.mit_mehr_pct)}; ${vzeu(ges.eigentuemer.mittel_eur)}`]], {hl: {0: 1}}),
    Q('Quelle: zwei_schichten.json (synthetische Mikrosimulation Deutschland, 2028, Kaufkraft 2026, mit CO₂-Preis, Bodenabgabe mit Stundung ab 65 und Altlastendienst). Schicht 1 rechnet die alten Renten unverändert und das einheitliche Grundauskommen; Schicht 2 die deutsche Altlast.'),
    H2('7.2 Nach Einkommenszehnteln'),
    tab([{t: 'Zehntel', w: 1526}, ...ZS.dezile.map(x => ({t: String(x.dezil), w: 750, al: RT}))], [['Mittel je Monat, €', ...ZS.dezile.map(x => (x.gesamt_eur >= 0 ? '+' : '−') + de(Math.abs(x.gesamt_eur)))]]),
    P(`In allen unteren neun Zehnteln haben die Haushalte im Mittel mehr als heute; das reichste Zehntel trägt mehr. Im untersten Zehntel haben ${pr(TG.zehntel1.gesamt.mit_mehr_pct)} mehr, im Mittel ${vzeu(TG.zehntel1.gesamt.mittel_eur)}: Viele werden heute schon aufgestockt (${pr(TG.zehntel1.aufstockung_heute_pct)}), und ihr Grundbedarf bleibt gleich.`),
    H2('7.3 Rentnerinnen und Rentner'),
    P(`Die Verluste der Rentner stammen aus der Altlast, nicht aus dem Grundsystem: Allein mit dem Grundsystem haben ${pr(s1.rentner.mit_mehr_pct)} der Rentnerhaushalte mehr; die deutsche Altlast mindert ihr Einkommen im Mittel um ${eu(-s2.rentner.mittel_eur)} je Monat. Mit beiden Schichten haben ${pr(ges.rentner.mit_mehr_pct)} mehr, im Mittel ${vzeu(ges.rentner.mittel_eur)}. Getroffen sind vor allem die höheren alten Renten.`),
    Q('Unsicherheiten: Satz auf Kapitaleinkommen und Vermögensteuer sind je Haushalt noch nicht eingerechnet (das reichste Zehntel trägt deshalb mehr als gezeigt); die Altersrenten sind vereinfacht zusammengesetzt (R38); die Rechnung ist statisch.'),
    gedanke('Ungleichheit muss den Schwächsten nützen',
      'John Rawls fragte, welche Ordnung Menschen wählen würden, die nicht wissen, welchen Platz sie darin einnehmen werden. Seine Antwort: gleiche Grundfreiheiten für alle, und Ungleichheiten nur, soweit sie den am wenigsten Begünstigten zum Vorteil gereichen. Die Zehntel-Tabelle ist eine Probe auf diesen Maßstab. Sie zeigt auch seine Grenze: Rentnerinnen und Rentner mit höheren alten Ansprüchen verlieren, weil die Altlast begrenzt wird, nicht weil das Grundsystem sie benachteiligt.',
      'John Rawls: A Theory of Justice (1971; dt. Eine Theorie der Gerechtigkeit, 1975), §§ 11–13, 24. Sinngemäß wiedergegeben.'),

    // 8
    H1('8 Andere Länder'),
    P('Das Grundsystem hat in jedem Land dieselben Regeln, gemessen am eigenen Grundbedarf. Wie viel davon ein Land als Dividende trägt, hängt von seiner Steuerbasis und seinen Aufgaben ab; die Altlast hängt von seiner Staatsschuld und seinen Rentenzusagen ab.'),
    tab([{t: '2028, Kaufkraft 2026', w: 1926}, {t: 'Anteil am Grundbedarf', w: 1150, al: RT}, {t: 'bar', w: 950, al: RT}, {t: 'Paket', w: 950, al: RT}, {t: 'Deckel, % BIP', w: 1150, al: RT}, {t: 'q', w: 950, al: RT}, {t: 'Beschäftigte mit mehr (allein / Familie)', w: 1950, al: RT}],
        ['FR', 'IT', 'ES', 'PL', 'EU30'].map(c => {
          const x = ST[c], al = x.altlastendienst, am = x.anteil_beschaeftigte_mit_mehr;
          return [x.name, pr(x.anteil_pct['2028']), eu(x.dividende_bar_erwachsen_eur['2028']), eu(x.paket_erwachsen_eur['2028']),
                  al.deckel_pct_bip !== undefined ? pr2(al.deckel_pct_bip) : '–', pr((al.anteilsrente_q ?? al.anteilsrente_q_bip_gewichtet) * 100, 0),
                  am ? `${pr(am.alleinstehend, 0)} / ${pr(am['Paar, ein Einkommen, 2 Kinder'], 0)}` : '–'];
        })),
    Q('Quelle: stand_d_laender.json (Prüfrechnung v5.8.0). Annahmen: Tragfähigkeit je Land aus dem Modell des Möglichkeitsraums übertragen; Übergangskosten wie in Deutschland; CO₂ der Haushalte nach Eurostat-Emissionen 2022 skaliert; Anteile mit mehr aus einer groben, übertragenen Lohnverteilung (überschätzt eher). Polen in Euro umgerechnet. Mittel der 30 Staaten: q nach BIP gewichtet; alle 30 Staaten erreichen 60 % BIP bis 2098. Eine eigene Deckungsrechnung je Land fehlt (R46).'),
    P(`Frankreich und Italien tragen hohe Rentenzusagen und Staatsschulden: Ihre Rente aus Beiträgen läge bei ${pr(ST.FR.altlastendienst.anteilsrente_q * 100, 0)} bzw. ${pr(ST.IT.altlastendienst.anteilsrente_q * 100, 0)} des Anspruchs. Polen kann seine Ansprüche voll bedienen. Die französische Dividende ist am kleinsten, weil Gesundheit und Pflege dort einen größeren Teil der Steuern binden.`),
    gedanke('Was als notwendig gilt, bestimmt die eigene Gesellschaft',
      'Adam Smith zählte zu den notwendigen Gütern nicht nur, was zum Überleben nötig ist, sondern alles, ohne das ein achtbarer Mensch nach den Sitten seines Landes nicht auskommen kann; sein Beispiel war das Leinenhemd, ohne das sich ein Tagelöhner seiner Zeit schämen müsste. Amartya Sen nahm diesen Gedanken auf: Armut ist der Mangel an Möglichkeiten, am Leben der eigenen Gesellschaft teilzuhaben. Deshalb misst das Grundsystem jede Leistung am Grundbedarf des eigenen Landes und nicht an einem Betrag, der überall gleich wäre.',
      'Adam Smith: Wealth of Nations (1776), Buch V, Kap. 2, Teil 2, Artikel 4 (Steuern auf Verbrauchsgüter). Amartya Sen: Poor, Relatively Speaking, Oxford Economic Papers 35 (1983). Sinngemäß wiedergegeben.'),

    // 9
    H1('9 Die 17 Ziele und die Gemeinschaft der Staaten'),
    H2('9.1 Spielregeln'),
    L([['Wer mitmacht: ', true], ['Mitglied der Vereinten Nationen; beide Menschenrechtspakte von 1966 ratifiziert; Vertragsstaat des Übereinkommens von Paris; rechtsstaatlich (Rule of Law Index mindestens 0,66). Wer die Grundlagen erfüllt, die Schwelle aber noch nicht, wendet die Regeln als Partner an.']]),
    L([['Dieselben Regeln, im eigenen Land: ', true], ['Jeder Staat zieht seine Steuern selbst ein und rechnet in Vielfachen seines eigenen Grundbedarfs.']]),
    L([['Altlasten: ', true], ['Seit Stand D trägt jedes Land seine Altlast selbst, höchstens mit einem Zehntel seiner Steuern (vorher: halb selbst, halb gemeinsam).']]),
    L([['Nachhaltig berichten: ', true], ['Jeder Staat berichtet mindestens alle vier Jahre an das Forum der Vereinten Nationen zu den 17 Zielen. Staaten mit hohem Einkommen gehen den Weg zu 0,7 % ihres Nationaleinkommens für Entwicklung.']]),
    L([['Offen und freiwillig: ', true], ['Wer die Voraussetzungen erfüllt, kann beitreten; wer austritt, nimmt seine Altlast mit. Die Werte aller Staaten stehen in einem öffentlichen Register.']]),
    Q('Quelle: projekt/Spielregeln-Staaten-und-Fonds-2026-11-07.md (Entwicklungsmodus, kein Beschluss); Regel 3 nach E37 (Stand D).'),
    H2('9.2 Beitrag zu den 17 Zielen'),
    P('Jede Regel zahlt auf mindestens eines der 17 Ziele ein: kein Mensch unter dem Grundbedarf (Ziel 1), Lebensmittel im günstigsten Label (Ziel 2), Gesundheit und Pflege aus Steuern (Ziel 3), feste Beträge je Kind für Schulen (Ziel 4), eigene Dividende und Einzelbesteuerung (Ziel 5), Wasser und Abwasser bei den Kommunen (Ziel 6), CO₂-Preis und Label (Ziele 7, 12, 13), Arbeit in jedem Alter (Ziel 8), Besteuerung des Bodens statt des Gebäudes (Ziele 9, 11, 15), weniger Ungleichheit (Ziel 10), Sonderstufe für Dünger und Pestizide (Ziel 14), Rechtsstaatlichkeit als Bedingung (Ziel 16) und eine offene Gemeinschaft der Staaten (Ziel 17). Gerechnet sind bisher die Wirkungen auf Armut und die unteren Einkommen (Ziele 1 und 10).'),
    gedanke('Ein Bund freier Staaten',
      'Immanuel Kant entwarf 1795 einen Frieden, der nicht auf einem Weltstaat beruht, sondern auf einem freiwilligen Bund freier Staaten mit republikanischer Verfassung, die sich an gemeinsame Regeln binden. Elinor Ostrom zeigte später an vielen Beispielen, dass Menschen gemeinsame Güter dauerhaft verwalten können, wenn die Regeln klar, an die örtlichen Verhältnisse angepasst und für alle sichtbar sind. Die Gemeinschaft der Staaten folgt diesem Bild: gemeinsame Regeln, eigene Umsetzung, offene Register, freier Beitritt und Austritt.',
      'Immanuel Kant: Zum ewigen Frieden (1795), Erster und Zweiter Definitivartikel. Elinor Ostrom: Governing the Commons (1990). Sinngemäß wiedergegeben.'),

    // 10
    H1('10 Was noch offen ist'),
    H2('10.1 Entscheidungen der Initiative'),
    L('Zeitplan: Lesart „Start 2035“ bestätigen (E36).'),
    L('Als beschlossen bestätigen: E31 neu (CO₂-Mehrkosten im Grundbedarf), E32a (Halbanrechnung für alle), E34 (Tätigkeitsbörse), E35 neu (kein staatliches Zeitkonto).'),
    L('Altlastendienst Deutschland: q mit dem Mittel der zehn Staaten (93 %) oder mit den eigenen Rentenansprüchen (99,8 %) rechnen (R46).'),
    L(`Fester Anteil ohne Wachstumsschub (E38): Ohne den Beitrag der Automatisierung wären nur ${pr(g.ohne_ki.anteil_tragbar_pct)} des Grundbedarfs tragbar statt ${pr(g.anteil_fest_pct)} (Korrektur 103). Zu entscheiden ist, welche Regel dann gilt.`),
    H2('10.2 Offene Rechnungen'),
    L('Umstellung der Rechnung auf den Start 2035 (R39).'),
    L('Rest im Haushalt Deutschland (Rücklage und Ausgleich) zuordnen (R36).'),
    L('Zusammensetzung der Altersrenten in der Mikrosimulation verbessern; Kapitaleinkommen und Vermögensteuer je Haushalt einrechnen (R38).'),
    L('Länderrechnung mit eigener Deckung je Land, Altersausgleich und Besitzständen je Land (R46).'),
    L('Basis der Erbschafts- und Unternehmensposition dokumentieren; oberes Band der Ausweichreaktionen bei Vermögen; handelsrechtliches Gutachten zur Besteuerung am Ort der Nutzung (Bedingungen der internen Prüfung vom Oktober 2026, B22, B23, M3, M4).'),
    L('Verhaltenswirkungen quantitativ schätzen (bisher qualitative Voruntersuchung).'),
    H2('10.3 Stand der Prüfung'),
    P('Die internen Prüfungen (anderes KI-Modell als die Rechnung, im Auftrag der Initiative) haben den Rechenkern von Stand C bis v4.42 bestätigt und Teile bis v4.63 nachgerechnet. Die Nachprüfung ist im Dezember 2026 auf Stand D (v5.5.1) umgestellt worden; Stand D ist noch nicht geprüft. Alle Korrekturen eigener Fehler stehen nummeriert im Logbuch (zuletzt Korrektur 103).'),
    gedanke('Aus Fehlern lernen, offen und öffentlich',
      'Karl Popper hielt nicht die Sicherheit einer Behauptung für das Kennzeichen von Wissenschaft, sondern dass sie prüfbar ist und an der Erfahrung scheitern kann. Eine offene Gesellschaft ist eine, die ihre Einrichtungen kritisieren und verbessern kann, ohne sie zu zerstören. Darum sind hier alle Rechnungen offen, alle Annahmen benannt und alle Fehler mit Nummer geführt: Ein Entwurf, dessen Irrtümer offen liegen, ist überprüfbar.',
      'Karl R. Popper: Logik der Forschung (1934); The Open Society and Its Enemies (1945; dt. Die offene Gesellschaft und ihre Feinde, 1957/58). Sinngemäß wiedergegeben.'),

    // 11
    H1('11 Quellen'),
    H2('Daten und Rechnung'),
    ...['Repository archicrowd/2828, Modellstand ' + VERSION + ': modell/stand_d.py, haushaltsplan_d.py, zwei_schichten.py, stand_d_laender.py, altvermoegen.py, arbeit_im_alter.py, grundsystem_regeln.py, treffgenauigkeit.py; Ergebnisse in daten/aggregate/. Logbuch Band III (Versionen v5.0.0 bis ' + VERSION + ').',
        'Eurostat: Staatsfinanzen 2025, vorläufig (Fundstellen in modell/haushaltsplan_d.py und daten/quellen.csv); Rentenansprüche nasa_10_pens1 (Tabelle 29); Ausgaben für Renten gf1002/gf1003 (Möglichkeitsraum); Einkommensverteilung ilc_di01 (EU-SILC 2025); Luftemissionen env_ac_ainah_r2 (2022, abgerufen 20.12.2026).',
        'OECD: Taxing Wages 2026 (Validierung der heutigen Steuer- und Abgabensysteme je Land).',
        'Statistisches Bundesamt, Deutsche Rentenversicherung, Deutsche Bundesbank (Vermögen und Altvermögen des Staates): Fundstellen je Wert in daten/quellen.csv und daten/aggregate/eingangswerte.csv.',
        'Vereinte Nationen: Agenda 2030 (A/RES/70/1); Internationaler Pakt über wirtschaftliche, soziale und kulturelle Rechte (1966); Internationaler Pakt über bürgerliche und politische Rechte (1966); Klimarahmenkonvention (1992); Übereinkommen von Paris (2015); Richtlinien für die Nutzung des SDG-Logos und der 17 Symbole (September 2023).',
        'Literatur zur Wirkung der Automatisierung: Acemoglu (2024, NBER Working Paper 32487); Filippucci, Gal und Schief (OECD 2024); Spanne in modell/dynamik33.toml.'].map(t => L(t)),
    H2('Philosophische Beiträge'),
    ...['Aristoteles: Nikomachische Ethik, Buch V (Bekker 1129a–1138b).',
        'Arendt, Hannah: The Human Condition. Chicago 1958 (dt. Vita activa oder Vom tätigen Leben, 1960).',
        'George, Henry: Progress and Poverty. New York 1879.',
        'Jonas, Hans: Das Prinzip Verantwortung. Versuch einer Ethik für die technologische Zivilisation. Frankfurt am Main 1979.',
        'Kant, Immanuel: Zum ewigen Frieden. Königsberg 1795.',
        'Ostrom, Elinor: Governing the Commons. Cambridge 1990.',
        'Paine, Thomas: Agrarian Justice. London 1797.',
        'Pius XI.: Quadragesimo anno. Rom 1931.',
        'Popper, Karl R.: Logik der Forschung. Wien 1935 (erschienen Ende 1934); The Poverty of Historicism. London 1957; The Open Society and Its Enemies. London 1945.',
        'Rawls, John: A Theory of Justice. Cambridge (Mass.) 1971.',
        'Sen, Amartya: Poor, Relatively Speaking. Oxford Economic Papers 35 (1983), 153–169.',
        'Simon, Herbert A.: UBI and the Flat Tax. Beitrag zum Forum „A Basic Income for All“ (Ph. Van Parijs), Boston Review, Oktober/November 2000.',
        'Smith, Adam: An Inquiry into the Nature and Causes of the Wealth of Nations. London 1776.'].map(t => L(t)),
    Q('Die Gedanken sind sinngemäß und verkürzt wiedergegeben, nicht wörtlich zitiert. Die Stellenangaben zu Subsidiarität (Nr. 79), Simon (Boston Review 2000), Aristoteles (Bekker-Zählung), Jonas (S. 36) und Rawls wurden im Dezember 2026 anhand von Textausgaben und Sekundärquellen im Netz geprüft; die übrigen folgen den üblichen Zitierweisen und sind nicht einzeln an einer Ausgabe geprüft.'),
  ];
};
