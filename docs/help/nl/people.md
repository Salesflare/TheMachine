---
title: Personen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 11427303b56ad46a
---
Iedereen met wie je contact hebt, op volgorde van hoe vaak je contact hebt, op basis van je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen niemand toe totdat je antwoordt. Ze staan onder Verborgen afzenders, onder de lijst: met Weergeven als persoon voeg je iemand toe. Velden, tags en importeren werken voor alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters: zie [The Graph](graph.md).

Een gedeelde inbox (info@, klantenservice, de eigen naam van een winkel) telt als onderdeel van de organisatie, niet als persoon, ook nadat je ernaar hebt geschreven.

## Pagina van iemand

Bovenaan staan hun foto, naam, titel, organisatie en locatie, met één regel over jullie contact ("Dagelijks contact · laatst contact gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Ouder contact wordt als datum weergegeven. Beweeg de muisaanwijzer erover voor de exacte datum. Daaronder vind je:

- **Contact**: hun telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of schrijven, of op **Kopiëren** om het te kopiëren. Hun **Verjaardag** staat hier ook, samen met de bron (Google Contacts, Google Calendar, Facebook, je notities of jij): zie [The Graph](graph.md#birthday).
- **Met jou**: wat ze voor je zijn, of ze een werk- of privécontact zijn, en je Family of Fleet, met **Bekijk in Fleet**.
- **Ook op**: de andere plekken waar je met ze praat. **Slack** opent hun profiel in Slack of je nieuwste Slack-thread met ze.
- De **Personen** en **Projecten** waar ze bij horen, **Open tussen jullie** (beloftes over en weer, met **Als gedaan markeren** en **Laten vallen**) en hun **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd als duidelijk is dat het om één persoon gaat, bijvoorbeeld een werkadres met hun eigen adres in de cc. Dat gebeurt ook wanneer iemand met wie je chat een afspraak boekt via de link die je hebt gestuurd, en hun bedrijf of achternaam overeenkomt.

Als er **Deze pagina kan niet worden geladen.** staat, tik je op **Opnieuw proberen**. Blijft die melding staan, tik dan onderaan de pagina op **Klopt er iets niet?**.

## Samenvatting

Een paar korte regels bovenaan iemands pagina met wat er is besloten, gevraagd, gepland of beloofd, en wie erbij betrokken was. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert eerst elke regel. Meestal gebeurt dat eenmaal per dag. Als er iets verandert, zoals een nieuwe deadline of een ingetrokken verzoek, gebeurt dat binnen een paar uur.

Een vage regel wordt weggelaten. Is er niets concreets te melden, dan is er geen samenvatting. Elke regel linkt naar de bron: berichten van één dag delen een datum en worden met het aantal berichten weergegeven. Je kunt ze samen openen.

**Bewerken** om de tekst aan te passen. Als er nieuws is, toont The Machine een **Voorgestelde update** met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de samenvatting weer uit handen.

Voorbereidingen voor meetings gebruiken de samenvatting, maar alleen de regels van de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team ziet hem nooit.

## Tijdlijn

Elke pagina van een persoon of organisatie heeft een tijdlijn, met het nieuwste bovenaan: e-mails, meetings met hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectwijzigingen. Met de chips bovenaan kies je één bron tegelijk. Met **Meer tonen** laad je oudere items.

Meetings die nog moeten plaatsvinden staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting staat wie erbij was, met elke persoon één keer. Bij een meeting met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn privé: de Graph van je team toont alleen wat je deelregels toestaan. Op een pagina toont **Team** boven de tijdlijn wat je teamgenoten hebben gedeeld. Bij elk item staat van wie het komt. Met **Van mij** zie je alleen je eigen items.

### Antwoorden vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden opent als chat zelf, vanuit de tijdlijn, Zoeken, de Inbox of een to-do, met onderaan een invoerveld. Een chatantwoord gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en dergelijke.

Een e-mail waarop je kunt antwoorden opent als thread, met de nieuwste e-mail open. Daaronder staan **Antwoorden**, **Allen beantwoorden** en **Doorsturen**. Je antwoord komt in die thread. **Aan** en **Onderwerp** zijn al ingevuld.

In een e-mailthread staat het onderwerp bovenaan in grote letters en wordt elk bericht als kaart weergegeven, met het nieuwste bovenaan het scherm. Oudere berichten worden ingeklapt tot één regel. Tik op een bericht om het te openen. Ongelezen berichten blijven open. Bij een lange thread zie je het eerste en laatste bericht. Klik op **meer berichten** voor de rest. Tik onder een afzender op **aan …** om Van, Aan, Cc en de datum te zien. Bijlagen staan als kaarten die je kunt openen of downloaden.

Tik op de naam, foto of lege ruimte in de kop van een chat of e-mail om **Gespreksinformatie** te openen. Je vindt dit ook onder **Meer opties** (⋮). Op touchscreens wordt alleen het bedieningselement dat je indrukt kort gemarkeerd.

In de Inbox op een breed scherm wordt Gespreksinformatie naast het gesprek geopend. Op een telefoon opent het op een eigen scherm. Scrol omlaag om de volgende onderdelen te zien.

In Gespreksinformatie zie je met wie het gesprek is, hun nummer of adres en het kanaal, **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (met **Gedaan tonen** voor afgeronde to-do's), foto's, bestanden, links, personen en organisaties met hun domeinen.

Elk item opent een eigen pagina. Met Terug ga je terug naar Gespreksinformatie op de plek waar je was, en daarna naar het gesprek. Klik op de naam van een afzender in een e-mailthread om die persoon ook te openen. Personen die de Graph nog niet kent, worden zonder link weergegeven.

Een groep, kanaal of e-mail aan meerdere mensen toont bovenaan de eigen naam (een Slack-kanaal als #naam). WhatsApp- en Telegram-groepen tonen indien beschikbaar hun eigen foto. Gespreksinformatie toont eerst de mensen van wie berichten zijn gezien, met de nieuwste bovenaan. Daarna volgen de andere leden die de service vermeldt, op naam. Bij elk bericht staat de foto of het initiaal van de afzender.

Klik of tik in de Inbox op een rij, of druk erop op Enter, om het gesprek op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met de pijltjestoetsen omhoog en omlaag wissel je tussen gesprekken. Kun je niet antwoorden, dan staat onderaan waarom.

Typ in een [Slack-kanaal of groeps-DM](slack.md#what-it-can-send) in het invoerveld om een bericht in het gesprek te plaatsen, of kies **Reageren in thread** bij een bericht. Sluit je antwoord in de thread met **×** om terug te gaan naar het kanaal. Je bericht verschijnt onderaan nadat je op **Versturen** hebt gedrukt.

Bij verzonden WhatsApp-berichten staan naast de tijd [vinkjes voor bezorging en lezen](whatsapp.md#what-it-reads). Andere apps tonen deze vinkjes niet.

Komt de enige naam uit het deel van een e-mailadres vóór de @, dan tonen de Inbox, de kop van het gesprek en **Gespreksinformatie** het volledige adres. Een weergavenaam uit de bron of een bekende naam in de Graph blijft als naam staan.

Als je Machine traag is of opnieuw opstart, verschijnt de naam van het gesprek meteen, met Laden… en **Opnieuw proberen** als het gesprek niet bereikbaar is.

Een chat ziet eruit als een chatapp. Bovenaan staan de foto of initialen van de persoon met het pictogram van de app, hun naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon voegt Enter een nieuwe regel toe en verschijnt het toetsenbord pas als je op het veld tikt.

Chats blijven op het nieuwste bericht staan terwijl foto's worden geladen. Als je oudere berichten leest wanneer er iets binnenkomt, kies je **Nieuwe berichten** om naar onderaan te gaan.

Op een telefoon opent een bericht op een eigen scherm. Tik op de pijl linksboven of gebruik de Terug-knop van je telefoon om terug te gaan naar de lijst, op de plek waar je was.

Een e-mailantwoord ziet eruit als in Gmail. Druk op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. De cursor staat in je tekst. Met het pictogram vóór de namen wissel je tussen de drie opties. Kies **Van** als je meer dan één adres hebt. Met de pijl naast **Aan** toon je Bcc en het onderwerp. Tik op een naam om het adres te zien, of op de × om die te verwijderen. Je handtekening en de geciteerde e-mail staan onder je tekst, achter **•••**.

Op een computer opent het antwoord als kaart onder het laatste bericht. De thread blijft erboven staan en je foto verschijnt ernaast. De namen staan op één regel. Klik erop om Aan, Cc en Bcc te wijzigen.

Met het menu aan het begin wissel je tussen Antwoorden, Allen beantwoorden en Doorsturen. Het menu bevat ook **Onderwerp bewerken** en **Openen in apart venster**. Daarmee opent het antwoord in een venster dat het hele scherm vult.

Druk op Ctrl+Enter of ⌘Enter om te versturen. Met Esc sluit je de kaart en bewaar je wat je hebt geschreven als concept. Met het prullenbakpictogram verwijder je het concept. Je kunt dit nog een paar seconden ongedaan maken met **Ongedaan maken**.

Op een telefoon, of nadat je **Openen in apart venster** hebt gekozen, brengt de pijl Terug je terug naar de thread. Wat je hebt geschreven blijft als concept onderaan staan. Kies **Concept verwijderen** onder ⋮ om het te verwijderen.

Druk op de paperclip om een bestand te versturen: in het WhatsApp-invoerveld of bovenaan een e-mailantwoord. Op een telefoon kun je met de camera ernaast een foto maken. In een chat verdwijnt de camera tijdelijk als je typt. Je kunt bestanden versturen via WhatsApp en e-mail. Andere chats versturen alleen tekst. Elk bestand verschijnt boven het veld, met een × om het te verwijderen. WhatsApp verstuurt één bestand per bericht. Je tekst komt eronder. Bij een e-mail kun je maximaal vijf bestanden toevoegen.

Druk onder een e-mailthread op **Doorsturen** om de e-mail naar iemand anders te sturen. De e-mail wordt als nieuwe e-mail verstuurd, niet in de thread, met de e-mail en bijlagen onder je tekst. Verwijder een bijlage met de bijbehorende ×.

Druk op het sterretje (**Maak een concept voor me**) om een concept te laten maken dat je kunt aanpassen. Er wordt niets verstuurd totdat je op Versturen drukt. Het menu **⋮** rechtsboven bevat **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden staan daar ook **Gespreksinformatie** en **Openen in**.

In de Inbox en in een gespreksvenster wordt **Gespreksinformatie** aangegeven met een omcirkelde i. Buiten de Inbox biedt het menu **⋮** ook **Openen in Inbox** als het gesprek in je Inbox staat. Hetzelfde bericht wordt daar geopend. Met de knop Terug van je browser ga je terug naar de pagina waar je het gesprek vandaan hebt geopend.

Nadat je op Versturen drukt, blijft het gesprek open en verschijnt je bericht meteen rechtsonder, met "Wordt verstuurd…" totdat het is verzonden. Lukt dat niet, dan staat er **Niet verstuurd**. Druk op **Opnieuw proberen** om het opnieuw te versturen. Het bericht blijft in het gesprek staan wanneer je het later opent, voordat de app zelf ermee is gesynchroniseerd.

Als je het venster sluit zonder te versturen, wordt je tekst bewaard voor de volgende keer. Het verschijnt in Activiteit, net als elk bericht dat je verstuurt. Als **Later versturen** of doorsturen niet kan worden ingesteld, blijft het in een to-do staan, zodat je het van daaruit kunt versturen.

**Antwoorden** wordt alleen weergegeven op plekken waar The Machine het antwoord kan versturen. Meetings, meldingen en gedeelde berichten van teamgenoten hebben deze optie niet.

## Werk en privé

De tabbladen **Werk** en **Privé** tonen personen op basis van hun Type, zoals vermeld op hun pagina. Je eigen keuze (**Bewerken**) is leidend. Anders zijn je Family en Friends, en mensen die voor jou familie of vrienden zijn (een vrouw, een vader), privécontacten, ongeacht vanaf welk adres ze schrijven. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Kies **Nieuwe persoon** bovenaan Personen, of **+** in de bovenbalk op een telefoon. Vul een naam in en, als je die hebt, een e-mailadres en organisatie. Als er al iemand zoals deze persoon in je Graph staat, toont het formulier die persoon eerst, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan hun pagina kun je hun naam, titel, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen aanpassen, net als wat ze voor je zijn en of het een werk- of privécontact is. In het veld **Notities** kun je alles zetten wat je wilt onthouden. Notities blijven behouden na het samenvoegen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Je wijzigingen blijven behouden, ook als de gegevens opnieuw worden opgezocht en na **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Maak je de naam leeg, dan wordt de naam uit hun berichten weer ingevuld.

Klik op hun foto om die te wijzigen: kies **Afbeelding uploaden**, selecteer een foto die voor hen is gevonden of kies **Foto verwijderen**. Snijd de foto bij voordat je hem opslaat: sleep hem in de cirkel om hem te verplaatsen en zoom in of uit met de schuifregelaar, het muiswiel of een knijpbeweging, totdat de hele foto past. Grote telefoonfoto's worden automatisch verkleind en rechtop gezet. Met **Opslaan** wordt de nieuwe foto overal meteen bijgewerkt. De foto blijft op je Machine.

## Twee personen samenvoegen

Als twee personen misschien dezelfde persoon zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Personen staat hoeveel mogelijke dubbelen er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief al hun berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze voorgoed gescheiden. Je keuze wordt even bij het paar getoond, waarna het paar uit de lijst verdwijnt. De lijst verdwijnt zodra er niets meer te vragen is.

Iemand met een adres dat alleen lijkt op een adres dat je kent, zoals acme-corp.example en acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om mensen op twee verschillende domeinen samen te voegen, want iedereen kan dezelfde naam invullen. Twee adressen op verschillende domeinen worden alleen voorgesteld als er nog iets anders overeenkomt, zoals dezelfde mensen of een klein project. Bij alleen dezelfde voornaam ("Sam" en "Sam Lee") is meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand met jouw naam maar een adres dat niet van jou is, wordt nooit voorgesteld. Voeg in plaats daarvan je andere adressen toe onder Instellingen, [Je adressen](settings.md#your-addresses).

Als alleen de voornaam overeenkomt op verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als ook het telefoonnummer of LinkedIn-profiel overeenkomt.

Als alleen de voornaam overeenkomt bij een meeting die vanuit een chat is gemaakt, of als het adres van iemand is die je al kende en alleen de persoon in de chat zegt dat het adres van hen is, wordt het je gevraagd. The Machine opent nooit een link om dit te controleren.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit gekoppeld aan de mensen die er via schrijven. Een werkcontact buiten je bedrijf en een privéchat met alleen een naam als overeenkomst worden niet automatisch gekoppeld. Ze worden als mogelijke match getoond.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je met **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** worden ze meteen weer gesplitst.

Je kunt twee personen ook zelf samenvoegen. Open een van hun pagina's, kies daarna **⋯**, **Zelfde persoon als…** en selecteer de andere persoon. Op de pagina van een samengevoegde persoon staat onder **Samengevoegd uit** waarom de personen zijn samengevoegd. Met **Ongedaan maken** splits je ze weer.

## Iemand definitief verwijderen

Open het menu ⋯ op hun pagina en kies **Definitief verwijderen…**. Kies daarna **Verwijderen**. De persoon en alles wat je Machine over hen weet, wordt verwijderd: hun vermelding, adressen, opgezochte gegevens, berichten die alleen tussen jullie zijn uitgewisseld en notities over hen.

To-do's waar ze bij betrokken zijn blijven staan, maar hun naam wordt verwijderd. Ze worden niet opnieuw toegevoegd, ook niet via een import of een Facebook-verjaardagsto-do met hun naam of adres. Dit kan niet ongedaan worden gemaakt.

## Niet bezorgd

Als een e-mail aan iemand niet wordt bezorgd, staat bij hun adres **Niet bezorgd**, met de datum. Een ander adres van hen komt eerst te staan. Nieuwe concepten worden nooit naar dit adres gestuurd als er een ander adres bekend is. Als dit hun enige adres is, waarschuwt het verzendscherm je, maar je kunt de e-mail nog steeds versturen.

Een e-mail geldt als niet bezorgd wanneer de mailserver zegt dat het adres niet bestaat, of na 3 tijdelijke fouten in een week. De melding verdwijnt als ze weer vanaf dat adres schrijven of als een e-mail naar dat adres wordt bezorgd.

## Functietitel en foto

Personen met een bedrijfsadres krijgen een functietitel, foto, LinkedIn en plaats. Die gegevens worden opgezocht zoals [organisatiegegevens](organization-data.md). Op een gehoste Machine worden alleen hun naam en bedrijfsdomein opgehaald. Voor een foto ontvangt Gravatar een hash van hun werkadres, nooit het adres zelf. Je kunt dit uitschakelen in **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Hiermee schakel je ook het [web zoeken vóór een eerste meeting](calendar.md#ready-for-your-meetings) uit.

Met deze instelling schakel je ook het websitebezoek vóór een eerste meeting en het web zoeken uit (zie [Klaargezet voor je meetings](calendar.md#ready-for-your-meetings)).

Als de zoekfunctie gegevens over iemand vindt, toont hun pagina ook hun over-mij-tekst, hoe lang ze hun huidige functie al hebben en hun twee vorige functies. Voorbereidingen gebruiken die gegevens ook, maar de over-mij-tekst alleen als ze zelf geen bio hebben.

Je contacten worden verder aangevuld met gegevens die ze al hebben opgegeven: een titel, telefoonnummer en tijdzone uit Slack, een bio en plaats uit X, een kopregel en foto uit LinkedIn, functietitels uit Google Contacts en Salesflare, en een contactfoto uit Salesflare als die daar zelf wordt bewaard. Beweeg de muisaanwijzer over de regel onder hun naam om te zien waar die vandaan komt.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functietitels en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- en Telegram-foto's worden opgehaald via je WhatsApp-synchronisatie en je Telegram-chats-koppeling: maximaal 50 opvragingen per dag per dienst, alleen voor mensen die al in je Graph staan. WhatsApp-groepen delen die dagelijkse limiet. Bij een Facebook-verjaardagsimport wordt de profielfoto toegevoegd van iemand zonder foto, zodra je die opslaat ([Routines](routines.md)). De foto's blijven op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld met iemands gedeelde profiel. Foto's uit Google Contacts, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je naar jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Bij een import wordt je eigen rij overgeslagen.

Onder Over jou staan je adressen en waar ze vandaan komen. Je kunt ze wijzigen in **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens met een teamgenoot of vriend te delen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine in je berichten herkent, staan op hun pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een titel. Iemand die zegt je accountant of klant te zijn, is niet genoeg. Dat moet ook blijken uit jouw kant, bijvoorbeeld uit je eigen berichten of meetings met die persoon. Er wacht niets op je goedkeuring. Klopt er iets niet? Pas het aan met **Bewerken** op hun pagina of met **⋯** bij de regel onder **Recente wijzigingen**. The Machine leert van je aanpassingen.

## Wat het over iemand weet

Feiten over iemand staan op hun pagina, onder **Bekend over**. De algemene feiten staan onder Leren. Met **Toevoegen** voeg je een feit toe, in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** pas je het meteen aan.
- Met **Niet over** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

## Recente wijzigingen

Onder **Recente wijzigingen**, ingeklapt vlak boven de tijdlijn van een persoon, organisatie of project, staan de wijzigingen en nieuwe inzichten van je Machine: een rol, waar iemand werkt, hoe twee personen met elkaar verbonden zijn, een feit of een projectwijziging. Bij elke regel staat de datum en de bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet? Met **⋯** kun je die meteen aanpassen: **Bewerken**, **Verwijderen**, **Niet over** of **Ongedaan maken** om een project terug te zetten naar de vorige plek. Er worden drie regels getoond. Met **Meer tonen** zie je de rest.

Bij iemand die je Machine vandaag heeft bijgewerkt, staat een stip in de lijst Personen. Bovenaan de lijst staat **Vandaag 4 personen bijgewerkt**, met hun namen. Zie [The Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over die persoon, organisatie of dat project.
