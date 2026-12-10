---
title: Mensen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 04e7f82c1b2878d1
---
Iedereen met wie je contact hebt, van meest naar minst recent, op basis van je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen pas iemand toe als je terugschrijft. Ze staan onder Verborgen afzenders, onder de lijst. Met **Als persoon tonen** voeg je iemand toe. Velden, tags en import werken op alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters: zie [The Graph](graph.md).

Een gedeelde inbox (info@, klantenservice, de eigen naam van een winkel) hoort bij de organisatie, niet bij een persoon, ook nadat je ernaar hebt geschreven.

## Pagina van iemand

Bovenaan staan hun foto, naam, functietitel, organisatie en plaats, met een regel over hoe je contact hebt ("Dagelijks contact · laatst gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Oudere contacten staan als datum. Beweeg de aanwijzer over de datum om de exacte datum te zien. Daaronder:

- **Contact**: hun telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of schrijven, of op **Kopiëren**. Hun **Verjaardag** staat hier ook, met de bron erbij (Google Contacts, Google Calendar, Facebook, je notities of jij): zie [The Graph](graph.md#birthday).
- **Met jou**: wat ze voor je zijn, een werk- of privécontact, en je familie of Fleet, met **Bekijk in Fleet**.
- **Ook op**: de andere plekken waar je met ze praat. **Slack** opent hun profiel in Slack of je nieuwste Slack-thread met ze.
- De **Mensen** en **Projecten** waar ze bij horen, **Open tussen jullie** (beloftes van beide kanten, met **Als gedaan markeren** en **Laten vallen**) en hun **Tijdlijn**.

Adressen en chats worden vanzelf aan iemand gekoppeld als duidelijk is dat ze bij dezelfde persoon horen, bijvoorbeeld een werkadres met diens eigen adres in cc. Ook als iemand met wie je chat een gesprek boekt via de link die je stuurde en de bedrijfsnaam of achternaam overeenkomt.

Als er **Deze pagina kan niet worden geladen.** staat, tik je op **Opnieuw proberen**. Blijft dat staan, gebruik dan **Klopt er iets niet?** onderaan de pagina.

## Samenvatting

Een paar korte regels bovenaan iemands pagina: wat er is besloten, gevraagd, gepland of beloofd, met de namen van iedereen erbij. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert elke regel eerst. Meestal gebeurt dat eenmaal per dag. Als er iets verandert in een kwestie met die persoon, zoals een nieuwe deadline of een ingetrokken verzoek, gebeurt het binnen een paar uur.

Een vage regel wordt weggelaten. Als er niets specifieks te zeggen is, is er geen samenvatting. Elke regel linkt naar de bron. Berichten van één dag delen één datum met het aantal berichten erbij en kunnen samen worden geopend.

Met **Bewerken** kun je de samenvatting in je eigen woorden zetten. Als er nieuws is, toont The Machine een **Voorgestelde update**, met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de samenvatting weer uit handen.

Voorbereidingen voor meetings gebruiken de samenvatting, maar alleen de regels van de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team kan hem niet zien.

## Tijdlijn

Elke pagina van een persoon of organisatie heeft een tijdlijn, met het nieuwste bovenaan: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectwijzigingen. De filters bovenaan tonen één bron tegelijk. Met **Meer tonen** laad je oudere items.

Aankomende meetings staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting zie je wie erbij was, met elke persoon één keer. Bij een meeting met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn privé. De Graph van je team toont alleen wat je deelregels toestaan. Met **Team** boven de tijdlijn op een pagina zie je wat teamgenoten hebben gedeeld. Bij elk item staat van wie het komt. **Van mij** toont alleen je eigen items.

### Reageren vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden, opent als chat zelf vanuit de tijdlijn, Zoeken, de inbox of een to-do. Onderaan staat het invoerveld. Je antwoord gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en vergelijkbare apps.

Een e-mail waarop je kunt antwoorden, opent als thread, met het nieuwste bericht open. Daaronder staan **Antwoorden**, **Allen beantwoorden** en **Doorsturen**. Je antwoord komt in die thread te staan, met **Aan** en **Onderwerp** ingevuld.

In een e-mailthread staat het onderwerp groot bovenaan en elk bericht op een kaart, met het nieuwste bovenaan het scherm. Oudere berichten worden ingeklapt tot één regel. Tik op een bericht om het te openen. Ongelezen berichten blijven open. In een lange thread zie je het eerste en het laatste bericht. Klik op **meer berichten** voor de rest. Tik onder de afzender op **aan …** om Van, Aan, Cc en de datum te zien. Bijlagen staan op kaarten die je kunt openen of downloaden.

Tik bovenaan een chat of e-mail, zoals in WhatsApp, op **Gespreksinformatie** voor informatie over met wie je praat, hun nummer of adres en het kanaal, **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (met **Gedaan tonen** voor afgeronde to-do's), de foto's, bestanden en links in de berichten, de mensen en elke organisatie die de Graph aan hen koppelt, met de bijbehorende domeinen.

Elk item opent een eigen pagina. Met Terug ga je terug naar Gespreksinformatie, waar je gebleven was, en daarna naar het gesprek. Als je in een e-mailthread op de naam van een afzender klikt, opent die persoon ook. Mensen die de Graph nog niet kent, staan zonder link.

Bij een groep, kanaal of e-mail aan meerdere mensen staat bovenaan de eigen naam, zoals een Slack-kanaal als #naam. WhatsApp- en Telegram-groepen tonen hun eigen foto als die beschikbaar is. In Gespreksinformatie staan eerst de mensen die iets hebben geschreven, van nieuwste naar oudste, en daarna de overige leden die de dienst vermeldt, op naam. Bij elk bericht staat de foto of de initialen van de afzender.

Klik of tik in de inbox op een rij, of druk op Enter terwijl die geselecteerd is, om het gesprek op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met de pijl-omhoog en pijl-omlaag ga je naar andere gesprekken. Een gesprek waarop je hier niet kunt antwoorden, opent hier ook om te lezen. Onderaan staat waarom, bijvoorbeeld omdat het je eigen bericht in een Slack-kanaal is en antwoorden vanuit hier naar één persoon gaan.

Als de enige naam afkomstig is van het deel van een e-mailadres vóór de @, tonen de inbox, de gesprekskop en **Gespreksinformatie** het volledige adres. Een weergavenaam van de bron of een bekende naam in de Graph blijft als naam staan.

Als je Machine traag is of opnieuw opstart, verschijnt de naam van het gesprek meteen met Laden…. Als het gesprek niet kan worden opgehaald, staat er **Opnieuw proberen**.

Een chat ziet eruit als een chatapp. Bovenaan staan de foto of initialen van de persoon met het pictogram van de app, hun naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon voegt Enter een nieuwe regel toe. Het toetsenbord verschijnt pas als je op het veld tikt.

Chats blijven bij het nieuwste bericht terwijl foto's laden. Als je oudere berichten leest wanneer er iets binnenkomt, tik je op **Nieuwe berichten** om naar beneden te springen.

Op een telefoon opent een bericht als een eigen scherm. Tik op de pijl linksboven of gebruik de terugknop van je telefoon om terug te gaan naar de lijst, op de plek waar je gebleven was.

Een e-mailantwoord ziet eruit als in Gmail. Druk op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. De cursor staat in je tekst. Met het pictogram vóór de namen wissel je tussen de drie opties. Kies **Van** als je meer dan één adres hebt. Met de pijl naast **Aan** toon je Bcc en het onderwerp. Tik op een naam om het adres te zien, of op de × om de naam te verwijderen. Je handtekening en de geciteerde e-mail staan onder je tekst, achter **•••**.

Op een computer opent het antwoord als kaart onder het laatste bericht. De thread blijft erboven staan, met je foto ernaast. De namen staan op één regel. Klik erop om Aan, Cc en Bcc te wijzigen.

In het menu aan het begin kun je wisselen tussen Antwoorden, Allen beantwoorden en Doorsturen. Je vindt er ook **Onderwerp bewerken** en **Openen in apart venster**. Daarmee opent het antwoord in een apart venster over het hele scherm.

Druk op Ctrl+Enter of ⌘Enter om te versturen. Met Esc sluit je de kaart en bewaar je wat je hebt geschreven als concept. Met het prullenbakpictogram verwijder je het concept. Je kunt dat een paar seconden ongedaan maken met **Ongedaan maken**.

Op een telefoon, of na **Openen in apart venster**, brengt de pijl terug naar de thread en blijft wat je hebt geschreven als concept onderaan staan. Kies **Concept verwijderen** onder ⋮ om het weg te gooien.

Druk op de paperclip om een bestand te versturen: in het WhatsApp-invoerveld of bovenaan een e-mailantwoord. Op een telefoon maakt de camera ernaast een foto. In een chat schuift die opzij terwijl je typt. Bestanden worden via WhatsApp en e-mail verstuurd. In andere chats kun je alleen tekst versturen. Elk bestand staat boven het invoerveld, met een × om het te verwijderen. WhatsApp verstuurt één bestand per bericht. Je tekst komt eronder. In een e-mail kun je maximaal vijf bestanden toevoegen.

Druk onder een e-mailthread op **Doorsturen** om de e-mail naar iemand anders te sturen. De e-mail wordt als nieuw bericht verstuurd, niet in de thread, met de e-mail en de bijlagen onder je tekst. Verwijder een bijlage met de ×.

Druk op het sterretje (**Maak een concept voor me**) om een concept te maken dat je kunt aanpassen. Er wordt niets verstuurd totdat je op versturen drukt. In het menu **⋮** rechtsboven staan **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, staan daar ook **Gespreksinformatie** en **Openen in**.

Na het versturen blijft het gesprek open en verschijnt je bericht meteen onderaan, met "Wordt verstuurd…" totdat het is verzonden. Als versturen niet lukt, staat er **Niet verstuurd**. Druk op **Opnieuw proberen** om het bericht opnieuw te versturen. Het blijft in het gesprek staan als je het later opent, nog voordat de app zelf ermee is gesynchroniseerd.

Als je het venster sluit zonder te versturen, wordt je tekst bewaard voor de volgende keer. Hij verschijnt in Activiteit, net als elk bericht dat je verstuurt. Als **Later versturen** of doorsturen niet kan worden ingesteld, blijft het bericht in een to-do staan zodat je het daar kunt versturen.

**Antwoorden** verschijnt alleen waar The Machine het antwoord kan versturen. Bij meetings, meldingen en gedeelde berichten van teamgenoten kan dat niet.

## Werk en privé

De tabbladen **Werk** en **Privé** tonen mensen op basis van hun Type, dat op hun pagina staat. Wat je zelf kiest (**Bewerken**) heeft voorrang. Anders zijn je familie en vrienden, en mensen die familie of vriend voor je zijn (een vrouw, een vader), privécontacten, welk adres ze ook gebruiken. Je team krijgt nooit je privécontacten te zien.

## Iemand toevoegen

Met **Nieuwe persoon** bovenaan Mensen, of **+** in de bovenbalk op een telefoon, voeg je iemand toe. Vul een naam in, en een e-mailadres en organisatie als je die weet. Als er al iemand in je Graph staat die erop lijkt, toont het formulier die persoon bovenaan, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt, blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan hun pagina wijzig je hun naam, functietitel, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen, wat ze voor je zijn en of ze bij Werk of Privé horen. Het veld **Notities** is voor alles wat je wilt onthouden. Notities blijven staan wanneer je mensen samenvoegt. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Je wijzigingen blijven staan, ook als hun gegevens opnieuw worden opgezocht en na **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam wist, wordt de naam uit hun berichten weer ingevuld.

Klik op hun foto om die te wijzigen: **Afbeelding uploaden**, kies een gevonden foto of **Foto verwijderen**. Voordat de foto wordt opgeslagen, kun je die bijsnijden. Versleep de foto in de cirkel om hem te verplaatsen. Zoom in of uit met de schuifregelaar, het muiswiel of een knijpbeweging, totdat de hele foto past. Grote telefoonfoto's worden automatisch verkleind en rechtgezet. Met **Opslaan** wordt de nieuwe foto overal meteen getoond. De foto blijft op je Machine.

## Twee mensen samenvoegen

Als twee mensen mogelijk dezelfde persoon zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Mensen staat hoeveel mogelijke dubbelen er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, met al hun berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze definitief apart. Je antwoord wordt even bij het paar getoond. Daarna verdwijnt het paar uit de lijst. De lijst verdwijnt zodra er niets meer te vragen is.

Iemand met een adres dat alleen lijkt op een adres dat je kent, zoals acme-corp.example en acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om mensen van twee domeinen samen te voegen, omdat iedereen die kan invullen. Twee adressen op verschillende domeinen worden alleen voorgesteld als er nog iets anders overeenkomt, zoals dezelfde mensen of een klein project. Bij alleen een voornaam ("Sam" en "Sam Lee") is meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt op een adres dat niet van jou is, wordt nooit voorgesteld. Voeg je andere adressen toe via Instellingen, [Je adressen](settings.md#your-addresses).

Als alleen een voornaam overeenkomt op verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als ook het telefoonnummer of LinkedIn-profiel overeenkomt.

Als alleen een voornaam overeenkomt met die van iemand uit een meeting die vanuit een chat is aangemaakt, of als het adres hoort bij iemand die je al kende en alleen de persoon in de chat zegt dat het adres van hen is, wordt het je gevraagd. The Machine opent nooit een link om dat te controleren.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit gekoppeld aan de mensen die er berichten via versturen. Een werkcontact van buiten je bedrijf en een privéchat met alleen een naam als overeenkomst worden niet automatisch samengevoegd. Ze worden als vraag getoond.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je als **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** kun je ze meteen weer allemaal splitsen.

Als je zelf twee mensen wilt samenvoegen, open je een van hen. Kies daarna **⋯**, **Zelfde persoon als…** en selecteer de ander. Op de pagina van de samengevoegde persoon staat onder **Samengevoegd uit** waarom de personen zijn samengevoegd. Met **Ongedaan maken** kun je ze weer splitsen.

## Iemand definitief verwijderen

Open het menu ⋯ op hun pagina en kies **Definitief verwijderen…**. Kies daarna **Verwijderen**. De persoon en alles wat je Machine over hen weet, worden verwijderd: hun vermelding, adressen, opgezochte gegevens, berichten die alleen tussen jullie zijn uitgewisseld en notities over hen.

To-do's waar ze bij betrokken zijn, blijven staan, maar hun naam wordt verwijderd. Ze worden niet opnieuw toegevoegd, ook niet via een import of een Facebook-verjaardagsto-do met hun naam of adres. Dit kan niet ongedaan worden gemaakt.

## Niet bezorgd

Als een e-mail aan iemand wordt teruggestuurd, staat bij hun adres **Niet bezorgd**, met de datum. Een ander adres van die persoon wordt dan als eerste getoond. Nieuwe concepten worden nooit naar dat adres verstuurd als er een ander bekend is. Is dat het enige adres, dan waarschuwt het verzendscherm je, maar kun je de e-mail nog steeds versturen.

Een e-mail telt als teruggestuurd als de mailserver zegt dat het adres niet bestaat, of na 3 tijdelijke fouten verspreid over een week. De melding verdwijnt als die persoon weer vanaf dat adres schrijft of als een e-mail naar dat adres wordt bezorgd.

## Functietitel en foto

Mensen met een bedrijfsadres krijgen een functietitel, foto, LinkedIn en stad, opgezocht zoals [gegevens van organisaties](organization-data.md). Op een gehoste Machine worden alleen hun naam en bedrijfsdomein gebruikt om gegevens op te zoeken. Voor een foto krijgt Gravatar een hash van hun werkadres, nooit het adres zelf. Je kunt dit uitschakelen in **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Daarmee schakel je ook de [zoekopdracht op internet vóór een eerste meeting](calendar.md#ready-for-your-meetings) uit.

Met die instelling schakel je ook het uitlezen van websites vóór een eerste meeting en de zoekopdracht op internet uit (zie [Klaar voor je meetings](calendar.md#ready-for-your-meetings)).

Als de gegevens zijn opgezocht, zie je op hun pagina ook hun beschrijving, hoe lang ze hun huidige functie al hebben en de twee functies daarvoor. Voorbereidingen lezen die ook. De beschrijving wordt alleen gebruikt als ze geen eigen biografie hebben.

Je contacten worden verder aangevuld met informatie die ze al hebben gelezen: een functietitel, telefoonnummer en tijdzone uit Slack, een biografie en plaats uit X, een kopregel en foto uit LinkedIn, functietitels uit Google Contacts en Salesflare, en een contactfoto uit Salesflare als die daar is opgeslagen. Beweeg de aanwijzer over de regel onder hun naam om te zien waar die vandaan komt.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functietitels en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Foto's van mensen op WhatsApp en Telegram komen binnen via je WhatsApp-synchronisatie en je Telegram-chatsverbinding. Je kunt per dienst maximaal 50 mensen per dag opzoeken, alleen als ze al in je Graph staan. WhatsApp-groepen delen die dagelijkse limiet. Een Facebook-verjaardagenimport voegt de profielfoto toe van iemand die nog geen foto heeft, als je die opslaat ([Routines](routines.md)). De foto's blijven op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld met iemands gedeelde gegevens. Foto's uit Google Contacts, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, horen altijd bij jou en zijn nooit iemand in je Graph. Als je jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Bij een import wordt je eigen rij overgeslagen.

Onder Over jou staan je adressen en de bron van elk adres. Je kunt ze wijzigen in **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens met een teamgenoot of vriend te delen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine in je berichten leest, staan op hun pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een functietitel. Iemand die zegt je boekhouder of klant te zijn, is niet genoeg. Daarvoor moet ook iets van jouw kant blijken, zoals je eigen berichten of meetings met die persoon. Je hoeft niets te bevestigen. Klopt het niet? Pas het aan met **Bewerken** op hun pagina of met **⋯** bij de regel in **Recente wijzigingen**. Je Machine leert van je wijzigingen.

## Wat je Machine over iemand weet

Feiten over iemand staan op hun pagina onder **Bekend over**. Algemene feiten staan onder Leren. Met **Toevoegen** voeg je een feit toe in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** wijzig je het feit meteen.
- Met **Niet over deze persoon** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het feit overal.

## Recente wijzigingen

Onder **Recente wijzigingen**, ingeklapt vlak boven de tijdlijn van een persoon, organisatie of project, staan de dingen die je Machine over hen heeft gewijzigd of geleerd: een rol, waar iemand werkt, hoe twee mensen aan elkaar verwant zijn, een feit of een projectwijziging. Bij elke regel staan de datum en bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet? Met **⋯** kun je die meteen aanpassen: **Bewerken**, **Verwijderen**, **Niet over deze persoon** of **Ongedaan maken** om een project terug te zetten naar de vorige plek. Je ziet drie regels. Met **Meer tonen** zie je de rest.

Bij iemand die je Machine vandaag heeft bijgewerkt, staat een stip in de lijst Mensen. Bovenaan de lijst staat **Vandaag 4 mensen bijgewerkt**, met hun namen erbij. Zie [The Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over die persoon, organisatie of dat project.
