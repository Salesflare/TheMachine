---
title: Mensen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 396d8f1f0ae73f3f
---
Iedereen met wie je contact hebt, van meest naar minst nauw contact, op basis van je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen niemand toe tot je terugschrijft. Ze staan onder Verborgen afzenders, onder de lijst: met **Als persoon tonen** voeg je iemand toe. Velden, tags en import werken op alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters: zie [The Graph](graph.md).

Een gedeelde inbox (info@, klantenservice, de naam van een winkel) telt als die van de organisatie, niet als die van een persoon. Ook niet nadat je ernaar hebt geschreven.

## Pagina van iemand

Bovenaan staan de foto, naam, functie, organisatie en plaats, plus één regel over jullie contact ("Dagelijks contact · laatste contact gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Ouder contact wordt weergegeven als een datum. Beweeg de aanwijzer erover voor de exacte datum. Daaronder:

- **Contact**: telefoonnummers en e-mailadressen. Tik op een nummer om te bellen of op een e-mailadres om te schrijven, of tik op **Kopiëren**. De **Verjaardag** staat hier ook, met de bron erbij (Google-contacten, Google Calendar, Facebook, je notities of jij): zie [The Graph](graph.md#birthday).
- **Met jou**: wat iemand voor je is, of diegene een werk- of privécontact is, en je familie of Fleet, met **Bekijk in Fleet**.
- **Ook op**: de andere plekken waar je met iemand praat. **Slack** opent diegene in Slack, of je nieuwste Slack-thread met diegene.
- De **Mensen** en **Projecten** waar iemand bij hoort, **Open tussen jullie** (beloftes van beide kanten, met **Als gedaan markeren** en **Laten vallen**) en de **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd wanneer duidelijk is dat ze bij dezelfde persoon horen, bijvoorbeeld een werkmail met het eigen adres in cc. Of wanneer iemand met wie je chat een gesprek boekt via de link die je hebt gestuurd, en de bedrijfsnaam of achternaam overeenkomt.

Als er **Deze pagina kan niet worden geladen.** staat, tik je op **Opnieuw proberen**. Blijft die melding staan, gebruik dan **Klopt er iets niet?** onderaan de pagina.

## Samenvatting

Een paar korte regels bovenaan iemands pagina: wat er is besloten, gevraagd, gepland of beloofd, met iedereen bij naam genoemd. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert elke regel eerst. Meestal gebeurt dat één keer per dag. Als er iets verandert in een zaak met die persoon, zoals een nieuwe deadline of een ingetrokken verzoek, gebeurt het binnen een paar uur.

Een vage regel wordt weggelaten. Als er niets specifieks te melden is, is er geen samenvatting. Elke regel linkt naar de bron. Berichten van één dag delen één datum en tonen hoeveel het er zijn. Ze openen samen.

Met **Bewerken** kun je de samenvatting in je eigen woorden zetten. Als er nieuws is, toont The Machine een **Voorgestelde update** met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de samenvatting weer uit handen.

Meetingvoorbereidingen gebruiken de samenvatting, maar alleen de regels van de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team ziet die nooit.

## Tijdlijn

Elke pagina van een persoon of organisatie heeft een tijdlijn, met de nieuwste items bovenaan: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectwijzigingen. Met de chips bovenaan kies je één bron tegelijk. Met **Meer tonen** laad je oudere items.

Meetings die nog moeten plaatsvinden staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting zie je wie erbij was, elke persoon één keer. Bij meetings met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn van jou: de Graph van je team toont alleen wat volgens je deelinstellingen zichtbaar is. Met **Team** boven de tijdlijn op een pagina zie je wat teamleden hebben gedeeld, met bij elk item van wie het komt. Met **Van mij** zie je alleen je eigen items.

### Reageren vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden, opent als chat zelf, vanuit de tijdlijn, Search, de Inbox of een to-do. Onderaan staat het invoerveld. Een chatantwoord gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en vergelijkbare apps.

Een e-mail waarop je kunt antwoorden, opent als thread, met het nieuwste bericht geopend. Daaronder staan **Antwoorden**, **Allen beantwoorden** en **Doorsturen**. Je antwoord komt in die thread, met **Aan** en **Onderwerp** ingevuld.

Een e-mailthread toont het onderwerp groot bovenaan en elk bericht als kaart, met het nieuwste bovenaan het scherm. Oudere berichten zijn ingeklapt tot één regel. Tik op een regel om het bericht te openen. Ongelezen berichten blijven open. Bij een lange thread zie je het eerste en laatste bericht. Klik op **eerdere berichten** voor de rest. Tik onder de afzender op **aan …** om Van, Aan, Cc en de datum te zien. Bijlagen verschijnen als kaarten die je kunt openen of downloaden.

Tik bovenaan een chat of e-mail, zoals in WhatsApp, voor **Gespreksinformatie**: met wie je praat, hun nummer of adres en het kanaal, **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (**Afgeronde tonen** voor voltooide to-do's), de foto's, bestanden en links in de berichten, de personen en alle organisaties die de Graph voor hen heeft, met hun domeinen.

Elk item opent een eigen pagina. Met Terug ga je terug naar Gespreksinformatie, op de plek waar je was, en daarna naar het gesprek. Klik in een e-mailthread op de naam van een afzender om ook die pagina te openen. Mensen die de Graph nog niet kent, hebben geen link.

Een groep, kanaal of e-mail aan meerdere mensen toont de groep bovenaan, met de eigen naam (een Slack-kanaal als #naam), niet de naam of foto van degene die als laatste schreef. Een Telegram-groep toont daar de eigen foto. De informatie toont eerst iedereen van wie in de groep is gezien dat diegene iets schreef, met de nieuwste bovenaan. Daarna volgen de overige leden van WhatsApp, Telegram of Slack, op naam. Bij elk bericht staat de foto van de afzender of diens initialen.

Klik of tik in de Inbox op een regel, of druk op Enter, om het gesprek op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met Omhoog en Omlaag ga je naar andere gesprekken. Een gesprek waarop je hier niet kunt antwoorden, opent ook hier om te lezen. Onderaan staat waarom, bijvoorbeeld omdat het je eigen bericht in een Slack-kanaal is en antwoorden vanuit hier naar één persoon gaan.

Een chat ziet eruit als in een chatapp. Bovenaan staan de foto of initialen van de persoon met het app-icoon, de naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon voegt Enter een nieuwe regel toe. Het toetsenbord opent pas als je op het veld tikt.

Op een telefoon opent een bericht op een eigen scherm. Tik linksboven op de pijl Terug of gebruik de Terug-knop van je telefoon om terug te gaan naar de lijst waar je was.

Een e-mailantwoord ziet eruit als in Gmail. Druk op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. De cursor staat in je tekst. Met het pictogram voor de namen wissel je tussen de drie opties. Kies **Van** als je meer dan één adres hebt. Met de pijl naast **Aan** toon je Bcc en het onderwerp. Tik op een naam voor het adres of op × om de naam te verwijderen. Je handtekening en de geciteerde e-mail staan onder je tekst, achter **•••**.

Met de pijl Terug ga je terug naar de thread. Je tekst wordt als concept onderaan bewaard. Kies **Concept verwijderen** onder ⋮ om het te verwijderen.

Druk op de paperclip om een bestand te versturen: in het WhatsApp-invoerveld of bovenaan een e-mailantwoord. Op een telefoon maak je met de camera ernaast een foto. In een chat schuift die opzij terwijl je typt. Bestanden worden via WhatsApp en e-mail verstuurd. Andere chats versturen alleen tekst. Elk bestand staat boven het invoerveld, met een × om het te verwijderen. WhatsApp verstuurt één bestand per bericht en zet je tekst eronder. Bij een e-mail kun je maximaal vijf bestanden toevoegen.

Druk onder een e-mailthread op **Doorsturen** om de e-mail naar iemand anders te sturen. De e-mail wordt als nieuwe e-mail verstuurd, niet in de thread, met de e-mail en bijlagen onder je tekst. Verwijder een bijlage met de ×.

Druk op het sterretje (**Maak een concept voor me**) voor een concept dat je kunt aanpassen. Er wordt niets verstuurd tot je op de verzendknop drukt. Het menu **⋮** rechtsboven bevat **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en vergelijkbare apps) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, staan daar ook **Gespreksinformatie** en **Openen in**.

Als je het venster sluit zonder te versturen, wordt je tekst bewaard voor de volgende keer. Je ziet die in Activiteit, net als elk bericht dat je verstuurt. Kan het bericht niet worden verstuurd, dan blijft het in een to-do staan zodat je het van daaruit kunt versturen.

**Antwoorden** wordt alleen getoond als The Machine het antwoord kan versturen. Bij meetings, meldingen en gedeelde berichten van teamleden is die optie er niet.

## Werk en privé

De tabbladen **Werk** en **Privé** tonen mensen op basis van hun Type, de categorie op hun pagina. Je eigen keuze (**Bewerken**) heeft voorrang. Anders zijn je familie en vrienden, en familie of vrienden voor jou (zoals een partner of ouder), privécontacten, ongeacht vanaf welk adres ze schrijven. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Kies **Nieuwe persoon** bovenaan Mensen of **+** in de bovenbalk op een telefoon. Vul een naam in, en ook een e-mailadres en organisatie als je die weet. Als er al iemand in je Graph staat die erop lijkt, toont het formulier die eerst, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan de pagina wijzig je iemands naam, functie, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen, wat diegene voor je is en of het een werk- of privécontact is. Het veld **Notities** is voor dingen die je wilt onthouden. Notities blijven staan na samenvoegingen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Je wijzigingen blijven bewaard, ook als de gegevens opnieuw worden opgezocht en na **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam leegmaakt, komt de naam uit de berichten terug.

Klik op de foto om die te wijzigen: kies **Afbeelding uploaden**, een gevonden foto van die persoon of **Foto verwijderen**. Snijd de foto bij voordat je die opslaat: sleep om de foto in de cirkel te verplaatsen en zoom in of uit met de schuifregelaar, het muiswiel of een knijpbeweging, tot de hele foto past. Grote foto's van telefoons worden automatisch verkleind en recht gedraaid. Met **Opslaan** wordt de nieuwe foto overal meteen getoond. De foto blijft op je Machine.

## Twee mensen samenvoegen

Als twee mensen mogelijk dezelfde persoon zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Mensen staat hoeveel mogelijke dubbelen er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, met al hun berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze voorgoed gescheiden. Je antwoord wordt even bij het paar getoond. Daarna verdwijnt het uit de lijst. De lijst verdwijnt zodra er niets meer te beoordelen is.

Iemand met een adres dat alleen lijkt op een adres dat je kent, zoals acme-corp.example tegenover acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om mensen van twee domeinen samen te voegen, want iedereen kan die naam invoeren. Twee adressen op verschillende domeinen worden alleen voorgesteld als er nog iets anders overeenkomt, zoals dezelfde mensen of een klein project. Bij alleen een voornaam ("Sam" en "Sam Lee") is meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die je eigen naam gebruikt met een adres dat niet van jou is, wordt nooit voorgesteld. Voeg je andere adressen toe via **Instellingen**, onder Account, bij [Je adressen](settings.md#your-addresses).

Als alleen een voornaam overeenkomt op verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als ook het telefoonnummer of LinkedIn-profiel overeenkomt.

Als alleen een voornaam overeenkomt bij een meeting die vanuit een chat is gemaakt, of als het adres van iemand is die je al kende en alleen de persoon in de chat zegt dat het adres van diegene is, wordt het je gevraagd. The Machine opent nooit een link om dat te controleren.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit gekoppeld aan de mensen die er berichten mee versturen. Een werkcontact buiten je bedrijf en een privéchat met alleen een naam die overeenkomt, worden niet automatisch samengevoegd. Ze worden als vraag getoond.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je als **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** splits je ze daarna allemaal weer.

Je kunt twee mensen zelf samenvoegen door een van hen te openen, daarna **⋯**, **Zelfde persoon als…** te kiezen en de ander te selecteren. Op de pagina van een samengevoegde persoon staat onder **Samengevoegd vanuit** waarom. Met **Ongedaan maken** splits je de personen weer.

## Iemand definitief verwijderen

Open op de pagina het menu ⋯ en kies **Definitief verwijderen…**. Kies daarna **Verwijderen**. De persoon en alles wat je Machine over diegene weet, worden verwijderd: de vermelding, adressen, opgezochte gegevens, berichten die alleen tussen jullie zijn uitgewisseld en notities over die persoon.

To-do's waarbij die persoon betrokken is, blijven staan, maar de naam wordt verwijderd. De persoon wordt niet opnieuw toegevoegd, ook niet via een import of een to-do voor Facebook-verjaardagen met diens naam of adres. Dit kun je niet ongedaan maken.

## Niet bezorgd

Als een e-mail aan iemand niet wordt bezorgd, staat er **Niet bezorgd** bij het adres, met de datum. Een ander adres van die persoon wordt dan als eerste getoond. Nieuwe concepten worden niet naar dat adres verstuurd als er een ander adres bekend is. Is dit het enige adres, dan krijg je een waarschuwing op het verzendscherm, maar je kunt de e-mail nog steeds versturen.

Een bericht geldt als niet bezorgd als de mailserver aangeeft dat het adres niet bestaat, of na drie tijdelijke fouten verspreid over een week. De melding verdwijnt als die persoon weer vanaf dat adres schrijft of als een e-mail naar dat adres wel wordt bezorgd.

## Functie en foto

Bij mensen met een bedrijfsadres worden een functie, foto, LinkedIn-profiel en plaats opgezocht, zoals bij [Organisatiegegevens](organization-data.md). Op een gehoste Machine worden alleen hun naam en bedrijfsdomein gebruikt voor de zoekopdracht. Voor een foto krijgt Gravatar een hash van het werkadres, nooit het adres zelf. Schakel dit uit via **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Hiermee schakel je ook het [webzoeken voor een eerste meeting](calendar.md#ready-for-your-meetings) uit.

Met deze instelling schakel je ook het websitebezoek vóór een eerste meeting en het webzoeken uit (zie [Klaargezet voor je meetings](calendar.md#ready-for-your-meetings)).

Als de zoekopdracht gegevens over iemand oplevert, toont de pagina ook de beschrijving, hoe lang diegene de huidige functie al heeft en de twee functies daarvoor. Voorbereidingen gebruiken die gegevens ook. De beschrijving wordt alleen gebruikt als iemand geen eigen bio heeft.

Je contacten worden aangevuld met informatie die ze al hebben gelezen: een functie, telefoonnummer en tijdzone uit Slack, een bio en plaats uit X, een kopregel en foto van LinkedIn, functietitels uit Google-contacten en Salesflare, en een contactfoto uit Salesflare als Salesflare die zelf heeft. Beweeg de aanwijzer over de regel onder de naam om te zien waar de informatie vandaan komt.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functies en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Foto's van WhatsApp en Telegram komen via je WhatsApp-synchronisatie en je Telegram-chats-koppeling: maximaal 50 per dag per app, alleen voor mensen die al in je Graph staan. Er wordt niets naar hen verstuurd. Met een Facebook-verjaardagsimport wordt bij het opslaan de profielfoto toegevoegd van iemand zonder foto ([Routines](routines.md)). Alles blijft op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld bij iemands gedeelde gegevens. Foto's uit Google-contacten, WhatsApp, Telegram of Facebook en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je naar jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Bij een import wordt je eigen regel overgeslagen.

Over jou toont je adressen en waar elk adres vandaan komt. Je kunt ze wijzigen via **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens naar een teamgenoot of vriend te sturen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine in je berichten herkent, staan op iemands pagina onder **Voor jou**, met alleen de woorden waaruit de rol blijkt, zoals een functietitel. Als iemand zegt je accountant of klant te zijn, is dat niet genoeg. Dat moet ook blijken uit jouw kant, bijvoorbeeld uit je eigen berichten of meetings met die persoon. Je hoeft niets te bevestigen. Klopt het niet? Pas het aan met **Bewerken** op de pagina of met **⋯** bij de regel onder **Recente wijzigingen**. Je Machine leert van je wijzigingen.

## Wat je Machine over iemand weet

Feiten over iemand staan op de pagina onder **Bekend over**. Onder Leren staan de algemene feiten. Met **Toevoegen** voeg je er een toe in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** wijzig je het feit meteen.
- Met **Niet over deze persoon** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

## Recente wijzigingen

**Recente wijzigingen** staat ingeklapt vlak boven de tijdlijn van een persoon, organisatie of project. Je ziet er wat je Machine aan die gegevens heeft gewijzigd of geleerd: een rol, waar iemand werkt, hoe twee mensen met elkaar verbonden zijn, een feit of een projectwijziging. Elke regel heeft een datum en bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet? Met **⋯** pas je die meteen aan: **Bewerken**, **Verwijderen**, **Niet over deze persoon** of **Ongedaan maken** om een project terug te zetten naar de vorige plek. Er worden drie regels getoond. Met **Meer tonen** zie je de rest.

Iemand van wie je Machine vandaag gegevens heeft bijgewerkt, heeft een klein stipje in de lijst Mensen. Bovenaan de lijst staat ook **4 mensen vandaag bijgewerkt**, met hun namen. Zie [The Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over diegene.
