---
title: Mensen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: graph.py, crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 39bca55947d5458d
---
Iedereen met wie je contact hebt, met de meest nabije contacten bovenaan. Ze komen uit je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen niemand toe tot je erop reageert. Ze staan onder Verborgen afzenders, onder de lijst. Met **Als persoon weergeven** voeg je iemand toe. Velden, tags en import werken voor alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters: zie [De Graph](graph.md).

Zoek op een naam of beschrijf wie je zoekt, bijvoorbeeld *advocaten in Londen*: zie [Zoeken](graph.md#search).

Een gedeelde inbox (info@, klantenservice, de naam van een winkel) telt voor de organisatie, niet als persoon. Ook niet nadat je ernaar hebt geschreven.

Iemand verschijnt in de lijst zodra diens naam binnenkomt. Een chat waarvan de afzender nog geen naam heeft, blijft in Inbox en wordt toegevoegd aan Mensen zodra de naam bekend is. De naam van een dienst zelf (LinkedIn, Slack) wordt nooit als naam gebruikt.

## Pagina van iemand

De link bovenaan brengt je terug naar de plek vanwaar je de pagina opende: **Inbox**, **To-do's** of **Agenda**, of **Mensen** als je de pagina vanuit de lijst Mensen opende. Dit werkt hetzelfde op een computer en op een telefoon.

Bovenaan staan hun foto, naam, functietitel, organisatie en plaats, en één regel over jullie contact, bijvoorbeeld ‘Dagelijks contact · laatst gisteren · volgende meeting di 27 okt’. Recent contact wordt weergegeven als ‘zojuist’, ‘3 uur geleden’, ‘gisteren’ of ‘3 dagen geleden’. Ouder contact wordt als datum weergegeven. Beweeg de aanwijzer erover om de exacte datum te zien. Daaronder vind je:

- **Contact**: hun telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of een bericht te sturen, of kies **Kopiëren**. Hun **Verjaardag** staat hier ook, met de bron erbij (Google Contacts, Google Calendar, Facebook, je notities of jij): zie [De Graph](graph.md#birthday).
- **Met jou**: wat ze voor je zijn, een werk- of privécontact, en je familie of Fleet, met **Bekijk in Fleet**.
- **Network** (onder **Met jou**): als er geen Machine wordt gevonden, kun je met **Uitnodigen voor The Machine** een uitnodiging opstellen. Op een telefoon staat de uitnodigingsknop onder de status.
- **Documenten**: de Google Docs- en Word-bestanden die ze bezitten of het laatst hebben bewerkt, met de nieuwste bovenaan. Zie [Documenten](docs.md#on-people-and-projects).
- **Ook op**: de andere plekken waar je met ze praat. **Slack** opent hun profiel in Slack of jullie nieuwste Slack-thread.
- De **Mensen** en **Projecten** waar ze deel van uitmaken, **Open tussen jullie** (beloftes over en weer, met **Als gedaan markeren** en **Laten vallen**) en hun **Tijdlijn**.

Adressen en chats worden vanzelf aan elkaar gekoppeld wanneer duidelijk is dat ze bij dezelfde persoon horen, bijvoorbeeld een werkmail met hun eigen adres in Cc. Ook als iemand met wie je chat een gesprek boekt via de link die je hebt gestuurd, en hun bedrijf of achternaam overeenkomt.

Als er staat **Deze pagina kan niet worden geladen.**, tik je op **Opnieuw proberen**. Blijft de melding staan, open dan **Help** en kies **Een bug melden**.

## Samenvatting

Bovenaan de pagina van iemand staan een paar korte regels over wat is besloten, gevraagd, gepland of beloofd, met alle namen erbij. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert elke regel eerst. Meestal gebeurt dat één keer per dag. Verandert er iets aan een kwestie, zoals een nieuwe deadline of een ingetrokken verzoek, dan gebeurt het binnen een paar uur.

Een vage regel wordt weggelaten. Is er niets concreets te melden, dan is er geen samenvatting. Elke regel linkt naar de bron. Berichten van dezelfde dag delen één datum met het aantal berichten erbij en worden samen geopend.

Kies **Bewerken** om de tekst aan te passen. Als er nieuws is, toont The Machine een **Voorgestelde update** met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de tekst weer aan The Machine.

Meetingvoorbereidingen gebruiken de samenvatting, maar alleen de regels van de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team kan hem niet zien.

## Tijdlijn

Elke pagina van een persoon en organisatie heeft een tijdlijn, met de nieuwste items bovenaan: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectupdates. Met de filters bovenaan kies je één bron tegelijk. **Meer tonen** laadt oudere items.

Meetings die nog moeten plaatsvinden staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. Met **Alles wat eraan komt tonen** zie je de rest. Een meeting toont wie erbij was, elke persoon één keer. Bij een meeting met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn van jou. De Graph van je team toont alleen wat volgens je deelregels zichtbaar is. Kies op een pagina **Team** boven de tijdlijn om te zien wat teamgenoten hebben gedeeld. Bij elk item staat van wie het komt. Met **Van mij** zie je alleen je eigen items.

### Reageren vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden, wordt geopend als chat zelf, vanuit de tijdlijn, Zoeken, Inbox of een to-do. Onderaan staat het invoerveld. Je antwoord gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en vergelijkbare diensten.

Een e-mail waarop je kunt antwoorden, wordt geopend als thread, met het nieuwste bericht open. Daaronder staan **Antwoorden**, **Allen beantwoorden** en **Doorsturen**. Je antwoord komt in die thread, met **Aan** en **Onderwerp** al ingevuld.

Een e-mailthread toont het onderwerp groot bovenaan en elk bericht als kaart, met het nieuwste bovenaan het scherm. Oudere berichten worden ingeklapt tot één regel. Tik op een regel om het bericht te openen. Ongelezen berichten blijven open. Bij een lange thread worden het eerste en laatste bericht getoond. Klik op **meer berichten** om de rest te zien. Tik op **aan …** onder een afzender om Van, Aan, Cc en de datum te zien. Bijlagen staan als kaarten die je kunt openen of downloaden.

Tik op de naam, foto of lege ruimte in de kop van een chat of e-mail om **Gespreksinformatie** te openen. Je vindt deze ook onder **Meer opties** (⋮). Op een touchscreen licht alleen de knop waarop je drukt kort op.

In Inbox op een breed scherm opent Gespreksinformatie naast het gesprek. Op een telefoon opent die op een apart scherm. Scrol omlaag om de volgende onderdelen te zien.

In Gespreksinformatie zie je met wie het gesprek is, hun nummer of adres en het kanaal, **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (**Voltooide tonen** voor afgeronde to-do's), foto's, bestanden, links, mensen en organisaties met hun domeinen.

Items met een Graph-profiel openen hun eigen pagina. Met Terug ga je terug naar het gesprek en eventuele informatie die je hebt geopend.

Een groep, kanaal of e-mail aan meerdere mensen toont bovenaan de eigen naam, zoals een Slack-kanaal als #naam. WhatsApp- en Telegram-groepen tonen hun eigen foto als die beschikbaar is. Gespreksinformatie toont eerst de mensen van wie berichten zijn gezien, met de nieuwste bovenaan. Daarna volgen de overige leden die de dienst vermeldt, op naam. Bij elk bericht staat de foto of de initialen van de afzender.

Klik of tik in Inbox op een rij, of druk erop op Enter, om het item op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met Omhoog en Omlaag ga je tussen gesprekken. Als je niet kunt antwoorden, staat onderaan waarom.

Typ in een [Slack-kanaal of groeps-DM](slack.md#what-it-can-send) in het invoerveld om een bericht in het gesprek te plaatsen, of kies **Reageren in thread** bij een bericht. Sluit je threadantwoord met **×** om terug te gaan naar het kanaal. Je bericht verschijnt onderaan nadat je op **Versturen** drukt.

Bij WhatsApp-berichten zie je [vinkjes naast de tijd](whatsapp.md#what-it-reads) als de status bekend is. Andere apps tonen deze vinkjes niet.

In Inbox met twee panelen staan de e-mailthread en het antwoord in het midden van het gesprekspaneel. Is er genoeg ruimte voor drie kolommen, dan blijft **Gespreksinformatie** rechts zichtbaar en staat die dus niet in het menu **⋮**. In een gesprek dat in een eigen venster is geopend, staat **Gespreksinformatie** wel in het menu.

Komt de enige bekende naam uit het deel van een e-mailadres vóór de @, dan tonen Inbox, de kop van het gesprek en **Gespreksinformatie** het volledige adres. Een weergavenaam van de bron of een bekende naam in de Graph wordt nog steeds als naam getoond.

Klik op de naam of foto van een afzender boven een chatbericht, een naam in een e-mailkop of **Gespreksinformatie**, of een @-vermelding die The Machine herkent. Als er een profiel is, wordt dat in de Graph geopend. Ga terug om verder te lezen waar je was gebleven.

Heeft iemand geen profiel, dan opent de naam een menu met hun adres of nummer, als dat beschikbaar is. **Bericht** opent een bestaande één-op-één-chat vanuit hetzelfde account, ook als die niet in de huidige Inbox-lijst staat. **Nieuwe to-do** maakt een to-do met hun naam. Druk op Enter of Spatie terwijl de naam is geselecteerd om de eerste actie te kiezen. Druk op Escape om het menu te sluiten.

Als je Machine traag is of opnieuw opstart, verschijnt de naam van het gesprek meteen met Laden…. Als het gesprek niet bereikbaar is, staat er **Opnieuw proberen**.

Een chat ziet eruit als in een chatapp. Bovenaan staan de foto of initialen van de persoon met het pictogram van de app, hun naam en daaronder de app. Het gesprek vult het scherm, met de nieuwste berichten onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon maakt Enter een nieuwe regel en verschijnt het toetsenbord pas als je op het veld tikt.

Chats blijven bij het nieuwste bericht terwijl foto's worden geladen. Als je oudere berichten leest wanneer er iets binnenkomt, kies dan **Nieuwe berichten** om naar onderaan te gaan.

Op een telefoon wordt een bericht op een apart scherm geopend. Tik op de pijl linksboven of gebruik de terugknop van je telefoon om terug te gaan naar de lijst, op de plek waar je die hebt verlaten.

Een e-mailantwoord ziet eruit als in Gmail. Druk op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. De cursor staat dan in je tekst. Met het pictogram vóór de namen wissel je tussen de drie opties. Kies **Van** als je meer dan één adres hebt. Met de pijl naast **Aan** toon je Bcc en het onderwerp. Tik op een naam om het adres te zien, of op de × om de naam te verwijderen. Je handtekening en de geciteerde e-mail staan onder je tekst, achter **•••**.

Op een computer opent het antwoord als kaart onder het laatste bericht. De thread blijft erboven staan en je foto staat naast het antwoord. De namen staan op één regel. Klik erop om Aan, Cc en Bcc te wijzigen.

Met het menu aan het begin wissel je tussen Antwoorden, Allen beantwoorden en Doorsturen. Het menu bevat ook **Onderwerp bewerken** en **Openen in apart venster**. Daarmee open je het antwoord over het hele venster.

Druk op Ctrl+Enter of ⌘Enter om te versturen. Met Esc sluit je de kaart en bewaar je wat je hebt geschreven als concept. Met het prullenbakpictogram verwijder je het concept; enkele seconden lang kun je dit met **Ongedaan maken** terugdraaien.

Op een telefoon, of nadat je **Openen in apart venster** kiest, brengt de pijl Terug je terug naar de thread. Je tekst blijft als concept aan het einde staan. Kies **Concept verwijderen** onder ⋮ om het te verwijderen.

Druk op de paperclip om een bestand te versturen: in het WhatsApp- of Intercom-invoerveld, of bovenaan een e-mailantwoord. Op een telefoon maakt de camera ernaast een foto. In een chat verdwijnt die even terwijl je typt. Je kunt bestanden versturen via WhatsApp, Intercom en e-mail. In andere chats kun je alleen tekst versturen. Elk bestand verschijnt boven het invoerveld, met een × om het te verwijderen.

WhatsApp verstuurt één bestand per bericht. De tekst die je typt, komt eronder te staan. Een e-mail- of Intercom-antwoord kan maximaal vijf bestanden bevatten en moet ook tekst bevatten.

Druk onder een e-mailthread op **Doorsturen** om de e-mail naar iemand anders te sturen. De e-mail wordt als nieuw bericht verstuurd, niet in de thread. De e-mail en bijlagen staan onder je tekst. Verwijder een bijlage met de ×.

Druk op het sterretje (**Maak een concept voor me**) om een concept te laten opstellen dat je kunt aanpassen. Er wordt niets verstuurd tot je op versturen drukt. Het menu **⋮** rechtsboven bevat **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, staan **Gespreksinformatie** en **Openen in** ook in dat menu.

In Inbox en in een gespreksvenster wordt **Gespreksinformatie** aangeduid met een omcirkelde i. Buiten Inbox biedt het menu **⋮** ook **Openen in Inbox** als het gesprek in Inbox staat. Zo open je daar hetzelfde bericht. Met de terugknop van je browser ga je terug naar de pagina vanwaar je het gesprek opende.

Als je vanuit het gesprek iemands profiel opent, brengt Terug je terug naar hetzelfde gesprek, op de plek waar je aan het lezen was.

Zodra je op de knop drukt, staat er **Versturen…**. Het gesprek blijft open en je bericht verschijnt onderaan. Kies **Annuleren** naast **Wacht op versturen** om [het versturen te stoppen](inbox.md#open-and-reply). Bij een mislukte verzending staat er **Niet verstuurd**. Druk op **Opnieuw proberen** om het nog eens te proberen. Een verstuurd antwoord blijft in het gesprek staan, ook voordat de app zelf ermee is gesynchroniseerd.

Open je het gesprek vanuit een [to-do](cards.md), dan telt het verstuurde antwoord mee voor die to-do. Een herinnering zet de to-do terug op **Wacht op anderen**. Moet je Machine nog lezen wat het antwoord heeft opgeleverd, dan staat bij de to-do dat het antwoord is verstuurd en dat wordt gecontroleerd wat er nog moet gebeuren.

Als je het venster sluit zonder te versturen, wordt je tekst bewaard voor de volgende keer. Kon een antwoord niet worden opgeslagen nadat je naar een ander gesprek bent gegaan, dan krijg je een melding dat het niet is verstuurd. Open het oorspronkelijke gesprek om je concept terug te vinden.

Een verstuurd antwoord verschijnt in Activiteit, net als elk ander bericht dat je verstuurt. Is **Later versturen** of een doorgestuurd bericht opgeslagen maar niet in de wachtrij gezet, dan wacht het in een to-do zodat je het daar kunt versturen.

**Antwoorden** wordt alleen getoond als The Machine het antwoord kan versturen. Meetings, meldingen en berichten die teamgenoten met je delen, hebben deze optie niet.

## Werk en privé

De tabbladen **Werk** en **Privé** tonen mensen op basis van hun Type, dat op hun pagina staat. Je eigen keuze (**Bewerken**) heeft voorrang. Anders worden je familie en vrienden, en mensen die familie of vrienden van je zijn (een vrouw, een vader), als privécontacten ingedeeld, ongeacht het adres waarmee ze schrijven. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Kies **Nieuwe persoon** bovenaan Mensen of **+** in de bovenbalk op een telefoon. Vul een naam in, en een e-mailadres en organisatie als je die weet. Staat iemand met die gegevens al in je Graph, dan toont het formulier die persoon bovenaan, zodat je die bestaande pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt, blijft staan, ook als er nog geen berichten zijn. Hun eerste bericht wordt aan hun profiel toegevoegd.

## Iemand bewerken

Met **Bewerken** bovenaan hun pagina kun je hun naam, functietitel, organisatie, locatie, LinkedIn-profiel, telefoonnummers, e-mailadressen, relatie tot jou en het type Werk of Privé wijzigen. Het veld **Notities** is voor informatie die je wilt onthouden. Notities blijven behouden bij het samenvoegen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Op een computer wordt een lange naam in de bewerkingskop afgekort met een ellipsis als die niet past. Beweeg de aanwijzer erover of kijk in het veld **Naam** om de volledige naam te zien.

De bewerkingsvelden gebruiken de volledige breedte van de pagina. Bij telefoon- en e-mailvelden is ruimte voor een verwijderknop.

In **Contact** toont de LinkedIn-link hun openbare gebruikersnaam als die beschikbaar is. Anders staat er **LinkedIn-profiel**. Beide openen het opgeslagen profiel.

Je wijzigingen blijven bewaard, ook als hun gegevens opnieuw worden opgezocht en na **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam wist, wordt de naam uit hun berichten weer ingevuld.

Klik op hun foto om die te wijzigen: kies **Afbeelding uploaden**, selecteer een foto die voor hen is gevonden of kies **Foto verwijderen**. Snijd de foto bij voordat je hem opslaat: versleep hem in de cirkel en zoom in met de schuifregelaar, het muiswiel of een knijpbeweging. Zoom uit tot de hele foto past. Grote telefoonfoto's worden automatisch verkleind en rechtop gezet. Met **Opslaan** wordt de nieuwe foto overal meteen bijgewerkt. De foto blijft op je Machine.

## Twee mensen samenvoegen

Als twee mensen misschien dezelfde persoon zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Mensen staat hoeveel mogelijke dubbelen er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief al hun berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze definitief apart. Je keuze wordt even bij het paar getoond, waarna het uit de lijst verdwijnt. De lijst verdwijnt zodra er niets meer te controleren is.

Iemand met een adres dat alleen lijkt op een adres dat je kent, zoals acme-corp.example tegenover acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om mensen van twee verschillende domeinen samen te voegen, want iedereen kan dezelfde naam gebruiken. Twee adressen op verschillende domeinen worden alleen als mogelijke match voorgesteld als er nog iets overeenkomt, zoals dezelfde mensen of een klein project. Bij alleen een voornaam (zoals ‘Sam’ en ‘Sam Lee’) is meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt met een adres dat niet van jou is, wordt nooit voorgesteld als dezelfde persoon. Voeg in plaats daarvan je andere adressen toe onder Instellingen, [Je adressen](settings.md#your-addresses).

Als alleen een voornaam overeenkomt op verschillende domeinen, zoals ‘Sam’ en ‘Sam Lee’, worden ze alleen voorgesteld als hetzelfde telefoonnummer of LinkedIn-profiel wordt gebruikt.

Als alleen een voornaam overeenkomt met iemand uit een meeting die vanuit een chat is aangemaakt, of als het adres van iemand is die je al kende en alleen de persoon in de chat zegt dat het adres van hen is, wordt het je gevraagd. The Machine opent nooit een link om dit uit te zoeken.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit gekoppeld aan de mensen die er berichten via versturen. Een werkcontact van buiten je bedrijf en een privéchat met alleen een naam gemeen worden niet vanzelf samengevoegd. Ze worden als mogelijke match voorgelegd.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je als **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** maak je alle samenvoegingen meteen ongedaan.

Wil je zelf twee mensen samenvoegen, open dan een van hen en kies **⋯**, **Zelfde persoon als…** en de andere persoon. Op de pagina van de samengevoegde persoon staat onder **Samengevoegd vanuit** waarom ze zijn samengevoegd. Met **Ongedaan maken** splits je ze weer.

## Iemand definitief verwijderen

Open op hun pagina het menu ⋯ en kies **Definitief verwijderen…** en daarna **Verwijderen**. De persoon en alles wat je Machine over hen weet, worden verwijderd: hun profiel, adressen, opgezochte gegevens, berichten die alleen tussen jullie zijn verstuurd en notities over hen.

To-do's waarbij ze betrokken zijn, blijven staan, maar hun naam wordt verwijderd. Ze worden niet opnieuw toegevoegd, ook niet via een import of een Facebook-verjaardagsto-do met hun naam of adres. Je kunt dit niet ongedaan maken.

## Teruggestuurd

Als een e-mail aan iemand wordt teruggestuurd, staat bij hun adres **Teruggestuurd**, met de datum. Een ander adres van die persoon staat dan bovenaan. Nieuwe concepten worden nooit naar dat adres gestuurd als er een ander adres bekend is. Is dit hun enige adres, dan waarschuwt het verzendscherm je, maar je kunt de e-mail nog steeds versturen.

Een teruggestuurde e-mail telt mee wanneer de mailserver zegt dat het adres niet bestaat, of na 3 tijdelijke fouten verspreid over een week. De melding verdwijnt als die persoon weer vanaf dat adres schrijft of als een e-mail naar dat adres wordt bezorgd.

Ook als een filter een bezorgingsrapport verbergt, telt de teruggestuurde e-mail nog steeds mee. Het rapport blijft uit Inbox en maakt geen to-do of melding aan.

Heb je dezelfde persoon vanuit dezelfde mailbox op twee adressen gemaild en wordt één e-mail teruggestuurd, dan gebruikt een vervolgbericht het werkende adres en de bijbehorende e-mailthread. Zelfs als Mensen die adressen niet koppelt, [kan bij opnieuw versturen worden getoond welk adres je moet gebruiken](follow-ups.md).

## Functietitel en foto

Mensen met een zakelijk adres krijgen een functietitel, foto, LinkedIn-profiel en plaats. Die worden opgezocht, net als [organisatiegegevens](organization-data.md). Op een gehoste Machine worden alleen hun naam en bedrijfsdomein opgezocht. Voor een foto krijgt Gravatar een hash van hun werkadres, nooit het adres zelf. Zet dit uit onder **Instellingen**, bij Beveiliging: **Werkcontacten opzoeken**.

Dit schakelt ook de [zoekopdracht op internet vóór een eerste meeting](calendar.md#ready-for-your-meetings) uit.

Deze instelling schakelt ook het lezen van websites vóór een eerste meeting en de zoekopdracht op internet uit (zie [Klaar voor je meetings](calendar.md#ready-for-your-meetings)).

Als de gegevens zijn gevonden, toont hun pagina ook hun biografie, hoelang ze hun huidige functie al hebben en de twee functies daarvoor. De voorbereidingen gebruiken die informatie ook. De biografie wordt alleen gebruikt als ze zelf geen biografie hebben.

Je contacten worden aangevuld met informatie die ze al hebben gedeeld: een functietitel, telefoonnummer en tijdzone uit Slack, een biografie en plaats uit X, een kopregel en foto van LinkedIn, functietitels uit Google Contacts en Salesflare, en een contactfoto van Salesflare als Salesflare die zelf heeft. Beweeg de aanwijzer over de regel onder hun naam om te zien waar de informatie vandaan komt.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functietitels en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- en Telegram-foto's van mensen komen binnen via je WhatsApp-synchronisatie en de verbinding met je Telegram-chats: maximaal 50 opzoekingen per dag per dienst, alleen voor mensen die al in je Graph staan. WhatsApp-groepen delen die dagelijkse limiet. Bij het importeren van verjaardagen van Facebook wordt de profielfoto toegevoegd van iemand die nog geen foto heeft, zodra je die opslaat ([Routines](routines.md)). De foto's blijven op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld met het profiel van die persoon. Foto's uit Google Contacts, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Bij een import wordt je eigen rij overgeslagen.

In Over jou staan je adressen en waar ze vandaan komen. Je kunt ze wijzigen onder **Instellingen**, bij Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens met een teamgenoot of vriend te delen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine in je berichten herkent, staan op hun pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een functietitel. Iemand die zegt je boekhouder of klant te zijn, is niet genoeg. Daarvoor is ook informatie van jouw kant nodig, zoals je eigen berichten of meetings met die persoon. Je hoeft dit niet zelf te bevestigen. Klopt er iets niet? Pas het aan met **Bewerken** op hun pagina of met **⋯** bij de regel onder **Recente wijzigingen**. Je Machine leert van je aanpassingen.

## Wat je Machine over iemand weet

Feiten over iemand staan op hun pagina onder **Bekend over**. Bij Leren staan de algemene feiten. Met **Toevoegen** voeg je een feit toe in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** pas je het direct aan.
- Met **Niet over** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** haal je het overal weg.

## Recente wijzigingen

Onder **Recente wijzigingen**, ingeklapt net boven de tijdlijn van een persoon, organisatie of project, staan dingen die je Machine aan hen heeft gewijzigd of over hen heeft geleerd: een rol, waar ze werken, hoe twee mensen verwant zijn, een feit of een projectupdate. Bij elke regel staan de datum en bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet, dan kun je die meteen aanpassen met **⋯**: **Bewerken**, **Verwijderen**, **Niet over** of **Ongedaan maken** om een project terug te zetten naar de vorige plek. Je ziet drie regels. Met **Meer tonen** zie je de rest.

Iemand die je Machine vandaag heeft bijgewerkt, heeft een kleine stip in de lijst Mensen. Bovenaan de lijst staan ook de namen bij **Vandaag 4 mensen bijgewerkt**. Zie [De Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over die persoon, organisatie of dat project. Kies bij een project **Pak dit op** om het hele project als doel over te dragen waar je Machine naartoe werkt (zie [Doelen](dashboard.md)).
