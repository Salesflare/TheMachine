---
title: Mensen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: machine/graph/core.py, crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 2e92da05bf24038f
---
Iedereen met wie je contact hebt, met de mensen met wie je het meest contact hebt bovenaan. Ze komen uit je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen pas iemand toe als je terugschrijft. Ze staan onder Verborgen afzenders, onderaan de lijst. Met Weergeven als persoon voeg je iemand toe. Velden, tags en import werken in alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters. Zie [De Graph](graph.md).

Zoek op een naam of beschrijf wie je zoekt, bijvoorbeeld *advocaten in Londen*. Zie [Zoeken](graph.md#search).

Een gedeelde inbox (info@, klantenservice of de eigen naam van een winkel) telt mee voor de organisatie, niet als persoon, ook niet nadat je ernaar hebt geschreven.

Iemand komt in de lijst zodra diens naam bekend is. Een chat waarvan de afzender nog geen naam heeft, blijft in Inbox en komt bij Mensen zodra de naam bekend is. De naam van een dienst zelf (LinkedIn, Slack) wordt nooit als naam gebruikt.

## Pagina van iemand

De link bovenaan brengt je terug naar de plek vanwaar je de pagina hebt geopend: **Inbox**, **To-do's** of **Agenda**, of **Mensen** als je de pagina vanuit de lijst Mensen hebt geopend. Dit werkt hetzelfde op een computer en een telefoon.

Bovenaan staan de foto, naam, functietitel, organisatie en locatie, met één regel over hoe jullie contact hebben ("Dagelijks contact · laatst contact gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Bij ouder contact staat een datum. Beweeg de aanwijzer erover voor de exacte datum. Daaronder vind je:

- **Contact**: telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of te schrijven, of kies **Kopiëren**. De **Verjaardag** staat hier ook, met de bron erbij (Google Contacten, Google Agenda, Facebook, je notities of jijzelf). Zie [De Graph](graph.md#birthday).
- **Met jou**: wat iemand voor je is, een werk- of privécontact, en je familie of Fleet, met **Bekijk in Fleet**.
- **Network** (onder **Met jou**): als er geen Machine wordt gevonden, kun je met **Uitnodigen voor The Machine** een uitnodiging opstellen. Op een telefoon staat de uitnodigingsknop onder de status.
- **Documenten**: de Google Docs- en Word-bestanden waarvan iemand eigenaar is of die iemand als laatste heeft bewerkt, nieuwste eerst. Zie [Documenten](docs.md#on-people-and-projects).
- **Ook op**: de andere plekken waar je met iemand praat. **Slack** opent die persoon in Slack, of je nieuwste Slack-thread met die persoon.
- **Mensen** en **Projecten** waar iemand bij hoort, **Open tussen jullie** (beloftes in beide richtingen, met **Als gedaan markeren** en **Laten vallen**) en de **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd als duidelijk is dat het om één persoon gaat, bijvoorbeeld een werkadres met diens eigen adres in CC. Dat gebeurt ook als iemand met wie je chat een gesprek boekt via de link die je stuurde, en diens bedrijf of achternaam overeenkomt.

Staat er **Deze pagina kan niet worden geladen.**? Tik dan op **Opnieuw proberen**. Blijft de melding staan, open dan **Help** en kies **Een bug melden**.

## Samenvatting

Een paar korte regels bovenaan iemands pagina: wat er is besloten, gevraagd, gepland of beloofd, met de namen van iedereen erbij. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert eerst elke regel. Meestal gebeurt dat één keer per dag. Als er iets verandert, zoals een nieuwe deadline of een ingetrokken verzoek, gebeurt het binnen een paar uur.

Een vage regel wordt weggelaten. Als er niets specifieks te melden is, is er geen samenvatting. Elke regel linkt naar de bron. Berichten van één dag delen één datum met het aantal berichten en worden samen geopend.

Kies **Bewerken** om de samenvatting op jouw manier te formuleren. Als er nieuws is, toont The Machine een **Voorgestelde update**, met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de samenvatting weer uit handen.

Voorbereidingen voor meetings gebruiken de samenvatting, maar alleen de regels van de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team ziet hem nooit.

## Tijdlijn

Elke pagina van een persoon of organisatie heeft een tijdlijn, nieuwste eerst. Je vindt er e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectwijzigingen. Met de chips bovenaan kies je één bron tegelijk. Met **Meer tonen** laad je oudere items.

Aankomende meetings staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting zie je wie erbij was, met elke persoon één keer. Bij een meeting met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn van jou. De Graph van je team toont alleen wat je deelregels toestaan. Kies op een pagina **Team** boven de tijdlijn om te zien wat teamgenoten hebben gedeeld. Bij elk item staat van wie het komt. Met **Van mij** zie je alleen je eigen items.

### Reageren vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden, opent als chat zelf vanuit de tijdlijn, Zoeken, de Inbox of een to-do. Onderaan staat het invoerveld. Je antwoord gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en vergelijkbare diensten.

Een e-mail waarop je kunt antwoorden, opent als thread, met het nieuwste bericht open. Daaronder staan **Antwoorden**, **Allen beantwoorden** en **Doorsturen**. Je antwoord komt in die thread en **Aan** en **Onderwerp** zijn al ingevuld.

Bij een e-mailthread staat het onderwerp groot bovenaan en staat elk bericht op een kaart, met het nieuwste bovenaan het scherm. Oudere berichten zijn ingeklapt tot één regel. Tik erop om ze te openen. Ongelezen berichten blijven open. Bij een lange thread zie je het eerste en laatste bericht. Klik op **meer berichten** om de rest te zien. Tik onder een afzender op **aan …** om Van, Aan, Cc en de datum te zien. Bijlagen staan op kaarten die je kunt openen of downloaden.

Tik op de naam, foto of lege ruimte in de kop van een chat of e-mail om **Gespreksinformatie** te openen. Je vindt dit ook onder **Meer opties** (⋮). Op een touchscreen wordt alleen het besturingselement waarop je drukt kort gemarkeerd.

In de Inbox op een breed scherm opent Gespreksinformatie naast het gesprek. Op een telefoon opent die op een apart scherm. Scroll omlaag om de volgende onderdelen te zien.

In Gespreksinformatie zie je met wie het gesprek is, diens nummer of adres en het kanaal, **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (**Afgeronde tonen** voor afgeronde to-do's), foto's, bestanden, links, personen en organisaties met hun domeinen.

Items met een Graph-profiel openen hun eigen pagina. Met Terug ga je terug naar het gesprek en eventuele informatie die je had geopend.

Bij een groep, kanaal of e-mail aan meerdere mensen staat bovenaan de eigen naam, zoals #naam voor een Slack-kanaal. WhatsApp- en Telegram-groepen tonen hun eigen foto als die beschikbaar is. Gespreksinformatie bevat de mensen van wie berichten zijn gezien, nieuwste eerst, gevolgd door de andere leden die de dienst vermeldt, op naam. Bij elk bericht staat de foto of initialen van de afzender.

Klik of tik in de Inbox op een rij, of druk erop op Enter, om die op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met Omhoog en Omlaag ga je naar een ander gesprek. Kun je niet antwoorden, dan staat onderaan waarom.

Typ in een [Slack-kanaal of groeps-DM](slack.md#what-it-can-send) in het invoerveld om iets in het gesprek te plaatsen, of kies **Reageren in thread** bij een bericht. Sluit het threadantwoord met **×** om terug te gaan naar het kanaal. Je bericht verschijnt onderaan zodra je op **Versturen** drukt.

Bij je WhatsApp-berichten staan [vinkjes naast de tijd](whatsapp.md#what-it-reads) als de status bekend is. Andere apps tonen deze vinkjes niet.

In de Inbox met twee panelen staan de e-mailthread en het antwoord midden in het gesprekspaneel. Is er genoeg ruimte voor drie kolommen, dan blijft **Gespreksinformatie** rechts zichtbaar. Je vindt die dan niet in het menu **⋮**. Een gesprek dat in een eigen venster is geopend, heeft **Gespreksinformatie** wel in het menu.

Komt de enige naam uit het deel van een e-mailadres vóór de @, dan tonen de Inbox, de gesprekskop en **Gespreksinformatie** het volledige adres. Een weergavenaam uit de bron of een bekende naam in de Graph wordt nog steeds als naam getoond.

Klik op de naam of foto van een afzender boven een chatbericht, op een naam in een e-mailkop of **Gespreksinformatie**, of op een @-vermelding die The Machine herkent. Als er een profiel is, opent dat in de Graph. Ga terug om verder te lezen waar je was gebleven.

Heeft iemand geen profiel, dan opent de naam een menu met diens adres of nummer, als dat beschikbaar is. Met **Bericht** open je een bestaand één-op-één-gesprek van hetzelfde account, ook als het niet in de huidige Inbox-lijst staat. Met **Nieuwe to-do** maak je een to-do met diens naam. Als je op de naam Enter of Spatie indrukt, krijgt de eerste actie de focus. Druk op Escape om het menu te sluiten.

Als je Machine traag is of opnieuw opstart, verschijnt de naam van het gesprek meteen met Laden… en **Opnieuw proberen** als het gesprek niet bereikbaar is.

Een chat ziet eruit als een chatapp. Bovenaan staan de foto of initialen van de persoon met het app-icoon, diens naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scroll omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon maakt Enter een nieuwe regel en verschijnt het toetsenbord pas als je op het veld tikt.

Chats blijven bij het nieuwste bericht terwijl foto's laden. Lees je oudere berichten wanneer er iets binnenkomt, kies dan **Nieuwe berichten** om naar onderaan te gaan.

Op een telefoon opent een bericht op een eigen scherm. Tik linksboven op de pijl Terug of gebruik de terugknop van je telefoon om terug te gaan naar de lijst, op de plek waar je was gebleven.

Een e-mailantwoord ziet eruit als in Gmail. Druk op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. De cursor staat dan in je tekst. Met het pictogram vóór de namen wissel je tussen de drie opties. Kies **Van** als je meer dan één adres hebt. Met de pijl naast **Aan** toon je Bcc en het onderwerp. Tik op een naam om het adres te zien, of op de × om de naam te verwijderen. Je handtekening en de geciteerde e-mail staan onder je tekst, achter **•••**.

Op een computer opent het antwoord als kaart onder het laatste bericht. De thread blijft erboven staan en je foto staat ernaast. De namen staan op één regel. Klik erop om Aan, Cc en Bcc te wijzigen.

Met het menu aan het begin wissel je tussen Antwoorden, Allen beantwoorden en Doorsturen. Je vindt er ook **Onderwerp bewerken** en **Openen in apart venster**, waarmee het antwoord in het hele venster wordt geopend.

Druk op Ctrl+Enter of ⌘Enter om te versturen. Met Esc sluit je de kaart en bewaar je wat je hebt geschreven als concept. Met het prullenbakpictogram verwijder je het concept. Je kunt dit nog een paar seconden **Ongedaan maken**.

Op een telefoon, of nadat je **Openen in apart venster** hebt gekozen, brengt de pijl Terug je terug naar de thread. Je tekst blijft als concept aan het einde staan. Kies **Concept verwijderen** onder ⋮ om het concept weg te gooien.

Druk op de paperclip om een bestand te versturen: in het WhatsApp- of Intercom-invoerveld, of bovenaan een e-mailantwoord. Op een telefoon maak je met de camera ernaast een foto. In een chat verdwijnt de camera tijdelijk terwijl je typt. Je kunt bestanden versturen via WhatsApp, Intercom en e-mail. Andere chats versturen alleen tekst. Elk bestand staat boven het invoerveld, met een × om het te verwijderen.

WhatsApp staat één bestand per bericht toe. De tekst die je typt komt eronder. In een e-mail- of Intercom-antwoord kun je maximaal vijf bestanden toevoegen. Daar moet ook wat tekst bij staan.

Druk onder een e-mailthread op **Doorsturen** om de e-mail naar iemand anders te sturen. De e-mail wordt als nieuw bericht verstuurd, niet in de thread. De e-mail en de bijlagen staan onder je tekst. Verwijder een bijlage met de ×.

Druk op de sterretjes (**Maak een concept voor me**) om een concept te maken dat je kunt aanpassen. Er wordt niets verstuurd voordat je op versturen drukt. In het menu **⋮** rechtsboven staan **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, staan daar ook **Gespreksinformatie** en **Openen in**.

In de Inbox en in een gespreksvenster herken je **Gespreksinformatie** aan een omcirkelde i. Buiten de Inbox staat in het menu **⋮** ook **Openen in Inbox** als het gesprek in je Inbox staat. Daarmee open je daar hetzelfde bericht. Met de terugknop van je browser ga je terug naar de pagina vanwaar je het gesprek hebt geopend.

Open je vanuit het gesprek iemands profiel, dan brengt Terug je terug naar hetzelfde gesprek en blijft je leespositie behouden.

Zodra je op de knop drukt, staat er **Versturen…**. Het gesprek blijft open en je bericht verschijnt onderaan. Kies **Annuleren** naast **Wacht op versturen** om [het versturen te stoppen](inbox.md#open-and-reply). Bij een mislukte verzending staat er **Niet verstuurd**. Druk op **Opnieuw proberen** om het opnieuw te proberen. Een verstuurd antwoord blijft in het gesprek staan, ook voordat de app zelf het heeft gesynchroniseerd.

Open je het gesprek vanuit een [to-do](cards.md), dan telt het verstuurde antwoord mee voor die to-do. Als je iemand herinnert, gaat de to-do terug naar **Wacht op anderen**. Moet je Machine lezen wat het antwoord heeft opgeleverd, dan staat bij de to-do dat het antwoord is verstuurd en dat wordt gecontroleerd wat er nog moet gebeuren.

Sluit je het venster zonder te versturen, dan wordt je tekst bewaard voor de volgende keer. Kan een antwoord niet worden opgeslagen nadat je naar een ander gesprek bent gegaan, dan krijg je een melding dat het niet is verstuurd. Open het oorspronkelijke gesprek om je concept terug te vinden.

Een verstuurd antwoord staat in Activiteit, net als elk bericht dat je verstuurt. Is **Later versturen** of een doorgestuurd bericht opgeslagen maar kan het niet worden ingepland, dan blijft het in een to-do staan zodat je het van daaruit kunt versturen.

**Antwoorden** staat alleen waar The Machine het antwoord kan versturen. Bij meetings, meldingen en gedeelde berichten van teamgenoten staat deze optie er niet.

## Werk en privé

Op de tabbladen **Werk** en **Privé** staan mensen op basis van hun Type, zoals dat op hun pagina staat. Jouw keuze (**Bewerken**) heeft voorrang. Anders zijn je familie en vrienden, en familie of vrienden van jou (een vrouw, een vader), privécontacten, ongeacht vanaf welk adres ze schrijven. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Met **Nieuwe persoon** bovenaan Mensen, of **+** in de bovenbalk op een telefoon, voeg je iemand toe. Vul een naam in en, als je die hebt, een e-mailadres en organisatie. Staat iemand die erop lijkt al in je Graph, dan toont het formulier die persoon bovenaan, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan iemands pagina wijzig je de naam, functietitel, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen, wat iemand voor je is, en Werk of Privé. Het veld **Notities** is voor alles wat je wilt onthouden. Notities blijven behouden bij het samenvoegen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Op een computer wordt een lange naam in de kop van het bewerkingsscherm afgekort met een weglatingsteken als die niet past. Beweeg de aanwijzer erover of kijk in het veld **Naam** om de volledige naam te zien.

De bewerkingsvelden gebruiken de volledige breedte van de pagina. Bij de telefoon- en e-mailregels is ruimte voor een verwijderknop.

In **Contact** toont de LinkedIn-link, als die beschikbaar is, de openbare gebruikersnaam. Anders staat er **LinkedIn-profiel**. Beide openen het opgeslagen profiel.

Je wijzigingen blijven staan, ook als de gegevens opnieuw worden opgezocht en bij **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam wist, komt de naam uit diens berichten terug.

Klik op de foto om die te wijzigen: kies **Afbeelding uploaden**, selecteer een foto die voor iemand is gevonden of kies **Foto verwijderen**. Snijd de foto bij voordat je die opslaat. Sleep de foto in de cirkel om hem te verplaatsen en zoom in met de schuifregelaar, het muiswiel of een knijpbeweging. Zoom uit tot de hele foto past. Grote telefoonfoto's worden automatisch verkleind en rechtop gezet. Met **Opslaan** wordt de nieuwe foto overal tegelijk getoond. De foto blijft op je Machine.

## Twee personen samenvoegen

Als twee mensen misschien dezelfde persoon zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Mensen staat hoeveel mogelijke dubbelen er zijn. Met **Nakijken** bekijk je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief alle berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze definitief apart. Je antwoord wordt even bij het paar getoond, waarna het uit de lijst verdwijnt. De lijst verdwijnt als er niets meer te vragen is.

Iemand met een adres dat alleen lijkt op een adres dat je kent, zoals acme-corp.example en acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om mensen op verschillende domeinen samen te voegen, want iedereen kan een naam invoeren. Twee adressen op verschillende domeinen worden alleen als mogelijke combinatie getoond als er nog iets anders overeenkomt, zoals dezelfde mensen of een klein project. Voor alleen een voornaam ("Sam" en "Sam Lee") is meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt op een adres dat niet van jou is, wordt nooit als mogelijke combinatie getoond. Voeg je andere adressen toe onder Instellingen, [Je adressen](settings.md#your-addresses).

Als alleen de voornaam overeenkomt op verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als ze hetzelfde telefoonnummer of LinkedIn-profiel hebben.

Als alleen een voornaam overeenkomt met een meeting die vanuit een chat is gemaakt, of als het adres hoort bij iemand die je al kende en alleen de persoon in de chat zegt dat het diens adres is, wordt het je gevraagd. The Machine opent nooit een link om dit uit te zoeken.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit samengevoegd met de mensen die er berichten via versturen. Een werkcontact van buiten je bedrijf en een privéchat waarbij alleen een naam overeenkomt, worden niet automatisch samengevoegd. Ze worden als mogelijke combinatie getoond.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je als **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** maak je ze meteen weer allemaal ongedaan.

Wil je zelf twee mensen samenvoegen, open dan een van hen, kies **⋯**, **Zelfde persoon als…** en selecteer de ander. Op de pagina van een samengevoegde persoon staat onder **Samengevoegd vanuit** waarom de pagina's zijn samengevoegd. Met **Ongedaan maken** splits je ze weer.

## Iemand definitief verwijderen

Open op diens pagina het menu ⋯ en kies **Definitief verwijderen…** en daarna **Verwijderen**. De persoon en alles wat je Machine over diegene weet, worden verwijderd: de vermelding, adressen, opgezochte gegevens, berichten die alleen tussen jullie zijn uitgewisseld en notities over die persoon.

To-do's waarbij die persoon betrokken is, blijven staan, maar diens naam wordt verwijderd. De persoon wordt niet opnieuw toegevoegd, ook niet via een import of een to-do voor Facebook-verjaardagen met diens naam of adres. Dit kun je niet ongedaan maken.

## Niet bezorgd

Als een e-mail aan iemand niet wordt bezorgd, staat **Niet bezorgd** met de datum bij diens adres. Een ander adres van die persoon komt dan eerst te staan. Nieuwe concepten worden nooit naar dit adres verstuurd als er een ander adres bekend is. Is dit het enige adres, dan waarschuwt het verstuurscherm je, maar kun je de e-mail alsnog versturen.

Een e-mail telt als niet bezorgd als de mailserver zegt dat het adres niet bestaat, of na 3 tijdelijke fouten in een week. De melding verdwijnt als die persoon weer vanaf dat adres schrijft of als een e-mail aan dat adres wordt bezorgd.

Ook als een filter een afleverrapport verbergt, telt de e-mail als niet bezorgd. Het rapport blijft uit de Inbox en maakt geen to-do of melding aan.

Heb je vanuit dezelfde mailbox naar dezelfde persoon op twee adressen geschreven en is één e-mail niet bezorgd, dan gebruikt een herinnering het werkende adres en de e-mailthread daarvan. Ook als Mensen die adressen niet aan elkaar koppelt, [kan een nieuwe verzending tonen welk adres je moet gebruiken](follow-ups.md).

## Functietitel en foto

Bij mensen met een bedrijfsadres worden een functietitel, foto, LinkedIn-profiel en stad opgezocht, net als [organisatiegegevens](organization-data.md). Op een gehoste Machine worden alleen hun naam en bedrijfsdomein opgezocht. Voor een foto krijgt Gravatar een hash van hun werkadres, nooit het adres zelf. Zet dit uit onder Beveiliging in **Instellingen**, met **Werkcontacten opzoeken**.

Hiermee stop je ook het [webzoeken voor een eerste meeting](calendar.md#ready-for-your-meetings).

Met deze instelling stop je ook het lezen van websites vóór een eerste meeting en het webzoeken (zie [Klaargezet voor je meetings](calendar.md#ready-for-your-meetings)).

Als de gegevens zijn gevonden, toont hun pagina ook de beschrijving, sinds wanneer iemand diens huidige functie heeft en de twee functies daarvoor. Voorbereidingen gebruiken die gegevens ook. De beschrijving wordt alleen gebruikt als iemand geen eigen biografie heeft.

Je contacten worden aangevuld met gegevens die ze al hebben gelezen: een functietitel, telefoonnummer en tijdzone van Slack, een biografie en locatie van X, een kopregel en foto van LinkedIn, functietitels van Google Contacten en Salesflare, en een contactfoto van Salesflare als die dienst zelf een foto heeft. Beweeg de aanwijzer over de regel onder hun naam om de bron te zien.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functietitels en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- en Telegram-foto's van mensen komen binnen via je WhatsApp-synchronisatie en je Telegram-chatkoppeling. Per dienst worden maximaal 50 mensen per dag opgezocht, alleen als ze al in je Graph staan. WhatsApp-groepen delen die dagelijkse limiet. Als je een Facebook-verjaardagsimport opslaat, wordt de profielfoto toegevoegd van iemand die nog geen foto heeft ([Routines](routines.md)). De foto's blijven op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld met iemands gedeelde gegevens. Foto's van Google Contacten, WhatsApp, Telegram of Facebook en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Bij een import wordt je eigen rij overgeslagen.

Onder Over jou staan je adressen met de bron erbij. Wijzig ze onder Account in **Instellingen**. Kies **Mijn contactgegevens delen** om je eigen contactgegevens met een teamgenoot of vriend te delen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine in je berichten vindt, staan op iemands pagina onder **Voor jou**, met alleen de woorden waaruit de rol blijkt, zoals een functietitel. Als iemand zegt je boekhouder of klant te zijn, is dat niet genoeg. Daarvoor is ook informatie van jouw kant nodig, zoals je eigen berichten of meetings met die persoon. Je hoeft niets te bevestigen. Klopt het niet? Pas het aan met **Bewerken** op diens pagina, of met **⋯** op de regel in **Recente wijzigingen**. The Machine leert van je wijzigingen.

## Wat The Machine over iemand weet

Feiten over iemand staan op diens pagina onder **Bekend over**. De algemene feiten staan onder Leren. Met **Toevoegen** voeg je een feit toe in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** wijzig je het meteen.
- Met **Niet over deze persoon** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

## Recente wijzigingen

**Recente wijzigingen** staat ingeklapt net boven de tijdlijn van een persoon, organisatie of project. Je ziet er wat je Machine over diegene heeft gewijzigd of geleerd: een rol, waar iemand werkt, hoe twee mensen aan elkaar zijn verbonden, een feit of een projectwijziging. Elke regel vermeldt de datum en de bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet, dan kun je die meteen aanpassen via **⋯**: **Bewerken**, **Verwijderen**, **Niet over deze persoon** of **Ongedaan maken** om een project terug te zetten naar de vorige plek. Er zijn drie regels zichtbaar. Met **Meer tonen** zie je de rest.

Iemand die je Machine vandaag heeft bijgewerkt, heeft een klein bolletje in de lijst Mensen. Bovenaan staat **Vandaag 4 mensen bijgewerkt**, met hun namen erbij. Zie [De Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over diegene. Kies bij een project **Pak dit op** om het hele project als doel over te dragen waar je Machine naartoe werkt (zie [Doelen](dashboard.md)).
