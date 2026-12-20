---
title: Mensen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, overzicht en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: eb342b5dd8aba342
---
Iedereen met wie je contact hebt, op volgorde van hoe vaak je contact hebt, op basis van je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen niemand toe tot je terugschrijft. Ze staan onder Verborgen afzenders, onder de lijst. Met Als persoon weergeven voeg je iemand toe. Velden, tags en import werken hetzelfde voor alle drie de lijsten. Elke lijst heeft eigen filters: zie [The Graph](graph.md).

Een gedeelde inbox (info@, klantenservice, de naam van een winkel) telt mee voor de organisatie, niet als persoon, ook niet nadat je ernaartoe hebt gemaild.

Iemand wordt vermeld zodra diens naam bekend is. Een chat waarvan de afzender nog geen naam heeft, blijft in Inbox en wordt aan Mensen toegevoegd zodra de naam bekend is. De naam van een dienst zelf (LinkedIn, Slack) wordt nooit als naam gebruikt.

## Pagina van iemand

Gebruik **‹ Inbox** om terug te gaan naar het gesprek van waaruit je de pagina hebt geopend. Anders brengt **‹ Mensen** je naar de lijst met mensen. Deze link staat zowel op een computer als op een telefoon.

Bovenaan staan de foto, naam, functie, organisatie en plaats, met één regel over jullie contact ("Dagelijks contact · laatste contact gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Ouder contact wordt weergegeven als een datum. Beweeg de aanwijzer erover voor de exacte datum. Daaronder:

- **Contact**: telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of te schrijven, of kies **Kopiëren**. Ook de **Verjaardag** staat hier, met de bron erbij (Google-contacten, Google Calendar, Facebook, je notities of jij): zie [The Graph](graph.md#birthday).
- **Met jou**: wat iemand voor je is, Werk- of Privécontact, en je Familie of Fleet, met **Bekijk in Fleet**.
- **Network** (onder **Met jou**): als er geen Machine wordt gevonden, kun je met **Uitnodigen voor The Machine** een uitnodiging opstellen. Op een telefoon staat de uitnodigingsknop onder de status.
- **Documenten**: de Google Docs- en Word-bestanden die iemand bezit of het laatst heeft bewerkt, nieuwste eerst. Zie [Docs](docs.md#on-people-and-projects).
- **Ook op**: de andere plekken waar je met iemand praat. **Slack** opent die persoon in Slack, of de nieuwste Slack-thread met die persoon.
- **Mensen** en **Projecten** waar iemand deel van uitmaakt, **Open tussen jullie** (beloftes over en weer, met **Als gedaan markeren** en **Laten vallen**) en de **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd als duidelijk is dat het om dezelfde persoon gaat, bijvoorbeeld een werkmail met diens eigen adres in cc. Dat gebeurt ook wanneer iemand met wie je chat een gesprek boekt via de link die je hebt gestuurd, en diens bedrijf of achternaam overeenkomt.

Als er **Deze pagina kan niet worden geladen.** staat, tik je op **Opnieuw proberen**. Blijft die melding staan, open dan **Help** en vervolgens **Een bug melden**.

## Overzicht

Een paar korte regels bovenaan iemands pagina: wat er is besloten, gevraagd, gepland of beloofd, met vermelding van iedereen. The Machine herschrijft het overzicht als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert eerst elke regel. Meestal gebeurt dat eenmaal per dag. Als er iets verandert, zoals een nieuwe deadline of een ingetrokken verzoek, gebeurt het binnen een paar uur.

Een vage regel wordt weggelaten. Als er niets specifieks te zeggen is, wordt er geen overzicht weergegeven. Elke regel linkt naar de bron. Berichten van dezelfde dag delen één datum met het aantal berichten en worden samen geopend.

Met **Bewerken** kun je het overzicht aanpassen. Als er nieuws is, toont The Machine een **Voorgestelde update**, met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je het overzicht terug aan The Machine.

Meetingvoorbereidingen gebruiken dit overzicht, maar alleen de regels van de kant van die to-do (Werk of Privé). Het overzicht blijft op je Machine. Je team ziet het nooit.

## Tijdlijn

Elke pagina van een persoon of organisatie heeft een tijdlijn, nieuwste eerst: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectwijzigingen. Met de filters bovenaan kies je één bron tegelijk. Met **Meer tonen** laad je oudere items.

Aankomende meetings staan bovenaan onder **Binnenkort**, met de eerstvolgende eerst. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting staat wie erbij was, met elke persoon één keer. Bij een meeting met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn van jou: de Graph van je team toont alleen wat volgens je deelregels mag. Met **Team** boven de tijdlijn op een pagina zie je wat teamleden hebben gedeeld, met bij elk item van wie het afkomstig is. **Van mij** toont alleen jouw items.

### Antwoorden vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden, wordt geopend als chat zelf, vanuit de tijdlijn, Zoeken, Inbox of een to-do. Onderaan staat het tekstvak. Een chatbericht wordt naar dezelfde chat op LinkedIn, WhatsApp, Slack en dergelijke gestuurd.

Een e-mail waarop je kunt antwoorden, wordt geopend als thread, met het nieuwste bericht open. Daaronder staan **Antwoorden**, **Allen beantwoorden** en **Doorsturen**. Je antwoord komt in die thread en de velden **Aan** en **Onderwerp** zijn ingevuld.

In een e-mailthread staat het onderwerp groot bovenaan. Elk bericht staat op een kaart, met het nieuwste bovenaan het scherm. Oudere berichten zijn samengevouwen tot één regel. Tik op een regel om het bericht te openen. Ongelezen berichten blijven open. In een lange thread worden het eerste en laatste bericht getoond. Klik op **meer berichten** om de rest te zien. Tik op **aan …** onder een afzender voor Van, Aan, Cc en de datum. Bijlagen staan op kaarten die je kunt openen of downloaden.

Tik op de naam, foto of lege ruimte in de kop van een chat of e-mail om **Gespreksinformatie** te openen. Je vindt dit ook onder **Meer opties** (⋮). Op touchscreens wordt alleen de knop die je indrukt kort gemarkeerd.

In Inbox op een breed scherm wordt Gespreksinformatie naast het gesprek geopend. Op een telefoon wordt het als apart scherm geopend. Scrol omlaag om de volgende onderdelen te zien.

In Gespreksinformatie zie je met wie het gesprek is, diens nummer of adres en het kanaal, **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (**Gedaan tonen** voor afgeronde to-do's), foto's, bestanden, links, mensen en organisaties met hun domeinen.

Items met een Graph-profiel openen hun eigen pagina. Met Terug ga je terug naar het gesprek en eventuele informatie die je hebt geopend.

Bij een groep, kanaal of e-mail aan meerdere mensen staat de eigen naam bovenaan (een Slack-kanaal als #naam). WhatsApp- en Telegram-groepen tonen hun eigen foto als die beschikbaar is. In Gespreksinformatie staan de mensen die hebben geschreven, nieuwste eerst, gevolgd door de andere leden die de dienst vermeldt, op naam. Bij elk bericht staat de foto of de initialen van de afzender.

Klik of tik in Inbox op een rij, of druk op Enter terwijl de rij geselecteerd is, om het gesprek op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met de pijltjestoetsen omhoog en omlaag ga je naar andere gesprekken. Als je niet kunt antwoorden, staat onderaan waarom.

Typ in een [Slack-kanaal of groeps-DM](slack.md#what-it-can-send) in het tekstvak om een bericht in het gesprek te plaatsen, of kies **Reageren in thread** bij een bericht. Sluit het threadantwoord met **×** om terug te gaan naar het kanaal. Nadat je op **Versturen** hebt gedrukt, verschijnt je bericht onderaan.

Bij WhatsApp-berichten staan [vinkjes naast de tijd](whatsapp.md#what-it-reads) als de status bekend is. Andere apps tonen deze vinkjes niet.

In Inbox met twee panelen staan de e-mailthread en het antwoord in het midden van het gesprekspaneel. Als er genoeg ruimte is voor drie kolommen, blijft **Gespreksinformatie** rechts zichtbaar. Je ziet die optie dan niet in het menu **⋮**. Een gesprek dat in een eigen venster is geopend, heeft **Gespreksinformatie** nog wel in het menu.

Als de enige naam afkomstig is van het deel van een e-mailadres vóór de @, tonen Inbox, de gesprekskop en **Gespreksinformatie** het volledige adres. Een weergavenaam uit de bron of een bekende naam in de Graph blijft als naam zichtbaar.

Klik op de naam of foto van een afzender boven een chatbericht, op een naam in een e-mailkop of **Gespreksinformatie**, of op een @vermelding die The Machine herkent. Als er een profiel is, wordt dat in de Graph geopend. Ga terug om verder te lezen waar je was gebleven.

Als er geen profiel is, opent de naam een menu met het adres of nummer, als dat beschikbaar is. Met **Bericht** open je een bestaand één-op-ééngesprek vanuit hetzelfde account, ook als het niet in de huidige Inbox-lijst staat. Met **Nieuwe to-do** maak je een to-do aan met de naam van die persoon. Druk op Enter of Spatie terwijl de naam geselecteerd is om de eerste actie te selecteren. Druk op Escape om het menu te sluiten.

Als je Machine traag is of opnieuw wordt opgestart, verschijnt de naam van het gesprek meteen met Laden… en **Opnieuw proberen** als de Machine niet bereikbaar is.

Een chat ziet eruit als een chatapp. Bovenaan staan de foto of initialen van de persoon met het app-pictogram, de naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon begint Enter een nieuwe regel en wordt het toetsenbord alleen geopend als je op het veld tikt.

Chats blijven bij het nieuwste bericht terwijl foto's worden geladen. Als je oudere berichten leest wanneer er iets binnenkomt, kies je **Nieuwe berichten** om naar beneden te gaan.

Op een telefoon wordt een bericht als apart scherm geopend. Tik linksboven op de pijl Terug of gebruik de Terug-knop van je telefoon om terug te gaan naar de lijst waar je vandaan kwam.

Een e-mailantwoord ziet eruit als dat van Gmail. Druk op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. De cursor staat dan in je tekst. Met het pictogram voor de namen wissel je tussen de drie opties. Kies **Van** als je meerdere adressen hebt. Met de pijl naast **Aan** toon je Bcc en het onderwerp. Tik op een naam voor het adres of op × om die te verwijderen. Je handtekening en de geciteerde e-mail, achter **•••**, staan onder je tekst.

Op een computer wordt het antwoord als kaart onder het laatste bericht geopend, met de thread erboven en je foto ernaast. De namen staan op één regel. Klik erop om Aan, Cc en Bcc te wijzigen.

Met het menu aan het begin wissel je tussen Antwoorden, Allen beantwoorden en Doorsturen. Het menu bevat ook **Onderwerp bewerken** en **Openen in apart venster**, waarmee het antwoord in het hele venster wordt geopend.

Druk op Ctrl+Enter of ⌘Enter om te versturen. Met Esc sluit je de kaart en blijft je tekst als concept bewaard. Met het prullenbakpictogram verwijder je het concept. Je kunt dit een paar seconden ongedaan maken met **Ongedaan maken**.

Op een telefoon, of nadat je **Openen in apart venster** hebt gekozen, brengt de pijl Terug je terug naar de thread. Je tekst blijft als concept onderaan staan. Kies **Concept verwijderen** onder ⋮ om het te verwijderen.

Druk op de paperclip om een bestand te versturen: in het WhatsApp- of Intercom-veld, of bovenaan een e-mailantwoord. Op een telefoon maakt de camera ernaast een foto. In een chat maakt die plaats terwijl je typt. Bestanden kunnen via WhatsApp, Intercom en e-mail worden verstuurd. In andere chats kun je alleen tekst versturen. Elk bestand staat boven het tekstvak, met een × om het te verwijderen.

WhatsApp accepteert één bestand per bericht. De tekst die je typt komt eronder. Bij een e-mail- of Intercom-antwoord kun je maximaal vijf bestanden toevoegen en moet je ook tekst schrijven.

Druk onder een e-mailthread op **Doorsturen** om de e-mail naar iemand anders te sturen. De e-mail wordt als nieuw bericht verstuurd, niet in de thread, met de e-mail en bijlagen onder je tekst. Verwijder een bijlage met de ×.

Druk op de sterretjes (**Maak een concept voor me**) om een concept te laten opstellen dat je kunt aanpassen. Er wordt niets verstuurd tot je op Versturen drukt. Het menu **⋮** rechtsboven bevat **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, staan daar ook **Gespreksinformatie** en **Openen in**.

In Inbox en in een gespreksvenster wordt **Gespreksinformatie** aangeduid met een omcirkelde i. Buiten Inbox bevat het menu **⋮** ook **Openen in Inbox** als het gesprek in je Inbox staat. Het bericht wordt daar op dezelfde plek geopend. Met de Terug-knop van je browser ga je terug naar de pagina waar het gesprek vandaan kwam.

Als je vanuit dat gesprek het profiel van iemand opent, brengt Terug je terug naar hetzelfde gesprek en blijf je op dezelfde plek in het gesprek.

Zodra je op de knop drukt, staat er **Versturen…**. Het gesprek blijft open en je bericht verschijnt onderaan. Kies **Annuleren** naast **Wacht op versturen** om [het versturen te stoppen](inbox.md#open-and-reply). Bij een mislukte verzending staat er **Niet verstuurd**. Druk op **Opnieuw proberen** om het opnieuw te proberen. Een verstuurd antwoord blijft in het gesprek staan, ook voordat de app zelf ermee is gesynchroniseerd.

Als je het gesprek opent vanuit een [to-do](cards.md), telt het verstuurde antwoord mee voor die to-do. Een herinnering zet de to-do terug op **Wacht op anderen**. Als je Machine moet lezen wat het antwoord heeft opgeleverd, staat er bij de to-do dat het antwoord is verstuurd en dat de Machine controleert wat er nog moet gebeuren.

Als je het venster sluit zonder te versturen, blijft je tekst bewaard voor de volgende keer. Als een antwoord niet kon worden opgeslagen nadat je naar een ander gesprek bent gegaan, krijg je een melding dat het niet is verstuurd. Open het oorspronkelijke gesprek om je concept terug te vinden.

Een verstuurd antwoord staat in Activiteit, net als elk bericht dat je verstuurt. Als **Later versturen** of een doorgestuurd bericht is opgeslagen maar niet kon worden ingepland, komt het in een to-do te staan, zodat je het van daaruit kunt versturen.

**Antwoorden** wordt alleen getoond als The Machine het antwoord kan versturen. Bij meetings, meldingen en gedeelde berichten van teamleden kan dat niet.

## Werk en Privé

De tabbladen **Werk** en **Privé** tonen mensen op basis van hun Type, dat op hun pagina staat. Je eigen keuze (**Bewerken**) gaat voor. Anders zijn je Familie en Vrienden, en familie of vrienden voor jou (een vrouw, een vader), Privé, ongeacht vanaf welk adres ze schrijven. Je team krijgt nooit Privécontacten te zien.

## Iemand toevoegen

Kies **Nieuwe persoon** bovenaan Mensen, of **+** in de bovenbalk op een telefoon. Vul een naam in, en als je die weet ook een e-mailadres en organisatie. Als iemand die erop lijkt al in je Graph staat, toont het formulier die persoon eerst, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan de pagina wijzig je de naam, functie, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen, wat iemand voor je is, en Werk of Privé. Het veld **Notities** is voor informatie die je wilt onthouden. Notities blijven behouden bij het samenvoegen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Op een computer wordt een lange naam in de bewerkkop afgekort met een beletselteken als die niet past. Beweeg de aanwijzer erover of kijk in het veld **Naam** om de volledige naam te zien.

De bewerkvelden gebruiken de volledige breedte van de pagina. Bij rijen voor telefoonnummers en e-mailadressen is ruimte voor een verwijderknop.

In **Contact** toont de LinkedIn-link de openbare gebruikersnaam als die beschikbaar is. Anders staat er **LinkedIn-profiel**. Beide openen het opgeslagen profiel.

Je wijzigingen blijven behouden, ook als de gegevens opnieuw worden opgezocht en bij **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam leegmaakt, wordt de naam uit diens berichten weer ingevuld.

Klik op de foto om die te wijzigen: kies **Afbeelding uploaden**, selecteer een gevonden foto of kies **Foto verwijderen**. Snijd de foto bij voordat je hem opslaat: sleep om de foto in de cirkel te verplaatsen en zoom met de schuifregelaar, het muiswiel of knijpen. Zoom uit tot de hele foto past. Grote telefoonfoto's worden automatisch verkleind en goed gedraaid. Met **Opslaan** wordt de nieuwe foto overal meteen getoond. De foto blijft op je Machine.

## Twee mensen samenvoegen

Als twee mensen mogelijk dezelfde persoon zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Mensen staat hoeveel mogelijke dubbele personen er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** worden ze samengevoegd, met al hun berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze voorgoed apart. Je antwoord wordt even bij het paar getoond, waarna het paar uit de lijst verdwijnt. De lijst verdwijnt zodra er niets meer te controleren is.

Iemand met een adres dat alleen lijkt op een adres dat je kent, zoals acme-corp.example voor acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om mensen van twee domeinen samen te voegen, omdat iedereen die naam kan gebruiken. Twee adressen op verschillende domeinen worden alleen als mogelijke match voorgesteld als er iets anders is dat ze verbindt, zoals dezelfde mensen of een klein project. Bij alleen een voornaam ("Sam" en "Sam Lee") is er meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt op een adres dat niet van jou is, wordt nooit als mogelijke match voorgesteld. Voeg je andere adressen toe onder Instellingen, [Je adressen](settings.md#your-addresses).

Als op verschillende domeinen alleen de voornaam overeenkomt, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als het telefoonnummer of LinkedIn-profiel hetzelfde is.

Als alleen een voornaam overeenkomt met die van iemand uit een meeting die vanuit een chat is aangemaakt, of als het adres van iemand is die je al kende en alleen de persoon in de chat zegt dat het diens adres is, krijg je een vraag. The Machine opent nooit een link om dit te controleren.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit samengevoegd met de mensen die er berichten naartoe sturen. Een werkcontact van buiten je bedrijf en een privéchat met alleen een naam als overeenkomst worden niet automatisch samengevoegd. Ze worden ter controle voorgesteld.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je hebt gemarkeerd met **Niet dezelfde**. Met **Ongedaan maken** maak je dit meteen voor alle paren ongedaan.

Je kunt twee mensen zelf samenvoegen door een van hun pagina's te openen en daarna **⋯**, **Zelfde persoon als…** te kiezen en de andere persoon te selecteren. Op de pagina van de samengevoegde persoon staat onder **Samengevoegd vanuit** waarom ze zijn samengevoegd, met **Ongedaan maken** om ze weer te splitsen.

## Iemand definitief verwijderen

Open op diens pagina het menu ⋯ en kies **Definitief verwijderen…**. Kies daarna **Verwijderen**. De persoon en alles wat je Machine over die persoon weet, worden verwijderd: diens vermelding, adressen, opgezochte gegevens, berichten die alleen tussen jullie zijn verstuurd en notities over die persoon.

To-do's waarbij die persoon betrokken is, blijven staan, maar diens naam wordt verwijderd. De persoon wordt niet opnieuw toegevoegd, ook niet via een import of een Facebook-verjaardagsto-do met diens naam of adres. Dit kan niet ongedaan worden gemaakt.

## Teruggestuurd

Als een e-mail aan iemand wordt teruggestuurd, staat er **Teruggestuurd** bij diens adres, met de datum. Een ander adres van die persoon komt dan eerst te staan. Nieuwe concepten worden nooit naar dat adres verstuurd als een ander adres bekend is. Is dit het enige adres, dan waarschuwt het verzendvenster je, maar kun je de e-mail wel versturen.

Een teruggestuurde e-mail wordt geregistreerd als de mailserver zegt dat het adres niet bestaat, of na 3 tijdelijke fouten binnen een week. De melding verdwijnt als die persoon weer vanaf dat adres schrijft, of als een e-mail naar dat adres wordt afgeleverd.

Als een filter een afleveringsrapport verbergt, wordt de teruggestuurde e-mail nog steeds geregistreerd. Het rapport blijft buiten Inbox en maakt geen to-do aan of verstuurt geen melding.

Als je vanaf dezelfde mailbox naar dezelfde persoon op twee adressen hebt geschreven en een ervan wordt teruggestuurd, gebruikt een vervolgbericht diens werkende adres en de bijbehorende e-mailthread.
Ook als Mensen die adressen niet aan elkaar koppelt, [kan bij opnieuw versturen worden getoond welk adres je kunt gebruiken](follow-ups.md).

## Functie en foto

Mensen met een bedrijfsadres krijgen een functie, foto, LinkedIn-profiel en stad opgezocht, net als [organisatiegegevens](organization-data.md). Op een gehoste Machine worden alleen hun naam en bedrijfsdomein opgezocht. Voor een foto krijgt Gravatar een hash van hun werkadres, nooit het adres zelf. Je kunt dit uitschakelen in **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Hierdoor wordt ook het [webonderzoek voor een eerste meeting](calendar.md#ready-for-your-meetings) stopgezet.

Met deze instelling stop je ook het uitlezen van websites vóór een eerste meeting en het webonderzoek (zie [Klaargezet voor je meetings](calendar.md#ready-for-your-meetings)).

Als de gegevens zijn gevonden, toont de pagina ook hun beschrijving, sinds wanneer ze hun huidige functie hebben en de twee functies daarvoor. De voorbereidingen gebruiken deze informatie ook. De beschrijving wordt alleen gebruikt als ze zelf geen bio hebben.

Je connecties worden aangevuld met informatie die ze al hebben gelezen: een functie, telefoonnummer en tijdzone van Slack, een bio en plaats van X, een kopregel en foto van LinkedIn, functies van Google-contacten en Salesflare, en een contactfoto van Salesflare als die daar zelf wordt bewaard. Beweeg de aanwijzer over de regel onder hun naam om te zien waar de informatie vandaan komt.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functies en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- en Telegram-foto's van mensen worden opgehaald via je WhatsApp-synchronisatie en de verbinding met je Telegram-chats: maximaal 50 opvragingen per dag voor elke dienst, alleen voor mensen die al in je Graph staan. WhatsApp-groepen delen die dagelijkse limiet. Bij een Facebook-verjaardagsimport wordt de profielfoto toegevoegd van iemand zonder foto, als je die opslaat ([Routines](routines.md)). De foto's blijven op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld met de gedeelde persoonsvermelding. Foto's uit Google-contacten, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en nummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je naar jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Bij een import wordt je eigen rij overgeslagen.

Onder Over jou staan je adressen en waar ze vandaan komen. Wijzig ze in **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens met een teamgenoot of vriend te delen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine in je berichten leest, staan op iemands pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een functietitel. Dat iemand zegt je accountant of klant te zijn, is niet genoeg. Daarvoor is ook informatie van jouw kant nodig, zoals je eigen berichten of meetings met die persoon. Je hoeft er niet op te wachten. Klopt het niet? Met **Bewerken** op diens pagina of **⋯** bij de regel in **Recente wijzigingen** kun je dat aanpassen. The Machine leert van je wijzigingen.

## Wat The Machine over iemand weet

Feiten over iemand staan op diens pagina onder **Bekend over**. Onder Leren staan de algemene feiten. Met **Toevoegen** voeg je er zelf een toe, in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** pas je het meteen aan.
- Met **Niet over** die persoon maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

## Recente wijzigingen

Onder **Recente wijzigingen**, dat vlak boven de tijdlijn van een persoon, organisatie of project is samengevouwen, staat wat je Machine over die persoon, organisatie of dat project heeft gewijzigd of geleerd: een rol, waar iemand werkt, hoe twee mensen aan elkaar verwant zijn, een feit of een projectwijziging. Bij elke regel staan de datum en de bron. Tik op de bron om het bericht te lezen.

Als een regel niet klopt, kun je die meteen aanpassen via **⋯**: kies **Bewerken**, **Verwijderen**, **Niet over** die persoon, of **Ongedaan maken** om een project terug te zetten naar de vorige locatie. Er worden drie regels getoond. Met **Meer tonen** zie je de rest.

Bij iemand die je Machine vandaag heeft bijgewerkt, staat een kleine stip in de lijst met mensen. Bovenaan die lijst staat **Vandaag zijn 4 mensen bijgewerkt**, met hun namen. Zie [The Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over die persoon, organisatie of dat project. Bij een project draagt **Pak dit op** het hele project over als doel waar je Machine aan werkt (zie [Doelen](dashboard.md)).
