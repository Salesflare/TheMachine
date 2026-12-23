---
title: Personen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: machine/graph/core.py, machine/people/crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 04d108ab276957d6
---
Iedereen met wie je contact hebt, met de meest nabije contacten bovenaan. De lijst komt uit je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen niemand toe totdat je terugschrijft. Ze staan onder Verborgen afzenders, onder de lijst: met **Als persoon tonen** voeg je iemand toe. Velden, tags en import werken voor alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters. Zie [Graph](graph.md).

Zoek op een naam of beschrijf wie je zoekt, bijvoorbeeld *advocaten in Londen*. Zie [Zoeken](graph.md#search).

Een gedeelde inbox (info@, klantenservice, de eigen naam van een winkel) telt mee voor de organisatie, niet als persoon. Dat blijft zo, ook nadat je ernaar hebt geschreven.

Iemand komt in de lijst zodra zijn naam bekend is. Een chat waarvan de afzender nog geen naam heeft, blijft in Inbox en komt bij Personen zodra de naam bekend wordt. De eigen naam van een dienst (LinkedIn, Slack) wordt nooit als naam gebruikt.

## Pagina van iemand

De link bovenaan brengt je terug naar de plek vanwaar je de pagina hebt geopend: **Inbox**, **To-do's** of **Agenda**, of **Personen** als je vanuit de lijst Personen kwam. Dit werkt hetzelfde op een computer en een telefoon.

Bovenaan staan de foto, naam, functietitel, organisatie en plaats, plus één regel over jullie contact ("Dagelijks contact · laatst contact gisteren · volgende meeting di. 27 okt."). Recent contact staat er als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Ouder contact staat als datum. Beweeg de aanwijzer erover voor de exacte datum. Daaronder:

- **Contact**: telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of te schrijven, of **Kopiëren**. Ook de **Verjaardag** staat hier, met de bron erbij (Google contacts, Google Calendar, Facebook, je notities of jijzelf). Zie [Graph](graph.md#birthday).
- **Met jou**: wat die persoon voor je is, als Werk- of privécontact, en je Familie of Fleet, met **Bekijk in Fleet**.
- **Network** (onder **Met jou**): als er geen Machine wordt gevonden, kun je met **Uitnodigen voor The Machine** een uitnodiging als concept maken. Op een telefoon staat de uitnodigingsknop onder de status.
- **Documenten**: de Google Docs- en Word-bestanden die die persoon bezit of als laatste heeft bewerkt, met de nieuwste bovenaan. Zie [Documenten](docs.md#on-people-and-projects).
- **Ook op**: de andere plekken waar je met die persoon praat. Met **Slack** open je die persoon in Slack, of de nieuwste Slack-thread met die persoon.
- De **Personen** en **Projecten** waar die persoon bij hoort, **Open tussen jullie** (beloftes van beide kanten, met **Als gedaan markeren** en **Laten vallen**) en de **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd als duidelijk is dat het om dezelfde persoon gaat, bijvoorbeeld een werkmail met het eigen adres van die persoon in cc. Dat gebeurt ook als iemand met wie je chat een gesprek boekt via de link die je die persoon stuurde, en het bedrijf of de achternaam overeenkomt.

Als de pagina de melding **Deze pagina kan niet worden geladen.** toont, tik je op **Opnieuw proberen**. Blijft de melding staan, open dan **Help** en daarna **Een bug melden**.

## Samenvatting

Een paar korte regels bovenaan iemands pagina: wat er is besloten, gevraagd, gepland of beloofd, met iedereen bij naam genoemd. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert eerst elke regel. Meestal gebeurt dit één keer per dag. Als er iets verandert, zoals een nieuwe deadline of een ingetrokken verzoek, gebeurt het binnen een paar uur.

Een vage regel wordt weggelaten. Als er niets specifieks te zeggen is, is er geen samenvatting. Elke regel linkt naar de bron. Berichten van één dag delen één datum met het aantal berichten erbij, en kunnen samen worden geopend.

Met **Bewerken** kun je de tekst aanpassen. Als er nieuws is, toont The Machine een **Voorgestelde update**, met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de tekst weer aan The Machine.

Meetingvoorbereidingen gebruiken de samenvatting, maar alleen de regels van de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team kan hem niet zien.

## Tijdlijn

Elke pagina van een persoon en organisatie heeft een tijdlijn, met het nieuwste bovenaan: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectupdates. Met de chips bovenaan kies je één bron tegelijk. Met **Meer tonen** laad je oudere items.

Meetings die nog moeten plaatsvinden staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting staat wie erbij was, met elke persoon maar één keer. Bij een meeting met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn van jou. De Graph van je team toont alleen wat je deelinstellingen toestaan. Op een pagina kun je boven de tijdlijn **Team** kiezen om te zien wat teamgenoten hebben gedeeld. Bij elk item staat van wie het komt. Met **Van mij** zie je alleen je eigen items.

### Reageren vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden, opent als chat zelf. Dat kan vanuit de tijdlijn, Zoeken, Inbox of een to-do. Onderaan staat het invoerveld. Je antwoord gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en vergelijkbare diensten.

Een e-mail waarop je kunt antwoorden, opent als thread, met het nieuwste bericht geopend. Daaronder staan **Antwoorden**, **Allen beantwoorden** en **Doorsturen**. Je antwoord komt in die thread en de velden **Aan** en **Onderwerp** zijn al ingevuld.

In een e-mailthread staat het onderwerp bovenaan in grote letters en wordt elk bericht als kaart weergegeven, met het nieuwste bovenaan. Oudere berichten zijn ingeklapt tot één regel. Tik op een regel om het bericht te openen. Ongelezen berichten blijven open. Bij een lange thread zie je het eerste en laatste bericht. Klik op **Meer berichten** om de rest te zien. Tik onder de afzender op **Aan …** voor Van, Aan, Cc en de datum. Bijlagen staan als kaarten die je kunt openen of downloaden.

Tik op de naam, foto of lege ruimte in de kop van een chat of e-mail om **Gespreksinformatie** te openen. Je vindt die ook onder **Meer opties** (⋮). Op een touchscreen wordt alleen de bediening die je indrukt kort gemarkeerd.

In Inbox op een breed scherm opent Gespreksinformatie naast het gesprek. Op een telefoon opent het op een eigen scherm. Scrol omlaag om de latere onderdelen te zien.

Gespreksinformatie toont met wie het gesprek is, het nummer of adres en het kanaal, **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (**Voltooide tonen** voor afgeronde items), foto's, bestanden, links, personen en organisaties met hun domeinen.

Items met een Graph-profiel openen hun eigen pagina. Met Terug ga je terug naar het gesprek en eventuele informatie die je hebt geopend.

Bij een groep, kanaal of e-mail aan meerdere personen staat bovenaan de eigen naam (een Slack-kanaal als #naam). WhatsApp- en Telegram-groepen tonen hun eigen foto als die beschikbaar is. Gespreksinformatie vermeldt eerst de personen van wie berichten zijn gezien, met de nieuwste bovenaan. Daarna volgen de overige leden die de dienst vermeldt, op naam. Bij elk bericht staat de foto of de initialen van de afzender.

Klik of tik in Inbox op een rij, of druk erop op Enter, om het gesprek op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met Omhoog en Omlaag ga je naar een ander gesprek. Als je niet kunt antwoorden, staat onderaan waarom.

Typ in een [Slack-kanaal of groeps-DM](slack.md#what-it-can-send) in het invoerveld om iets in het gesprek te plaatsen, of kies **Reageren in thread** bij een bericht. Sluit het threadantwoord met **×** om terug te gaan naar het kanaal. Je bericht verschijnt onderaan nadat je op **Versturen** hebt gedrukt.

Bij WhatsApp-berichten staan [vinkjes naast de tijd](whatsapp.md#what-it-reads) als de status bekend is. Andere apps tonen deze vinkjes niet.

In Inbox met twee panelen staan de e-mailthread en het antwoord midden in het gesprekspaneel. Als er genoeg ruimte is voor drie kolommen, blijft **Gespreksinformatie** rechts zichtbaar. Je ziet die dan niet in het menu **⋮**. Een gesprek dat in een eigen venster is geopend, heeft **Gespreksinformatie** nog wel in het menu.

Als alleen het deel van een e-mailadres vóór de @ als naam bekend is, toont Inbox, de gesprekskop en **Gespreksinformatie** het hele adres. Een weergavenaam van de bron of een bekende naam in de Graph wordt nog steeds als naam getoond.

Klik op de naam of foto van een afzender boven een chatbericht, op een naam in de e-mailkop of **Gespreksinformatie**, of op een @vermelding die The Machine herkent. Als er een profiel is, opent het in de Graph. Ga terug om verder te lezen waar je gebleven was.

Als er geen profiel is, opent de naam een menu met het adres of nummer, als dat bekend is. Met **Bericht** open je een bestaand één-op-ééngesprek van hetzelfde account, ook als het niet in de huidige Inbox-lijst staat. Met **Nieuwe to-do** maak je een to-do met de naam van die persoon. Als je op de naam op Enter of Spatie drukt, wordt de eerste actie geselecteerd. Druk op Escape om het menu te sluiten.

Als je Machine traag is of opnieuw opstart, verschijnt de naam van het gesprek meteen met Laden…. Als het gesprek niet bereikbaar is, verschijnt **Opnieuw proberen**.

Een chat ziet eruit als in een chatapp. Bovenaan staan de foto of initialen van de persoon met het app-pictogram, de naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon voegt Enter een nieuwe regel toe. Het toetsenbord verschijnt pas als je op het veld tikt.

Chats blijven bij het nieuwste bericht terwijl foto's worden geladen. Als je oudere berichten leest wanneer er iets binnenkomt, kies dan **Nieuwe berichten** om naar onderaan te gaan.

Op een telefoon opent een bericht op een eigen scherm. Tik linksboven op de pijl Terug of gebruik de Terug-knop van je telefoon om terug te gaan naar de lijst waar je vandaan kwam.

Een e-mailantwoord ziet eruit als in Gmail. Druk op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. De cursor staat dan in je tekst. Met het pictogram vóór de namen wissel je tussen de drie opties. Kies **Van** als je meer dan één adres hebt. Met de pijl naast **Aan** toon je Bcc en het onderwerp. Tik op een naam om het adres te zien, of op de × ernaast om de naam te verwijderen. Je handtekening en de geciteerde e-mail staan onder je tekst, achter **•••**.

Op een computer opent het antwoord als kaart onder het laatste bericht. De thread blijft erboven staan en je foto staat naast het antwoord. De namen staan op één regel. Klik erop om Aan, Cc en Bcc te wijzigen.

Met het menu aan het begin wissel je tussen Beantwoorden, Allen beantwoorden en Doorsturen. Je vindt er ook **Onderwerp bewerken** en **Openen in apart venster**. Daarmee opent het antwoord over het hele venster.

Druk op Ctrl+Enter of ⌘Enter om te versturen. Met Esc sluit je de kaart en bewaar je wat je hebt geschreven als concept. Met het prullenbakpictogram verwijder je het concept. Je kunt dit een paar seconden ongedaan maken met **Ongedaan maken**.

Op een telefoon, of na **Openen in apart venster**, brengt de pijl Terug je terug naar de thread. Je tekst blijft als concept aan het einde bewaard. Kies **Concept verwijderen** onder ⋮ om het weg te gooien.

Druk op de paperclip om een bestand te versturen: in het WhatsApp- of Intercom-veld, of bovenaan een e-mailantwoord. Op een telefoon kun je met de camera ernaast een foto maken. In een chat schuift de camera opzij terwijl je typt. Bestanden versturen kan via WhatsApp, Intercom en e-mail. Andere chats versturen alleen tekst. Elk bestand staat boven het invoerveld, met een × om het te verwijderen.

WhatsApp verstuurt één bestand per bericht. Je tekst komt eronder. Bij e-mail- en Intercom-antwoorden kun je maximaal vijf bestanden toevoegen. Je moet er tekst bij zetten.

Druk onder een e-mailthread op **Doorsturen** om de e-mail naar iemand anders te sturen. De e-mail wordt een nieuw bericht, niet onderdeel van de thread. De e-mail en bijlagen staan onder je tekst. Verwijder een bijlage met de ×.

Druk op het sterretje (**Maak een concept voor me**) voor een concept dat je kunt aanpassen. Er wordt niets verstuurd totdat je op Versturen drukt. Het menu **⋮** rechtsboven bevat **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, bevat het menu ook **Gespreksinformatie** en **Openen in**.

In Inbox en in een gespreksvenster wordt **Gespreksinformatie** aangegeven met een omcirkelde i. Buiten Inbox bevat het menu **⋮** ook **Openen in Inbox** als het gesprek in je Inbox staat. Hetzelfde bericht wordt daar geopend. Met de Terug-knop van je browser ga je terug naar de pagina vanwaar je het gesprek hebt geopend.

Als je vanuit het gesprek iemands profiel opent, brengt Terug je terug naar hetzelfde gesprek, met je leespositie behouden.

Zodra je op de knop drukt, staat er **Versturen…**. Het gesprek blijft open en je bericht verschijnt onderaan. Kies **Annuleren** naast **Wacht op versturen** om [het versturen te stoppen](inbox.md#open-and-reply). Bij een mislukte verzending staat er **Niet verstuurd**. Druk op **Opnieuw proberen** om het nog eens te proberen. Een verstuurd antwoord blijft in het gesprek staan, ook voordat de app het zelf heeft gesynchroniseerd.

Als je het gesprek opent vanuit een [to-do](cards.md), telt het verstuurde antwoord mee voor die to-do. Als je iemand een herinnering stuurt, gaat de to-do terug naar **Wacht op anderen**. Als je Machine moet lezen wat het antwoord heeft opgeleverd, staat er bij de to-do dat het antwoord is verstuurd en dat wordt gecontroleerd wat er nog moet gebeuren.

Als je het venster sluit zonder iets te versturen, wordt je tekst bewaard voor de volgende keer. Als een antwoord niet kon worden opgeslagen nadat je naar een ander gesprek bent gegaan, staat er een melding dat het niet is verstuurd. Open het oorspronkelijke gesprek om je concept terug te vinden.

Een verstuurd antwoord verschijnt in Activiteit, net als elk bericht dat je verstuurt. Als **Later versturen** of een doorgestuurd bericht is opgeslagen maar niet in de wachtrij kon worden gezet, blijft het in een to-do staan. Van daaruit kun je het versturen.

**Antwoorden** wordt alleen getoond als The Machine het antwoord kan versturen. Meetings, meldingen en gedeelde berichten van teamgenoten hebben deze optie niet.

## Werk en privé

De tabbladen **Werk** en **Privé** tonen personen op basis van hun Type, zoals dat op hun pagina staat. Je eigen keuze (**Bewerken**) heeft voorrang. Anders zijn je Familie en Vrienden, en familie of vrienden voor jou (een vrouw, een vader), privécontacten, welk adres ze ook gebruiken. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Met **Nieuwe persoon** bovenaan Personen, of **+** in de bovenbalk op een telefoon, voeg je iemand toe. Vul een naam in en, als je die hebt, een e-mailadres en organisatie. Als er al iemand in je Graph staat die erop lijkt, toont het formulier die persoon eerst, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt, blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan de pagina wijzig je de naam, functietitel, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen, wat die persoon voor je is en of het een werk- of privécontact is. Het veld **Notities** is voor informatie die je wilt onthouden. Notities blijven behouden wanneer je personen samenvoegt. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Op een computer wordt een lange naam in de kop van het bewerkscherm afgekort met een beletselteken. Beweeg de aanwijzer erover of kijk in het veld **Naam** om de volledige naam te zien.

De bewerkingsvelden gebruiken de volledige breedte van de pagina. Bij telefoon- en e-mailvelden blijft ruimte over voor een verwijderknop.

In **Contact** toont de LinkedIn-link de openbare gebruikersnaam, als die beschikbaar is. Anders staat er **LinkedIn-profiel**. Beide openen het opgeslagen profiel.

Je wijzigingen blijven staan, ook als de gegevens opnieuw worden opgezocht en wanneer je **Samenvoegen** en **Ongedaan maken** gebruikt. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam wist, wordt de naam uit de berichten teruggezet.

Klik op de foto om die te wijzigen: **Afbeelding uploaden**, kies een gevonden foto van die persoon of **Foto verwijderen**. Snijd de foto bij voordat je hem opslaat: versleep hem in de cirkel en zoom in met de schuifregelaar, het muiswiel of een knijpbeweging. Zoom uit tot de hele foto past. Grote telefoonfoto's worden kleiner gemaakt en automatisch rechtgezet. Met **Opslaan** wordt de nieuwe foto overal meteen getoond. De foto blijft op je Machine.

## Twee personen samenvoegen

Als twee personen misschien dezelfde zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Personen staat hoeveel mogelijke dubbelen er zijn. Met **Nakijken** zie je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze definitief uit elkaar. Je keuze wordt even bij het paar getoond. Daarna verdwijnt het paar uit de lijst. De lijst verdwijnt als er niets meer te beoordelen is.

Iemand met een adres dat alleen lijkt op dat van iemand die je kent, zoals acme-corp.example en acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om twee personen van verschillende domeinen samen te voegen, want iedereen kan die naam gebruiken. Twee adressen op verschillende domeinen worden alleen als mogelijke match voorgesteld als er nog iets anders overeenkomt, zoals dezelfde personen of een klein project. Bij alleen een voornaam ("Sam" en "Sam Lee") is meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt op een adres dat niet van jou is, wordt nooit als mogelijke match voorgesteld. Voeg in plaats daarvan je andere adressen toe onder Instellingen, [Je adressen](settings.md#your-addresses).

Als alleen een voornaam overeenkomt bij verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als het telefoonnummer of LinkedIn-profiel hetzelfde is.

Als alleen een voornaam overeenkomt met iemand uit een meeting die vanuit een chat is aangemaakt, of als het adres hoort bij iemand die je al kende en alleen de persoon in de chat zegt dat het adres van hem is, wordt het je gevraagd. The Machine opent nooit een link om dit te controleren.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit gekoppeld aan de personen die er via schrijven. Een werkcontact van buiten je bedrijf en een privéchat met alleen een naam gemeen worden niet automatisch samengevoegd. Ze worden ter beoordeling voorgelegd.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je als **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** maak je dat meteen voor alle paren ongedaan.

Als je zelf twee personen wilt samenvoegen, open je een van de pagina's. Kies daarna **⋯**, **Zelfde persoon als…** en de andere persoon. Op de pagina van de samengevoegde persoon staat onder **Samengevoegd vanuit** waarom ze zijn samengevoegd. Met **Ongedaan maken** splits je ze weer.

## Iemand definitief verwijderen

Open op de pagina het menu ⋯ en kies **Definitief verwijderen…**. Kies daarna **Verwijderen**. De persoon en wat je Machine over hem weet, worden verwijderd: de vermelding, adressen, opgezochte gegevens, berichten die alleen tussen jullie zijn uitgewisseld en notities over hem.

To-do's waarbij die persoon betrokken is, blijven staan, maar zijn naam wordt verwijderd. Hij wordt niet opnieuw toegevoegd, ook niet via een import of een to-do voor verjaardagen van Facebook met zijn naam of adres. Dit kun je niet ongedaan maken.

## Niet bezorgd

Als een e-mail aan iemand niet wordt bezorgd, staat **Niet bezorgd** met de datum naast het adres. Een ander adres van die persoon komt als eerste te staan. Nieuwe concepten worden nooit naar dat adres verstuurd als een ander adres bekend is. Als dit het enige adres is, waarschuwt het verstuurvenster je, maar je kunt de e-mail nog steeds versturen.

Een niet-bezorgde e-mail telt mee als de mailserver zegt dat het adres niet bestaat, of na 3 tijdelijke fouten binnen een week. De status verdwijnt als die persoon weer vanaf dat adres schrijft, of als een e-mail ernaartoe wel wordt bezorgd.

Als een filter een bezorgingsrapport verbergt, telt de e-mail nog steeds als niet bezorgd. Het rapport blijft buiten Inbox en maakt geen to-do aan of melding.

Als je dezelfde persoon vanaf hetzelfde postvak op twee adressen hebt gemaild en één e-mail niet is bezorgd, gebruikt een herinnering het werkende adres en de bijbehorende e-mailthread.
Zelfs als Personen die adressen niet koppelt, kan [opnieuw versturen tonen welk adres je moet gebruiken](follow-ups.md).

## Functietitel en foto

Van personen met een bedrijfsadres worden een functietitel, foto, LinkedIn-profiel en woonplaats opgezocht, net als [organisatiegegevens](organization-data.md). Op een gehoste Machine worden alleen hun naam en bedrijfsdomein opgezocht. Voor een foto stuurt Gravatar een hash van hun werkadres, nooit het adres zelf. Je kunt dit uitschakelen in **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Hierdoor wordt ook het [web zoeken voorafgaand aan een eerste meeting](calendar.md#ready-for-your-meetings) uitgeschakeld.

Deze instelling schakelt ook het lezen van websites voorafgaand aan een eerste meeting en het zoeken op internet uit (zie [Klaargezet voor je meetings](calendar.md#ready-for-your-meetings)).

Als de zoekfunctie informatie over iemand vindt, toont diens pagina ook de beschrijving, hoelang die persoon de huidige functie al heeft en de twee functies daarvoor. De voorbereidingen gebruiken die informatie ook. De beschrijving wordt alleen gebruikt als iemand geen eigen bio heeft.

Je connecties worden aangevuld met informatie die al is opgezocht: een functietitel, telefoonnummer en tijdzone uit Slack, een bio en plaats uit X, een kopregel en foto uit LinkedIn, functietitels uit Google contacts en Salesflare, en een contactfoto uit Salesflare als die daar is opgeslagen. Beweeg de aanwijzer over de regel onder de naam om te zien waar de informatie vandaan komt.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functietitels en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- en Telegram-foto's van personen worden opgehaald via je WhatsApp-synchronisatie en de koppeling met je Telegram-chats: maximaal 50 opzoekingen per dag voor elk, alleen voor personen die al in je Graph staan. WhatsApp-groepen delen dezelfde dagelijkse limiet. Een import van Facebook-verjaardagen voegt de profielfoto toe van iemand zonder foto wanneer je die opslaat ([Routines](routines.md)). De foto's blijven op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld bij iemands gedeelde gegevens. Foto's uit Google contacts, WhatsApp, Telegram of Facebook en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je naar jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Bij een import wordt je eigen rij overgeslagen.

Onder Over jou staan je adressen en de bron van elk adres. Je kunt ze wijzigen in **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je contactgegevens met een teamgenoot of vriend te delen. Zie [Een contact delen](share-contact.md).

## Wat die persoon voor je is

Rollen die je Machine in je berichten herkent, staan op de pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een functietitel. Alleen zeggen dat iemand je boekhouder of klant is, is niet genoeg. Dat moet ook uit jouw kant blijken, bijvoorbeeld uit je eigen berichten of meetings met die persoon. Je hoeft er niet op te wachten. Klopt het niet? Pas het aan met **Bewerken** op de pagina, of met **⋯** op de regel onder **Recente wijzigingen**. The Machine leert van je aanpassingen.

Zoeken en chatten vinden personen ook op basis van hun rol. Vraag bijvoorbeeld: “Waar heeft mijn boekhouder om gevraagd?” Zie [Een vraag stellen](keyboard.md#ask-a-question).

## Wat The Machine over iemand weet

Feiten over iemand staan op diens pagina onder **Bekend over**. Onder Leren staan de algemene feiten. Met **Toevoegen** voeg je er een toe in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** pas je het meteen aan.
- Met **Niet over deze persoon** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

## Recente wijzigingen

Onder **Recente wijzigingen**, ingeklapt vlak boven de tijdlijn van een persoon, organisatie of project, zie je wat je Machine over die persoon, organisatie of dat project heeft gewijzigd of geleerd: een rol, waar iemand werkt, hoe twee personen verwant zijn, een feit of een projectwijziging. Bij elke regel staan de datum en de bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet? Met **⋯** kun je die meteen aanpassen: **Bewerken**, **Verwijderen**, **Niet over deze persoon** of **Ongedaan maken** om een project terug te zetten naar de vorige plek. Er worden drie regels getoond. Met **Meer tonen** zie je de rest.

Bij iemand die je Machine vandaag heeft bijgewerkt, staat een stip in de lijst Personen. Bovenaan de lijst staat **Vandaag 4 personen bijgewerkt** met hun namen. Zie [Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over die persoon, organisatie of dat project. Bij een project geeft **Pak dit op** het hele project over als doel waar je Machine naartoe werkt (zie [Doelen](dashboard.md)).
