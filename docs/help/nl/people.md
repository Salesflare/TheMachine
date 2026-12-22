---
title: Mensen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: c11e0c4a3308126f
---
Iedereen met wie je contact hebt, met wie je het meest contact hebt bovenaan, op basis van je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen niemand toe tot je antwoordt. Ze staan onder Verborgen afzenders, onder de lijst: met Weergeven als persoon voeg je iemand toe. Velden, tags en importeren werken in alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters: zie [Graph](graph.md).

Een gedeelde inbox (info@, klantenservice, de naam van een winkel) telt voor de organisatie, niet als persoon, ook niet nadat je ernaar schrijft.

Iemand staat in de lijst zodra zijn naam binnenkomt. Een chat waarvan de afzender nog geen naam heeft, blijft in Inbox en komt bij Mensen zodra de naam binnen is. De naam van een dienst (LinkedIn, Slack) wordt nooit als naam van die persoon gebruikt.

## De pagina van iemand

De link bovenaan brengt je terug naar de plek vanwaar je de pagina hebt geopend: **Inbox**, **To-do's** of **Kalender**, of **Mensen** als je de pagina vanuit de lijst Mensen hebt geopend. Dit werkt hetzelfde op een computer en een telefoon.

Bovenaan staan de foto, naam, titel, organisatie en locatie, gevolgd door één regel over hoe je contact hebt ("Dagelijks contact · laatst gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Oudere contacten worden als datum weergegeven. Beweeg de aanwijzer erover voor de exacte datum. Daaronder staat:

- **Contact**: telefoonnummers en e-mailadressen. Tik erop om te bellen of te schrijven, of **Kopiëren** om het te kopiëren. De **Verjaardag** staat hier ook, met de bron erbij (Google Contacts, Google Calendar, Facebook, je notities of jij): zie [Graph](graph.md#birthday).
- **Met jou**: wat iemand voor jou is, Werk- of Privécontact, en je Familie of Fleet, met **Bekijk in Fleet**.
- **Network** (onder **Met jou**): als er geen Machine wordt gevonden, kun je met **Uitnodigen voor The Machine** een uitnodiging opstellen. Op een telefoon staat de uitnodigingsknop onder de status.
- **Documenten**: de Google Docs- en Word-bestanden die iemand bezit of het laatst heeft bewerkt, nieuwste eerst. Zie [Documenten](docs.md#on-people-and-projects).
- **Ook op**: de andere plekken waar je met iemand praat. Met **Slack** open je die persoon in Slack, of je nieuwste Slack-thread met die persoon.
- De **Mensen** en **Projecten** waar iemand deel van uitmaakt, **Open tussen jullie** (beloftes van beide kanten, met **Als gedaan markeren** en **Laten vallen**) en de **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd als duidelijk is dat ze bij dezelfde persoon horen, bijvoorbeeld een werkmail met hun eigen adres in cc. Dat gebeurt ook als iemand met wie je chat een gesprek boekt via de link die je diegene hebt gestuurd, en diens bedrijf of achternaam overeenkomt.

Als de pagina de melding **Deze pagina kan niet worden geladen.** toont, tik je op **Opnieuw proberen**. Blijft de melding staan, open dan **Help** en daarna **Een bug melden**.

## Samenvatting

Bovenaan iemands pagina staan een paar korte regels over wat is besloten, gevraagd, gepland of beloofd, met alle betrokkenen bij naam. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert elke regel eerst. Meestal gebeurt dat eenmaal per dag. Als er iets verandert, zoals een nieuwe deadline of een ingetrokken verzoek, gebeurt het binnen een paar uur.

Een vage regel wordt weggelaten. Als er niets concreets te melden is, is er geen samenvatting. Elke regel verwijst naar de bron: berichten van dezelfde dag delen één datum met het aantal berichten erbij en kunnen samen worden geopend.

Met **Bewerken** kun je de tekst aanpassen. Als er nieuws is, toont The Machine een **Voorgestelde update**, met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de samenvatting weer aan The Machine.

De voorbereiding van meetings gebruikt de samenvatting, alleen de regels aan de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team kan die niet zien.

## Tijdlijn

Elke pagina van een persoon en organisatie heeft een tijdlijn, nieuwste eerst: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectupdates. Met de filters bovenaan kies je één bron tegelijk. Met **Meer tonen** laad je oudere items.

Meetings die nog moeten plaatsvinden staan bovenaan onder **Binnenkort**, de eerstvolgende eerst. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting staat wie erbij was, elke persoon één keer. Bij een meeting met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn privé: de Team-Graph toont alleen wat je deelinstellingen toestaan. Op een pagina voegt **Team** boven de tijdlijn gedeelde informatie van teamgenoten toe. Bij elk item staat van wie het komt. Met **Van mij** zie je alleen je eigen informatie.

### Antwoorden vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden, wordt geopend als chat zelf, vanuit de tijdlijn, Zoeken, Inbox of een to-do, met het invoerveld onderaan. Een chatantwoord gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en vergelijkbare diensten.

Een e-mail waarop je kunt antwoorden, wordt geopend in de thread, met de nieuwste e-mail open en **Antwoorden**, **Allen beantwoorden** en **Doorsturen** eronder. Je antwoord komt in die thread, met **Aan** en **Onderwerp** ingevuld.

Een e-mailthread toont het onderwerp groot bovenaan en elk bericht als kaart, met het nieuwste bovenaan het scherm. Oudere berichten zijn ingeklapt tot één regel. Tik op een bericht om het te openen. Ongelezen berichten blijven open. Bij een lange thread zie je het eerste en laatste bericht. Klik op **meer berichten** voor de rest. Tik op **aan …** onder de afzender voor Van, Aan, Cc en de datum. Bijlagen staan als kaarten die je kunt openen of downloaden.

Tik op de naam, foto of lege ruimte in de kop van een chat of e-mail om **Gespreksinformatie** te openen. Je vindt die ook onder **Meer opties** (⋮). Op een touchscreen licht alleen de knop die je indrukt kort op.

In Inbox op een breed scherm wordt Gespreksinformatie naast het gesprek geopend. Op een telefoon wordt die op een eigen scherm geopend. Scrol omlaag om de latere onderdelen te zien.

In Gespreksinformatie zie je met wie het gesprek is, hun nummer of adres en het kanaal, **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (**Afgeronde tonen** voor afgeronde to-do's), foto's, bestanden, links, mensen en organisaties met hun domeinen.

Items met een Graph-profiel openen hun eigen pagina. Met Terug ga je terug naar het gesprek en eventuele informatie die je had geopend.

Een groep, kanaal of e-mail aan meerdere mensen toont bovenaan de eigen naam (een Slack-kanaal als #naam). WhatsApp- en Telegram-groepen tonen hun eigen foto als die beschikbaar is. Gespreksinformatie toont eerst de mensen van wie berichten zijn gezien, nieuwste eerst, gevolgd door de andere leden die de dienst vermeldt, op naam. Elk bericht toont de foto of initialen van de afzender.

Klik of tik in Inbox op een rij, of druk erop op Enter, om het gesprek op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en wordt het gesprek ernaast geopend. Met Omhoog en Omlaag ga je naar een ander gesprek. Als je niet kunt antwoorden, staat onderaan waarom.

Typ in een [Slack-kanaal of groeps-DM](slack.md#what-it-can-send) in het invoerveld om een bericht in het gesprek te plaatsen, of kies **Reageren in thread** bij een bericht. Sluit het threadantwoord met **×** om terug te gaan naar het kanaal. Nadat je op **Versturen** hebt gedrukt, staat je bericht onderaan.

Bij WhatsApp-berichten staan [vinkjes naast de tijd](whatsapp.md#what-it-reads) als de status bekend is. Andere apps tonen deze vinkjes niet.

In Inbox naast elkaar staan de e-mailthread en het antwoord in het midden van het gesprekspaneel. Als er genoeg ruimte is voor drie kolommen, blijft **Gespreksinformatie** rechts in beeld. Je ziet die dan niet in het menu **⋮**. Bij een gesprek dat in een eigen venster is geopend, staat **Gespreksinformatie** wel in het menu.

Als de enige naam afkomstig is van het deel van een e-mailadres vóór de @, tonen Inbox, de kop van het gesprek en **Gespreksinformatie** het volledige adres. Een weergavenaam uit de bron of een bekende naam in de Graph blijft als naam zichtbaar.

Klik op de naam of foto van een afzender boven een chatbericht, op een naam in een e-mailkop of **Gespreksinformatie**, of op een @vermelding die The Machine herkent. Als er een profiel is, wordt het in de Graph geopend. Ga terug om verder te lezen waar je was gebleven.

Als er geen profiel is, opent de naam een menu met het adres of nummer, als dat beschikbaar is. Met **Bericht** open je een bestaande één-op-éénconversatie vanuit hetzelfde account, ook als die niet in de huidige lijst van Inbox staat. Met **Nieuwe to-do** maak je een to-do met de naam van die persoon. Druk op Enter of Spatie terwijl de naam is geselecteerd om de eerste actie te kiezen. Druk op Escape om het menu te sluiten.

Als je Machine traag is of opnieuw wordt opgestart, verschijnt de naam van het gesprek meteen met Laden… en **Opnieuw proberen** als het gesprek niet bereikbaar is.

Een chat ziet eruit als een chatapp. Bovenaan staan de foto of initialen van de persoon met het pictogram van de app, de naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon voegt Enter een nieuwe regel toe en opent het toetsenbord pas als je op het veld tikt.

Chats blijven bij het nieuwste bericht terwijl foto's laden. Als je oudere berichten leest wanneer er iets binnenkomt, kies je **Nieuwe berichten** om naar onderaan te gaan.

Op een telefoon wordt een bericht op een eigen scherm geopend. Tik op de pijl linksboven of gebruik Terug op je telefoon om terug te gaan naar de lijst waar je vandaan kwam.

Een e-mailantwoord ziet eruit als in Gmail. Druk op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. De cursor staat dan in je tekst. Met het pictogram vóór de namen wissel je tussen de drie opties. Kies **Van** als je meer dan één adres hebt. Met de pijl naast **Aan** toon je Bcc en het onderwerp. Tik op een naam om het adres te zien, of op × om die te verwijderen. Je handtekening en de geciteerde e-mail, achter **•••**, staan onder je tekst.

Op een computer wordt het antwoord geopend als kaart onder het laatste bericht, met de thread erboven en je foto ernaast. De namen staan op één regel. Klik erop om Aan, Cc en Bcc te wijzigen.

Met het menu aan het begin wissel je tussen Antwoorden, Allen beantwoorden en Doorsturen. Het bevat ook **Onderwerp bewerken** en **Openen in apart venster**, waarmee je het antwoord in het volledige venster opent.

Druk op Ctrl+Enter of ⌘Enter om te versturen. Met Esc sluit je de kaart en bewaar je wat je hebt geschreven als concept. Met het prullenbakpictogram verwijder je het concept; enkele seconden lang kun je dat met **Ongedaan maken** terugdraaien.

Op een telefoon of na **Openen in apart venster** brengt de pijl terug naar de thread. Wat je hebt geschreven blijft als concept onderaan staan. Kies **Concept verwijderen** onder ⋮ om het weg te gooien.

Druk op de paperclip om een bestand te versturen: in het WhatsApp- of Intercom-veld, of bovenaan een e-mailantwoord. Op een telefoon maakt de camera ernaast een foto. In een chat gaat de camera opzij terwijl je typt. Bestanden kunnen via WhatsApp, Intercom en e-mail worden verstuurd. Andere chats versturen alleen tekst. Elk bestand staat boven het invoerveld met een × om het te verwijderen.

WhatsApp verstuurt één bestand per bericht. De tekst die je typt komt eronder. In een e-mail- of Intercom-antwoord kun je maximaal vijf bestanden toevoegen en moet je ook tekst invoeren.

Druk op **Doorsturen** onder een e-mailthread om die naar iemand anders te sturen. De e-mail wordt als nieuwe e-mail verstuurd, niet in de thread, met de e-mail en bijlagen onder je tekst. Verwijder een bijlage met de ×.

Druk op het sterretje (**Maak een concept voor me**) om een concept te maken dat je kunt aanpassen. Er wordt niets verstuurd tot je op versturen drukt. Het menu **⋮** rechtsboven bevat **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, staan **Gespreksinformatie** en **Openen in** er ook.

In Inbox en in een gespreksvenster wordt **Gespreksinformatie** aangeduid met een omcirkelde i. Buiten Inbox biedt het menu **⋮** ook **Openen in Inbox** als het gesprek in Inbox staat. Zo open je daar hetzelfde bericht. Met de terugknop van je browser ga je terug naar de pagina waar het gesprek vandaan kwam.

Als je vanuit het gesprek iemands profiel opent, brengt Terug je terug naar hetzelfde gesprek en blijf je op dezelfde plek.

Zodra je op de knop drukt, staat er **Versturen…**. Het gesprek blijft open en je bericht staat onderaan. Kies **Annuleren** naast **Wacht op versturen** om [het versturen te stoppen](inbox.md#open-and-reply). Als versturen mislukt, staat er **Niet verstuurd**. Druk op **Opnieuw proberen** om het nog eens te proberen. Een verstuurd antwoord blijft in het gesprek staan, ook voordat de app zelf is gesynchroniseerd.

Als je het gesprek vanuit een [to-do](cards.md) opent, telt het verstuurde antwoord mee voor die to-do. Een herinnering zet de to-do terug op **Wacht op anderen**. Als je Machine moet lezen wat het antwoord heeft gedaan, laat de to-do zien dat het antwoord is verstuurd en dat wordt gecontroleerd wat er nog moet gebeuren.

Als je het venster sluit zonder te versturen, wordt je tekst bewaard voor de volgende keer. Als een antwoord niet kon worden opgeslagen nadat je naar een ander gesprek bent gegaan, krijg je de melding dat het niet is verstuurd. Open het oorspronkelijke gesprek om je concept terug te vinden.

Een verstuurd antwoord verschijnt in Activiteit, net als elk ander bericht dat je verstuurt. Als **Later versturen** of een doorgestuurd bericht is opgeslagen maar niet in de wachtrij kon worden gezet, staat het in een to-do zodat je het van daaruit kunt versturen.

**Antwoorden** wordt alleen getoond op plekken waar The Machine het antwoord kan versturen. Meetings, meldingen en gedeelde berichten van teamgenoten hebben deze optie niet.

## Werk en Privé

De tabbladen **Werk** en **Privé** tonen mensen op basis van hun type, dat op hun pagina staat. Je eigen keuze (**Bewerken**) gaat voor. Anders zijn je familie en vrienden, en familie of vrienden voor jou (een vrouw, een vader), privécontacten, ongeacht vanaf welk adres ze schrijven. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Met **Nieuwe persoon** bovenaan Mensen, of **+** in de bovenbalk op een telefoon, voeg je iemand toe. Vul een naam in, en een e-mailadres en organisatie als je die weet. Als er al iemand vergelijkbaars in je Graph staat, toont het formulier die persoon eerst, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan de pagina wijzig je de naam, titel, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen, wat iemand voor je is en of het een werk- of privécontact is. Het veld **Notities** is bedoeld voor dingen die je wilt onthouden. Notities blijven behouden na samenvoegen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Op een computer wordt een lange naam in de bewerkkop afgekort met een beletselteken als die niet past. Beweeg de aanwijzer erover of kijk in het veld **Naam** om de volledige naam te zien.

De bewerkvelden gebruiken de volledige breedte van de pagina. Bij de telefoon- en e-mailregels blijft ruimte vrij voor een verwijderknop.

In **Contact** toont de LinkedIn-link de openbare gebruikersnaam als die beschikbaar is. Anders staat er **LinkedIn-profiel**. Beide openen het opgeslagen profiel.

Je wijzigingen blijven behouden als de gegevens opnieuw worden opgezocht, en ook na **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam leegt, komt de naam uit de berichten terug.

Klik op de foto om die te wijzigen: kies **Afbeelding uploaden**, een gevonden foto of **Foto verwijderen**. Snijd de foto bij voordat je die opslaat: sleep om de foto in de cirkel te verplaatsen en zoom uit met de schuifregelaar, het muiswiel of een knijpbeweging tot de hele foto past. Grote telefoonfoto's worden automatisch verkleind en rechtgezet. Met **Opslaan** wordt de nieuwe foto meteen overal getoond. De foto blijft op je Machine.

## Twee mensen samenvoegen

Als twee mensen mogelijk dezelfde persoon zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Mensen staat hoeveel mogelijke dubbels er zijn. Met **Nakijken** open je de personen onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief alle berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze voorgoed apart. Je antwoord wordt even bij het paar getoond, waarna het paar uit de lijst verdwijnt. De lijst verdwijnt als er niets meer te beoordelen is.

Iemand met een adres dat alleen lijkt op een adres dat je kent, zoals acme-corp.example en acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om iemand op twee verschillende domeinen samen te voegen, omdat iedereen die naam kan typen. Twee adressen op verschillende domeinen worden alleen voorgesteld als er iets anders is dat ze met elkaar verbindt, zoals dezelfde mensen of een klein project. Voor alleen een voornaam ("Sam" en "Sam Lee") is meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt op een adres dat niet van jou is, wordt nooit voorgesteld. Voeg in plaats daarvan je andere adressen toe via Instellingen, [Je adressen](settings.md#your-addresses).

Als alleen de voornaam overeenkomt bij verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als ze hetzelfde telefoonnummer of LinkedIn-profiel hebben.

Als alleen een voornaam overeenkomt bij een meeting die vanuit een chat is aangemaakt, of als het adres van iemand is die je al kende en alleen de persoon in de chat zegt dat het diens adres is, wordt het je gevraagd. The Machine opent nooit een link om dit uit te zoeken.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit samengevoegd met de mensen die via dat adres schrijven. Een werkcontact van buiten je bedrijf en een privéchat met alleen een naam gemeen worden niet automatisch samengevoegd. Ze worden als vraag weergegeven.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je als **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** maak je ze direct weer allemaal ongedaan.

Als je zelf twee mensen wilt samenvoegen, open je een van hen en kies je **⋯**, **Zelfde persoon als…** en de andere persoon. Op de pagina van de samengevoegde persoon staat onder **Samengevoegd vanuit** waarom ze zijn samengevoegd. Met **Ongedaan maken** maak je dit weer ongedaan.

## Iemand definitief verwijderen

Open het menu ⋯ op de pagina en kies **Definitief verwijderen…** en daarna **Verwijderen**. Zo verwijder je de persoon en alles wat je Machine over die persoon weet: de vermelding, adressen, opgezochte gegevens, berichten die alleen tussen jullie twee zijn uitgewisseld en notities over die persoon.

To-do's waarbij die persoon betrokken is, blijven staan, maar de naam wordt verwijderd. De persoon wordt niet opnieuw toegevoegd, ook niet via een import of een to-do over Facebook-verjaardagen met diens naam of adres. Dit kan niet ongedaan worden gemaakt.

## Teruggestuurd

Als een e-mail aan iemand wordt teruggestuurd, staat **Teruggestuurd** bij het adres, met de datum. Een ander adres van die persoon wordt dan bovenaan gezet. Nieuwe concepten worden niet naar dat adres gestuurd als er een ander adres bekend is. Is dit het enige adres, dan waarschuwt het verzendvenster je, maar kun je de e-mail nog steeds versturen.

Een teruggestuurde e-mail telt mee als de mailserver zegt dat het adres niet bestaat, of na 3 tijdelijke fouten binnen een week. De melding verdwijnt als die persoon weer vanaf dat adres schrijft of als een e-mail naar dat adres wordt afgeleverd.

Als een filter een bezorgingsrapport verbergt, telt de teruggestuurde e-mail nog steeds mee. Het rapport blijft uit Inbox en maakt geen to-do aan of stuurt geen melding.

Als je dezelfde persoon vanaf dezelfde mailbox op twee adressen hebt gemaild en één e-mail wordt teruggestuurd, gebruikt een vervolgbericht het werkende adres en de bijbehorende e-mailthread.
Ook als Mensen die adressen niet koppelt, [kan een nieuwe verzending laten zien welk adres je moet gebruiken](follow-ups.md).

## Functietitel en foto

Bij mensen met een bedrijfsadres worden een functietitel, foto, LinkedIn en stad opgezocht, net als [organisatiegegevens](organization-data.md). Op een gehoste Machine worden alleen hun naam en bedrijfsdomein opgezocht. Voor een foto krijgt Gravatar een hash van hun werkadres, nooit het adres zelf. Schakel dit uit via **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Hiermee schakel je ook het [web zoeken vóór een eerste meeting](calendar.md#ready-for-your-meetings) uit.

Met deze instelling schakel je ook het lezen van websites vóór een eerste meeting en het zoeken op internet uit (zie [Klaargezet voor je meetings](calendar.md#ready-for-your-meetings)).

Als de gegevens zijn opgezocht, toont de pagina ook de over-tekst, hoelang iemand de huidige functie heeft en de twee functies daarvoor. De voorbereiding leest deze gegevens ook. De over-tekst wordt alleen gebruikt als iemand geen eigen bio heeft.

Je contacten krijgen meer informatie uit bronnen die ze al hebben gelezen: een titel, telefoonnummer en tijdzone uit Slack, een bio en locatie uit X, een kopregel en foto uit LinkedIn, functietitels uit Google Contacts en Salesflare en een contactfoto uit Salesflare als die daar zelf is opgeslagen. Beweeg de aanwijzer over de regel onder de naam om te zien waar de informatie vandaan komt.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functietitels en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- en Telegram-foto's komen via je WhatsApp-synchronisatie en je Telegram-chatkoppeling: maximaal 50 opzoekingen per dag per dienst, alleen voor mensen die al in je Graph staan. WhatsApp-groepen delen die dagelijkse limiet. Als je een Facebook-verjaardagenimport opslaat, wordt de profielfoto toegevoegd van iemand die nog geen foto heeft ([Routines](routines.md)). De foto's blijven op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld met iemands gedeelde profiel. Foto's uit Google Contacts, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Bij een import wordt je eigen rij overgeslagen.

Over jou toont je adressen en waar elk adres vandaan komt. Wijzig ze via **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens met een teamgenoot of vriend te delen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine in je berichten herkent, staan op de pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een titel. Dat iemand zegt je boekhouder of klant te zijn, is niet genoeg: dat moet ook blijken uit jouw kant, bijvoorbeeld uit je eigen berichten of meetings met die persoon. Je hoeft er zelf niets over te zeggen. Klopt het niet? Met **Bewerken** op de pagina of **⋯** bij de regel in **Recente wijzigingen** pas je het aan. Je Machine leert van je wijzigingen.

## Wat je Machine over iemand weet

Feiten over iemand staan op diens pagina onder **Bekend over**. Bij Leren staan de algemene feiten. Met **Toevoegen** voeg je er een toe, in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** wijzig je het direct.
- Met **Niet over** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

## Recente wijzigingen

**Recente wijzigingen**, ingeklapt net boven de tijdlijn van een persoon, organisatie of project, toont wat je Machine over die persoon, organisatie of dat project heeft gewijzigd of geleerd: een rol, waar iemand werkt, hoe twee mensen met elkaar verbonden zijn, een feit of een projectupdate. Elke regel heeft een datum en bron. Tik op de bron om het bericht te lezen.

Als een regel niet klopt, kun je die direct aanpassen via **⋯**: **Bewerken**, **Verwijderen**, **Niet over** of **Ongedaan maken** om een project terug te zetten naar de vorige plek. Er worden drie regels getoond. Met **Meer tonen** zie je de rest.

Bij iemand die je Machine vandaag heeft bijgewerkt, staat een klein bolletje in de lijst Mensen. Bovenaan de lijst staat **Vandaag 4 mensen bijgewerkt**, met hun namen erbij. Zie [Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over die persoon, organisatie of dat project. Bij een project draagt **Pak dit op** het hele project over als doel waar je Machine aan werkt (zie [Doelen](dashboard.md)).
