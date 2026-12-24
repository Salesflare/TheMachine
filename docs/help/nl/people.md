---
title: Mensen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 3908f68c3b8eb6cb
---
Iedereen met wie je contact hebt, met de mensen met wie je het meest contact hebt bovenaan. De lijst is gebaseerd op je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen pas iemand toe als je terugschrijft. Ze staan onder Verborgen afzenders, onder de lijst. Met Weergeven als persoon voeg je iemand toe. Velden, tags en import werken op alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters: zie [The Graph](graph.md).

Zoek op een naam of beschrijf wie je zoekt, bijvoorbeeld *advocaten in Londen*: zie [Zoeken](graph.md#search).

Een gedeelde inbox (info@, klantenservice of de naam van een winkel) hoort bij de organisatie, niet bij een persoon, ook niet nadat je ernaar hebt geschreven.

Iemand wordt weergegeven zodra diens naam binnenkomt. Een chat waarvan de afzender nog geen naam heeft, blijft in Inbox en komt bij Mensen te staan zodra de naam binnenkomt. De naam van een dienst zelf, zoals LinkedIn of Slack, wordt nooit als diens naam gebruikt.

## Pagina van iemand

De link bovenaan brengt je terug naar de plek waar je de pagina hebt geopend: **Inbox**, **To-do's** of **Agenda**, of naar **Mensen** als je de pagina vanuit de lijst met mensen hebt geopend. Dit werkt hetzelfde op een computer en telefoon.

Bovenaan staan hun foto, naam, functie, organisatie en locatie, plus één regel over jullie contact ("Dagelijks contact · laatste contact gisteren · volgende meeting di. 27 okt."). Recent contact wordt weergegeven als bijvoorbeeld "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Ouder contact wordt als datum weergegeven. Beweeg de aanwijzer erover voor de exacte datum. Daaronder vind je:

- **Contact**: hun telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of te schrijven, of kies **Kopiëren**. Hun **Verjaardag** staat hier ook, met de bron erbij (Google Contacts, Google Calendar, Facebook, je notities of jij): zie [The Graph](graph.md#birthday).
- **Met jou**: wat ze voor je zijn, als werk- of privécontact, en je Familie of Fleet, met **Bekijk in Fleet**.
- **Network** (onder **Met jou**): als er geen Machine wordt gevonden, kun je met **Uitnodigen voor The Machine** een uitnodiging opstellen. Op een telefoon staat de uitnodigingsknop onder de status.
- **Documenten**: de nieuwste Google Docs- en Word-bestanden die ze bezitten of als laatste hebben bewerkt. Zie [Documenten](docs.md#on-people-and-projects).
- **Ook op**: de andere plekken waar je met ze praat. **Slack** opent hun profiel in Slack of je nieuwste Slack-thread met ze.
- De **Mensen** en **Projecten** waar ze bij horen, **Open tussen jullie** (beloftes over en weer, met **Als gedaan markeren** en **Laten vallen**) en hun **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd als duidelijk is dat het om dezelfde persoon gaat, bijvoorbeeld een werkmail met diens eigen adres in de cc. Dat gebeurt ook als iemand met wie je chat een gesprek boekt via de link die je hebt gestuurd, en diens bedrijf of achternaam overeenkomt.

Als je de melding **Deze pagina kan niet worden geladen.** ziet, tik je op **Opnieuw proberen**. Blijft de melding verschijnen, open dan **Help** en kies **Een bug melden**.

## Samenvatting

Een paar korte regels bovenaan iemands pagina, over wat er is besloten, gevraagd, gepland of beloofd, met alle betrokkenen bij naam. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt. Hij controleert eerst elke regel. Meestal gebeurt dat één keer per dag. Als er iets verandert, zoals een nieuwe deadline of een ingetrokken verzoek, gebeurt het binnen een paar uur.

Een vage regel wordt weggelaten. Is er niets concreets te zeggen, dan is er geen samenvatting. Elke regel linkt naar de bron. Berichten van één dag delen één datum met het aantal berichten en kunnen samen worden geopend.

Kies **Bewerken** om de samenvatting in je eigen woorden te zetten. Als er nieuws is, toont The Machine een **Voorgestelde update** met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de samenvatting weer aan The Machine.

Voorbereidingen voor meetings gebruiken de samenvatting, maar alleen de regels van de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team ziet hem nooit.

## Tijdlijn

Elke pagina van een persoon of organisatie heeft een tijdlijn, met de nieuwste items bovenaan: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectwijzigingen. Met de chips bovenaan kies je één bron tegelijk. Met **Meer tonen** laad je oudere items.

Meetings die nog moeten plaatsvinden staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting staan de deelnemers, ieder één keer. Bij meetings met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn van jou. De Graph van je team toont alleen wat volgens je deelinstellingen is toegestaan. Met **Team** boven de tijdlijn op een pagina zie je wat teamleden hebben gedeeld. Bij elk item staat van wie het komt. Met **Van mij** zie je alleen je eigen items.

### Reageren vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt reageren, opent als chat zelf vanuit de tijdlijn, Zoeken, Inbox of een to-do. Onderaan staat het invoerveld. Je antwoord gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en vergelijkbare diensten.

Een e-mail waarop je kunt reageren, opent als thread met de nieuwste e-mail open. Daaronder staan **Antwoorden**, **Allen beantwoorden** en **Doorsturen**. Je antwoord komt in die thread terecht, met **Aan** en **Onderwerp** ingevuld.

In een e-mailthread staat het onderwerp groot bovenaan en wordt elk bericht als kaart weergegeven, met het nieuwste bovenaan. Oudere berichten worden ingeklapt tot één regel. Tik erop om ze te openen. Ongelezen berichten blijven open. In een lange thread worden het eerste en laatste bericht getoond. Klik op **meer berichten** voor de rest. Tik onder de afzender op **aan …** om Van, Aan, Cc en de datum te zien. Bijlagen staan als kaarten die je kunt openen of downloaden.

Tik op de naam, foto of lege ruimte in de kop van een chat of e-mail om **Gespreksinformatie** te openen. Je vindt deze ook onder **Meer opties** (⋮). Op een touchscreen wordt alleen de bediening waarop je drukt kort gemarkeerd.

In Inbox op een breed scherm opent Gespreksinformatie naast het gesprek. Op een telefoon opent het op een eigen scherm. Scrol omlaag om de volgende onderdelen te zien.

Gespreksinformatie toont met wie het gesprek is, hun nummer of adres en het kanaal, **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (**Voltooide tonen** voor afgeronde to-do's), foto's, bestanden, links, mensen en organisaties met hun domeinen.

Items met een Graph-profiel openen hun eigen pagina. Met Terug ga je terug naar het gesprek en eventuele informatie die je hebt geopend.

Bij een groep, kanaal of e-mail aan meerdere mensen staat bovenaan de eigen naam, zoals #naam voor een Slack-kanaal. WhatsApp- en Telegram-groepen tonen hun eigen foto als die beschikbaar is. Gespreksinformatie toont eerst de mensen van wie berichten zijn gezien, met de nieuwste bovenaan. Daarna volgen de andere leden die de dienst vermeldt, op naam. Bij elk bericht staat de foto of initialen van de afzender.

Klik of tik in Inbox op een rij, of druk op Enter terwijl de rij geselecteerd is, om het gesprek op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met de pijltjes omhoog en omlaag ga je naar andere gesprekken. Kun je niet reageren, dan staat onderaan waarom.

Typ in een [Slack-kanaal of groeps-DM](slack.md#what-it-can-send) in het invoerveld om een bericht in het gesprek te plaatsen, of kies **Reageren in thread** bij een bericht. Sluit je threadreactie met **×** om terug te gaan naar het kanaal. Je bericht verschijnt onderaan nadat je op **Versturen** hebt gedrukt.

Bij WhatsApp-berichten verschijnen [vinkjes naast de tijd](whatsapp.md#what-it-reads) als de status bekend is. Andere apps tonen deze vinkjes niet.

In Inbox met twee deelvensters staan de e-mailthread en je antwoord in het midden van het gesprekspaneel. Is er genoeg ruimte voor drie kolommen, dan blijft **Gespreksinformatie** rechts zichtbaar en staat die dus niet in het menu **⋮**. In een gesprek dat in een eigen venster is geopend, staat **Gespreksinformatie** wel in het menu.

Als de enige naam afkomstig is van het deel van een e-mailadres vóór de @, tonen Inbox, de kop van het gesprek en **Gespreksinformatie** het volledige adres. Een weergavenaam van de bron of een bekende naam in de Graph wordt wel als naam getoond.

Klik op de naam of foto van een afzender boven een chatbericht, op een naam in een e-mailkop of **Gespreksinformatie**, of op een @-vermelding die The Machine herkent. Als er een profiel is, opent het in de Graph. Ga terug om verder te lezen waar je gebleven was.

Als er geen profiel is, opent de naam een menu met het adres of nummer, als dat beschikbaar is. Met **Bericht** open je een bestaand gesprek met één persoon vanuit hetzelfde account, ook als het niet in de huidige Inbox-lijst staat. Met **Nieuwe to-do** maak je een to-do met diens naam. Druk op Enter of de spatiebalk terwijl de naam geselecteerd is om de eerste actie te kiezen. Druk op Escape om het menu te sluiten.

Als je Machine traag is of opnieuw opstart, verschijnt de naam van het gesprek meteen met Bezig met laden… en **Opnieuw proberen** als het gesprek niet kan worden opgehaald.

Een chat ziet eruit als een chatapp. Bovenaan staan de foto of initialen van de persoon met het pictogram van de app, diens naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon voegt Enter een nieuwe regel toe en opent het toetsenbord alleen als je op het veld tikt.

Chats blijven bij het nieuwste bericht terwijl foto's laden. Als je oudere berichten leest wanneer er iets binnenkomt, kies je **Nieuwe berichten** om naar onderaan te gaan.

Op een telefoon opent een bericht op een eigen scherm. Tik linksboven op de pijl Terug of gebruik de terugknop van je telefoon om terug te gaan naar de lijst, op de plek waar je die hebt verlaten.

Een e-mailantwoord ziet eruit als in Gmail. Druk op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. De cursor staat dan in je tekst. Met het pictogram voor de namen wissel je tussen de drie opties. Kies **Van** als je meer dan één adres hebt. Met de pijl naast **Aan** toon je Bcc en het onderwerp. Tik op een naam om het adres te zien of op × om de naam te verwijderen. Je handtekening en de geciteerde e-mail, achter **•••**, komen onder je tekst.

Op een computer opent het antwoord als kaart onder het laatste bericht. De thread blijft erboven staan en je foto staat ernaast. De namen staan op één regel. Klik erop om Aan, Cc en Bcc te wijzigen.

Met het menu aan het begin wissel je tussen Antwoorden, Allen beantwoorden en Doorsturen. Je vindt er ook **Onderwerp bewerken** en **Openen in apart venster**. Daarmee open je het antwoord over het hele venster.

Druk op Ctrl+Enter of ⌘Enter om te versturen. Met Esc sluit je de kaart en bewaar je je tekst als concept. Met het prullenbakpictogram verwijder je het concept. Je kunt dit enkele seconden ongedaan maken met **Ongedaan maken**.

Op een telefoon of na **Openen in apart venster** blijven het onderwerp en de eerste woorden van de e-mail waarop je reageert boven je tekst staan. Tik erop om de hele e-mail te lezen. Met de pijl Terug ga je terug naar de thread en blijft je tekst als concept onderaan staan. Kies **Concept verwijderen** onder ⋮ om het te verwijderen.

Druk op de paperclip om een bestand te versturen: in het WhatsApp- of Intercom-invoerveld, of bovenaan een e-mailantwoord. Op een telefoon maakt de camera ernaast een foto. In een chat schuift die opzij terwijl je typt. Bestanden kunnen via WhatsApp, Intercom en e-mail worden verstuurd. Andere chats versturen alleen tekst. Elk bestand verschijnt boven het invoerveld met een × om het te verwijderen.

WhatsApp staat één bestand per bericht toe. Wat je typt, komt eronder te staan. Een e-mail- of Intercom-antwoord kan maximaal vijf bestanden bevatten en moet tekst bevatten.

Druk onder een e-mailthread op **Doorsturen** om de e-mail naar iemand anders te sturen. De e-mail wordt als nieuw bericht verstuurd, niet in de thread, met de e-mail en bijlagen onder je tekst. Verwijder een bijlage met de bijbehorende ×.

Druk op het sterretje (**Maak een concept voor me**) voor een concept dat je kunt aanpassen. Er wordt niets verstuurd totdat je op Versturen drukt. Het menu **⋮** rechtsboven bevat **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, vind je daar ook **Gespreksinformatie** en **Openen in**.

In Inbox en in een gespreksvenster wordt **Gespreksinformatie** aangegeven met een omcirkelde i. Buiten Inbox biedt het menu **⋮** ook **Openen in Inbox** als het gesprek in je Inbox staat. Daarmee open je daar hetzelfde bericht. Met de terugknop van je browser ga je terug naar de pagina waar het gesprek vandaan kwam.

Als je vanuit dat gesprek iemands profiel opent, brengt Terug je naar hetzelfde gesprek en blijf je op dezelfde plek verder lezen.

Zodra je erop drukt, staat er **Versturen…** op de knop. Het gesprek blijft open en je bericht verschijnt onderaan. Kies **Annuleren** naast **Wacht op versturen** om [het versturen te stoppen](inbox.md#open-and-reply). Bij een mislukte verzending staat er **Niet verstuurd**. Druk op **Opnieuw proberen** om het nog eens te proberen. Een verstuurd antwoord blijft in het gesprek staan, ook voordat de app zelf is gesynchroniseerd.

Als je het gesprek opent vanuit een [to-do](cards.md), telt het verstuurde antwoord mee voor die to-do. Een herinnering zet de to-do terug op **Wacht op anderen**. Als je Machine moet lezen wat het antwoord heeft opgeleverd, staat er bij de to-do dat het antwoord is verstuurd en dat wordt gecontroleerd wat er nog moet gebeuren.

Als je het venster sluit zonder iets te versturen, wordt je tekst bewaard voor de volgende keer. Als een antwoord niet kon worden opgeslagen nadat je naar een ander gesprek ging, krijg je een melding dat het niet is verstuurd. Open het oorspronkelijke gesprek om je concept terug te vinden.

Een verstuurd antwoord staat in Activiteit, net als elk ander bericht dat je verstuurt. Als **Later versturen** of een doorgestuurd bericht is opgeslagen maar niet in de wachtrij kon worden gezet, staat het in een to-do zodat je het daar kunt versturen.

**Antwoorden** staat alleen waar The Machine het antwoord kan versturen. Bij meetings, meldingen en berichten die teamleden hebben gedeeld, is die optie er niet.

## Werk en Privé

De tabbladen **Werk** en **Privé** tonen mensen op basis van hun Type, het type op hun pagina. Wat je zelf kiest met **Bewerken** gaat voor. Je Familie en Vrienden, en familieleden of vrienden van jou (een vrouw, een vader), zijn anders Privé, ongeacht vanaf welk adres ze schrijven. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Kies **Nieuwe persoon** bovenaan Mensen, of **+** in de bovenbalk op een telefoon. Vul een naam in en voeg een e-mailadres en organisatie toe als je die weet. Als er al iemand in je Graph staat die erop lijkt, toont het formulier die persoon eerst, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt, blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan hun pagina kun je hun naam, functie, organisatie, locatie, LinkedIn-profiel, telefoonnummers en e-mailadressen wijzigen, net als wat ze voor je zijn en of ze Werk of Privé zijn. Het veld **Notities** is voor alles wat je wilt onthouden. Notities blijven behouden als je mensen samenvoegt. Met **Opslaan** bewaar je je wijzigingen. Met **Annuleren** laat je alles zoals het was.

Op een computer wordt een lange naam in de bewerkingskop afgekort met een beletselteken als hij niet past. Beweeg de aanwijzer erover of bekijk het veld **Naam** om de volledige naam te zien.

De bewerkingsvelden gebruiken de volledige breedte van de pagina. Bij de telefoon- en e-mailvelden blijft ruimte over voor een verwijderknop.

In **Contact** toont de LinkedIn-link hun openbare gebruikersnaam als die beschikbaar is. Anders staat er **LinkedIn-profiel**. Beide openen het opgeslagen profiel.

Je wijzigingen blijven behouden, ook als hun gegevens opnieuw worden opgezocht en na **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam wist, wordt de naam uit hun berichten teruggezet.

Klik op hun foto om die te wijzigen: kies **Afbeelding uploaden**, een gevonden foto van hen of **Foto verwijderen**. Snijd de foto bij voordat je hem opslaat: versleep hem in de cirkel en zoom uit met de schuifregelaar, het muiswiel of een knijpbeweging totdat de hele foto past. Grote telefoonfoto's worden voor je verkleind en goed gedraaid. Met **Opslaan** wordt de nieuwe foto overal meteen getoond. De foto blijft op je Machine.

## Twee mensen samenvoegen

Als twee mensen mogelijk dezelfde persoon zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Mensen staat hoeveel mogelijke dubbelen er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief al hun berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze definitief gescheiden. Je antwoord verschijnt even bij het paar, waarna het uit de lijst verdwijnt. De lijst verdwijnt als er niets meer te vragen is.

Iemand met een adres dat alleen lijkt op een adres dat je kent, zoals acme-corp.example voor acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om mensen van twee domeinen samen te voegen, want iedereen kan een naam typen. Twee adressen op verschillende domeinen worden alleen voorgesteld als er nog iets anders is dat ze met elkaar verbindt, zoals dezelfde mensen of een klein project. Bij alleen een voornaam ("Sam" en "Sam Lee") is meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt op een adres dat niet van jou is, wordt nooit voorgesteld. Voeg in plaats daarvan je andere adressen toe onder Instellingen, [Je adressen](settings.md#your-addresses).

Als alleen een voornaam overeenkomt bij verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als ze hetzelfde telefoonnummer of LinkedIn-profiel hebben.

Als alleen een voornaam overeenkomt bij een meeting die vanuit een chat is aangemaakt, of als het adres toebehoort aan iemand die je al kende en alleen de persoon in de chat zegt dat het diens adres is, wordt het je gevraagd. The Machine opent nooit een link om dit na te gaan.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit samengevoegd met de mensen die er berichten mee versturen. Een werkcontact van buiten je bedrijf en een privéchat met alleen een naam gemeen worden niet automatisch samengevoegd. Ze worden als vraag getoond.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je als **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** maak je ze direct weer allemaal los.

Om zelf twee mensen samen te voegen, open je een van hen. Kies daarna **⋯**, **Zelfde persoon als…** en selecteer de andere persoon. Op de pagina van een samengevoegde persoon staat onder **Samengevoegd vanuit** waarom ze zijn samengevoegd, met **Ongedaan maken** om ze weer te scheiden.

## Iemand definitief verwijderen

Open op hun pagina het menu ⋯ en kies **Definitief verwijderen…**. Kies daarna **Verwijderen**. Hiermee verwijder je die persoon en alles wat je Machine over hen weet: hun profiel, adressen, opgezochte gegevens, berichten die alleen tussen jullie twee zijn uitgewisseld en notities over hen.

To-do's waarbij ze betrokken zijn, blijven staan, maar hun naam wordt verwijderd. Ze worden niet opnieuw toegevoegd, ook niet via een import of een to-do voor Facebook-verjaardagen met hun naam of adres. Dit kan niet ongedaan worden gemaakt.

## Niet bezorgd

Als een e-mail aan iemand niet wordt bezorgd, staat er **Niet bezorgd** bij hun adres, met de datum. Een ander adres van die persoon staat dan bovenaan. Nieuwe concepten worden nooit naar dat adres verstuurd als een ander adres bekend is. Is het hun enige adres, dan krijg je een waarschuwing in het verzendvenster. Je kunt de e-mail nog steeds versturen.

Een e-mail wordt als niet bezorgd gezien wanneer de mailserver zegt dat het adres niet bestaat, of na 3 tijdelijke fouten verspreid over een week. De melding verdwijnt wanneer die persoon weer vanaf dat adres schrijft of wanneer een e-mail aan dat adres wordt bezorgd.

Ook als een filter een bezorgingsrapport verbergt, telt de e-mail als niet bezorgd. Het rapport blijft buiten Inbox en maakt geen to-do aan of melding aan.

Als je dezelfde persoon vanaf dezelfde mailbox op twee adressen hebt gemaild en één e-mail niet wordt bezorgd, gebruikt een vervolgbericht het werkende adres en de bijbehorende e-mailthread.
Zelfs als Mensen die adressen niet aan elkaar koppelt, kan [bij opnieuw versturen worden getoond welk adres je moet gebruiken](follow-ups.md).

## Functie en foto

Van mensen met een bedrijfsadres worden een functie, foto, LinkedIn-profiel en stad opgezocht, net als [organisatiegegevens](organization-data.md). Op een gehoste Machine worden alleen hun naam en bedrijfsdomein opgezocht. Voor een foto krijgt Gravatar een hash van hun werkadres, nooit het adres zelf. Schakel dit uit via **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Hierdoor wordt ook het [zoeken op internet vóór een eerste meeting](calendar.md#ready-for-your-meetings) uitgeschakeld.

Met deze instelling wordt ook het lezen van websites vóór een eerste meeting en het zoeken op internet uitgeschakeld (zie [Klaargezet voor je meetings](calendar.md#ready-for-your-meetings)).

Als de gegevens zijn opgezocht, toont hun pagina ook hun beschrijving, hoe lang ze hun huidige functie hebben en de twee functies daarvoor. Voorbereidingen gebruiken die gegevens ook. De beschrijving wordt alleen gebruikt als ze geen eigen biografie hebben.

Je connecties krijgen meer gegevens op basis van informatie die al is ingelezen: een functie, telefoonnummer en tijdzone uit Slack, een biografie en locatie van X, een kopregel en foto van LinkedIn, functies uit Google Contacts en Salesflare, en een contactfoto uit Salesflare als Salesflare die zelf heeft opgeslagen. Beweeg de aanwijzer over de regel onder hun naam om de bron te zien.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functies en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- en Telegram-foto's van mensen komen binnen via je WhatsApp-synchronisatie en je Telegram-chatskoppeling: voor elke dienst maximaal 50 opzoekingen per dag, alleen voor mensen die al in je Graph staan. WhatsApp-groepen delen die dagelijkse limiet. Bij een Facebook-verjaardagenimport wordt de profielfoto toegevoegd van iemand die nog geen foto heeft wanneer je die opslaat ([Routines](routines.md)). De foto's blijven op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto met het gedeelde profiel van iemand meegestuurd. Foto's uit Google Contacts, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en nummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je naar jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Bij een import wordt je eigen rij overgeslagen.

Over jou toont je adressen en de bron van elk adres. Wijzig ze in **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens naar een teamgenoot of vriend te sturen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine in je berichten leest, staan op hun pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een functie. Alleen zeggen dat iemand je boekhouder of klant is, is niet genoeg. Dat moet ook blijken uit jouw kant, zoals je eigen berichten of meetings met die persoon. Er hoeft niets op jouw bevestiging te wachten. Klopt er iets niet? Met **Bewerken** op hun pagina pas je het aan, of kies je **⋯** bij de regel onder **Recente wijzigingen**. The Machine leert van je wijzigingen.

Je kunt mensen ook op rol vinden in Zoeken en chat. Vraag bijvoorbeeld: “waar vroeg mijn boekhouder om?” Als nog niemand die rol heeft, vraagt Zoeken wie je bedoelt. Je keuze wordt hier bewaard. Zie [Een vraag stellen](keyboard.md#ask-a-question).

## Wat The Machine over iemand weet

Feiten over iemand staan op hun pagina onder **Bekend over**. De algemene feiten staan onder Leren. Met **Toevoegen** voeg je er zelf een toe. Elk feit heeft een menu:

- Met **Bewerken** pas je het feit direct aan.
- Met **Niet over deze persoon** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het feit overal.

## Recente wijzigingen

**Recente wijzigingen** staat ingeklapt vlak boven de tijdlijn van een persoon, organisatie of project. Hier staan wijzigingen die je Machine heeft aangebracht of informatie die hij over hen heeft geleerd: een rol, waar iemand werkt, hoe twee mensen verwant zijn, een feit of een projectwijziging. Bij elke regel staan de datum en bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet, dan kun je die direct aanpassen via **⋯**: **Bewerken**, **Verwijderen**, **Niet over deze persoon** of **Ongedaan maken** om een project terug te zetten naar de vorige plek. Je ziet drie regels. Met **Meer tonen** zie je de rest.

Iemand van wie je Machine vandaag gegevens heeft bijgewerkt, heeft een stipje in de lijst Mensen. Bovenaan de lijst staat dan **Vandaag 4 mensen bijgewerkt**, met hun namen erbij. Zie [The Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over hen aan. Bij een project geeft **Pak dit op** het hele project over als doel waar je Machine naartoe werkt (zie [Doelen](dashboard.md)).
