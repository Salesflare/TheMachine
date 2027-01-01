---
title: Mensen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/people/departures.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 2e73fb79d8a2d995
---
Iedereen met wie je contact hebt, met wie je het meest contact hebt bovenaan. Ze komen uit je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen niemand toe totdat je antwoordt. Ze staan onder Verborgen afzenders, onderaan de lijst. Met Weergeven als persoon voeg je iemand toe. Velden, tags en importeren werken voor alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters: zie [De Graph](graph.md).

Zoek op een naam of beschrijf wie je zoekt, bijvoorbeeld *advocaten in Londen*: zie [Zoeken](graph.md#search).

Een gedeelde inbox (info@, klantenservice, de eigen naam van een winkel) telt mee voor de organisatie, niet als persoon, ook niet nadat je ernaar hebt geschreven.

Iemand komt op de lijst zodra diens naam bekend wordt. Een chat waarvan de afzender nog geen naam heeft, blijft in Inbox en komt bij Mensen zodra de naam bekend is. De naam van een dienst zelf (LinkedIn, Slack) wordt nooit als naam gebruikt.

## Pagina van iemand

De link bovenaan brengt je terug naar de plek vanwaar je de pagina hebt geopend: **Inbox**, **To-do's** of **Agenda**, of **Mensen** als je de pagina vanuit de lijst met mensen hebt geopend. Dit werkt hetzelfde op een computer en op een telefoon.

Bovenaan staan de foto, naam, functietitel, organisatie en locatie, plus één regel over jullie contact ("Dagelijks contact · laatste contact gisteren · volgende meeting di. 27 okt."). Recent contact wordt weergegeven als bijvoorbeeld "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Oudere contactmomenten krijgen een datum. Beweeg eroverheen om de exacte datum te zien. Daaronder vind je:

- **Contact**: de telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of een bericht te sturen, of kies **Kopiëren**. Bij meer dan drie telefoonnummers toont **Alles tonen** de rest. Ook de **Verjaardag** staat hier, met de bron (Google-contacten, Google Agenda, Facebook, je notities of jijzelf): zie [De Graph](graph.md#birthday).
- **Met jou**: wat iemand voor je is, een Werk- of Privécontact, en je familie of Fleet, met **Bekijk in Fleet**.
- **Network** (onder **Met jou**): als er geen Machine wordt gevonden, kun je met **Uitnodigen voor The Machine** een uitnodiging opstellen. Op een telefoon staat de uitnodigingsknop onder de status.
- **Documenten**: bestanden en links die jullie elkaar hebben gestuurd, en documenten en notities van of over die persoon, nieuwste eerst. Zie [Documenten](docs.md#on-people-and-projects).
- **Ook op**: de andere plekken waar je met die persoon praat. **Slack** opent die persoon in Slack, of je nieuwste Slack-thread met die persoon.
- De **Mensen** en **Projecten** waar die persoon deel van uitmaakt, **Open tussen jullie** (beloftes over en weer, met **Als gedaan markeren** en **Gaat niet door**, en open to-do's met of over die persoon; bij een gesnoozede to-do staat wanneer die terugkomt), en de **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd als duidelijk is dat ze bij dezelfde persoon horen, bijvoorbeeld een werkmail met diens eigen adres in de cc. Dat gebeurt ook als iemand met wie je chat een gesprek boekt via de link die je hebt gestuurd, en diens bedrijf of achternaam overeenkomt.

Als je de melding **Deze pagina kan niet worden geladen.** ziet, tik je op **Opnieuw proberen**. Blijft de melding staan, open dan **Help** en daarna **Een bug melden**.

## Samenvatting

Een paar korte regels bovenaan iemands pagina: wat er is besloten, gevraagd, gepland of beloofd, met alle betrokkenen bij naam. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert elke regel eerst. Meestal gebeurt dat eens per dag. Als er iets verandert, zoals een nieuwe deadline of een ingetrokken verzoek, gebeurt het binnen een paar uur.

Een vage regel wordt weggelaten. Als er niets concreets te melden is, verschijnt er geen samenvatting. Elke regel linkt naar de bron. Berichten van één dag worden gebundeld onder één datum, met het aantal erbij. Klik erop om ze samen te openen.

**Bewerken** om het op jouw manier te verwoorden. Als er nieuws is, toont The Machine een **Voorgestelde update**, met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de tekst weer terug.

De voorbereidingen voor meetings gebruiken deze samenvatting, maar alleen de regels voor de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team kan die niet zien.

## Tijdlijn

Elke pagina van een persoon en organisatie heeft een tijdlijn, nieuwste eerst: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectwijzigingen. Met de filters bovenaan bekijk je één bron tegelijk. Met **Meer tonen** laad je oudere items.

Meetings die nog moeten plaatsvinden staan bovenaan onder **Binnenkort**, op volgorde van eerstvolgende. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting zie je wie erbij was, elke persoon één keer. Een meeting met notities of een transcript krijgt het label **Notities** of **Transcript**. Klik erop om die te lezen.

Je tijdlijnen zijn van jou. De Graph van je team toont alleen wat volgens je deelinstellingen zichtbaar is. Op een pagina toont **Team** boven de tijdlijn wat teamgenoten hebben gedeeld, met bij elk item wie het heeft gedeeld. Met **Van mij** zie je alleen je eigen items.

### Antwoorden vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden, opent als chat zelf, vanuit de tijdlijn, Zoeken, de Inbox of een to-do, met het invoerveld onderaan. Een chatantwoord gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en vergelijkbare apps.

Een e-mail waarop je kunt antwoorden, opent als thread, met het nieuwste bericht open. Daaronder staan **Antwoorden**, **Allen beantwoorden** en **Doorsturen**. Je antwoord komt in die thread terecht, met **Aan** en **Onderwerp** al ingevuld.

In een e-mailthread staat het onderwerp groot bovenaan en wordt elk bericht als kaart weergegeven, met het nieuwste bovenaan het scherm. Oudere berichten zijn ingeklapt tot één regel. Tik op een bericht om het te openen. Ongelezen berichten blijven open. Bij een lange thread zie je het eerste en laatste bericht. Klik op **meer berichten** om de rest te zien. Tik onder de afzender op **aan …** om Van, Aan, Cc en de datum te zien. Bijlagen worden weergegeven als kaarten die je kunt openen of downloaden.

Tik op de naam, foto of lege ruimte in de kop van een chat of e-mail om **Gespreksinformatie** te openen. Je vindt dit ook onder **Meer opties** (⋮). Op een touchscreen wordt alleen de bediening waarop je tikt kort gemarkeerd.

In de Inbox op een breed scherm wordt Gespreksinformatie naast het gesprek geopend. Op een telefoon opent het op een eigen scherm. Scrol omlaag om de latere onderdelen te zien.

Gespreksinformatie toont met wie het gesprek is, hun nummer of adres en het kanaal, **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (**Afgeronde tonen** voor afgeronde to-do's), foto's, bestanden, links, personen en organisaties met hun domeinen.

Items met een Graph-profiel openen hun eigen pagina. Met Terug ga je terug naar het gesprek en de informatie die je hebt geopend.

Bij een groep, kanaal of e-mail aan meerdere mensen staat bovenaan de eigen naam (een Slack-kanaal als #name). WhatsApp- en Telegram-groepen tonen hun eigen foto als die beschikbaar is. Gespreksinformatie toont eerst de mensen van wie berichten zijn gezien, nieuwste eerst. Daarna volgen de andere leden die de dienst vermeldt, op naam. Bij elk bericht staat de foto of de initialen van de afzender.

Klik of tik in de Inbox op een rij, of druk op Enter, om het gesprek op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met Omhoog en Omlaag ga je naar andere gesprekken. Als je niet kunt antwoorden, staat onderaan waarom.

In een [Slack-kanaal of groeps-DM](slack.md#what-it-can-send) typ je in het veld om iets in het gesprek te plaatsen. Of kies **Reageren in thread** bij een bericht. Een antwoord op een reactie in een thread begint in die thread. Sluit de reactie met **×** om terug te gaan naar het gesprek. Nadat je op **Versturen** drukt, verschijnt je bericht onderaan of in de thread.

Bij WhatsApp-berichten zie je [vinkjes naast de tijd](whatsapp.md#what-it-reads) als de status bekend is. Andere apps tonen deze vinkjes niet.

In de Inbox met twee panelen staan de e-mailthread en het antwoord in het midden van het gesprekspaneel. Als er genoeg ruimte is voor drie kolommen, blijft **Gespreksinformatie** rechts in beeld. Daarom staat het niet in het menu **⋮**. Een gesprek dat in een eigen venster is geopend, heeft **Gespreksinformatie** wel in het menu.

Als de enige naam afkomstig is van het gedeelte van een e-mailadres vóór de @, tonen de Inbox, de gesprekskop en **Gespreksinformatie** het volledige adres. Een weergavenaam uit de bron of een bekende naam in de Graph wordt wel als naam getoond.

Klik op de naam of foto boven een chatbericht, op een naam in een e-mailkop of **Gespreksinformatie**, of op een @-vermelding die The Machine herkent. Als er een profiel is, opent dat in de Graph. Ga terug om verder te lezen waar je gebleven was.

Als er geen profiel is, opent de naam een menu met het adres of nummer, als dat beschikbaar is. Met **Bericht** open je een bestaande één-op-éénconversatie vanuit hetzelfde account, ook als die niet in de huidige Inbox-lijst staat. Met **Nieuwe to-do** maak je een to-do met de naam van die persoon. Als je op de naam op Enter of Spatie drukt, krijgt de eerste actie de focus. Druk op Escape om het menu te sluiten.

Als je Machine traag is of opnieuw opstart, verschijnt de naam van het gesprek meteen met Laden… en **Opnieuw proberen** als het gesprek niet bereikbaar is.

Een chat ziet eruit als in een chatapp. Bovenaan staan de foto of initialen van de persoon met het appicoon, diens naam en daaronder de app. Het gesprek vult het scherm, met de nieuwste berichten onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon voegt Enter een nieuwe regel toe. Het toetsenbord opent pas als je op het veld tikt.

Chats blijven bij het nieuwste bericht terwijl foto's worden geladen. Als je oudere berichten leest wanneer er iets binnenkomt, kies dan **Nieuwe berichten** om naar onderaan te gaan.

Op een telefoon opent een bericht op een eigen scherm. Tik op de pijl linksboven of gebruik de terugknop van je telefoon om terug te gaan naar de lijst waar je vandaan kwam.

Een e-mailantwoord ziet eruit als in Gmail. Druk op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. De cursor staat dan in je tekst. Met het pictogram vóór de namen wissel je tussen de drie opties. Kies **Van** als je meer dan één adres hebt. Met de pijl naast **Aan** toon je Bcc en het onderwerp. Tik op een naam om het adres te zien, of op de × ernaast om de naam te verwijderen. Je handtekening en de geciteerde e-mail staan onder je tekst, achter **•••**.

Iedereen aan de e-mail blijft erbij staan, hoeveel mensen het ook zijn. Eén e-mail kan naar maximaal 500 mensen. Zijn het er meer, dan meldt The Machine dat wanneer je de e-mail verstuurt. Er wordt niets verstuurd.

Op een computer opent het antwoord als kaart onder het laatste bericht. De thread blijft erboven staan en je foto staat ernaast. De namen staan op één regel. Klik erop om Aan, Cc en Bcc te wijzigen.

Met het menu aan het begin wissel je tussen Antwoorden, Allen beantwoorden en Doorsturen. Het menu bevat ook **Onderwerp bewerken** en **Openen in apart venster**. Daarmee open je het antwoord over het hele venster.

Druk op Ctrl+Enter of ⌘Enter om te versturen. Met Esc sluit je de kaart en bewaar je wat je hebt geschreven als concept. Met het prullenbakpictogram verwijder je het concept. Daarna kun je enkele seconden **Ongedaan maken** kiezen.

Op een telefoon, of nadat je **Openen in apart venster** hebt gekozen, staan het onderwerp en de eerste woorden van de e-mail waarop je antwoordt boven je tekst. Tik erop om de hele e-mail te lezen. Met de pijl terug ga je terug naar de thread en blijft wat je hebt geschreven als concept onderaan staan. Kies **Concept verwijderen** onder ⋮ om het te verwijderen.

Druk op de paperclip om een bestand te versturen: in het WhatsApp- of Intercom-veld, of bovenaan een e-mailantwoord. Op een telefoon maak je met de camera ernaast een foto. In een chat verdwijnt de camera tijdelijk terwijl je typt. Je kunt bestanden versturen via WhatsApp, Intercom en e-mail. Andere chats versturen alleen tekst. Elk bestand verschijnt boven het invoerveld met een × om het te verwijderen.

Via WhatsApp kun je één bestand per bericht versturen. Je tekst komt eronder te staan. In een e-mail of Intercom-antwoord kun je maximaal vijf bestanden toevoegen. Je moet er ook tekst bij zetten.

Druk onder een e-mailthread op **Doorsturen** om de e-mail naar iemand anders te sturen. Die wordt verstuurd als een nieuwe e-mail, niet in de thread, met de e-mail en bijlagen onder je tekst. Verwijder een bijlage met de × ernaast.

Druk op de sparkle (**Maak een concept voor me**) om een concept te maken dat je kunt aanpassen. Daarmee vervang je wat je al hebt getypt. Met **Ongedaan maken** haal je je tekst terug. Er wordt niets verstuurd totdat je op Versturen drukt. Het menu **⋮** rechtsboven bevat **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, staan daar ook **Gespreksinformatie** en **Openen in**.

In de Inbox en in een gespreksvenster herken je **Gespreksinformatie** aan een omcirkelde i. Buiten de Inbox bevat het menu **⋮** ook **Openen in Inbox** als het gesprek in je Inbox staat. Daarmee open je daar hetzelfde bericht. Met de terugknop van je browser ga je terug naar de pagina waar het gesprek vandaan kwam.

Als je vanuit het gesprek iemands profiel opent, brengt Terug je terug naar hetzelfde gesprek en blijf je op dezelfde plek in het gesprek.

Zodra je op de knop drukt, staat er **Versturen…**. Het gesprek blijft open en je bericht verschijnt onderaan. Kies **Annuleren** naast **Wacht op versturen** om het [versturen te stoppen](inbox.md#open-and-reply). Bij een mislukte verzending staat er **Niet verstuurd**. Druk op **Opnieuw proberen** om het opnieuw te proberen. Een verstuurd antwoord blijft in het gesprek staan, ook voordat de app het heeft gesynchroniseerd.

Als je het gesprek opent vanuit een [to-do](cards.md), telt het verstuurde antwoord mee voor die to-do. Een herinnering zet de to-do terug op **Wacht op anderen**. Wanneer je Machine moet lezen wat het antwoord heeft gedaan, staat bij de to-do dat het antwoord is verstuurd en dat wordt gecontroleerd wat er nog moet gebeuren.

Als je het venster sluit zonder te versturen, wordt je tekst bewaard voor de volgende keer. Bij een e-mail worden ook de mensen, het onderwerp en **Van** bewaard die je hebt aangepast. Als een antwoord niet kon worden opgeslagen nadat je naar een ander gesprek bent gegaan, verschijnt er een melding dat het niet is verstuurd. Open het oorspronkelijke gesprek om je concept terug te vinden.

Een verstuurd antwoord staat in Activiteit, net als elk bericht dat je verstuurt. Als **Later versturen** of een doorgestuurd bericht is opgeslagen maar niet in de wachtrij kon worden gezet, blijft het in een to-do staan zodat je het daar kunt versturen.

**Antwoorden** wordt alleen weergegeven op plekken waar The Machine het antwoord kan versturen. Meetings, meldingen en gedeelde berichten van teamgenoten hebben deze optie niet.

## Werk en Privé

De tabbladen **Werk** en **Privé** tonen mensen op basis van hun Type, dat op hun pagina staat. Wat jij kiest (**Bewerken**) gaat voor. Anders zijn je familie en vrienden, en familie of vrienden voor jou (een vrouw, een vader), Privé, ongeacht vanaf welk adres ze schrijven. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Kies bovenaan Mensen **Nieuwe persoon**, of **+** in de bovenbalk op een telefoon. Vul een naam in, en eventueel een e-mailadres en organisatie. Als er al iemand in je Graph staat die erop lijkt, toont het formulier die persoon bovenaan, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan de pagina wijzig je iemands naam, functietitel, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen, wat die persoon voor je is en of het een Werk- of Privécontact is. Het veld **Notities** is voor informatie die je wilt onthouden. Notities blijven behouden na het samenvoegen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Op een computer wordt een lange naam in de kop van het bewerkingsscherm afgekort met een beletselteken als die niet past. Beweeg eroverheen of kijk in het veld **Naam** om de volledige naam te zien.

De bewerkingsvelden nemen de volledige breedte van de pagina-inhoud in. Onder **Bewerken** staan alle telefoonnummers op de pagina, elk met de bron. Als je een nummer verwijdert, verwijder je alleen dat nummer. Als je er een toevoegt, blijven de andere staan.

In **Contact** toont de LinkedIn-link de openbare gebruikersnaam als die beschikbaar is. Anders staat er **LinkedIn-profiel**. Beide openen het opgeslagen profiel.

Je wijzigingen blijven behouden, ook als de gegevens opnieuw worden opgezocht en na **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Bij gegevens waarvan je kunt zien waar ze vandaan komen, blijft een gewiste gevonden waarde weg. Als je de naam wist, wordt de naam uit de berichten weer gebruikt.

Klik op de foto om die te wijzigen: **Afbeelding uploaden**, een gevonden foto kiezen of **Foto verwijderen**. Snijd de foto bij voordat je die opslaat: sleep om de foto in de cirkel te verplaatsen en zoom met de schuifregelaar, het muiswiel of een knijpbeweging uit totdat de hele foto past. Grote telefoonfoto's worden voor je verkleind en rechtop gezet. Met **Opslaan** wordt de nieuwe foto meteen overal weergegeven. De foto blijft op je Machine.

## Twee mensen samenvoegen

Als twee mensen mogelijk dezelfde persoon zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Mensen staat hoeveel mogelijke dubbelen er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief alle berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze definitief gescheiden. Je keuze wordt even bij het paar weergegeven, waarna het uit de lijst verdwijnt. De lijst verdwijnt als er niets meer te beoordelen is.

Iemand met een adres dat alleen lijkt op een adres dat je kent, zoals acme-corp.example en acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om twee mensen van verschillende domeinen samen te voegen, omdat iedereen die naam kan gebruiken. Twee adressen op verschillende domeinen worden alleen voorgesteld als er nog iets anders is dat ze met elkaar verbindt, zoals dezelfde mensen of een klein project. Bij alleen een voornaam ("Sam" en "Sam Lee") is meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt met een adres dat niet van jou is, wordt nooit voorgesteld. Voeg je andere adressen toe via Instellingen, [Je adressen](settings.md#your-addresses).

Als op verschillende domeinen alleen de voornaam overeenkomt, zoals "Sam" en "Sam Lee", worden de mensen alleen voorgesteld als ze hetzelfde telefoonnummer of LinkedIn-profiel hebben.

Als alleen een voornaam overeenkomt met een meeting die vanuit een chat is gemaakt, of als het adres van iemand is die je al kende en alleen de persoon in de chat zegt dat het adres van diegene is, wordt het aan je gevraagd. The Machine opent nooit een link om dit te controleren.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit samengevoegd met de mensen die er via schrijven. Een werkcontact van buiten je bedrijf en een privéchat met alleen een naam gemeen worden niet automatisch samengevoegd. Ze worden ter beoordeling getoond.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je op **Niet dezelfde** hebt gezet. Met **Ongedaan maken** maak je ze meteen weer allemaal los.

Wil je zelf twee mensen samenvoegen? Open dan een van hen en kies **⋯**, **Zelfde persoon als…** en de andere persoon. Op de pagina van de samengevoegde persoon staat onder **Samengevoegd van** waarom de personen zijn samengevoegd. Met **Ongedaan maken** maak je ze weer los. Iedereen krijgt dan de nummers, notities en gegevens terug die je eerder op diens pagina had ingevuld.

## Iemand definitief verwijderen

Open op de pagina het menu ⋯ en kies **Definitief verwijderen…**, gevolgd door **Verwijderen**. De persoon wordt verwijderd, samen met wat je Machine over die persoon weet: de vermelding, adressen, opgezochte gegevens, berichten die alleen tussen jullie twee zijn uitgewisseld en notities over die persoon.

To-do's waarbij die persoon betrokken is, blijven staan, maar diens naam wordt verwijderd. De persoon wordt niet opnieuw toegevoegd, ook niet via een import of een Facebook-verjaardagsto-do met diens naam of adres. Dit kun je niet ongedaan maken.

## Teruggestuurd

Als een e-mail aan iemand wordt teruggestuurd, staat er **Teruggestuurd** bij het adres, met de datum. Een ander adres van die persoon komt bovenaan te staan. Nieuwe concepten worden nooit naar het teruggestuurde adres gestuurd als er een ander adres bekend is. Is dit het enige adres, dan waarschuwt het verzendvenster je, maar je kunt de e-mail nog wel versturen.

Een e-mail telt als teruggestuurd als de mailserver zegt dat het adres niet bestaat, of na 3 tijdelijke fouten binnen een week. De melding verdwijnt wanneer die persoon weer vanaf dat adres schrijft of wanneer een e-mail naar dat adres aankomt.

Ook als een filter een bezorgingsrapport verbergt, wordt de teruggestuurde e-mail nog steeds geregistreerd. Het rapport komt niet in de Inbox en maakt geen to-do of melding aan.

Als je dezelfde persoon vanaf dezelfde mailbox op twee adressen hebt gemaild en één e-mail wordt teruggestuurd, gebruikt een vervolgbericht het werkende adres en de bijbehorende e-mailthread.
Ook als Mensen de adressen niet aan elkaar koppelt, [kan bij opnieuw versturen worden aangegeven welk adres je moet gebruiken](follow-ups.md).

## Vertrokken bij een organisatie

Deze functie wordt getest, dus misschien zie je die nog niet. Als iemands automatische antwoord zegt dat diegene er niet meer werkt, staat dat onder diens naam op de pagina: **Vertrokken bij Oak Ltd, laatste werkdag 12 dec**. Druk erop om te zien waar de informatie vandaan komt en het antwoord te lezen, of om aan te geven dat het **Niet juist** is. Als in het antwoord staat aan wie je voortaan kunt schrijven, staat naast het antwoord een link naar die persoon.

Als je op het punt staat een e-mail naar dat adres te versturen, zie je dezelfde regel: bij de to-do, boven de e-mail in het verzendvenster en in een antwoord als diegene sinds dat bericht is vertrokken. Je kunt de e-mail nog steeds versturen. Zodra diegene vanaf het nieuwe adres heeft geschreven, gaat een nieuw concept naar dat adres. Een bestaand gesprek blijft het oude adres gebruiken.

Vakantie of verlof telt niet mee en maakt nooit een to-do aan. De regel verdwijnt zodra diegene weer vanaf dat adres schrijft.

## Functietitel en foto

Mensen met een bedrijfsadres krijgen een opgezochte functietitel, foto, LinkedIn-profiel en stad, net als [organisatiegegevens](organization-data.md). Op een gehoste Machine worden alleen hun naam en bedrijfsdomein opgezocht. Voor een foto krijgt Gravatar een hash van het werkadres, nooit het adres zelf. Schakel dit uit in **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Met die schakelaar stop je ook het lezen van de website en het zoeken op internet vóór een eerste meeting. Zie [Klaar voor je meetings](calendar.md#ready-for-your-meetings).

Als de gegevens zijn gevonden, toont de pagina ook de tekst over die persoon, hoelang diegene de huidige functie heeft en de twee functies daarvoor. De voorbereidingen gebruiken deze informatie ook. De tekst over de persoon wordt alleen gebruikt als diegene geen eigen biografie heeft.

Je contacten worden verder aangevuld met informatie die ze al hebben gelezen: een functietitel, telefoonnummer en tijdzone uit Slack, een biografie en locatie van X, een kop en foto van LinkedIn, functietitels uit Google Contacts en Salesflare, en een contactfoto uit Salesflare als die daar zelf wordt bewaard. Beweeg over de regel onder de naam om te zien waar de informatie vandaan komt.

## Hoe weet je dit?

Klik of tik op een gegeven op iemands pagina: de naam, functietitel, locatie, verjaardag of het adres. Bij een telefoonnummer, e-mailadres of link klik of tik je op het woord ervoor. Op een computer zie je aan een streepje onder de tekst dat je erop kunt klikken. Op één regel staat waar het gegeven vandaan komt, wie het nog meer noemt en wat er eerder stond.

Met **Alle bronnen** zie je elke waarde één keer, met de bron erbij. Met **Lezen** open je het bericht waarin de waarde is gevonden. Als twee bronnen elkaar tegenspreken en er niets is om de kwestie op te lossen, worden beide waarden met hun bron getoond. Druk op de juiste waarde.

Met **Niet juist** verwijder je een waarde definitief, ook als een andere bron die opnieuw vermeldt. Er kan nog wel een nieuwe waarde worden gevonden, maar een oudere functietitel, organisatie of locatie wordt niet teruggezet. Druk op **Bewerken** en daarna op **Alle bronnen** om die te bekijken. Met **Ongedaan maken** of door de waarde zelf in **Bewerken** in te voeren, zet je die terug. Dit werkt ook op de pagina van een organisatie.

De handtekening onder iemands eigen e-mails vult de functietitel, telefoonnummers, website, LinkedIn en het adres aan. The Machine leest maximaal 250 handtekeningen per maand, te beginnen bij de mensen die je het best kent. De nieuwste handtekening telt. Wat je zelf hebt ingevuld, gaat altijd voor. Wat collega's gemeen hebben, zoals het kantooradres en het hoofdnummer, staat op de pagina van hun organisatie.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functietitels en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- en Telegram-foto's van mensen komen binnen via je WhatsApp-synchronisatie en de koppeling met je Telegram-chats. Je kunt maximaal 50 mensen per dag per dienst opzoeken, en alleen als ze al in je Graph staan. WhatsApp-groepen delen die dagelijkse limiet. Bij een Facebook-verjaardagsimport wordt de profielfoto toegevoegd van iemand zonder foto, zodra je die opslaat ([Routines](routines.md)). De foto's blijven op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld met iemands gedeelde profiel. Foto's uit Google Contacts, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Bij een import wordt je eigen rij overgeslagen.

Onder Over jou staan je adressen en waar ze vandaan komen. Wijzig ze in **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens met een teamgenoot of vriend te delen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine in je berichten herkent, staan op iemands pagina onder **Voor jou**, alleen met de woorden waaruit de rol blijkt, zoals een functietitel. Alleen zeggen dat iemand je accountant of klant is, is niet genoeg. Er is ook iets van jouw kant nodig, zoals je eigen berichten of meetings met die persoon. Je hoeft niets goed te keuren. Klopt er iets niet? Pas het aan met **Bewerken** op de pagina, of met **⋯** op de regel bij **Recente wijzigingen**. Je Machine leert van je wijzigingen.

Je kunt mensen ook op rol zoeken en erover chatten: vraag bijvoorbeeld “wat heeft mijn accountant gevraagd?” Als niemand die rol heeft, vraagt Zoeken wie je bedoelt. Je keuze wordt hier bewaard. Zie [Een vraag stellen](keyboard.md#ask-a-question).

## Wat de Machine over iemand weet

Feiten over iemand staan op diens pagina onder **Bekend over**. Bij Leren staan algemene feiten. Met **Toevoegen** voeg je een feit toe in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** pas je het daar meteen aan.
- Met **Niet over deze persoon** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

Wat je corrigeert, blijft gecorrigeerd. Onder een feit staat waar het vandaan komt. Druk op **Uit je notities** om het aan te passen.

Deze functie wordt getest, dus misschien zie je die nog niet. Gezondheid en voeding staan bovenaan. Informatie over hoe je iemand schrijft, staat in een eigen groepje: **Wanneer je iemand schrijft**. Als twee feiten niet allebei waar kunnen zijn, staat het tweede onder het eerste. Druk op **Het eerste behouden**, **Gebruik deze** of **Beide zijn goed**.

Een bankrekeningnummer staat onder **Contact**, bij **Bank**. Alleen de laatste cijfers zijn zichtbaar. Met **Kopiëren** kopieer je het volledige nummer. Verwijder een verkeerd nummer met **⋯** en **Verwijderen**.

## Recente wijzigingen

**Recente wijzigingen**, ingeklapt net boven de tijdlijn van een persoon, organisatie of project, toont wat je Machine over die persoon, organisatie of dat project heeft gewijzigd of geleerd: een rol, waar iemand werkt, hoe twee mensen met elkaar te maken hebben, een feit of een projectwijziging. Elke regel heeft een datum en bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet? Gebruik **⋯** om die meteen aan te passen: **Bewerken**, **Verwijderen**, **Niet over deze persoon** of **Ongedaan maken** om een project terug te zetten naar de vorige plek. Er worden drie regels getoond. Met **Meer tonen** zie je de rest.

Iemand die je Machine vandaag heeft bijgewerkt, krijgt een stip in de lijst met Mensen. Bovenaan staat **Vandaag 4 mensen bijgewerkt**, met hun namen erbij. Zie [De Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over die persoon, organisatie of dat project. Bij een project draag je met **Pak dit op** het hele project over als doel waar je Machine naartoe werkt (zie [Doelen](dashboard.md)).
