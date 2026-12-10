---
title: Personen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 0a1a726d1f6ddab6
---
Iedereen met wie je contact hebt, op volgorde van meest naar minst contact, uit je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen niemand toe totdat je terugschrijft. Ze staan onder Verborgen afzenders, onder de lijst. Met Als persoon tonen voeg je iemand toe. Velden, tags en importeren werken op alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters: bekijk [The Graph](graph.md).

Een gedeelde inbox (info@, klantenservice, de eigen naam van een winkel) telt mee voor de organisatie, niet als persoon. Ook niet nadat je ernaar hebt geschreven.

## Pagina van iemand

Bovenaan staan de foto, naam, functietitel, organisatie en plaats, plus één regel over hoe je contact hebt ("Dagelijks contact · laatst contact gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Ouder contact wordt als datum weergegeven. Beweeg de aanwijzer erover voor de exacte datum. Daaronder:

- **Contact**: de telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of te schrijven, of **Kopiëren** om het te kopiëren. Je ziet hier ook hun **Verjaardag**, met de bron (Google Contacts, Google Calendar, Facebook, je notities of jij): bekijk [The Graph](graph.md#birthday).
- **Met jou**: wat die persoon voor je is, of het een werk- of privécontact is, en je familie of Fleet, met **Bekijk in Fleet**.
- **Ook op**: de andere plekken waar je met die persoon praat. **Slack** opent die persoon in Slack, of je nieuwste Slack-gesprek met die persoon.
- De **Personen** en **Projecten** waar die persoon bij hoort, **Open tussen jullie** (beloftes over en weer, met **Als gedaan markeren** en **Laten vallen**) en de **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd als duidelijk is dat het om één persoon gaat, bijvoorbeeld een werkmail met diens eigen adres in de cc. Ook als iemand met wie je chat een gesprek boekt via de link die je die persoon stuurde, en diens bedrijf of achternaam overeenkomt.

Staat er op een pagina **Deze pagina kan niet worden geladen.**? Tik dan op **Opnieuw proberen**. Blijft die melding staan, tik dan onderaan de pagina op **Klopt er iets niet?**

## Samenvatting

Een paar korte regels bovenaan iemands pagina: wat er is besloten, gevraagd, gepland of beloofd, met vermelding van iedereen. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert elke regel eerst. Meestal één keer per dag, maar binnen een paar uur als er iets verandert tussen jullie, zoals een nieuwe deadline of een ingetrokken verzoek.

Een vage regel wordt weggelaten. Als er niets concreets te melden is, is er geen samenvatting. Elke regel linkt naar de bron: berichten van één dag delen één datum met het aantal berichten en openen samen.

**Bewerken** om het in je eigen woorden te zeggen. Bij nieuws toont The Machine een **Voorgestelde update** met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de samenvatting weer uit handen.

De voorbereiding van meetings gebruikt de samenvatting, alleen de regels aan de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team ziet die nooit.

## Tijdlijn

Elke pagina van een persoon of organisatie heeft een tijdlijn, met het nieuwste bovenaan: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectupdates. Met de filters bovenaan toon je één bron tegelijk. Met **Meer tonen** laad je oudere items.

Meetings die nog moeten plaatsvinden staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting zie je wie erbij was, elke persoon één keer. Bij een meeting met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn alleen van jou: de Team Graph toont alleen wat je deelinstellingen toestaan. Op een pagina toont **Team** boven de tijdlijn wat teamgenoten hebben gedeeld, met bij elk item wie het heeft gedeeld. **Van mij** toont alleen jouw items.

### Antwoorden vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden, opent als chat zelf vanuit de tijdlijn, Zoeken, de Inbox of een to-do, met onderaan een invoerveld. Een antwoord op een chat komt terecht in dezelfde chat op LinkedIn, WhatsApp, Slack en dergelijke.

Een e-mail waarop je kunt antwoorden, opent als gesprek, met het nieuwste bericht open. Daaronder staan **Antwoorden**, **Allen beantwoorden** en **Doorsturen**. Je antwoord komt in dat gesprek terecht, met **Aan** en **Onderwerp** al ingevuld.

In een e-mailgesprek staat het onderwerp groot bovenaan en is elk bericht een kaart. Het nieuwste staat bovenaan het scherm. Oudere berichten zijn ingeklapt tot één regel. Tik op een regel om het bericht te openen. Ongelezen berichten blijven open. Bij een lang gesprek zie je het eerste en laatste bericht. Klik op **meer berichten** voor de rest. Tik onder een afzender op **aan …** voor Van, Aan, Cc en de datum. Bijlagen worden weergegeven als kaarten die je kunt openen of downloaden.

Tik bovenaan een chat of e-mail, zoals in WhatsApp, op **Gespreksinformatie** voor informatie over het gesprek: met wie het is, hun nummer of adres en het kanaal, **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (**Gedaan tonen** voor afgeronde items), de foto's, bestanden en links in de berichten, de personen en alle organisaties die Graph voor hen heeft, met hun domeinen.

Elk item opent een eigen pagina. Met Terug ga je terug naar de Gespreksinformatie op de plek waar je was, en daarna naar het gesprek. Klik in een e-mailgesprek op de naam van een afzender om diens pagina te openen. Mensen die Graph nog niet kent, worden zonder link weergegeven.

Bij een groep, kanaal of e-mail aan meerdere mensen staat de groep bovenaan met de eigen naam (een Slack-kanaal als #naam), niet met de naam of foto van de laatste afzender. Bij een Telegram-groep staat daar de eigen foto. In de informatie staan eerst de mensen die er het laatst iets hebben geschreven, daarna de overige leden van WhatsApp, Telegram of Slack, op naam. Bij elk bericht staat de foto of, als die ontbreekt, de initialen van de afzender.

Klik of tik in de Inbox op een rij, of druk op Enter terwijl de rij is geselecteerd, om het gesprek op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met Omhoog en Omlaag ga je naar een ander gesprek. Ook een gesprek waarop je hier niet kunt antwoorden, opent om te lezen, met onderaan een regel die uitlegt waarom. Bijvoorbeeld je eigen bericht in een Slack-kanaal, omdat je vanuit hier maar één persoon kunt antwoorden.

Als je Machine traag is of opnieuw opstart, verschijnt de naam van het gesprek meteen met Laden… en **Opnieuw proberen** als het niet kan worden geopend.

Een chat ziet eruit als in een chatapp. Bovenaan staan de foto of initialen van de persoon met het pictogram van de app, diens naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scroll omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om een bericht te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon voegt Enter een nieuwe regel toe en wordt het toetsenbord alleen geopend als je op het veld tikt.

Chats blijven bij het nieuwste bericht terwijl foto's worden geladen. Als je oudere berichten leest wanneer er iets binnenkomt, tik dan op **Nieuwe berichten** om naar beneden te gaan.

Op een telefoon opent een bericht in een eigen scherm. Tik linksboven op de pijl Terug of gebruik de Terug-knop van je telefoon om terug te gaan naar de lijst op de plek waar je was.

Een e-mailantwoord ziet eruit als in Gmail. Druk op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. De cursor staat dan in je tekst. Met het pictogram vóór de namen wissel je tussen de drie opties. Kies **Van** als je meer dan één adres hebt. Met de pijl naast **Aan** toon je Bcc en het onderwerp. Tik op een naam voor het adres, of op × om de naam te verwijderen. Je handtekening en de geciteerde e-mail staan onder je tekst, achter **•••**.

Op een computer opent het antwoord als kaart onder het laatste bericht. Het gesprek blijft erboven staan en je foto staat ernaast. De namen staan op één regel. Klik erop om Aan, Cc en Bcc te wijzigen.

Met het menu aan het begin wissel je tussen Beantwoorden, Allen beantwoorden en Doorsturen. Het menu bevat ook **Onderwerp bewerken** en **Openen in apart venster**. Daarmee opent het antwoord in een venster dat het hele scherm beslaat.

Druk op Ctrl+Enter of ⌘Enter om het bericht te versturen. Met Esc sluit je de kaart en bewaar je wat je hebt geschreven als concept. Met het prullenbakpictogram verwijder je het concept. Je kunt dit een paar seconden ongedaan maken met **Ongedaan maken**.

Op een telefoon, of nadat je **Openen in apart venster** hebt gekozen, brengt de pijl Terug je terug naar het gesprek. Wat je hebt geschreven blijft als concept onderaan staan. Kies **Concept verwijderen** onder ⋮ om het te verwijderen.

Druk op de paperclip om een bestand te versturen: in het WhatsApp-veld of bovenaan een e-mailantwoord. Op een telefoon maak je met de camera ernaast een foto. In een chat schuift die opzij terwijl je typt. Bestanden kunnen via WhatsApp en e-mail worden verstuurd. Andere chats versturen alleen tekst. Elk bestand verschijnt boven het vak met een × om het te verwijderen. Via WhatsApp kun je één bestand per bericht versturen. Je tekst komt eronder te staan. Aan een e-mail kun je maximaal vijf bestanden toevoegen.

Druk onder een e-mailgesprek op **Doorsturen** om de e-mail naar iemand anders te sturen. De e-mail wordt als nieuwe e-mail verstuurd, niet in het gesprek, met de e-mail en de bijlagen onder je tekst. Verwijder een bijlage met de ×.

Druk op het sterretje (**Maak een concept voor me**) voor een concept dat je kunt aanpassen. Er wordt niets verstuurd totdat je op Versturen drukt. In het menu **⋮** rechtsboven staan **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, staan daar ook **Gespreksinformatie** en **Openen in**.

Als je het venster sluit zonder te versturen, blijft je tekst bewaard voor de volgende keer. Het verschijnt in Activiteit, net als elk bericht dat je verstuurt. Als het niet kan worden verstuurd, komt het in een to-do te staan zodat je het van daaruit kunt versturen.

**Antwoorden** wordt alleen getoond op plekken waar The Machine je antwoord kan versturen. Bij meetings, meldingen en gedeelde berichten van teamgenoten ontbreekt die optie.

## Werk en Privé

De tabbladen **Werk** en **Privé** tonen mensen op basis van hun Type, dat op hun pagina staat. Wat je zelf kiest (**Bewerken**) heeft voorrang. Anders zijn je familie en vrienden, en familie of vrienden van jou (een echtgenote, een vader), privécontacten, ongeacht vanaf welk adres ze schrijven. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Kies **Nieuwe persoon** bovenaan Personen, of **+** in de bovenbalk op een telefoon. Vul een naam in, en eventueel een e-mailadres en organisatie. Als iemand met die gegevens al in je Graph staat, wordt die eerst in het formulier getoond, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan iemands pagina wijzig je de naam, functietitel, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen, wat die persoon voor je is en of het een werk- of privécontact is. Het veld **Notities** is bedoeld voor alles wat je wilt onthouden. Notities blijven behouden wanneer je mensen samenvoegt. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Je wijzigingen blijven staan, ook als de gegevens opnieuw worden opgezocht en wanneer je items **Samenvoegen** of **Ongedaan maken** kiest. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam wist, komt de naam uit diens berichten terug.

Klik op de foto om die te wijzigen: **Afbeelding uploaden**, een gevonden foto kiezen of **Foto verwijderen**. Snijd de foto bij voordat je hem opslaat: sleep de foto in de cirkel om hem te verplaatsen en zoom in of uit met de schuifregelaar, het muiswiel of een knijpbeweging, totdat de hele foto past. Grote telefoonfoto's worden automatisch kleiner gemaakt en rechtop gezet. Met **Opslaan** wordt de nieuwe foto meteen overal getoond. De foto blijft op je Machine.

## Twee mensen samenvoegen

Als twee mensen mogelijk dezelfde persoon zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Personen zie je hoeveel mogelijke dubbelen er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief alle berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze voorgoed gescheiden. Je keuze wordt even bij het paar getoond, waarna het paar uit de lijst verdwijnt. De lijst verdwijnt zodra er niets meer te vragen is.

Iemand met een adres dat alleen lijkt op een bekend adres, zoals acme-corp.example tegenover acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om mensen op twee domeinen samen te voegen, omdat iedereen die kan invullen. Twee adressen op verschillende domeinen worden alleen als dezelfde persoon voorgesteld als er nog iets anders overeenkomt, zoals dezelfde mensen of een klein project. Bij alleen een voornaam ("Sam" en "Sam Lee") is er meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt op een adres dat niet van jou is, wordt nooit voorgesteld. Voeg in plaats daarvan je andere adressen toe via Instellingen, [Je adressen](settings.md#your-addresses).

Als alleen een voornaam overeenkomt op verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als het telefoonnummer of LinkedIn-profiel hetzelfde is.

Als alleen een voornaam overeenkomt met een meeting die vanuit een chat is aangemaakt, of als het adres hoort bij iemand die je al kende en alleen de persoon in de chat zegt dat het adres van diegene is, wordt het aan je gevraagd. The Machine opent nooit een link om dit te controleren.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit samengevoegd met de mensen die via dat adres schrijven. Een werkcontact van buiten je bedrijf en een privéchat die alleen een naam gemeen hebben, worden niet automatisch samengevoegd. Ze verschijnen als vraag.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je als **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** maak je alle samenvoegingen meteen weer ongedaan.

Wil je zelf twee mensen samenvoegen, open dan een van hen en kies vervolgens **⋯**, **Zelfde persoon als…** en de andere persoon. Op de pagina van een samengevoegde persoon staat onder **Samengevoegd vanuit** waarom de mensen zijn samengevoegd. Met **Ongedaan maken** maak je dit weer ongedaan.

## Iemand definitief verwijderen

Open op diens pagina het menu ⋯ en kies **Definitief verwijderen…**. Kies daarna **Verwijderen**. Hiermee verwijder je de persoon en wat je Machine over die persoon weet: de vermelding, adressen, opgezochte gegevens, berichten die alleen tussen jullie zijn uitgewisseld en notities over die persoon.

To-do's waar die persoon bij betrokken is, blijven staan, maar de naam wordt verwijderd. De persoon wordt niet opnieuw toegevoegd, ook niet via een import of een Facebook-verjaardagsto-do met diens naam of adres. Dit kun je niet ongedaan maken.

## Niet bezorgd

Als een e-mail aan iemand niet wordt bezorgd, staat **Niet bezorgd** met de datum bij het adres. Een ander adres van die persoon wordt dan eerst getoond. Nieuwe concepten worden nooit naar dat adres gestuurd als er een ander adres bekend is. Is dit het enige adres, dan krijg je een waarschuwing op het verzendscherm, maar kun je de e-mail nog steeds versturen.

Een e-mail telt als niet bezorgd als de mailserver zegt dat het adres niet bestaat, of na 3 tijdelijke fouten in een week. De status wordt gewist zodra die persoon opnieuw vanaf dat adres schrijft of als een e-mail naar dat adres wordt bezorgd.

## Functietitel en foto

Bij mensen met een bedrijfsadres worden een functietitel, foto, LinkedIn en plaats opgezocht, net als bij [organisatiegegevens](organization-data.md). Op een gehoste Machine worden alleen hun naam en bedrijfsdomein gebruikt voor de zoekopdracht. Voor een foto ontvangt Gravatar een hash van hun werkadres, nooit het adres zelf. Schakel dit uit via **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Hiermee wordt ook [de websitezoekopdracht voor een eerste meeting](calendar.md#ready-for-your-meetings) uitgeschakeld.

Met deze instelling wordt ook de website gelezen voordat je een eerste meeting hebt, en de zoekopdracht op internet uitgeschakeld (zie [Klaar voor je meetings](calendar.md#ready-for-your-meetings)).

Als de gegevens zijn opgezocht, toont hun pagina ook hun biografie, hoelang ze hun huidige functie hebben en de twee functies daarvoor. De voorbereiding gebruikt deze gegevens ook. De biografie wordt alleen gebruikt als iemand zelf geen biografie heeft.

Je connecties vullen gegevens verder aan op basis van wat ze al hebben ingelezen: een functietitel, telefoonnummer en tijdzone uit Slack, een biografie en plaats van X, een kopregel en foto van LinkedIn, functietitels uit Google Contacts en Salesflare, en de foto van een contact uit Salesflare als Salesflare die zelf heeft. Beweeg de aanwijzer over de regel onder hun naam om te zien waar de informatie vandaan komt.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functietitels en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Foto's van WhatsApp en Telegram komen binnen via je WhatsApp-synchronisatie en je verbinding met Telegram-chats: maximaal 50 per dag van elke dienst, alleen voor mensen die al in je Graph staan. Er wordt niets naar hen verstuurd. Als je een Facebook-verjaardagsimport opslaat, wordt de profielfoto toegevoegd van iemand zonder foto ([Routines](routines.md)). Alles blijft op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld bij het record van een persoon. Foto's van Google Contacts, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je naar jezelf zoekt of iemand toevoegt met een van je adressen, opent **Over jou**. Bij een import wordt je eigen rij overgeslagen.

In Over jou staan je adressen en de bron van elk adres. Je kunt ze wijzigen via **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens met een teamgenoot of vriend te delen. Bekijk [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine in je berichten leest, staan op iemands pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een functietitel. Als iemand zegt je boekhouder of klant te zijn, is dat niet genoeg. Daarvoor zijn ook berichten of meetings van jouw kant nodig. Je hoeft hier niets voor te bevestigen. Klopt het niet? Pas de rol aan met **Bewerken** op diens pagina, of met **⋯** op de regel onder **Recente wijzigingen**. The Machine leert van je aanpassingen.

## Wat The Machine over iemand weet

Feiten over iemand staan op diens pagina onder **Bekend over**. Algemene feiten staan onder Leren. Met **Toevoegen** voeg je een feit toe in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** wijzig je het feit meteen.
- Met **Niet over** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

## Recente wijzigingen

**Recente wijzigingen** staat ingeklapt net boven de tijdlijn van een persoon, organisatie of project. Je ziet er wat je Machine over hen heeft gewijzigd of geleerd: een rol, waar iemand werkt, hoe twee mensen aan elkaar verwant zijn, een feit of een projectupdate. Elke regel heeft een datum en bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet? Gebruik **⋯** om die meteen aan te passen: **Bewerken**, **Verwijderen**, **Niet over** of **Ongedaan maken** om een project terug te zetten. Je ziet drie regels. Met **Meer tonen** bekijk je de rest.

Iemand van wie je Machine vandaag gegevens heeft bijgewerkt, heeft een stip naast de naam in de lijst Personen. Bovenaan de lijst staat **Vandaag 4 personen bijgewerkt**, met hun namen. Bekijk [The Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over die persoon, organisatie of dat project.
