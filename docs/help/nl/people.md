---
title: Personen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: machine/graph/core.py, machine/people/crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 2780d2176bc1fe20
---
Iedereen met wie je contact hebt, op volgorde van hoe vaak je contact hebt. De lijst komt uit je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen niemand toe totdat je antwoordt. Ze staan onder Verborgen afzenders, onderaan de lijst. Met Weergeven als persoon voeg je iemand toe. Velden, tags en importeren werken op alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters: zie [Graph](graph.md).

Zoek op een naam of beschrijf wie je zoekt, zoals *advocaten in Londen*: zie [Zoeken](graph.md#search).

Een gedeelde inbox (info@, klantenservice, de naam van een winkel) telt voor de organisatie, niet als persoon, ook niet nadat je ernaar hebt geschreven.

Iemand verschijnt in de lijst zodra zijn naam bekend is. Een chat waarvan de afzender nog geen naam heeft, blijft in Inbox en komt bij Personen te staan zodra de naam bekend is. De naam van een dienst (LinkedIn, Slack) wordt nooit als zijn naam gebruikt.

## De pagina van iemand

De link bovenaan brengt je terug naar de plek waar je de pagina hebt geopend: **Inbox**, **To-do's** of **Agenda**, of **Personen** vanuit de lijst Personen. Dit werkt hetzelfde op een computer en een telefoon.

Bovenaan staan zijn foto, naam, functietitel, organisatie en plaats, plus één regel over jullie contact ("Dagelijks contact · laatst gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Oudere contacten worden als datum weergegeven. Beweeg de muisaanwijzer erover voor de exacte datum. Daaronder:

- **Contact**: zijn telefoonnummers en e-mailadressen. Tik erop om te bellen of schrijven, of kies **Kopiëren**. Zijn **Verjaardag** staat hier ook, met de bron (Google-contacten, Google Calendar, Facebook, je notities of jij): zie [Graph](graph.md#birthday).
- **Met jou**: wat hij voor je is, Werk- of privécontact, en je familie of Fleet, met **Bekijk in Fleet**.
- **Network** (onder **Met jou**): als er geen Machine wordt gevonden, kun je met **Uitnodigen voor The Machine** een uitnodiging opstellen. Op een telefoon staat de uitnodigingsknop onder de status.
- **Documenten**: de Google Docs- en Word-bestanden waarvan hij eigenaar is of die hij als laatste heeft bewerkt, nieuwste eerst. Zie [Documenten](docs.md#on-people-and-projects).
- **Ook op**: de andere plekken waar je met hem praat. **Slack** opent hem in Slack, of opent je nieuwste Slack-thread met hem.
- **Personen** en **Projecten** waar hij deel van uitmaakt, **Open tussen jullie** (beloftes over en weer, met **Als gedaan markeren** en **Laten vallen**) en zijn **Tijdlijn**.

Zijn adressen en chats worden automatisch samengevoegd als duidelijk is dat ze bij dezelfde persoon horen, bijvoorbeeld een werkmail met zijn eigen adres in CC. Ook als iemand met wie je chat een gesprek boekt via de link die je hem stuurde, en zijn bedrijf of achternaam overeenkomt.

Als de pagina de melding **Deze pagina kan niet worden geladen.** toont, tik je op **Opnieuw proberen**. Blijft de melding verschijnen, open dan **Help** en kies **Een bug melden**.

## Samenvatting

Een paar korte regels bovenaan iemands pagina: wat is besloten, gevraagd, gepland of beloofd, met alle namen erbij. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert elke regel eerst. Meestal gebeurt dit eenmaal per dag. Als er iets verandert, zoals een nieuwe deadline of een ingetrokken verzoek, gebeurt het binnen een paar uur.

Een vage regel wordt weggelaten. Als er niets concreets te melden is, verschijnt er geen samenvatting. Elke regel linkt naar de bron. Berichten van één dag delen één datum met het aantal berichten en kunnen tegelijk worden geopend.

**Bewerken** om de tekst aan te passen. Als er nieuws is, toont The Machine een **Voorgestelde update** met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** laat je The Machine de tekst weer aanpassen.

De voorbereiding van meetings gebruikt deze samenvatting, maar alleen de regels aan de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team kan hem niet zien.

## Tijdlijn

Elke pagina van een persoon of organisatie heeft een tijdlijn, nieuwste eerst: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectwijzigingen. Met de filters bovenaan bekijk je één bron tegelijk. Met **Meer tonen** laad je oudere items.

Meetings die nog moeten plaatsvinden staan bovenaan onder **Binnenkort**, met de eerstvolgende eerst. Met **Alles wat eraan komt tonen** bekijk je de rest. Bij een meeting staat wie erbij was, met elke persoon één keer. Bij een meeting met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn van jou. De Graph van je team toont alleen wat je deelregels toestaan. Op een pagina toont **Team** boven de tijdlijn wat teamgenoten hebben gedeeld, met bij elk item wie het heeft gedeeld. **Van mij** toont alleen jouw items.

### Antwoorden vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden, opent als chat zelf vanuit de tijdlijn, Zoeken, Inbox of een to-do, met het invoerveld onderaan. Een chatantwoord gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en dergelijke.

Een e-mail waarop je kunt antwoorden, opent als thread met het nieuwste bericht open. Daaronder staan **Antwoorden**, **Allen beantwoorden** en **Doorsturen**. Je antwoord komt in die thread terecht, met **Aan** en **Onderwerp** al ingevuld.

Een e-mailthread toont het onderwerp groot bovenaan en elk bericht als kaart, met het nieuwste bovenaan het scherm. Oudere berichten zijn samengevouwen tot één regel. Tik erop om ze te openen. Ongelezen berichten blijven open. Bij een lange thread worden het eerste en laatste bericht getoond. Klik op **meer berichten** om de rest te bekijken. Tik onder een afzender op **aan …** voor Van, Aan, Cc en de datum. Bijlagen verschijnen als kaarten die je kunt openen of downloaden.

Tik op de naam, foto of lege ruimte in de kop van een chat of e-mail om **Gespreksinformatie** te openen. Je vindt die ook onder **Meer opties** (⋮). Op een touchscreen wordt alleen de bediening die je indrukt kort gemarkeerd.

In Inbox op een breed scherm opent Gespreksinformatie naast het gesprek. Op een telefoon opent het op een eigen scherm. Scrol omlaag om de volgende onderdelen te zien.

In Gespreksinformatie zie je met wie het gesprek is, zijn nummer of adres en het kanaal, **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (**Afgeronde tonen** voor voltooide to-do's), foto's, bestanden, links, personen en organisaties met hun domeinen.

Items met een Graph-profiel openen hun eigen pagina. Met Terug ga je terug naar het gesprek en eventuele informatie die je had geopend.

Een groep, kanaal of e-mail aan meerdere mensen toont bovenaan zijn eigen naam (een Slack-kanaal als #name). WhatsApp- en Telegram-groepen tonen hun eigen foto als die beschikbaar is. Gespreksinformatie toont eerst de mensen van wie berichten zijn gezien, nieuwste eerst, gevolgd door de andere leden die de dienst vermeldt, op naam. Bij elk bericht staat de foto of de initialen van de afzender.

Klik of tik in Inbox op een rij, of druk erop op Enter, om het op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met Omhoog en Omlaag ga je naar andere gesprekken. Als je niet kunt antwoorden, staat onderaan waarom.

Typ in een [Slack-kanaal of groeps-DM](slack.md#what-it-can-send) in het veld om iets in het gesprek te plaatsen, of kies **Reageren in thread** bij een bericht. Sluit het antwoord in de thread met **×** om terug te gaan naar het kanaal. Je bericht verschijnt onderaan nadat je op **Versturen** hebt gedrukt.

Bij WhatsApp-berichten van jou staan [vinkjes naast de tijd](whatsapp.md#what-it-reads) als de status bekend is. Andere apps tonen deze vinkjes niet.

In Inbox met een zij-aan-zijweergave staan de e-mailthread en het antwoord midden in het gespreksvenster. Als er ruimte is voor drie kolommen, blijft **Gespreksinformatie** rechts zichtbaar. Je ziet deze dus niet in het menu **⋮**. Een gesprek dat in een eigen venster is geopend, heeft **Gespreksinformatie** wel in het menu.

Als alleen het deel van een e-mailadres vóór @ als naam bekend is, tonen Inbox, de gesprekskop en **Gespreksinformatie** het volledige adres. Een weergavenaam uit de bron of een bekende naam in de Graph wordt wel als naam getoond.

Klik op de naam of foto van een afzender boven een chatbericht, op een naam in een e-mailkop of in **Gespreksinformatie**, of op een @-vermelding die The Machine herkent. Als er een profiel is, opent het in de Graph. Ga terug om verder te lezen waar je gebleven was.

Als er geen profiel is, opent de naam een menu met het adres of nummer, als die beschikbaar zijn. Met **Bericht** open je een bestaande één-op-één-conversatie vanuit hetzelfde account, ook als die niet in de huidige Inbox-lijst staat. Met **Nieuwe to-do** maak je een to-do met zijn naam. Als je op de naam op Enter of Spatie drukt, krijgt de eerste actie de focus. Druk op Escape om het menu te sluiten.

Als je Machine traag is of opnieuw opstart, wordt de naam van het gesprek meteen getoond met Laden… en **Opnieuw proberen** als de Machine niet bereikbaar is.

Een chat ziet eruit als in een chatapp. Bovenaan staan de foto of initialen van de persoon met het app-icoon, zijn naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om het bericht te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon maakt Enter een nieuwe regel en verschijnt het toetsenbord pas als je op het veld tikt.

Chats blijven bij het nieuwste bericht terwijl foto's laden. Als je oudere berichten leest wanneer er iets binnenkomt, kies je **Nieuwe berichten** om naar beneden te gaan.

Op een telefoon opent een bericht op een eigen scherm. Tik linksboven op de pijl Terug of gebruik de Terug-knop van je telefoon om terug te gaan naar de lijst waar je vandaan kwam.

Een e-mailantwoord ziet eruit als in Gmail. Druk op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. De cursor staat dan in je tekst. Met het pictogram vóór de namen wissel je tussen de drie opties. Kies **Van** als je meerdere adressen hebt. Met de pijl naast **Aan** toon je Bcc en het onderwerp. Tik op een naam om het adres te zien, of op de × ernaast om de naam te verwijderen. Je handtekening en de geciteerde e-mail staan onder je tekst, achter **•••**.

Op een computer opent het antwoord als kaart onder het laatste bericht, met de thread erboven en je foto ernaast. De namen staan op één regel. Klik erop om Aan, Cc en Bcc te wijzigen.

Met het menu aan het begin wissel je tussen Antwoorden, Allen beantwoorden en Doorsturen. Je vindt er ook **Onderwerp bewerken** en **Openen in apart venster**, waarmee het antwoord in het hele venster wordt geopend.

Druk op Ctrl+Enter of ⌘Enter om te versturen. Met Esc sluit je de kaart en bewaar je wat je hebt geschreven als concept. Met het prullenbakpictogram verwijder je het concept. Je kunt dit een paar seconden ongedaan maken met **Ongedaan maken**.

Op een telefoon, of nadat je **Openen in apart venster** hebt gekozen, brengt de pijl Terug je terug naar de thread. Je tekst blijft als concept aan het einde staan. Kies **Concept verwijderen** onder ⋮ om het te verwijderen.

Druk op de paperclip om een bestand te versturen: in het WhatsApp- of Intercom-veld, of bovenaan een e-mailantwoord. Op een telefoon maakt de camera ernaast een foto. In een chat wordt de camera tijdens het typen opzijgezet. Bestanden kunnen via WhatsApp, Intercom en e-mail worden verstuurd. Andere chats versturen alleen tekst. Elk bestand verschijnt boven het veld, met een × om het te verwijderen.

WhatsApp staat één bestand per bericht toe. De tekst die je typt, komt eronder. In een e-mail- of Intercom-antwoord kun je maximaal vijf bestanden toevoegen en moet je ook tekst typen.

Druk onder een e-mailthread op **Doorsturen** om de e-mail naar iemand anders te sturen. De e-mail wordt als nieuw bericht verstuurd, niet in de thread, met de e-mail en bijlagen onder je tekst. Verwijder een bijlage met de bijbehorende ×.

Druk op het sterretje (**Maak een concept voor me**) om een concept te laten maken dat je kunt aanpassen. Er wordt niets verstuurd totdat je op versturen drukt. Het menu **⋮** rechtsboven bevat **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, staan daar ook **Gespreksinformatie** en **Openen in**.

In Inbox en in een gespreksvenster herken je **Gespreksinformatie** aan een omcirkelde i. Buiten Inbox staat in het menu **⋮** ook **Openen in Inbox** als het gesprek in je Inbox staat. Daarmee open je hetzelfde bericht daar. Met de Terug-knop van je browser ga je terug naar de pagina waar je het gesprek vandaan haalde.

Als je vanuit dat gesprek iemands profiel opent, brengt Terug je terug naar hetzelfde gesprek en naar de plek waar je aan het lezen was.

Zodra je op de knop drukt, staat er **Versturen…**. Het gesprek blijft open en je bericht verschijnt onderaan. Kies **Annuleren** naast **Wacht op versturen** om het [versturen te stoppen](inbox.md#open-and-reply). Bij een mislukte verzending staat er **Niet verstuurd**. Druk op **Opnieuw proberen** om het nog eens te proberen. Een verstuurd antwoord blijft in het gesprek staan, ook voordat de app zelf is gesynchroniseerd.

Als je het gesprek vanuit een [to-do](cards.md) opent, telt het verstuurde antwoord mee voor die to-do. Als je een herinnering stuurt, wordt de status weer **Wacht op anderen**. Als je Machine moet lezen wat het antwoord heeft gedaan, staat in de to-do dat het antwoord is verstuurd en dat hij controleert wat er nog moet gebeuren.

Als je het venster sluit zonder te versturen, wordt je tekst bewaard voor de volgende keer. Als een antwoord niet kon worden opgeslagen nadat je van gesprek wisselde, verschijnt een melding dat het niet is verstuurd. Open het oorspronkelijke gesprek om je concept terug te vinden.

Een verstuurd antwoord verschijnt in Activiteit zoals elk bericht dat je verstuurt. Als **Later versturen** of een doorgestuurd bericht is opgeslagen maar niet kon worden ingepland, wacht het in een to-do zodat je het daar kunt versturen.

**Antwoorden** wordt alleen getoond als The Machine het antwoord kan versturen. Meetings, meldingen en gedeelde berichten van teamgenoten hebben deze optie niet.

## Werk en Privé

De tabbladen **Werk** en **Privé** tonen mensen op basis van hun Type, zoals dat op hun pagina staat. Je eigen keuze (**Bewerken**) heeft voorrang. Anders zijn je familie en vrienden, en familie of vrienden voor jou (een vrouw, een vader), privé, ongeacht het adres waarvan ze schrijven. Je team ziet je privécontacten nooit.

## Iemand toevoegen

Kies **Nieuwe persoon** bovenaan Personen, of **+** in de bovenbalk op een telefoon. Vul een naam in, en als je die weet ook een e-mailadres en organisatie. Als iemand die erop lijkt al in je Graph staat, toont het formulier die persoon eerst, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt, blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan zijn pagina wijzig je zijn naam, functietitel, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen, wat hij voor je is en of hij Werk of Privé is. Het veld **Notities** is voor dingen die je wilt onthouden. Notities blijven behouden bij het samenvoegen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Op een computer wordt een lange naam in de bewerkingskop afgekapt met een beletselteken als hij niet past. Beweeg de muisaanwijzer erover of kijk in het veld **Naam** om de volledige naam te zien.

De bewerkingsvelden gebruiken de volledige breedte van de pagina. Bij de telefoon- en e-mailregels is ruimte voor een verwijderknop.

In **Contact** toont de LinkedIn-link zijn openbare handle als die beschikbaar is. Anders staat er **LinkedIn-profiel**. Beide openen het opgeslagen profiel.

Je wijzigingen blijven behouden wanneer zijn gegevens opnieuw worden opgezocht, en ook na **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam leegmaakt, wordt de naam uit zijn berichten hersteld.

Klik op zijn foto om die te wijzigen: **Afbeelding uploaden**, kies een foto die voor hem is gevonden of **Foto verwijderen**. Snijd de foto bij voordat je hem opslaat: versleep de foto in de cirkel en zoom met de schuifregelaar, het muiswiel of een knijpbeweging totdat de hele foto past. Grote foto's van telefoons worden automatisch verkleind en rechtgezet. Met **Opslaan** wordt de nieuwe foto overal meteen getoond. De foto blijft op je Machine.

## Twee personen samenvoegen

Als twee personen mogelijk dezelfde zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Personen staat hoeveel mogelijke dubbelen er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief al hun berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze definitief gescheiden. Je antwoord verschijnt kort bij het paar, waarna het uit de lijst verdwijnt. De lijst verdwijnt als er niets meer te vragen is.

Iemand met een adres dat alleen lijkt op een adres dat je kent, zoals acme-corp.example tegenover acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om mensen op twee domeinen samen te voegen, omdat iedereen die naam kan gebruiken. Twee adressen op verschillende domeinen worden alleen voorgesteld als er iets anders is dat ze verbindt, zoals dezelfde mensen of een klein project. Bij alleen een voornaam ("Sam" en "Sam Lee") is er meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt op een adres dat niet van jou is, wordt nooit voorgesteld. Voeg in plaats daarvan je andere adressen toe onder Instellingen, [Je adressen](settings.md#your-addresses).

Als alleen een voornaam overeenkomt op verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als ze hetzelfde telefoonnummer of LinkedIn-profiel hebben.

Als alleen een voornaam overeenkomt met een meeting die vanuit een chat is aangemaakt, of als het adres van iemand is die je al kende en alleen de persoon in de chat zegt dat het zijn adres is, wordt het je gevraagd. The Machine opent nooit een link om dat te controleren.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit gekoppeld aan de mensen die er via schrijven. Een werkcontact van buiten je bedrijf en een persoonlijke chat met alleen een naam gemeen worden niet automatisch samengevoegd. Ze worden als vraag weergegeven.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je als **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** splits je ze meteen weer.

Als je zelf twee personen wilt samenvoegen, open je een van hen, kies je **⋯**, **Zelfde persoon als…** en selecteer je de ander. Op de pagina van de samengevoegde persoon staat onder **Samengevoegd op basis van** waarom de personen zijn samengevoegd. Met **Ongedaan maken** splits je ze weer.

## Iemand definitief verwijderen

Open op zijn pagina het menu ⋯, kies **Definitief verwijderen…** en daarna **Verwijderen**. Hiermee verwijder je hem en wat je Machine over hem weet: zijn gegevens, adressen, opgezochte informatie, berichten die alleen tussen jullie twee zijn uitgewisseld en notities over hem.

To-do's waarbij hij betrokken is, blijven staan, maar zijn naam wordt verwijderd. Hij wordt niet opnieuw toegevoegd, ook niet via een import of een Facebook-verjaardagsto-do met zijn naam of adres. Dit kan niet ongedaan worden gemaakt.

## Niet bezorgd

Als een e-mail aan iemand niet kan worden bezorgd, staat **Niet bezorgd** met de datum bij zijn adres en komt een ander adres van hem bovenaan te staan. Nieuwe concepten worden nooit naar dat adres verstuurd als er een ander bekend is. Is dit zijn enige adres, dan waarschuwt het verstuurvenster je, maar je kunt de e-mail alsnog versturen.

Een niet-bezorgd bericht telt mee als de mailserver zegt dat het adres niet bestaat, of na drie tijdelijke fouten in een week. De melding wordt verwijderd als hij weer vanaf dat adres schrijft of als een e-mail naar dat adres wordt bezorgd.

Als een filter een bezorgingsrapport verbergt, telt de melding nog steeds mee. Het rapport blijft uit Inbox en maakt geen to-do aan of verstuurt geen melding.

Als je dezelfde persoon vanuit dezelfde mailbox op twee adressen hebt gemaild en één adres niet werkt, gebruikt een vervolgbericht zijn werkende adres en de bijbehorende e-mailthread.
Ook als Personen die adressen niet koppelt, [kan een opnieuw te versturen bericht tonen welk adres je moet gebruiken](follow-ups.md).

## Functietitel en foto

Bij mensen met een bedrijfsadres worden een functietitel, foto, LinkedIn-profiel en plaats opgezocht, net als [organisatiegegevens](organization-data.md). Op een gehoste Machine worden alleen hun naam en bedrijfsdomein opgezocht. Voor een foto krijgt Gravatar een hash van hun werkadres, nooit het adres zelf. Schakel dit uit in **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Hiermee schakel je ook het [web zoeken vóór een eerste meeting](calendar.md#ready-for-your-meetings) uit.

Met deze instelling schakel je ook het lezen van websites vóór een eerste meeting en het web zoeken uit (zie [Klaar voor je meetings](calendar.md#ready-for-your-meetings)).

Als hun gegevens zijn gevonden, toont hun pagina ook hun beschrijving, hoelang ze hun huidige functie hebben en de twee functies daarvoor. De voorbereidingen gebruiken deze informatie ook. De beschrijving wordt alleen gebruikt als ze geen eigen bio hebben.

Je contacten worden aangevuld met informatie die ze al hebben gelezen: een functietitel, telefoonnummer en tijdzone van Slack, een bio en plaats van X, een kopregel en foto van LinkedIn, functietitels van Google-contacten en Salesflare, en een contactfoto van Salesflare als de dienst die zelf heeft opgeslagen. Beweeg de muisaanwijzer over de regel onder hun naam om de bron te zien.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functietitels en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

De WhatsApp- en Telegram-foto's van mensen worden opgehaald via je WhatsApp-synchronisatie en Telegram-chats-koppeling: maximaal 50 zoekopdrachten per dag per dienst, alleen voor mensen die al in je Graph staan. WhatsApp-groepen delen die dagelijkse limiet. Met een Facebook-verjaardagsimport wordt de profielfoto toegevoegd van iemand zonder foto, zodra je die opslaat ([Routines](routines.md)). De foto's blijven op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld bij het profiel van die persoon. Foto's van Google-contacten, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en nummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je naar jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Bij een import wordt je eigen rij overgeslagen.

Bij Over jou staan je adressen en de bron van elk adres. Je wijzigt ze in **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens naar een teamgenoot of vriend te sturen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine in je berichten herkent, staan op zijn pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een functietitel. Alleen zeggen dat iemand je accountant of klant is, is niet genoeg. Dat moet ook blijken uit jouw kant, bijvoorbeeld uit je eigen berichten of meetings met hem. Er wordt niet op je bevestiging gewacht. Klopt het niet? Pas het aan met **Bewerken** op zijn pagina, of met **⋯** bij de regel in **Recente wijzigingen**. Je Machine leert van je aanpassingen.

## Wat je over iemand weet

Feiten over iemand staan op zijn pagina onder **Bekend over**. Onder Leren staan de algemene feiten. Met **Toevoegen** voeg je in je eigen woorden een feit toe. Elk feit heeft een menu:

- Met **Bewerken** pas je het direct aan.
- Met **Niet over deze persoon** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** haal je het overal weg.

## Recente wijzigingen

**Recente wijzigingen**, ingeklapt vlak boven de tijdlijn van een persoon, organisatie of project, toont wat je Machine over hen heeft gewijzigd of geleerd: een rol, waar iemand werkt, hoe twee personen aan elkaar verwant zijn, een feit of een projectwijziging. Bij elke regel staan de datum en de bron. Tik op de bron om het bericht te lezen.

Als een regel niet klopt, kun je die met **⋯** direct aanpassen: **Bewerken**, **Verwijderen**, **Niet over deze persoon** of **Ongedaan maken** om een project terug te zetten naar de vorige plek. Er worden drie regels getoond. Met **Meer tonen** zie je de rest.

Bij iemand die je Machine vandaag heeft bijgewerkt, staat een kleine stip in de lijst Personen. Bovenaan de lijst staat **Vandaag 4 personen bijgewerkt** met hun namen. Zie [Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over die persoon, organisatie of dat project. Bij een project zet **Pak dit op** het hele project om in een doel waar je Machine naartoe werkt (zie [Doelen](dashboard.md)).
