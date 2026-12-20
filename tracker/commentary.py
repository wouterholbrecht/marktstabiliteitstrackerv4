"""Vaste duidingsteksten per signaal (Druckenmiller-raamwerk).

De teksten zijn bewust statisch: ze beschrijven de logica, niet de actuele stand.
De actuele stand komt uit signals.py zodat er nooit een cijfer 'verzonnen' wordt.
"""

UST10Y = """
**Waarom volgen we dit op?**
Druckenmiller kijkt in de eerste plaats naar liquiditeit en naar de prijs van geld, niet naar
bedrijfswinsten. De 10-jaarsrente is de risicovrije discontovoet voor zowat elke andere
activaklasse: als die stijgt, daalt de contante waarde van toekomstige kasstromen, verzwaart de
herfinanciering van de Amerikaanse staatsschuld en verliezen de lange obligaties op bankbalansen
marktwaarde. Hij heeft zijn portefeuille de voorbije jaren expliciet gepositioneerd tegen langlopend
Amerikaans staatspapier, precies omdat hij verwacht dat de combinatie van hoge tekorten en een
te soepele Fed de lange rente omhoog duwt ([Reuters/The Financial Wire](https://www.newsbreak.com/the-financial-wire-382710013/4769734113822-stanley-druckenmiller-is-betting-against-u-s-treasury-bonds-wagering-the-fed-reignites-inflation)).

**Wat betekent stijgen of dalen?**
- *Oplopend:* strakkere financiele condities. De obligatiemarkt eist een hogere termijnpremie, meestal
  omdat ze inflatie, een te groot begrotingstekort of een verlies aan geloofwaardigheid van de Fed
  inprijst. Dat is het gevaarlijke soort rentestijging: aandelen en obligaties dalen dan samen.
- *Dalend:* ofwel verzachting van de inflatiedruk (gunstig), ofwel een vlucht naar veiligheid omdat de
  groei instort (ongunstig). De richting alleen volstaat dus niet - lees ze samen met signaal 2 en 3.

**Waarom ligt de drempel op 5% gedurende 3 opeenvolgende dagen?**
5% is het niveau waarop de rente in de vorige cyclus telkens is afgeketst: de 10-jaarsrente piekte op
4,98% op 19 oktober 2023 en sloot na 2007 geen enkele handelsdag boven 5,00%, tot eind september 2026
([FRED, reeks DGS10](https://fred.stlouisfed.org/series/DGS10)). Sindsdien is dat veranderd: de
weekgemiddelden stonden van 25 september tot en met 23 oktober 2026 boven 5% (piek 5,26% begin oktober), waarmee de
3-dagenregel in die periode voldaan was. Een breuk boven dat niveau is dus geen gewone beweging maar een
mogelijke regimewissel; de latere terugval naar rond 5% laat zien dat het niveau een knelpunt blijft en geen
eenmalige grens. De eis van drie opeenvolgende dagen filtert intradag-ruis,
veilingongelukjes en eendaagse uitschieters weg: pas als de markt het niveau drie dagen op rij
vasthoudt, gaat het om een aanvaard nieuw prijsniveau en niet om een technische piek.

**Uitzonderingen en beperkingen**
- Een hogere rente die volledig gedreven wordt door sterkere reele groei (stijgende reele rente met
  stabiele of dalende inflatieverwachtingen) is historisch niet bearish voor risicoactiva. De drempel
  vangt het niveau, niet de oorzaak - controleer altijd of het om een termijnpremie- of een groeischok gaat.
- Het signaal is gebaseerd op dagelijkse *slotkoersen* van FRED. Intradag is de rente in oktober 2023
  wel degelijk kort boven 5% gegaan zonder dat de slotkoers dat bevestigde; zo'n dag telt hier niet mee.
- De reeks kent gaten op Amerikaanse feestdagen. "Opeenvolgende dagen" betekent opeenvolgende
  *handelsdagen*, niet kalenderdagen.
"""

KRE = """
**Waarom volgen we dit op?**
De regionale banken zijn in dit raamwerk het transmissiekanaal tussen hoge rente en de reele economie.
Druckenmiller wees er na de val van SVB expliciet op dat de mediane regionale bank ongeveer 43% van
haar kredietportefeuille in commercieel vastgoed heeft zitten, waarvan ongeveer 40% kantoren, en dat
SVB "waarschijnlijk het topje van de ijsberg" was
([Fortune/Yahoo Finance](https://finance.yahoo.com/news/billionaire-investor-stanley-druckenmiller-warns-200255702.html),
[GuruFocus - Sohn 2023](https://www.gurufocus.com/news/2011956/stanley-druckenmiller-notes-from-the-may-2023-sohn-conference)).
KRE is de meest liquide manier om die stress in realtime af te lezen: de ETF prijst de gepercipieerde
solvabiliteit van dat deel van het banksysteem elke seconde opnieuw.

**Wat betekent stijgen of dalen?**
- *Dalend:* de markt prijst kredietverliezen, deposito-uitstroom of kapitaalbehoefte in. Banken
  reageren daarop door minder krediet te verstrekken - de kredietimpuls valt weg voordat het in de
  officiele economische cijfers zichtbaar is. Een scherpe daling is dus een vooruitlopende indicator.
- *Stijgend:* vertrouwen in bankbalansen, doorgaans samen met een steilere rentecurve (betere
  netto-rentemarge) of verwachte deregulering. Dat wijst op een gezonde kredietverstrekking.

**Waarom ligt de drempel op -30%?**
-30% is geen gewone correctie meer: het is het niveau waarop de markt niet langer lagere winsten
maar mogelijke insolventie inprijst. Ter kalibratie: tijdens de regionalebankencrisis van maart 2023
verloor KRE binnen enkele weken ruim een derde van zijn waarde. De drempel wordt in deze tracker
*relatief* berekend, tegenover het rollende 52-weeks hoogtepunt, zodat hij automatisch meebeweegt met
de koers en dus jaren later nog altijd hetzelfde betekent.

**Belangrijke correctie op de oorspronkelijke drempel**
De oorspronkelijk opgegeven vloer van $31,50 ging uit van een koers van ongeveer $45. KRE noteert
intussen aanzienlijk hoger, waardoor die absolute vloer overeenkomt met een veel diepere daling dan de
bedoelde -30%. De vaste vloer staat daarom standaard uitgeschakeld (wel zichtbaar als paarse lijn in de
grafiek) en de statuslogica gebruikt de relatieve -30%-regel. Je kan de vaste vloer terug activeren via
`absolute_floor_enabled: true` in `config.yaml`.

**Uitzonderingen en beperkingen**
- KRE is een gelijkgewogen ETF met een beperkt aantal namen. Een idiosyncratisch probleem bij een of
  twee grote leden kan de index bewegen zonder dat er systeemrisico is. Kijk in dat geval of de daling
  breed gedragen is.
- Fusies, kapitaalverhogingen en de jaarlijkse herweging veranderen de samenstelling. Een sprong in de
  koers is niet altijd een marktoordeel.
- Sinds de invoering van de Fed-faciliteiten in 2023 kan een liquiditeitsprobleem sneller worden
  afgedekt dan vroeger. De ETF kan dus dalen zonder dat er effectief bankfalingen volgen; het signaal
  meet gepercipieerd risico, geen uitkomst.
"""

CREDIT = """
**Waarom volgen we dit op?**
Kredietmarkten breken bijna altijd voor aandelenmarkten. De high yield option-adjusted spread (OAS) is
de extra vergoeding die beleggers eisen boven staatspapier om bedrijfsrisico te dragen; het is de
zuiverste marktprijs van wanbetalingsrisico en van de bereidheid om risico te financieren. In het
Druckenmiller-raamwerk sluit dit signaal de keten: dure financiering (signaal 1) plus een krimpend
bankkanaal (signaal 2) leidt tot herfinancieringsproblemen, en die worden hier zichtbaar voordat ze in
winstcijfers opduiken.

**Wat betekent stijgen of dalen?**
- *Oplopend:* beleggers eisen meer compensatie, de herfinancieringsmarkt sluit voor de zwakste
  emittenten en de kans op een wanbetalingsgolf stijgt. Een snelle verwijding is belangrijker dan het
  absolute niveau: het tempo verraadt of het om herprijzing of om paniek gaat.
- *Dalend/krap:* overvloedige liquiditeit en risicobereidheid. Erg krappe spreads zijn comfortabel op
  korte termijn, maar betekenen ook dat de markt weinig buffer heeft voor tegenvallers.

**Waarom ligt de drempel op 6%?**
6% ligt net boven de piek van de vorige verkrappingscyclus: in juli 2022 topte de high yield spread rond
583-600 basispunten zonder dat er een recessie volgde
([MUFG](https://www.mufgamericas.com/sites/default/files/document/2022-08/chart-of-the-day-8-2-hy-spreads-and-yields-tightened-in-july-to-well-below-recession-thresholds.pdf),
[NAIC](https://content.naic.org/sites/default/files/capital-markets-special-reports-ye2022-markets-wrap-up.pdf)).
Alles daarboven is historisch pas voorgekomen in echte stressepisodes: 1.087 bp in maart 2020
([CFA Institute](https://rpc.cfainstitute.org/blogs/enterprising-investor/2025/think-weve-seen-the-last-1000-bps-high-yield-spread-think-again))
en meer dan 21% in december 2008. Een OAS van 6% markeert dus de grens tussen "duurder krediet" en
"gesloten kredietmarkt". De waarschuwingsgrens op 4,5% komt overeen met de recentste stresspieken
zonder recessie: 4,53% in oktober 2023 en 4,61% op 7 april 2025 tijdens de tariefschok
([FRED, reeks BAMLH0A0HYM2](https://fred.stlouisfed.org/series/BAMLH0A0HYM2)).

**Over HYG vs AGG**
De oorspronkelijke vraag was om de spread af te leiden uit HYG tegenover AGG. Die twee ETF's leveren
geen echte spread op: AGG is geen staatspapierbenchmark maar een brede aggregaatindex met een andere
looptijd en kredietmix, en beide fondsen publiceren geen historische OAS. De tracker gebruikt daarom de
officiele ICE BofA US High Yield OAS van FRED als hoofdreeks - exact de reeks waar de 6%-drempel op
geijkt is - en toont het TTM-yieldverschil tussen HYG en AGG als stippellijn ter kruispeiling. Die proxy
ligt structureel lager dan de OAS en telt niet mee in de statusbepaling.

**Uitzonderingen en beperkingen**
- Spreads kunnen mechanisch verwijden wanneer de onderliggende staatsrente scherp *daalt* in een
  vlucht naar veiligheid, zonder dat het kredietrisico zelf verslechtert.
- De samenstelling van de high yield index is de voorbije jaren kwalitatief verbeterd (meer BB, minder
  CCC). Bij gelijk economisch risico noteert de index daardoor structureel krapper dan vroeger, wat de
  6%-drempel vandaag strenger maakt dan tien jaar geleden.
- De OAS wordt eenmaal per handelsdag gepubliceerd en verschijnt met een dag vertraging op FRED. In een
  snel bewegende markt loopt dit signaal dus een dag achter op de aandelenmarkt.
"""

CROSS_SIGNAL = """
**Hoe lees je de drie signalen samen?**
De volgorde is niet toevallig: rente (prijs van geld) leidt tot bankstress (aanbod van krediet) leidt tot
kredietstress (prijs van krediet). Een enkel rood signaal is een waarschuwing; twee tegelijk betekent dat
het mechanisme effectief doorwerkt. Wanneer alle drie tegelijk rood staan gaat het niet meer om een
correctie maar om een systeemgebeurtenis. Omgekeerd: zolang de kredietspreads krap blijven, is een
scherpe daling van bankaandelen historisch vaker een sectorprobleem dan het begin van een crisis.
"""

UST2Y = """
**Waarom volgen we dit op?**
De 2-jaarsrente is de markt-voorspeller van het Fed-beleid: ze weerspiegelt de gemiddeld verwachte Fed funds-rente
over de komende twee jaar (plus een kleine premie). Druckenmiller stelt al decennia dat de Fed en de
liquiditeit de markt sturen, niet de bedrijfswinsten. De 2Y toont wat de markt al heeft ingeprijsd, vaak maanden
voor het beleid effectief verandert, en is daarom het vroegste signaal in dit raamwerk.

**Hoe lees je de grafiek?**
Vergelijk de 2Y-yield (blauw) met de bovengrens van de Fed funds-doelrange (rode stapjeslijn).
- *2Y duidelijk boven Fed funds:* de markt verwacht renteverhogingen (verstrakking). Het verschil in
  basispunten gedeeld door 25 is ruwweg het aantal verwachte stappen.
- *2Y duidelijk onder Fed funds:* de markt verwacht renteverlagingen (verruiming).
- *2Y ongeveer gelijk aan Fed funds:* de markt verwacht geen wijziging.

Voorbeelden: eind augustus 2025 stond de 2Y rond 3,6-3,75% terwijl de bovengrens nog 4,50% was; de Fed verlaagde daarna op
17 september, 29 oktober en 10 december 2025 (samen 75 bp). In september 2026 steeg de 2Y snel richting 4,8% en
de Fed verhoogde op 16 september 2026 voor het eerst sinds 2023, een tweede keer op 9 december 2026.

**Waarom 25 bp en 100 bp?**
25 bp is precies een gewone FOMC-stap: onder dat verschil ligt de markt op een lijn met het beleid (groen). Vanaf
25 bp prijst de markt minstens een stap in (geel). Vanaf 100 bp, vier stappen, verwacht de markt een grote of snelle
koerswijziging (rood), ofwel agressieve verstrakking ofwel noodverlagingen in een crisis. Dit zijn eigen,
indicatieve grenzen en geen onderdeel van de oorspronkelijke Druckenmiller-regels; het signaal telt daarom niet mee in
de globale status. Een negatieve curve (10Y onder 2Y) is historisch een recessiewaarschuwing.

**Uitzonderingen en beperkingen**
- *Vlucht naar veiligheid:* in de week van 17 maart 2023 zakte de 2Y met ongeveer 0,9 procentpunt (weekgemiddelde
  van ca. 4,9% naar ca. 4,0%) door de SVB-crisis. Dat was paniek, geen beleidsprognose: de Fed verhoogde op 22 maart
  2023 gewoon met 25 bp. Een scherpe daling van de 2Y tijdens bankstress zegt dus weinig over het Fed-beleid.
- *De markt vergist zich ook:* begin 2026 lag de 2Y 15 tot 33 bp onder de Fed funds-bovengrens (verlagingen ingeprijsd),
  terwijl de Fed uiteindelijk verhoogde.
- *De curve-inversie van 2022-2024 duurde meer dan twee jaar zonder recessie:* het signaal is bruikbaar als
  richting, niet als timing.
- De 2Y bevat ook een premie en wordt beinvloed door veilingen en vraag naar kortetermijnpapier.
"""

VIX = """
**Waarom volgen we dit op?**
De VIX meet de volatiliteit die in S&P 500-opties voor de komende 30 dagen wordt ingeprijsd: de angstmeter van de
aandelenmarkt. Hij reageert direct op stress en liquiditeitsdruk. In dit raamwerk is hij een bevestiging: als de
rente, de banken of het krediet onder druk komen, laat de VIX zien of dat ook de brede markt raakt (gedwongen
verkopen, afbouw van hefboom).

**Hoe lees je de grafiek?**
- *VIX onder 20:* normale schommelingen. Zeer lage standen (rond 15 of lager) wijzen op zelfgenoegzaamheid: gunstig, maar de
  markt is dan kwetsbaar voor een schok.
- *VIX 20 tot 30:* verhoogde onrust, beleggers betalen meer voor bescherming.
- *VIX boven 30:* marktstress. Echte crisissen gaan gepaard met standen ver daarboven (oktober 2008 en maart 2020 boven 80,
  april 2025 boven 50). De lichtblauwe lijn toont het hoogste dagslot van elke week, zodat pieken die op vrijdag al
  weggevallen zijn toch zichtbaar blijven.
- *Dalend na een piek:* de stress neemt af. Pieken zijn kort: op 20 november 2026 sloot de VIX op 35,89 en op de
  eerstvolgende handelsdag op 26,62.

**Waarom 20 en 30?**
Het zijn marktconventies, geen Druckenmiller-regels: onder 20 is normaal, boven 30 spreekt men van stress. Daarom is de
VIX een bevestigende indicator en telt hij niet mee in de globale status.

**Uitzonderingen en beperkingen**
- De VIX meet verwachte aandelenvolatiliteit, geen kredietrisico of banksolvabiliteit: tijdens de bankencrisis van maart
  2023 bleef hij onder 30, terwijl regionale banken instortten. Lees hem samen met signaal 2 en 3.
- Hoge rentes hoeven de VIX niet te laten stijgen: in oktober 2026 stond de 10Y boven 5% terwijl de VIX rond 15 tot 20
  bleef; pas in november 2026 volgde de uitverkoop (VIX 35,89 op 20 november).
- De VIX valt na een schok vaak snel terug, ook als de onderliggende problemen blijven bestaan.
"""

TEXTS = {
    "ust10y": UST10Y,
    "kre": KRE,
    "credit_spread": CREDIT,
    "ust2y": UST2Y,
    "vix": VIX,
}
