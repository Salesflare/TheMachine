---
title: Mensen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 73bc8ee4eb32d589
---
Iedereen met wie je contact hebt, op volgorde van wie het dichtst bij je staat, uit je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen pas iemand toe als je terugschrijft. Ze staan onder Verborgen afzenders, onder de lijst. Met Als persoon weergeven voeg je iemand toe. Velden, tags en importeren werken hetzelfde in alle drie de lijsten. Elke lijst heeft eigen filters: zie [The Graph](graph.md).

Een gedeelde inbox (info@, klantenservice, de naam van een winkel) telt voor de organisatie, niet als persoon, ook nadat je ernaar hebt geschreven.

## Pagina van iemand

Bovenaan staan hun foto, naam, titel, organisatie en plaats, plus één regel over hoe jullie contact hebben ("Dagelijks contact · laatste contact gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Ouder contact wordt als datum weergegeven. Beweeg de muisaanwijzer erover voor de exacte datum. Daaronder:

- **Contact**: hun telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of schrijven, of **Kopiëren** om het te kopiëren. Hun **Verjaardag** staat hier ook, met de bron (Google Contacten, Google Calendar, Facebook, je notities of jij): zie [The Graph](graph.md#birthday).
- **Met jou**: wat ze voor je zijn, een werk- of privécontact, en je familie of Fleet, met **Bekijk in Fleet**.
- **Ook op**: de andere plekken waar je met ze praat. **Slack** opent ze in Slack, of opent je nieuwste Slack-gesprek met ze.
- De **Mensen** en **Projecten** waar ze deel van uitmaken, **Open tussen jullie** (beloftes over en weer, met **Als gedaan markeren** en **Laten vallen**) en hun **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd als duidelijk is dat het om dezelfde persoon gaat, bijvoorbeeld een werkadres met hun eigen adres in CC. Dat gebeurt ook als iemand met wie je chat een gesprek boekt via de link die je daar hebt gestuurd, en hun bedrijf of achternaam overeenkomt.

Als er **Deze pagina kan niet worden geladen.** staat, tik je op **Opnieuw proberen**. Blijft dat zo, gebruik dan **Klopt er iets niet?** onderaan de pagina.

## Samenvatting

Bovenaan iemands pagina staan een paar korte regels over wat er is besloten, gevraagd, gepland of beloofd, met de namen van iedereen die erbij betrokken is. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert elke regel eerst. Meestal gebeurt dat eenmaal per dag, maar binnen een paar uur als er iets verandert in een zaak met die persoon, zoals een nieuwe deadline of een ingetrokken verzoek.

Een vage regel wordt weggelaten. Als er niets specifieks te melden is, is er geen samenvatting. Elke regel verwijst naar de bron: berichten van dezelfde dag worden gebundeld onder één datum, met het aantal berichten erbij, en openen samen.

**Bewerken** om het op jouw manier te zeggen. Als er nieuws is, toont The Machine een **Voorgestelde update**, met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de tekst weer terug aan The Machine.

De voorbereiding voor meetings gebruikt de samenvatting, maar alleen de regels aan de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team ziet hem nooit.

## Tijdlijn

Elke pagina van een persoon of organisatie heeft een tijdlijn, met het nieuwste bovenaan: e-mails, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectwijzigingen. Met de chips bovenaan kies je één bron tegelijk. Met **Meer tonen** laad je oudere items.

Meetings die nog moeten plaatsvinden staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting staat wie erbij was, met elke persoon één keer. Bij een meeting met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn van jou: de Graph van je team toont alleen wat volgens je deelregels zichtbaar is. Op een pagina toont **Team** boven de tijdlijn wat teamgenoten hebben gedeeld, met bij elk item van wie het komt. **Van mij** toont alleen jouw items.

### Reageren vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden opent als chat zelf, vanuit de tijdlijn, Zoeken of de Inbox, met onderaan een invoerveld. Een antwoord op een chat gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en dergelijke. Een e-mail waarop je kunt antwoorden opent als gesprek, met **Antwoorden**, **Allen beantwoorden** en **Doorsturen** onder het nieuwste bericht. Je antwoord komt in dat gesprek terecht, met **Aan** en **Onderwerp** al ingevuld.

Een lange e-mailthread opent met het nieuwste bericht bovenaan en toont het eerste en laatste bericht. Klik tussen die berichten op **eerdere berichten** om de rest te zien.

Tik bovenaan een chat of e-mail, zoals in WhatsApp, op **Gespreksinformatie** voor informatie over met wie je praat, hun nummer of adres en het kanaal, plus **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (**Afgeronde tonen** voor afgeronde to-do's), de foto's, bestanden en links in de berichten, de mensen en alle organisaties die de Graph voor ze heeft, met hun domeinen.

Elk item opent een eigen pagina. Met Terug ga je terug naar Gespreksinformatie op de plek waar je was, en daarna naar het gesprek. Klik op de naam van een afzender in een e-mailthread om ook hun pagina te openen. Mensen die de Graph nog niet kent, staan er zonder link.

Bij een groep, kanaal of e-mail aan meerdere mensen staat de groep bovenaan, niet de foto van één lid. Bij een Telegram-groep staat daar de eigen foto van de groep. De informatie toont eerst iedereen die er iets in heeft geschreven, met de nieuwste bovenaan. Daarna staan de overige leden van WhatsApp, Telegram of Slack, op naam. Bij elk bericht staat de foto van de afzender of diens initialen.

Klik of tik in de Inbox op een rij, of druk op Enter terwijl de rij is geselecteerd, om het item op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met Omhoog en Omlaag wissel je tussen gesprekken.

Een chat ziet eruit als in een chatapp. Bovenaan staan de foto of initialen van de persoon met het pictogram van de app, hun naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om het bericht te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon voegt Enter een nieuwe regel toe en opent het toetsenbord pas als je op het veld tikt.

Op een telefoon opent een bericht op een eigen scherm. Tik linksboven op de pijl Terug of gebruik de Terug-knop van je telefoon om terug te gaan naar de lijst waar je was.

Een e-mailantwoord ziet eruit als in een mailapp. Bovenaan staat het onderwerp en daaronder de thread, zodat je die kunt lezen. Druk onder de thread op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. Gebruik de pijl naast **Aan** voor Cc en Bcc. Verwijder iemand met de × naast hun naam, of typ een adres om iemand toe te voegen. Je handtekening staat onder je tekst en de e-mail waarop je antwoordt wordt eronder geciteerd, zoals in mailapps. Druk op **•••** om die te zien.

Druk op de paperclip om een bestand te versturen: in het WhatsApp-invoerveld of in de werkbalk van een e-mail. Op een telefoon maakt de camera ernaast een foto. In een chat verdwijnt die tijdelijk terwijl je typt. Bestanden kun je versturen via WhatsApp en e-mail. Andere chats versturen alleen tekst. Elk bestand verschijnt boven het invoerveld, met een × om het te verwijderen. Per WhatsApp-bericht kun je één bestand versturen. Je tekst komt eronder. Bij een e-mail kun je maximaal vijf bestanden toevoegen.

Druk onder de e-mailthread op **Doorsturen** om de e-mail naar iemand anders te sturen. De e-mail wordt als een nieuwe e-mail verstuurd, niet in de thread, met de e-mail en bijlagen onder je tekst. Verwijder een bijlage met de × ernaast.

Druk op het sterretje (**Maak een concept voor me**) voor een concept dat je kunt aanpassen. Er wordt niets verstuurd tot je op de verzendknop drukt. Het menu **⋮** rechtsboven bevat **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, staan daar ook **Gespreksinformatie** en **Openen in**.

Als je het venster sluit zonder het bericht te versturen, wordt je tekst bewaard voor de volgende keer. Je ziet hem in Activiteit, net als elk bericht dat je verstuurt. Als het bericht niet kan worden verstuurd, blijft het als to-do staan, zodat je het daar kunt versturen.

**Antwoorden** wordt alleen getoond als The Machine het antwoord kan versturen. Bij meetings, meldingen en gedeelde berichten van teamgenoten staat deze optie er niet.

## Werk en Privé

De tabbladen **Werk** en **Privé** tonen mensen op basis van hun Type, dat op hun pagina staat. Je eigen keuze (**Bewerken**) gaat voor. Anders zijn je familie en vrienden, en familie of vrienden voor wie jij dat bent (een vrouw of vader bijvoorbeeld), privé, ongeacht vanaf welk adres ze schrijven. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Gebruik **Nieuwe persoon** bovenaan Mensen of **+** in de bovenbalk op een telefoon. Vul een naam in, en eventueel een e-mailadres en organisatie. Als iemand die erop lijkt al in je Graph staat, toont het formulier die persoon bovenaan, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan hun pagina kun je hun naam, titel, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen aanpassen, net als wat ze voor je zijn en of het om Werk of Privé gaat. Het veld **Notities** is voor alles wat je wilt onthouden. Notities blijven behouden bij het samenvoegen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** maak je ze ongedaan.

Je wijzigingen blijven staan, ook als hun gegevens opnieuw worden opgezocht en na **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam wist, komt de naam uit hun berichten terug.

Klik op hun foto om die te wijzigen: **Afbeelding uploaden**, kies een foto die voor hen is gevonden of **Foto verwijderen**. De foto blijft op je Machine.

## Twee mensen samenvoegen

Als twee mensen mogelijk dezelfde persoon zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Mensen staat hoeveel mogelijke dubbelen er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief alle berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze definitief apart. Je keuze wordt even bij het paar getoond, waarna het paar uit de lijst verdwijnt. De lijst verdwijnt als er niets meer te beoordelen is.

Iemand met een adres dat alleen lijkt op dat van iemand die je kent, zoals acme-corp.example tegenover acmecorp.example, wordt nooit voorgesteld als dezelfde persoon. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om mensen van twee domeinen samen te voegen, omdat iedereen die naam kan typen. Twee adressen op verschillende domeinen worden alleen voorgesteld als iets anders ze met elkaar in verband brengt, zoals dezelfde mensen of een klein project. Bij alleen een voornaam ("Sam" en "Sam Lee") is er meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt op een adres dat niet van jou is, wordt nooit voorgesteld. Voeg je andere adressen toe via Instellingen, [Je adressen](settings.md#your-addresses).

Als alleen de voornaam overeenkomt op verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als ook het telefoonnummer of LinkedIn-profiel overeenkomt.

Als alleen de voornaam overeenkomt bij een meeting die vanuit een chat is gemaakt, of als iemand op een adres staat van iemand die je al kende en alleen de persoon in de chat zegt dat het hun adres is, krijg je een vraag. The Machine opent nooit een link om dat uit te zoeken.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit samengevoegd met de mensen die er via schrijven. Een werkcontact van buiten je bedrijf en een privéchat met alleen een naam gemeen worden niet automatisch samengevoegd. Ze worden ter beoordeling getoond.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je als **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** direct daarna splits je ze allemaal weer.

Wil je zelf twee mensen samenvoegen, open dan een van hun pagina's en kies **⋯**, **Zelfde persoon als…** en de andere persoon. Op de pagina van een samengevoegde persoon staat onder **Samengevoegd vanuit** waarom de pagina's zijn samengevoegd. Met **Ongedaan maken** splits je ze weer.

## Iemand definitief verwijderen

Open het menu ⋯ op hun pagina en kies **Definitief verwijderen…**. Kies daarna **Verwijderen**. Hiermee verwijder je die persoon en wat je Machine over hen weet: hun vermelding, adressen, opgezochte gegevens, berichten die alleen tussen jullie zijn uitgewisseld en notities over hen.

To-do's waar die persoon bij betrokken is, blijven staan, maar hun naam wordt verwijderd. Ze worden niet opnieuw toegevoegd, ook niet door een import of een verjaardags-to-do uit Facebook met hun naam of adres. Dit kun je niet ongedaan maken.

## Niet afgeleverd

Als een e-mail aan iemand niet wordt afgeleverd, staat **Niet afgeleverd** bij hun adres, met de datum. Een ander adres van die persoon komt bovenaan te staan. Nieuwe concepten worden nooit naar dat adres gestuurd als een ander adres bekend is. Is dit het enige adres, dan waarschuwt het verzendvenster je, maar kun je de e-mail nog steeds versturen.

Een e-mail geldt als niet afgeleverd als de mailserver meldt dat het adres niet bestaat, of na drie tijdelijke fouten binnen een week. De melding verdwijnt als die persoon weer vanaf dat adres schrijft of als een e-mail naar dat adres wordt afgeleverd.

## Functietitel en foto

Bij mensen met een bedrijfsadres worden een functietitel, foto, LinkedIn-profiel en woonplaats opgezocht, net als [organisatiegegevens](organization-data.md). Op een gehoste Machine worden bij het opzoeken alleen hun naam en bedrijfsdomein gebruikt. Voor een foto krijgt Gravatar een hash van hun werkadres, nooit het adres zelf. Zet dit uit via **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Hiermee zet je ook het [web zoeken voorafgaand aan een eerste meeting](calendar.md#ready-for-your-meetings) uit.

Met deze instelling wordt ook het lezen van websites voorafgaand aan een eerste meeting en het zoeken op internet uitgezet (zie [Klaar voor je meetings](calendar.md#ready-for-your-meetings)).

Als hun gegevens zijn gevonden, staat op hun pagina ook hun biografie, sinds wanneer ze hun huidige functie hebben en de twee functies daarvoor. De voorbereiding voor meetings gebruikt die gegevens ook, maar alleen de biografie als ze zelf geen bio hebben.

Je contacten worden aangevuld met gegevens die ze al hebben gelezen: een titel, telefoonnummer en tijdzone van Slack, een bio en plaats van X, een kopregel en foto van LinkedIn, functietitels van Google Contacten en Salesflare, en een foto van een contact uit Salesflare als Salesflare die zelf heeft. Beweeg de muisaanwijzer over de regel onder hun naam om te zien waar die vandaan komt.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functietitels en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Foto's van WhatsApp en Telegram komen binnen via je WhatsApp-synchronisatie en je Telegram-chatkoppeling: maximaal 50 per dag voor elk, alleen voor mensen die al in je Graph staan. Er wordt niets naar hen verstuurd. Bij een import van verjaardagen uit Facebook wordt de profielfoto toegevoegd van iemand die nog geen foto heeft, als je die opslaat ([Routines](routines.md)). Alles blijft op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld met de gegevens van die persoon. Foto's uit Google Contacten, WhatsApp, Telegram of Facebook en foto's die je zelf hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je naar jezelf zoekt of iemand toevoegt met een van je adressen, opent **Over jou**. Bij een import wordt je eigen rij overgeslagen.

Bij Over jou staan je adressen en waar ze vandaan komen. Je wijzigt ze in **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens naar een teamgenoot of vriend te sturen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine in je berichten vindt, staan op hun pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een functietitel. Dat iemand zegt dat die je accountant of klant is, is niet genoeg. Daarvoor is ook iets van jouw kant nodig, zoals je eigen berichten of meetings met die persoon. Je hoeft nergens toestemming voor te geven. Klopt er iets niet? **Bewerken** op hun pagina lost het op. Je kunt ook **⋯** gebruiken op de regel onder **Recente wijzigingen**. The Machine leert van je wijzigingen.

## Wat het over iemand weet

Feiten over iemand staan op hun pagina onder **Bekend over**. Onder Leren staan de algemene feiten. Met **Toevoegen** voeg je er zelf een toe. Elk feit heeft een menu:

- Met **Bewerken** pas je het direct aan.
- Met **Niet over deze persoon** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

## Recente wijzigingen

Onder **Recente wijzigingen**, ingeklapt net boven de tijdlijn van een persoon, organisatie of project, staat wat je Machine over hen heeft gewijzigd of geleerd: een rol, waar iemand werkt, de relatie tussen twee mensen, een feit of een projectwijziging. Bij elke regel staan de datum en bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet, gebruik dan **⋯** om die direct aan te passen: **Bewerken**, **Verwijderen**, **Niet over deze persoon** of **Ongedaan maken** om een project terug te zetten naar de vorige plek. Er worden drie regels getoond. Met **Meer tonen** zie je de rest.

Als je Machine vandaag iets heeft bijgewerkt over iemand, staat er een stip naast die persoon in de lijst Mensen. Bovenaan de lijst staat dan **Vandaag 4 mensen bijgewerkt**, met hun namen. Zie [The Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over die persoon, organisatie of dat project.
