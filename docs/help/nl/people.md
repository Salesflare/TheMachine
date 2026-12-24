---
title: Mensen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: machine/graph/core.py, machine/people/crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: bcce58e2784dc22c
---
Iedereen met wie je contact hebt, eerst de mensen met wie je het meest contact hebt, uit je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen pas iemand toe als je terugschrijft. Ze staan onder Verborgen afzenders, onderaan de lijst. Met Als persoon weergeven voeg je iemand toe. Velden, tags en importeren werken in alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters: zie [Graph](graph.md).

Zoek op een naam of beschrijf wie je zoekt, bijvoorbeeld *advocaten in Londen*: zie [Zoeken](graph.md#search).

Een gedeelde inbox (info@, klantenservice of de naam van een winkel) hoort bij de organisatie, niet bij een persoon, ook niet nadat je ernaar hebt geschreven.

Iemand verschijnt in de lijst zodra diens naam bekend is. Een chat waarvan de afzender nog geen naam heeft, blijft in Inbox staan en komt bij Mensen zodra de naam bekend is. De naam van een dienst, zoals LinkedIn of Slack, wordt nooit als hun naam gebruikt.

## Pagina van iemand

De link bovenaan brengt je terug naar de plek waar je de pagina hebt geopend: **Inbox**, **To-do's** of **Agenda**, of **Mensen** als je de pagina vanuit de lijst Mensen hebt geopend. Dit werkt hetzelfde op een computer en op een telefoon.

Bovenaan staan hun foto, naam, titel, organisatie en locatie, met één regel over jullie contact ("Dagelijks contact · laatst contact gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als bijvoorbeeld "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Ouder contact wordt als datum weergegeven. Beweeg de muisaanwijzer erover voor de exacte datum. Daaronder staat:

- **Contact**: hun telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of te schrijven, of kies **Kopiëren**. Hun **Verjaardag** staat hier ook, met de bron erbij (Google Contacten, Google Calendar, Facebook, je notities of jij): zie [Graph](graph.md#birthday).
- **Met jou**: wat ze voor je zijn, als Werk- of Privécontact, en je Familie of Fleet, met **Bekijk in Fleet**.
- **Network** (onder **Met jou**): als er geen Machine wordt gevonden, kun je met **Uitnodigen voor The Machine** een uitnodiging opstellen. Op een telefoon staat de uitnodigingsknop onder de status.
- **Documenten**: de Google Docs- en Word-bestanden die ze bezitten of het laatst hebben bewerkt, nieuwste eerst. Zie [Documenten](docs.md#on-people-and-projects).
- **Ook op**: de andere plekken waar je met ze praat. **Slack** opent ze in Slack of opent je nieuwste Slack-thread met ze.
- De **Mensen** en **Projecten** waar ze bij horen, **Open tussen jullie** (beloftes over en weer, met **Als gedaan markeren** en **Laten vallen**) en hun **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd als duidelijk is dat ze bij dezelfde persoon horen, bijvoorbeeld een werkadres met hun eigen adres in de CC. Dat gebeurt ook als iemand met wie je chat een afspraak boekt via de link die je stuurde, en diens bedrijf of achternaam overeenkomt.

Als er **Deze pagina kan niet worden geladen.** staat, tik je op **Opnieuw proberen**. Blijft de melding staan, open dan **Help** en daarna **Een bug melden**.

## Samenvatting

Bovenaan iemands pagina staan een paar korte regels over wat er is besloten, gevraagd, gepland of beloofd, met alle namen erbij. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert elke regel eerst. Meestal gebeurt dat eenmaal per dag. Als er iets verandert in een kwestie met die persoon, bijvoorbeeld een nieuwe deadline of een ingetrokken verzoek, gebeurt het binnen een paar uur.

Een vage regel wordt weggelaten. Als er niets concreets te melden is, verschijnt er geen samenvatting. Elke regel verwijst naar de bron: berichten van één dag delen één datum met het aantal berichten erbij, en kunnen samen worden geopend.

Kies **Bewerken** om de tekst aan te passen. Als er nieuws is, toont The Machine een **Voorgestelde update** met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de tekst weer uit handen.

De voorbereidingen voor meetings gebruiken deze samenvatting, alleen de regels aan de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team kan die niet zien.

## Tijdlijn

Elke pagina van een persoon of organisatie heeft een tijdlijn, met het nieuwste bovenaan: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectupdates. Met de filters bovenaan toon je één bron tegelijk. Met **Meer tonen** laad je oudere items.

Aankomende meetings staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting staat wie erbij was, elke persoon één keer. Bij meetings met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn van jou: de Graph van je team toont alleen wat volgens je deelinstellingen is toegestaan. Op een pagina voegt **Team** boven de tijdlijn toe wat teamgenoten hebben gedeeld, met bij elk item de naam van degene die het heeft gedeeld. **Van mij** toont alleen jouw items.

### Reageren vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden, opent als chat zelf vanuit de tijdlijn, Zoeken, Inbox of een to-do, met het invoerveld onderaan. Een antwoord op een chat gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en vergelijkbare apps.

Een e-mail waarop je kunt antwoorden, opent als thread, met het nieuwste bericht open. Daaronder staan **Antwoorden**, **Allen beantwoorden** en **Doorsturen**. Je antwoord komt in die thread te staan, met **Aan** en **Onderwerp** ingevuld.

Bovenaan een e-mailthread staat het onderwerp groot. Elk bericht staat op een kaart, met het nieuwste bovenaan het scherm. Oudere berichten zijn samengevouwen tot één regel. Tik op een bericht om het te openen. Ongelezen berichten blijven open. Bij een lange thread worden het eerste en laatste bericht getoond. Klik op **meer berichten** voor de rest. Tik op **aan …** onder een afzender om Van, Aan, Cc en de datum te zien. Bijlagen staan op kaarten die je kunt openen of downloaden.

Tik op de naam, foto of lege ruimte in de kop van een chat of e-mail om **Gespreksinformatie** te openen. Je vindt dit ook onder **Meer opties** (⋮). Op een touchscreen wordt alleen de knop waarop je drukt kort gemarkeerd.

In Inbox op een breed scherm opent Gespreksinformatie naast het gesprek. Op een telefoon opent het als een apart scherm. Scrol omlaag om de volgende onderdelen te bekijken.

Gespreksinformatie toont met wie je het gesprek voert, hun nummer of adres en het kanaal, **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (**Voltooide tonen** voor afgeronde to-do's), foto's, bestanden, links, mensen en organisaties met hun domeinen.

Items met een Graph-profiel openen hun eigen pagina. Met Terug ga je terug naar het gesprek en alle informatie die je hebt geopend.

Een groep, kanaal of e-mail aan meerdere mensen toont bovenaan de eigen naam, zoals een Slack-kanaal als #name. WhatsApp- en Telegram-groepen tonen hun eigen foto als die beschikbaar is. Gespreksinformatie toont de mensen van wie berichten zijn gezien, nieuwste eerst, gevolgd door de andere leden die de dienst vermeldt, op naam. Bij elk bericht staat de foto of de initialen van de afzender.

Klik of tik in Inbox op een rij, of druk op Enter terwijl je die rij selecteert, om het gesprek op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met Omhoog en Omlaag ga je naar een ander gesprek. Als je niet kunt antwoorden, staat onderaan waarom.

Typ in een [Slack-kanaal of groeps-DM](slack.md#what-it-can-send) in het invoerveld om iets in het gesprek te plaatsen, of kies **Reageren in thread** bij een bericht. Sluit het antwoord in de thread met **×** om terug te gaan naar het kanaal. Je bericht verschijnt onderaan nadat je op **Versturen** drukt.

Bij WhatsApp-berichten zie je [vinkjes naast de tijd](whatsapp.md#what-it-reads) als de status bekend is. Andere apps tonen deze vinkjes niet.

In Inbox met een zij-aan-zijindeling staan de e-mailthread en het antwoord in het midden van het gespreksvenster. Als er genoeg ruimte is voor drie kolommen, blijft **Gespreksinformatie** rechts zichtbaar en staat die dus niet in het menu **⋮**. In een gesprek dat in een eigen venster is geopend, staat **Gespreksinformatie** nog wel in het menu.

Als alleen het deel van een e-mailadres vóór de @ als naam bekend is, toont Inbox, de kop van het gesprek en **Gespreksinformatie** het volledige adres. Een weergavenaam uit de bron of een bekende naam in de Graph blijft als naam staan.

Klik op de naam of foto van een afzender boven een chatbericht, op een naam in de kop van een e-mail of in **Gespreksinformatie**, of op een @vermelding die The Machine herkent. Als er een profiel is, opent dat in de Graph. Ga terug om verder te lezen waar je was gebleven.

Als er geen profiel is, opent de naam een menu met het adres of nummer, indien beschikbaar. Met **Bericht** open je een bestaand één-op-ééngesprek vanuit hetzelfde account, ook als het niet in de huidige lijst van Inbox staat. Met **Nieuwe to-do** maak je een to-do met hun naam. Als je op Enter of de spatiebalk drukt terwijl de naam geselecteerd is, komt de eerste actie in focus. Druk op Escape om het menu te sluiten.

Als je Machine traag is of opnieuw opstart, verschijnt de naam van het gesprek meteen met Bezig met laden… en zie je **Opnieuw proberen** als het gesprek niet bereikbaar is.

Een chat ziet eruit als een chatapp. Bovenaan staan de foto of initialen van de persoon met het apppictogram, hun naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon voegt Enter een nieuwe regel toe. Het toetsenbord verschijnt pas als je op het veld tikt.

Chats blijven bij het nieuwste bericht terwijl foto's laden. Als je oudere berichten leest wanneer er iets binnenkomt, kies je **Nieuwe berichten** om naar onderaan te gaan.

Op een telefoon wordt een bericht op een eigen scherm geopend. Tik linksboven op de pijl Terug of gebruik de Terug-knop van je telefoon om terug te gaan naar de lijst waar je was.

Een e-mailantwoord ziet eruit als in Gmail. Druk op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. De cursor staat dan in je tekst. Met het pictogram vóór de namen wissel je tussen de drie opties. Kies **Van** als je meerdere adressen hebt. Met de pijl naast **Aan** toon je Bcc en het onderwerp. Tik op een naam om het adres te zien of op de × om de naam te verwijderen. Je handtekening en de geciteerde e-mail staan onder je tekst, achter **•••**.

Op een computer opent het antwoord als kaart onder het laatste bericht, met de thread erboven en je foto ernaast. De namen staan op één regel. Klik erop om Aan, Cc en Bcc aan te passen.

Met het menu aan het begin wissel je tussen Antwoorden, Allen beantwoorden en Doorsturen. Je vindt er ook **Onderwerp bewerken** en **Openen in apart venster**, waarmee het antwoord in het hele venster wordt geopend.

Druk op Ctrl+Enter of ⌘Enter om te versturen. Met Esc sluit je de kaart en bewaar je je tekst als concept. Met het prullenbakpictogram verwijder je het concept. Je kunt dit enkele seconden ongedaan maken met **Ongedaan maken**.

Op een telefoon, of nadat je **Openen in apart venster** hebt gekozen, brengt de pijl Terug je terug naar de thread. Je tekst blijft als concept onderaan staan. Kies **Concept verwijderen** onder ⋮ om het te verwijderen.

Druk op de paperclip om een bestand te versturen: in het WhatsApp- of Intercom-invoerveld, of bovenaan een e-mailantwoord. Op een telefoon maakt de camera ernaast een foto. In een chat maakt de camera plaats terwijl je typt. Je kunt bestanden versturen via WhatsApp, Intercom en e-mail. In andere chats kun je alleen tekst versturen. Elk bestand staat boven het invoerveld met een × waarmee je het verwijdert.

WhatsApp staat één bestand per bericht toe. Je tekst komt eronder. Bij e-mail- en Intercom-antwoorden kun je maximaal vijf bestanden toevoegen en moet je ook tekst typen.

Druk onder een e-mailthread op **Doorsturen** om de e-mail naar iemand anders te sturen. De e-mail wordt als een nieuwe e-mail verstuurd, niet in de thread, met de e-mail en bijlagen onder je tekst. Verwijder een bijlage met de ×.

Druk op de sterretjes (**Maak een concept voor me**) om een concept te laten maken dat je kunt aanpassen. Er wordt niets verstuurd totdat je op versturen drukt. Het menu **⋮** rechtsboven bevat **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, staan daar ook **Gespreksinformatie** en **Openen in**.

In Inbox en in een gespreksvenster wordt **Gespreksinformatie** aangegeven met een omcirkelde i. Buiten Inbox biedt het menu **⋮** ook **Openen in Inbox** als het gesprek in Inbox staat. Daarmee open je daar hetzelfde bericht. Met de knop Terug van je browser ga je terug naar de pagina waar je het gesprek vandaan hebt geopend.

Als je vanuit dat gesprek iemands profiel opent, brengt Terug je terug naar hetzelfde gesprek en blijf je op dezelfde plek verder lezen.

De knop toont **Versturen…** zodra je erop drukt. Het gesprek blijft open en je bericht verschijnt onderaan. Kies **Annuleren** naast **Wacht op versturen** om [het versturen te stoppen](inbox.md#open-and-reply). Bij een mislukte verzending staat er **Niet verstuurd**. Druk op **Opnieuw proberen** om het opnieuw te proberen. Een verstuurd antwoord blijft in het gesprek staan, ook voordat de app zelf is gesynchroniseerd.

Als je het gesprek opent vanuit een [to-do](cards.md), telt het verstuurde antwoord mee voor die to-do. Een herinnering zet die terug op **Wacht op anderen**. Als je Machine moet lezen wat het antwoord heeft opgeleverd, laat de to-do zien dat het antwoord is verstuurd en dat je Machine controleert wat er nog moet gebeuren.

Als je het venster sluit zonder iets te versturen, blijft je tekst bewaard voor de volgende keer. Als een antwoord niet kon worden opgeslagen nadat je van gesprek wisselde, staat er een melding dat het niet is verstuurd. Open het oorspronkelijke gesprek om je concept terug te vinden.

Een verstuurd antwoord staat in Activiteit, net als elk ander bericht dat je verstuurt. Als **Later versturen** of een doorgestuurd bericht is opgeslagen maar niet kon worden ingepland, komt het in een to-do te staan. Van daaruit kun je het versturen.

**Antwoorden** wordt alleen getoond als The Machine het antwoord kan versturen. Meetings, meldingen en gedeelde berichten van teamgenoten hebben deze optie niet.

## Werk en Privé

Op de tabbladen **Werk** en **Privé** staan mensen op basis van hun Type, dat op hun pagina staat. Jouw eigen keuze (**Bewerken**) gaat voor. Anders zijn je Familie en vrienden, en familie of vrienden voor jou (een vrouw, een vader), Privé, ongeacht vanaf welk adres ze schrijven. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Kies **Nieuwe persoon** bovenaan Mensen, of **+** in de bovenbalk op een telefoon. Vul een naam in en eventueel een e-mailadres en organisatie. Als iemand in je Graph al op die persoon lijkt, toont het formulier diegene bovenaan, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt blijft staan, ook als er nog geen berichten zijn. Hun eerste bericht wordt aan hen gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan hun pagina kun je hun naam, titel, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen wijzigen, net als wat ze voor je zijn en of het een werk- of privécontact is. Het veld **Notities** is bedoeld voor dingen die je wilt onthouden. Notities blijven behouden bij samenvoegen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Op een computer wordt een lange naam in de kop van het bewerkingsscherm afgekapt met een ellips als die niet past. Beweeg de muisaanwijzer erover of bekijk het veld **Naam** om de volledige naam te zien.

De bewerkingsvelden gebruiken de volledige breedte van de pagina. Bij de telefoon- en e-mailregels is ruimte vrijgehouden voor een verwijderknop.

In **Contact** toont de LinkedIn-link hun openbare gebruikersnaam als die beschikbaar is. Anders staat er **LinkedIn-profiel**. Beide openen het opgeslagen profiel.

Je wijzigingen blijven behouden, ook wanneer hun gegevens opnieuw worden opgezocht en bij **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam wist, wordt de naam uit hun berichten teruggezet.

Klik op hun foto om die te wijzigen: **Afbeelding uploaden**, kies een foto die voor hen is gevonden of kies **Foto verwijderen**. Snijd de foto bij voordat je die opslaat: versleep de foto in de cirkel en zoom in met de schuifregelaar, het muiswiel of een knijpbeweging. Zoom uit totdat de hele foto past. Grote telefoonfoto's worden automatisch verkleind en rechtop gezet. Met **Opslaan** wordt de nieuwe foto meteen overal bijgewerkt. De foto blijft op je Machine staan.

## Twee mensen samenvoegen

Als twee mensen mogelijk dezelfde persoon zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Mensen staat hoeveel mogelijke dubbele personen er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief al hun berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze definitief apart. Je keuze wordt even bij het paar getoond, waarna het paar uit de lijst verdwijnt. De lijst verdwijnt zodra er niets meer te vragen is.

Iemand met een adres dat alleen lijkt op een adres dat je kent, zoals acme-corp.example tegenover acmecorp.example, wordt nooit voorgesteld als dezelfde persoon. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om mensen op twee domeinen samen te voegen, omdat iedereen een naam kan typen. Twee adressen op verschillende domeinen worden alleen voorgesteld als er nog iets anders overeenkomt, zoals dezelfde mensen of een klein project. Bij alleen een voornaam ("Sam" en "Sam Lee") is meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die je eigen naam gebruikt op een adres dat niet van jou is, wordt nooit voorgesteld. Voeg je andere adressen toe via Instellingen, [Je adressen](settings.md#your-addresses).

Als alleen een voornaam overeenkomt op verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als het telefoonnummer of LinkedIn-profiel hetzelfde is.

Als alleen een voornaam overeenkomt bij een meeting die vanuit een chat is aangemaakt, of als het adres van iemand is die je al kende en alleen de persoon in de chat zegt dat het adres van hen is, wordt het aan je gevraagd. The Machine opent nooit een link om dit uit te zoeken.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit samengevoegd met de mensen die er berichten mee versturen. Een werkcontact buiten je bedrijf en een privéchat met alleen een naam als overeenkomst worden niet automatisch samengevoegd. Ze worden als vraag weergegeven.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je als **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** splits je ze meteen weer.

Wil je zelf twee mensen samenvoegen, open dan een van hun pagina's. Kies daarna **⋯**, **Zelfde persoon als…** en de andere persoon. Op de pagina van een samengevoegde persoon staat onder **Samengevoegd vanuit** waarom ze zijn samengevoegd. Met **Ongedaan maken** splits je ze weer.

## Iemand definitief verwijderen

Open op hun pagina het menu ⋯ en kies **Definitief verwijderen…**. Kies daarna **Verwijderen**. Hiermee verwijder je de persoon en alles wat je Machine over hen weet: hun vermelding, adressen, opgezochte gegevens, berichten die alleen tussen jullie twee zijn uitgewisseld en notities over hen.

To-do's waarbij ze betrokken zijn, blijven staan, maar hun naam wordt verwijderd. Ze worden niet opnieuw toegevoegd, ook niet via een import of een to-do voor Facebook-verjaardagen met hun naam of adres. Dit kan niet ongedaan worden gemaakt.

## Teruggestuurd

Als een e-mail aan iemand wordt teruggestuurd, staat er **Teruggestuurd** bij hun adres, met de datum. Een ander adres van hen wordt eerst getoond. Nieuwe concepten worden nooit naar dat adres gestuurd als er een ander adres bekend is. Als dat hun enige adres is, waarschuwt het verzendscherm je, maar je kunt de e-mail nog steeds versturen.

Een teruggestuurde e-mail wordt geregistreerd als de mailserver meldt dat het adres niet bestaat, of na 3 tijdelijke fouten binnen een week. Dit wordt verwijderd zodra ze vanaf dat adres schrijven of als een e-mail aan dat adres wel aankomt.

Als een filter een afleveringsrapport verbergt, wordt de teruggestuurde e-mail nog steeds geregistreerd. Het rapport blijft uit Inbox en maakt geen to-do aan of stuurt geen melding.

Als je dezelfde persoon vanaf dezelfde mailbox op twee adressen hebt gemaild en één e-mail is teruggestuurd, gebruikt een vervolgbericht hun werkende adres en de bijbehorende e-mailthread. Ook als Mensen die adressen niet koppelt, kan [bij het opnieuw versturen worden aangegeven welk adres je moet gebruiken](follow-ups.md).

## Functietitel en foto

Bij mensen met een bedrijfsadres worden een functietitel, foto, LinkedIn en plaats opgezocht, net als [organisatiegegevens](organization-data.md). Op een gehoste Machine worden alleen hun naam en bedrijfsdomein opgezocht. Voor een foto vraagt Gravatar een hash van hun werkadres op, nooit het adres zelf. Schakel dit uit via **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Hiermee schakel je ook de [zoekopdracht op internet vóór een eerste meeting](calendar.md#ready-for-your-meetings) uit.

Met deze instelling schakel je ook het uitlezen van websites vóór een eerste meeting en de zoekopdracht op internet uit (zie [Voorbereiding op je meetings](calendar.md#ready-for-your-meetings)).

Als de informatie is gevonden, toont hun pagina ook hun beschrijving, hoelang ze al in hun huidige functie werken en de twee functies die ze daarvoor hadden. De voorbereidingen gebruiken deze informatie ook. De beschrijving wordt alleen gebruikt als ze geen eigen bio hebben.

Je contacten worden verder aangevuld met informatie die andere bronnen al hebben gelezen: een titel, telefoonnummer en tijdzone uit Slack, een bio en plaats uit X, een kopregel en foto van LinkedIn, functietitels uit Google Contacten en Salesflare, en een foto uit Salesflare als die daar is opgeslagen. Beweeg de muisaanwijzer over de regel onder hun naam om te zien waar de informatie vandaan komt.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functietitels en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Foto's van mensen in WhatsApp en Telegram komen binnen via je WhatsApp-synchronisatie en de koppeling met je Telegram-chats: maximaal 50 opzoekingen per dag voor elk, alleen voor mensen die al in je Graph staan. WhatsApp-groepen delen die dagelijkse limiet. Bij een import van Facebook-verjaardagen wordt de profielfoto van iemand zonder foto toegevoegd als je die opslaat ([Routines](routines.md)). De foto's blijven op je Machine staan.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld met het profiel van die persoon. Foto's uit Google Contacten, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je naar jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Een import slaat je eigen rij over.

Bij Over jou staan je adressen en waar elk adres vandaan komt. Je kunt ze wijzigen in **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je contactgegevens met een teamgenoot of vriend te delen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor jou is

Rollen die je Machine in je berichten leest, staan op hun pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een functietitel. Als iemand zegt dat die je accountant of klant is, is dat niet genoeg. Dat moet ook blijken uit jouw kant, bijvoorbeeld uit je eigen berichten of meetings met die persoon. Je Machine wacht niet tot je iets zegt. Klopt er iets niet? Pas het aan met **Bewerken** op hun pagina of met **⋯** bij de regel onder **Recente wijzigingen**. Je Machine leert van je aanpassingen.

Zoeken en chat kunnen ook mensen op basis van hun rol vinden: vraag bijvoorbeeld “wat vroeg mijn accountant?”. Als niemand die rol heeft, vraagt Zoeken wie je bedoelt. Je keuze wordt hier bewaard. Zie [Een vraag stellen](keyboard.md#ask-a-question).

## Wat je Machine over iemand weet

Feiten over iemand staan op hun pagina onder **Bekend over**. Onder Leren bewaart je Machine de algemene feiten. Met **Toevoegen** voeg je er zelf een toe, in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** pas je het meteen aan.
- Met **Niet over** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

## Recente wijzigingen

**Recente wijzigingen**, ingeklapt direct boven de tijdlijn van een persoon, organisatie of project, toont wat je Machine over hen heeft gewijzigd of geleerd: een rol, waar ze werken, hoe twee mensen aan elkaar zijn gerelateerd, een feit of een projectupdate. Bij elke regel staan de datum en de bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet? Met **⋯** pas je die meteen aan: **Bewerken**, **Verwijderen**, **Niet over** of **Ongedaan maken** om een project terug te zetten. Er worden drie regels getoond. Met **Meer tonen** zie je de rest.

Bij iemand die je Machine vandaag heeft bijgewerkt, staat een kleine stip in de lijst Mensen. Bovenaan de lijst staan de namen bij **4 mensen vandaag bijgewerkt**. Zie [Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over diegene. Kies bij een project **Pak dit op** om het hele project over te dragen als doel waar je Machine naartoe werkt (zie [Doelen](dashboard.md)).
