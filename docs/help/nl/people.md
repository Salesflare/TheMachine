---
title: Personen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: ff089df6609de7a5
---
Iedereen met wie je contact hebt, van meest naar minst belangrijk, op basis van je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen pas iemand toe als je terugschrijft. Ze staan onder Verborgen afzenders, onder de lijst. Met **Als persoon weergeven** voeg je iemand toe. Velden, tags en import werken op alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters. Zie [The Graph](graph.md).

Zoek op naam of beschrijf wie je zoekt, bijvoorbeeld *advocaten in Londen*. Zie [Zoeken](graph.md#search).

Een gedeelde inbox (info@, klantenservice, de eigen naam van een winkel) telt voor de organisatie, niet als persoon, ook niet nadat je ernaar hebt geschreven.

Iemand verschijnt in de lijst zodra zijn naam binnenkomt. Een chat waarvan de afzender nog geen naam heeft, blijft in Inbox en komt bij Personen zodra de naam bekend is. De naam van een dienst zelf (LinkedIn, Slack) wordt nooit als naam van de persoon gebruikt.

## Pagina van iemand

De link bovenaan brengt je terug naar de plek waar je de pagina hebt geopend: **Inbox**, **To-do's** of **Agenda**, of **Personen** als je de pagina vanuit de lijst Personen hebt geopend. Dat werkt hetzelfde op een computer en een telefoon.

Bovenaan staan zijn foto, naam, functie, organisatie en locatie, plus een regel over hoe je contact hebt ("Dagelijks contact · laatste contact gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Ouder contact wordt als datum weergegeven. Beweeg de aanwijzer erover om de exacte datum te zien. Daaronder:

- **Contact**: zijn telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of schrijven, of kies **Kopiëren**. Zijn **Verjaardag** staat hier ook, met de bron erbij (Google Contacten, Google Agenda, Facebook, je notities of jij). Zie [The Graph](graph.md#birthday).
- **Met jou**: wat hij voor je is, als werk- of privécontact, en je Familie of Fleet, met **Bekijk in Fleet**.
- **Network** (onder **Met jou**): als er geen Machine wordt gevonden, kun je met **Uitnodigen voor The Machine** een uitnodiging opstellen. Op een telefoon staat de uitnodigingsknop onder de status.
- **Documenten**: bestanden en links die jullie elkaar hebben gestuurd, en documenten en notities van of over hem, nieuwste eerst. Zie [Documenten](docs.md#on-people-and-projects).
- **Ook op**: de andere plekken waar je met hem praat. Met **Slack** open je hem in Slack of je nieuwste Slack-thread met hem.
- **Personen** en **Projecten** waar hij deel van uitmaakt, **Open tussen jullie** (beloftes van beide kanten, met **Als gedaan markeren** en **Laten vallen**) en zijn **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd als duidelijk is dat het om dezelfde persoon gaat, bijvoorbeeld een werkmail waarin zijn eigen adres in cc staat. Ook als iemand met wie je chat een gesprek boekt via de link die je hem stuurde, en zijn bedrijf of achternaam overeenkomt.

Als de pagina **Deze pagina kon niet worden geladen.** toont, tik je op **Opnieuw proberen**. Blijft die melding staan, open dan **Help** en kies **Een bug melden**.

## Samenvatting

Een paar korte regels bovenaan iemands pagina over wat is besloten, gevraagd, gepland of beloofd, met de namen van iedereen erbij. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt. Hij controleert elke regel eerst. Meestal gebeurt dit één keer per dag, maar binnen een paar uur als er iets verandert, zoals een nieuwe deadline of een ingetrokken verzoek.

Een vage regel wordt weggelaten. Als er niets specifieks te zeggen is, is er geen samenvatting. Elke regel verwijst naar de bron. Berichten van één dag delen één datum, met het aantal erbij, en kunnen samen worden geopend.

Met **Bewerken** kun je de tekst aanpassen. Als er nieuws is, toont The Machine een **Voorgestelde update**, met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de tekst weer aan hem terug.

De voorbereiding van meetings gebruikt deze samenvatting, maar alleen de regels aan de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team ziet hem niet.

## Tijdlijn

Elke pagina van een persoon of organisatie heeft een tijdlijn, nieuwste eerst: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectwijzigingen. Met de chips bovenaan kies je één bron tegelijk. Met **Meer tonen** laad je oudere items.

Aankomende meetings staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting staat wie erbij was, elke persoon één keer. Een meeting met notities of een transcript heeft het label **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn van jou. De Graph van je team laat alleen zien wat je deelregels toestaan. Met **Team** boven de tijdlijn op een pagina zie je ook wat teamgenoten hebben gedeeld, met bij elk item wie het heeft gedeeld. Met **Van mij** zie je alleen je eigen items.

### Reageren vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden, opent als chat zelf vanuit de tijdlijn, Zoeken, de Inbox of een to-do, met onderaan een invoerveld. Je antwoord gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en dergelijke.

Een e-mail waarop je kunt antwoorden, opent als thread, met het nieuwste bericht geopend. Daaronder staan **Antwoorden**, **Allen beantwoorden** en **Doorsturen**. Je antwoord komt in die thread, met **Aan** en **Onderwerp** al ingevuld.

In een e-mailthread staat het onderwerp groot bovenaan en is elk bericht een kaart. Het nieuwste staat bovenaan het scherm. Oudere berichten zijn ingeklapt tot één regel. Tik erop om ze te openen. Ongelezen berichten blijven open. Bij een lange thread zie je het eerste en laatste bericht. Klik op **meer berichten** voor de rest. Tik op **aan …** onder een afzender voor Van, Aan, Cc en de datum. Bijlagen staan als kaarten die je kunt openen of downloaden.

Tik op de naam, foto of lege ruimte in de kop van een chat of e-mail om **Gespreksinformatie** te openen. Je vindt die ook onder **Meer opties** (⋮). Op een touchscreen wordt alleen de bediening die je indrukt kort gemarkeerd.

In de Inbox op een breed scherm opent Gespreksinformatie naast het gesprek. Op een telefoon opent die op een eigen scherm. Scrol omlaag voor de rest.

In Gespreksinformatie zie je met wie het gesprek is, hun nummer of adres en het kanaal, **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (**Afgeronde tonen** voor voltooide to-do's), foto's, bestanden, links, personen en organisaties met hun domeinen.

Items met een Graph-profiel openen hun eigen pagina. Met Terug ga je terug naar het gesprek en eventuele informatie die je had geopend.

Een groep, kanaal of e-mail aan meerdere mensen toont bovenaan zijn eigen naam (een Slack-kanaal als #naam). WhatsApp- en Telegram-groepen tonen hun eigen foto als die beschikbaar is. In Gespreksinformatie staan eerst de mensen die iets hebben geschreven, nieuwste eerst, gevolgd door de andere leden die de dienst vermeldt, op naam. Bij elk bericht staat de foto of de initialen van de afzender.

Klik of tik in de Inbox op een rij, of druk erop op Enter, om het gesprek op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met Omhoog en Omlaag ga je tussen gesprekken. Als je niet kunt antwoorden, staat onderaan waarom.

Typ in een [Slack-kanaal of groeps-DM](slack.md#what-it-can-send) in het invoerveld om iets naar het gesprek te sturen, of kies **Reageren in thread** bij een bericht. Sluit je antwoord in de thread met **×** om terug te gaan naar het kanaal. Je bericht verschijnt onderaan nadat je op **Versturen** drukt.

Bij WhatsApp-berichten staan [vinkjes naast de tijd](whatsapp.md#what-it-reads) als de status bekend is. Andere apps tonen deze vinkjes niet.

In de Inbox naast elkaar staan de e-mailthread en het antwoord in het midden van het gesprekspaneel. Als er genoeg ruimte is voor drie kolommen, blijft **Gespreksinformatie** rechts zichtbaar en staat die dus niet in het menu **⋮**. Bij een gesprek dat in een eigen venster is geopend, staat **Gespreksinformatie** wel in het menu.

Als de enige bekende naam afkomstig is van het deel van een e-mailadres vóór de @, tonen de Inbox, de kop van het gesprek en **Gespreksinformatie** het volledige adres. Een weergavenaam van de bron of een bekende naam in de Graph wordt wel als naam getoond.

Klik op de naam of foto van een afzender boven een chatbericht, op een naam in een e-mailkop of in **Gespreksinformatie**, of op een @vermelding die The Machine herkent. Als er een profiel is, opent dat in de Graph. Ga terug om verder te lezen waar je was gebleven.

Als er geen profiel is, opent de naam een menu met het adres of nummer als dat beschikbaar is. Met **Bericht** open je een bestaande één-op-éénconversatie vanuit hetzelfde account, ook als die niet in de huidige Inbox-lijst staat. Met **Nieuwe to-do** maak je een to-do met zijn naam. Druk op Enter of Spatie terwijl de naam de focus heeft om de eerste actie te selecteren. Druk op Escape om het menu te sluiten.

Als je Machine traag is of opnieuw opstart, verschijnt de naam van het gesprek meteen met Laden… en **Opnieuw proberen** als het gesprek niet bereikbaar is.

Een chat ziet eruit als een chatapp. Bovenaan staan de foto of initialen van de persoon met het pictogram van de app, zijn naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon voegt Enter een nieuwe regel toe en opent het toetsenbord pas als je op het veld tikt.

Chats blijven bij het nieuwste bericht terwijl foto's laden. Als je oudere berichten leest wanneer er iets binnenkomt, kies je **Nieuwe berichten** om naar onderaan te gaan.

Op een telefoon opent een bericht op een eigen scherm. Tik op de pijl linksboven of gebruik de terugknop van je telefoon om terug te gaan naar de lijst waar je vandaan kwam.

Een e-mailantwoord ziet eruit als in Gmail. Druk op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. De cursor staat dan in je tekst. Met het pictogram vóór de namen wissel je tussen de drie opties. Kies **Van** als je meer dan één adres hebt. Met de pijl naast **Aan** toon je Bcc en het onderwerp. Tik op een naam voor het bijbehorende adres of op de × om de naam te verwijderen. Je handtekening en de geciteerde e-mail, achter **•••**, staan onder je tekst.

Op een computer opent het antwoord als kaart onder het laatste bericht. De thread blijft erboven staan, met je foto ernaast. De namen staan op één regel. Klik erop om Aan, Cc en Bcc te wijzigen.

Met het menu aan het begin wissel je tussen Antwoorden, Allen beantwoorden en Doorsturen. Je vindt er ook **Onderwerp bewerken** en **Openen in apart venster**. Daarmee open je het antwoord in het hele venster.

Druk op Ctrl+Enter of ⌘Enter om te versturen. Met Esc sluit je de kaart en bewaar je wat je hebt geschreven als concept. Met het prullenbakpictogram verwijder je het concept. Daarna kun je enkele seconden lang **Ongedaan maken** kiezen.

Op een telefoon of nadat je **Openen in apart venster** hebt gekozen, blijven het onderwerp en de eerste woorden van de e-mail waarop je antwoordt boven je tekst staan. Tik erop om de hele e-mail te lezen. Met de pijl terug ga je naar de thread. Je tekst blijft als concept onderaan staan. Kies **Concept verwijderen** onder ⋮ om het weg te gooien.

Druk op de paperclip om een bestand te versturen: in het WhatsApp- of Intercom-invoerveld, of bovenaan een e-mailantwoord. Op een telefoon maakt de camera ernaast een foto. In een chat verdwijnt die tijdelijk terwijl je typt. Je kunt bestanden versturen via WhatsApp, Intercom en e-mail. Andere chats versturen alleen tekst. Elk bestand verschijnt boven het invoerveld, met een × om het te verwijderen.

WhatsApp accepteert één bestand per bericht. De tekst die je typt komt eronder. In een e-mail- of Intercom-antwoord kun je maximaal vijf bestanden toevoegen en moet je ook tekst schrijven.

Druk onder de thread van een e-mail op **Doorsturen** om die naar iemand anders te sturen. De e-mail wordt als nieuwe e-mail verstuurd, niet in de thread, met de e-mail en bijlagen onder je tekst. Verwijder een bijlage met de bijbehorende ×.

Druk op het sterretje (**Maak een concept voor me**) voor een concept dat je kunt aanpassen. Er wordt niets verstuurd voordat je op versturen drukt. In het menu **⋮** rechtsboven staan **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, staan daar ook **Gespreksinformatie** en **Openen in**.

In de Inbox en in een gespreksvenster wordt **Gespreksinformatie** aangegeven met een omcirkelde i. Buiten de Inbox staat in het menu **⋮** ook **Openen in Inbox** als het gesprek in je Inbox staat. Daarmee open je daar hetzelfde bericht. Met de terugknop van je browser ga je terug naar de pagina waar het gesprek vandaan kwam.

Als je vanuit dat gesprek iemands profiel opent, brengt Terug je terug naar hetzelfde gesprek en blijft je leespositie behouden.

De knop toont **Versturen…** zodra je erop drukt. Het gesprek blijft open en je bericht verschijnt onderaan. Kies **Annuleren** naast **Wacht op versturen** om het [stop te zetten](inbox.md#open-and-reply). Bij een mislukte verzending staat **Niet verstuurd**. Druk op **Opnieuw proberen** om het opnieuw te proberen. Een verstuurd antwoord blijft in het gesprek staan, ook voordat de app het heeft gesynchroniseerd.

Als je het gesprek opent vanuit een [to-do](cards.md), telt het verstuurde antwoord mee voor die to-do. Een herinnering zet die terug op **Wacht op anderen**. Als je Machine moet lezen wat het antwoord heeft gedaan, laat de to-do zien dat het antwoord is verstuurd en dat hij controleert wat er nog moet gebeuren.

Als je het venster sluit zonder te versturen, wordt je tekst bewaard voor de volgende keer. Als een antwoord niet kon worden opgeslagen nadat je naar een ander gesprek bent gegaan, krijg je een melding dat het niet is verstuurd. Open het oorspronkelijke gesprek om je concept terug te vinden.

Een verstuurd antwoord verschijnt in Activiteit zoals elk bericht dat je verstuurt. Als **Later versturen** of een doorgestuurd bericht is opgeslagen maar niet in de wachtrij kon worden gezet, blijft het in een to-do staan zodat je het daar kunt versturen.

**Antwoorden** wordt alleen getoond als The Machine het antwoord kan versturen. Meetings, meldingen en gedeelde berichten van teamgenoten hebben deze optie niet.

## Werk en Privé

De tabbladen **Werk** en **Privé** tonen personen op basis van hun Type op hun pagina. Je eigen keuze (**Bewerken**) gaat voor. Anders zijn je Familie en Vrienden, en familie of vrienden voor jou (een vrouw, een vader), privécontacten, ongeacht vanaf welk adres ze schrijven. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Met **Nieuwe persoon** bovenaan Personen of **+** in de bovenbalk op een telefoon voeg je iemand toe. Vul een naam in, en als je die hebt ook een e-mailadres en organisatie. Als er al iemand is zoals die persoon in je Graph, toont het formulier die eerst, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan zijn pagina wijzig je zijn naam, functie, organisatie, locatie, LinkedIn-profiel, telefoonnummers en e-mailadressen, wat hij voor je is en of hij een werk- of privécontact is. Het veld **Notities** is bedoeld voor informatie die je wilt onthouden. Notities blijven behouden na het samenvoegen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Op een computer wordt een lange naam in de kop van het bewerkingsscherm afgekapt met een beletselteken als hij niet past. Beweeg de aanwijzer erover of kijk in het veld **Naam** om de volledige naam te zien.

De bewerkingsvelden gebruiken de volledige breedte van de pagina. Bij de telefoon- en e-mailregels is ruimte voor een verwijderknop.

In **Contact** toont de LinkedIn-link zijn openbare gebruikersnaam als die beschikbaar is. Anders staat er **LinkedIn-profiel**. Beide openen het opgeslagen profiel.

Je wijzigingen blijven behouden als zijn gegevens opnieuw worden opgezocht, en ook na **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam wist, wordt de naam uit zijn berichten teruggezet.

Klik op zijn foto om die te wijzigen: kies **Afbeelding uploaden**, een gevonden foto of **Foto verwijderen**. Snijd de foto bij voordat je hem opslaat: versleep hem om hem in de cirkel te verplaatsen en zoom in met de schuifregelaar, het muiswiel of een knijpbeweging. Zoom uit tot de hele foto past. Grote foto's van je telefoon worden verkleind en automatisch rechtop gezet. Met **Opslaan** wordt de nieuwe foto overal meteen getoond. De foto blijft op je Machine.

## Twee personen samenvoegen

Als twee personen misschien dezelfde persoon zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Personen staat hoeveel mogelijke dubbelen er zijn. Met **Nakijken** open je de paren onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief alle berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze definitief apart. Je keuze wordt even bij het paar getoond, waarna het uit de lijst verdwijnt. De lijst verdwijnt als er niets meer te beoordelen is.

Iemand met een adres dat alleen lijkt op een bekend adres, zoals acme-corp.example en acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om personen met verschillende domeinen samen te voegen, omdat iedereen een naam kan intypen. Twee adressen op verschillende domeinen worden alleen voorgesteld als er nog iets is dat ze aan elkaar koppelt, zoals dezelfde mensen of een klein project. Bij alleen een voornaam ("Sam" en "Sam Lee") is meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt op een adres dat niet van jou is, wordt nooit voorgesteld. Voeg je andere adressen toe via **Instellingen**, [Je adressen](settings.md#your-addresses).

Als alleen de voornaam overeenkomt bij verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als ze hetzelfde telefoonnummer of LinkedIn-profiel hebben.

Als alleen de voornaam overeenkomt bij een meeting die vanuit een chat is aangemaakt, of het adres van iemand is die je al kende en alleen de persoon in de chat zegt dat het adres van hem is, wordt het aan je gevraagd. The Machine opent nooit een link om dit te controleren.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit samengevoegd met de personen die via dat adres schrijven. Een werkcontact van buiten je bedrijf en een privéchat die alleen een naam gemeen hebben, worden niet automatisch samengevoegd. Ze worden als mogelijk paar ter beoordeling getoond.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je op **Niet dezelfde** hebt gezet. Met **Ongedaan maken** maak je ze meteen weer allemaal ongedaan.

Wil je zelf twee personen samenvoegen, open dan een van hen en kies **⋯**, **Zelfde persoon als…** en de andere persoon. Op de pagina van de samengevoegde persoon staat onder **Samengevoegd uit** waarom. Met **Ongedaan maken** splits je ze weer.

## Iemand definitief verwijderen

Open op zijn pagina het menu ⋯ en kies **Definitief verwijderen…** en daarna **Verwijderen**. De persoon en alles wat je Machine over hem weet worden verwijderd: zijn profiel, adressen, opgezochte gegevens, berichten die alleen tussen jullie zijn uitgewisseld en notities over hem.

To-do's waarin hij voorkomt blijven staan, maar zijn naam wordt verwijderd. Hij wordt niet opnieuw toegevoegd, ook niet door een import of een to-do voor Facebook-verjaardagen met zijn naam of adres. Dit kan niet ongedaan worden gemaakt.

## Niet bezorgd

Als een e-mail aan iemand niet wordt bezorgd, krijgt zijn adres het label **Niet bezorgd** met de datum. Een ander adres van hem komt dan bovenaan. Nieuwe concepten worden nooit naar dat adres verstuurd als er een ander adres bekend is. Als het zijn enige adres is, waarschuwt het verzendvenster je, maar je kunt de e-mail nog steeds versturen.

Een e-mail telt als niet bezorgd als de mailserver zegt dat het adres niet bestaat, of na 3 tijdelijke fouten binnen een week. De melding verdwijnt als hij weer vanaf dat adres schrijft of als een e-mail naar dat adres wel wordt bezorgd.

Als een filter een afleverrapport verbergt, wordt de mislukte bezorging nog steeds geregistreerd. Het rapport blijft uit de Inbox en maakt geen to-do aan of stuurt geen melding.

Als je dezelfde persoon vanaf dezelfde mailbox naar twee adressen hebt gemaild en één adres niet werkt, gebruikt een vervolgbericht zijn werkende adres en de bijbehorende e-mailthread. Zelfs als Personen die adressen niet aan elkaar koppelt, [kan bij opnieuw versturen worden getoond welk adres je kunt gebruiken](follow-ups.md).

## Functie en foto

Bij personen met een bedrijfsadres worden een functie, foto, LinkedIn-profiel en stad opgezocht, net als [organisatiegegevens](organization-data.md). Op een gehoste Machine worden alleen hun naam en bedrijfsdomein opgezocht. Voor een foto krijgt Gravatar een hash van hun werkadres, nooit het adres zelf. Schakel dit uit via **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Hiermee wordt ook het [web zoeken vóór een eerste meeting](calendar.md#ready-for-your-meetings) uitgeschakeld.

Met deze instelling wordt ook de website niet meer bekeken voor een eerste meeting en wordt de zoekopdracht op het web uitgeschakeld. Zie [Klaar voor je meetings](calendar.md#ready-for-your-meetings).

Als de gegevens zijn gevonden, toont zijn pagina ook zijn beschrijving, hoelang hij zijn huidige functie heeft en de twee functies daarvoor. Ook voorbereidingen gebruiken deze informatie. De beschrijving wordt alleen gebruikt als hij zelf geen bio heeft.

Je contacten worden verder aangevuld met informatie die al is opgezocht: een functie, telefoonnummer en tijdzone uit Slack, een bio en locatie uit X, een kopregel en foto uit LinkedIn, functietitels uit Google Contacten en Salesflare, en een contactfoto uit Salesflare als die daar zelf is opgeslagen. Beweeg de aanwijzer over de regel onder zijn naam om te zien waar de informatie vandaan komt.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functies en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- en Telegram-foto's van personen komen via je WhatsApp-synchronisatie en de verbinding met je Telegram-chats. Je kunt per dienst maximaal 50 personen per dag opzoeken, alleen als ze al in je Graph staan. WhatsApp-groepen delen die dagelijkse limiet. Een import van Facebook-verjaardagen voegt de profielfoto toe van iemand zonder foto wanneer je die opslaat ([Routines](routines.md)). De foto's blijven op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto bij het gedeelde profiel van een persoon opgeslagen. Foto's uit Google Contacten, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je naar jezelf zoekt of iemand toevoegt met een van je adressen, opent **Over jou**. Bij een import wordt je eigen rij overgeslagen.

In Over jou staan je adressen en de bron van elk adres. Wijzig ze via **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens met een teamgenoot of vriend te delen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine uit je berichten haalt, staan op zijn pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een functietitel. Dat iemand zegt je boekhouder of klant te zijn, is niet genoeg. Ook jouw kant telt mee, zoals je eigen berichten of meetings met hem. Je hoeft niets te bevestigen. Klopt het niet? Pas het aan via **Bewerken** op zijn pagina of via **⋯** bij de regel onder **Recente wijzigingen**. The Machine leert van je aanpassingen.

Zoeken en chat kunnen ook op basis van deze rol personen vinden. Vraag bijvoorbeeld: “waar vroeg mijn boekhouder om?” Als nog niemand die rol heeft, vraagt Zoeken wie je bedoelt. Je keuze wordt hier bewaard. Zie [Een vraag stellen](keyboard.md#ask-a-question).

## Wat The Machine over iemand weet

Feiten over iemand staan op zijn pagina onder **Bekend over**. Onder **Leren** staan algemene feiten. Met **Toevoegen** voeg je nog een feit toe, in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** pas je het meteen aan.
- Met **Niet over** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

## Recente wijzigingen

**Recente wijzigingen**, ingeklapt net boven de tijdlijn van een persoon, organisatie of project, toont wat je Machine over diegene heeft gewijzigd of geleerd: een rol, waar iemand werkt, hoe twee personen met elkaar verbonden zijn, een feit of een projectwijziging. Elke regel heeft een datum en bron. Tik op de bron om het bericht te lezen.

Als een regel niet klopt, kun je die meteen aanpassen via **⋯**: **Bewerken**, **Verwijderen**, **Niet over** of **Ongedaan maken** om een project terug te zetten naar de vorige plek. Er worden drie regels getoond. Met **Meer tonen** zie je de rest.

Iemand die je Machine vandaag heeft bijgewerkt, heeft een kleine stip in de lijst Personen. Bovenaan de lijst staat **Vandaag 4 personen bijgewerkt**, met de namen erbij. Zie [The Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over diegene. Bij een project draagt **Pak dit op** het hele project over als doel waar je Machine naartoe werkt. Zie [Doelen](dashboard.md).
