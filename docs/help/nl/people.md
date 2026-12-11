---
title: Personen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 15ac704c14c643a9
---
Iedereen met wie je contact hebt, met de meest nabije contacten bovenaan, uit je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen pas iemand toe als je terugschrijft. Ze staan onder Verborgen afzenders, onder de lijst: met **Als persoon tonen** voeg je iemand toe. Velden, tags en import werken op alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters: zie [The Graph](graph.md).

Een gedeelde inbox (info@, klantenservice, de naam van een winkel) telt als organisatie, niet als persoon, ook nadat je ernaar hebt geschreven.

## Pagina van iemand

Bovenaan staan de foto, naam, titel, organisatie en locatie, plus een regel over jullie contact ("Dagelijks contact · laatst contact gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Bij ouder contact staat een datum. Houd de aanwijzer erboven voor de exacte datum. Daaronder:

- **Contact**: telefoonnummers en e-mailadressen. Tik op een nummer om te bellen of op een e-mailadres om te schrijven, of **Kopiëren**. De **Verjaardag** staat hier ook, met de bron erbij (Google-contacten, Google Calendar, Facebook, je notities of jij): zie [The Graph](graph.md#birthday).
- **Met jou**: wat diegene voor je is, Werk- of Privécontact, en je familie of Fleet, met **Bekijk in Fleet**.
- **Ook op**: de andere plekken waar jullie contact hebben. **Slack** opent diegene in Slack of jullie nieuwste Slack-thread.
- **Personen** en **Projecten** waar diegene bij hoort, **Open tussen jullie** (beloftes over en weer, met **Als gedaan markeren** en **Laten vallen**) en de **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd als duidelijk is dat het om één persoon gaat, bijvoorbeeld een werkmail met diens eigen adres in cc. Dat gebeurt ook wanneer iemand met wie je chat een gesprek boekt via de link die je stuurde en de bedrijfsnaam of achternaam overeenkomt.

Als een pagina de melding **Deze pagina kan niet worden geladen.** toont, tik je op **Opnieuw proberen**. Blijft de melding staan, gebruik dan **Klopt er iets niet?** onderaan de pagina.

## Samenvatting

Een paar korte regels bovenaan iemands pagina: wat is besloten, gevraagd, gepland of beloofd, met iedereen bij naam genoemd. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert elke regel eerst. Meestal gebeurt dat eenmaal per dag, of binnen een paar uur als er iets verandert, zoals een nieuwe deadline of een ingetrokken verzoek.

Een vage regel wordt weggelaten. Is er niets specifieks te melden, dan is er geen samenvatting. Elke regel linkt naar de bron. Berichten van één dag delen één datum en worden samen geopend.

Met **Bewerken** schrijf je de samenvatting op jouw manier. Als er nieuws is, toont The Machine een **Voorgestelde update**, met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de samenvatting weer uit handen.

Meetingvoorbereidingen gebruiken de samenvatting, maar alleen de regels van de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team kan hem niet zien.

## Tijdlijn

Elke pagina van een persoon of organisatie heeft een tijdlijn, met de nieuwste items bovenaan: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), chats via WhatsApp, Telegram, Slack, LinkedIn en X, to-do's, beloftes en projectupdates. Met de filters bovenaan toon je één bron tegelijk. Met **Meer tonen** laad je oudere items.

Meetings die nog moeten plaatsvinden staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting staat wie erbij was, elke persoon één keer. Bij meetings met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn alleen van jou. De Graph van je team toont alleen wat je deelinstellingen toestaan. Op een pagina toont **Team** boven de tijdlijn wat teamgenoten hebben gedeeld, met bij elk item wie het heeft gedeeld. **Van mij** toont alleen jouw items.

### Reageren vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden opent als chat zelf, vanuit de tijdlijn, Zoeken, de Inbox of een to-do. Onderaan staat het invoerveld. Je antwoord gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en vergelijkbare apps.

Een e-mail waarop je kunt antwoorden opent als thread, met het nieuwste bericht open. Daaronder staan **Antwoorden**, **Allen beantwoorden** en **Doorsturen**. Je antwoord komt in die thread terecht, met **Aan** en **Onderwerp** al ingevuld.

Bij een e-mailthread staat het onderwerp groot bovenaan en wordt elk bericht als kaart weergegeven, met het nieuwste bovenaan het scherm. Oudere berichten zijn ingeklapt tot één regel. Tik erop om ze te openen. Ongelezen berichten blijven open. In een lange thread zie je het eerste en laatste bericht. Klik op **meer berichten** voor de rest. Tik op **aan …** onder een afzender om Van, Aan, Cc en de datum te bekijken. Bijlagen verschijnen als kaarten die je kunt openen of downloaden.

Tik op de naam, foto of lege ruimte in de kop van een chat of e-mail om **Gespreksinformatie** te openen. Je vindt die ook onder **Meer opties** (⋮). Op een touchscreen wordt alleen de bediening die je indrukt kort gemarkeerd.

In de Inbox op een breed scherm opent Gespreksinformatie naast het gesprek. Op een telefoon opent die op een eigen scherm. Scrol omlaag om de volgende onderdelen te zien.

In Gespreksinformatie zie je met wie het gesprek is, diens nummer of adres en het kanaal, **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (**Afgeronde tonen** voor voltooide to-do's), foto's, bestanden, links, personen en organisaties met hun domeinen.

Items met een Graph-profiel openen hun eigen pagina. Met Terug ga je terug naar het gesprek en eventuele informatie die je had geopend.

Een groep, kanaal of e-mail aan meerdere mensen toont bovenaan de eigen naam (een Slack-kanaal als #name). WhatsApp- en Telegram-groepen tonen hun eigen foto als die beschikbaar is. Gespreksinformatie toont eerst de mensen van wie berichten zijn gezien, met de nieuwste bovenaan, en daarna de andere leden die de dienst vermeldt, op naam. Bij elk bericht staat de foto of de initialen van de afzender.

Klik of tik in de Inbox op een rij, of druk op Enter, om het gesprek op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met Omhoog en Omlaag wissel je tussen gesprekken. Als je niet kunt antwoorden, staat onderaan waarom.

Typ in een [Slack-kanaal of groeps-DM](slack.md#what-it-can-send) in het invoerveld om iets in het gesprek te plaatsen, of kies **Reageren in thread** bij een bericht. Sluit je antwoord in de thread met **×** om terug te gaan naar het kanaal. Je bericht verschijnt onderaan nadat je op **Versturen** drukt.

Bij WhatsApp-berichten zie je [vinkjes naast de tijd](whatsapp.md#what-it-reads) als de status bekend is. Andere apps tonen deze vinkjes niet.

In de Inbox met twee naast elkaar geopende vensters staan de e-mailthread en het antwoord in het midden van het gesprekspaneel. Is er ruimte voor drie kolommen, dan blijft **Gespreksinformatie** rechts zichtbaar en staat die dus niet in het menu **⋮**. Een gesprek dat in een eigen venster is geopend, heeft **Gespreksinformatie** wel in het menu.

Als alleen het deel van een e-mailadres vóór de @ als naam bekend is, tonen de Inbox, de gesprekskop en **Gespreksinformatie** het volledige adres. Een weergavenaam uit de bron of een bekende naam in de Graph wordt wel als naam getoond.

Klik op de naam of foto van een afzender boven een chatbericht, op een naam in een e-mailkop of **Gespreksinformatie**, of op een @vermelding die The Machine herkent. Heeft diegene een profiel, dan opent dat in de Graph. Ga terug om verder te lezen waar je gebleven was.

Heeft diegene geen profiel, dan opent de naam een menu met het adres of nummer, als dat beschikbaar is. Met **Bericht** open je een bestaand één-op-ééngesprek vanaf hetzelfde account, ook als het niet in de huidige Inbox-lijst staat. **Nieuwe to-do** maakt een to-do met diens naam. Druk op Enter of Spatie terwijl de naam is geselecteerd om de eerste actie te kiezen. Druk op Escape om het menu te sluiten.

Als je Machine traag is of opnieuw opstart, verschijnt de naam van het gesprek meteen met Laden… en **Opnieuw proberen** als het gesprek niet bereikbaar is.

Een chat ziet eruit als een chatapp. Bovenaan staan de foto of initialen van de persoon met het app-icoon, diens naam en daaronder de app. Het gesprek vult het scherm, met de nieuwste berichten onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon maakt Enter een nieuwe regel en wordt het toetsenbord alleen geopend als je op het veld tikt.

Chats blijven bij het nieuwste bericht terwijl foto's laden. Als je oudere berichten leest wanneer er iets binnenkomt, kies je **Nieuwe berichten** om naar onderaan te springen.

Op een telefoon opent een bericht op een eigen scherm. Tik linksboven op de pijl Terug of gebruik de terugknop van je telefoon om terug te gaan naar de lijst, op de plek waar je was gebleven.

Een antwoord op een e-mail ziet eruit als in Gmail. Druk op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. De cursor staat in je tekst. Met het pictogram vóór de namen wissel je tussen de drie opties. Kies **Van** als je meer dan één adres hebt. Met de pijl naast **Aan** toon je Bcc en het onderwerp. Tik op een naam om het adres te zien, of op de × ernaast om de naam te verwijderen. Je handtekening en de geciteerde e-mail, achter **•••**, staan onder je tekst.

Op een computer opent het antwoord als kaart onder het laatste bericht, met de thread erboven en je foto ernaast. De namen staan op één regel. Klik erop om Aan, Cc en Bcc te wijzigen.

Met het menu aan het begin wissel je tussen Antwoorden, Allen beantwoorden en Doorsturen. Het bevat ook **Onderwerp bewerken** en **Openen in apart venster**. Daarmee open je het antwoord in een venster dat het hele scherm beslaat.

Druk op Ctrl+Enter of ⌘Enter om te versturen. Met Esc sluit je de kaart en bewaar je wat je hebt geschreven als concept. Met het prullenbakpictogram verwijder je het concept; enkele seconden lang kun je dat **Ongedaan maken**.

Op een telefoon, of nadat je **Openen in apart venster** hebt gekozen, brengt de pijl Terug je terug naar de thread. Je tekst wordt als concept aan het einde bewaard. Kies **Concept verwijderen** onder ⋮ om het concept weg te gooien.

Druk op de paperclip om een bestand te versturen: in het WhatsApp-invoerveld of bovenaan een e-mailantwoord. Op een telefoon maakt de camera ernaast een foto. In een chat verdwijnt de camera tijdelijk terwijl je typt. Bestanden worden via WhatsApp en e-mail verstuurd. Andere chats versturen alleen tekst. Elk bestand verschijnt boven het invoerveld, met een × om het te verwijderen. WhatsApp verstuurt één bestand per bericht. Je tekst komt eronder. Bij een e-mail kun je maximaal vijf bestanden toevoegen.

Druk onder de e-mailthread op **Doorsturen** om de e-mail naar iemand anders te sturen. De e-mail wordt als nieuw bericht verstuurd, niet in de thread, met de e-mail en bijlagen onder je tekst. Verwijder een bijlage met de × ernaast.

Druk op het sterretje (**Maak een concept voor me**) om een concept te maken dat je kunt aanpassen. Er wordt niets verstuurd voordat je op Versturen drukt. Het menu **⋮** rechtsboven bevat **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en vergelijkbare apps) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, staan daar ook **Gespreksinformatie** en **Openen in**.

In de Inbox en in een gespreksvenster herken je **Gespreksinformatie** aan een omcirkelde i. Buiten de Inbox biedt het menu **⋮** ook **Openen in Inbox** als het gesprek in je Inbox staat. Hetzelfde bericht wordt daar geopend. Met de terugknop van je browser ga je terug naar de pagina waar het gesprek vandaan kwam.

Na het versturen blijft het gesprek open en verschijnt je bericht meteen rechtsonder. Kies **Annuleren** naast **Wacht op versturen** om [het versturen te stoppen](inbox.md#open-and-reply). Als het versturen mislukt, staat er **Niet verstuurd**. Druk op **Opnieuw proberen** om het nog eens te proberen. Een verstuurd antwoord blijft in het gesprek staan als je het later opent, ook voordat de app zelf is gesynchroniseerd.

Als je het venster sluit zonder te versturen, wordt je tekst bewaard voor de volgende keer. Die verschijnt in Activiteit, net als elk bericht dat je verstuurt. Als **Later versturen** of doorsturen niet kan worden ingesteld, blijft het als to-do staan, zodat je het van daaruit kunt versturen.

**Antwoorden** wordt alleen getoond als The Machine het antwoord kan versturen. Meetings, meldingen en gedeelde berichten van teamgenoten hebben deze optie niet.

## Werk en Privé

De tabbladen **Werk** en **Privé** tonen mensen op basis van hun Type, zoals dat op hun pagina staat. Je eigen keuze (**Bewerken**) gaat voor. Anders vallen je familie en vrienden, en familie of vrienden voor jou (een vrouw, een vader), onder Privé, ongeacht vanaf welk adres ze schrijven. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Kies **Nieuwe persoon** bovenaan Personen, of **+** in de bovenbalk op een telefoon. Vul een naam in, en ook een e-mailadres en organisatie als je die weet. Staat iemand die erop lijkt al in je Graph, dan toont het formulier die persoon eerst, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan de pagina wijzig je de naam, titel, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen, wat die persoon voor je is en of het om een werk- of privécontact gaat. Het veld **Notities** is bedoeld voor dingen die je wilt onthouden. Notities blijven behouden bij samenvoegen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Je wijzigingen blijven bewaard, ook wanneer de gegevens opnieuw worden opgezocht en na **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam wist, wordt de naam uit diens berichten weer ingevuld.

Klik op de foto om die te wijzigen: kies **Afbeelding uploaden**, selecteer een foto die voor die persoon is gevonden of kies **Foto verwijderen**. Snijd de foto bij voordat je die opslaat: versleep de foto in de cirkel en zoom in of uit met de schuifregelaar, het muiswiel of een knijpbeweging, totdat de hele foto past. Grote telefoonfoto's worden automatisch verkleind en recht gedraaid. Met **Opslaan** wordt de nieuwe foto overal meteen getoond. De foto blijft op je Machine.

## Twee personen samenvoegen

Als twee personen mogelijk dezelfde zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Personen staat hoeveel mogelijke dubbelen er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief alle berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze definitief apart. Je keuze verschijnt even bij het paar, waarna het uit de lijst verdwijnt. De lijst verdwijnt zodra er niets meer te beoordelen is.

Iemand met een adres dat alleen lijkt op een adres dat je kent, zoals acme-corp.example en acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om twee personen op verschillende domeinen samen te voegen, want iedereen kan dezelfde naam gebruiken. Twee adressen op verschillende domeinen worden alleen als hetzelfde voorgesteld als er nog iets anders overeenkomt, zoals dezelfde mensen of een klein project. Bij alleen een voornaam ("Sam" en "Sam Lee") is er meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt met een adres dat niet van jou is, wordt nooit als dezelfde persoon voorgesteld. Voeg je andere adressen toe onder Instellingen, [Je adressen](settings.md#your-addresses).

Als op verschillende domeinen alleen de voornaam overeenkomt, zoals "Sam" en "Sam Lee", worden ze alleen als dezelfde voorgesteld als het telefoonnummer of LinkedIn-profiel ook overeenkomt.

Als alleen een voornaam overeenkomt met een meeting die vanuit een chat is gemaakt, of als het adres is van iemand die je al kende en alleen de persoon in de chat zegt dat het adres van hem of haar is, wordt het je gevraagd. The Machine opent nooit een link om dat te controleren.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit gekoppeld aan de mensen die via dat adres schrijven. Een werkcontact buiten je bedrijf en een privéchat met alleen een naam die overeenkomt, worden niet automatisch samengevoegd. Ze worden ter beoordeling getoond.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je als **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** maak je ze direct daarna allemaal weer ongedaan.

Wil je zelf twee personen samenvoegen, open dan een van hun pagina's. Kies **⋯**, **Zelfde persoon als…** en selecteer de andere persoon. Op de pagina van een samengevoegde persoon staat onder **Samengevoegd op basis van** waarom de personen zijn samengevoegd. Met **Ongedaan maken** splits je ze weer.

## Iemand definitief verwijderen

Open op de pagina van die persoon het menu ⋯ en kies **Definitief verwijderen…**, daarna **Verwijderen**. De persoon en alles wat je Machine over hem weet worden verwijderd: het profiel, adressen, opgezochte gegevens, berichten die alleen tussen jullie zijn verstuurd en notities over hem.

To-do's waarbij die persoon betrokken is, blijven staan, maar diens naam wordt verwijderd. Die persoon wordt niet opnieuw toegevoegd, ook niet via een import of een Facebook-verjaardagsto-do met diens naam of adres. Dit kan niet ongedaan worden gemaakt.

## Teruggestuurd

Als een e-mail aan iemand wordt teruggestuurd, staat **Teruggestuurd** bij diens adres, met de datum. Een ander adres van die persoon staat erboven. Nieuwe concepten worden nooit naar dat adres gestuurd als een ander adres bekend is. Is dat het enige adres, dan waarschuwt het verzendvenster je, maar je kunt de e-mail nog steeds versturen.

Een e-mail telt als teruggestuurd als de mailserver zegt dat het adres niet bestaat, of na drie tijdelijke fouten in een week. De melding verdwijnt als die persoon weer vanaf dat adres schrijft of als een e-mail naar dat adres aankomt.

## Functietitel en foto

Bij mensen met een zakelijk adres worden een functietitel, foto, LinkedIn en stad opgezocht, net als [organisatiegegevens](organization-data.md). Op een gehoste Machine worden hiervoor alleen de naam en het bedrijfsdomein opgehaald. Voor een foto krijgt Gravatar een hash van het werkadres, nooit het adres zelf. Je kunt dit uitzetten onder **Instellingen**, bij Beveiliging: **Werkcontacten opzoeken**.

Hierdoor wordt ook het [zoeken op internet voor een eerste meeting](calendar.md#ready-for-your-meetings) uitgeschakeld.

Met deze instelling wordt ook het lezen van websites vóór een eerste meeting en het zoeken op internet uitgeschakeld (zie [Klaargezet voor je meetings](calendar.md#ready-for-your-meetings)).

Als de gegevens zijn gevonden, toont de pagina ook de beschrijving, hoelang die persoon de huidige functie heeft en de twee functies daarvoor. Meetingvoorbereidingen gebruiken deze gegevens ook. De beschrijving wordt alleen gebruikt als die persoon geen eigen biografie heeft.

Je contacten worden verder aangevuld met informatie die al is opgehaald: een titel, telefoonnummer en tijdzone van Slack, een biografie en locatie van X, een kopregel en foto van LinkedIn, functietitels uit Google-contacten en Salesflare, en een profielfoto uit Salesflare als die daar is opgeslagen. Houd de aanwijzer boven de regel onder de naam om de bron te zien.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functietitels en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

De foto's van mensen op WhatsApp en Telegram komen via je WhatsApp-synchronisatie en je Telegram-chats-koppeling. Per koppeling worden dagelijks maximaal 50 foto's opgezocht, alleen voor mensen die al in je Graph staan. WhatsApp-groepen delen die dagelijkse limiet. Een import van Facebook-verjaardagen voegt de profielfoto toe van iemand die nog geen foto heeft, zodra je die opslaat ([Routines](routines.md)). De foto's blijven op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto bij het gedeelde profiel van die persoon opgeslagen. Foto's uit Google-contacten, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, horen altijd bij jou en zijn nooit iemand in je Graph. Als je naar jezelf zoekt of iemand toevoegt met een van je adressen, opent **Over jou**. Bij een import wordt je eigen rij overgeslagen.

Bij Over jou staan je adressen en de bron van elk adres. Wijzig ze onder **Instellingen**, bij Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens naar een teamgenoot of vriend te sturen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine in je berichten herkent, staan op diens pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een titel. Alleen zeggen dat iemand je accountant of klant is, volstaat niet. Daarvoor is ook informatie van jouw kant nodig, bijvoorbeeld je eigen berichten of meetings met die persoon. Je hoeft er niets voor te bevestigen. Klopt het niet? Met **Bewerken** op diens pagina pas je het aan, of gebruik je **⋯** bij de regel onder **Recente wijzigingen**. The Machine leert van je wijzigingen.

## Wat het over iemand weet

Informatie over iemand staat op diens pagina onder **Bekend over**. Algemene informatie staat onder Leren. Met **Toevoegen** voeg je zelf informatie toe. Elk gegeven heeft een menu:

- Met **Bewerken** wijzig je het meteen.
- Met **Niet over** maak je er weer een algemeen gegeven van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

## Recente wijzigingen

**Recente wijzigingen**, ingeklapt net boven de tijdlijn van een persoon, organisatie of project, toont wat je Machine over diegene heeft gewijzigd of geleerd: een rol, waar iemand werkt, de relatie tussen twee personen, een feit of een projectupdate. Elke regel toont de datum en bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet? Met **⋯** pas je die meteen aan: **Bewerken**, **Verwijderen**, **Niet over** of **Ongedaan maken** om een project terug te zetten naar de vorige plek. Er worden drie regels getoond. Met **Meer tonen** zie je de rest.

Bij iemand die je Machine vandaag heeft bijgewerkt, staat een klein stipje in de lijst Personen. Bovenaan de lijst staat **Vandaag 4 personen bijgewerkt**, met hun namen. Zie [The Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over die persoon, organisatie of dat project.
