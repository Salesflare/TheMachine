---
title: Personen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f5ae2d1e6843f557
---
Iedereen met wie je contact hebt, van meest naar minst recent, op basis van je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen niemand toe totdat je terugschrijft. Ze staan onder Verborgen afzenders, onder de lijst. **Als persoon tonen** voegt iemand toe. Velden, tags en import werken voor alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters: zie [The Graph](graph.md).

Een gedeelde inbox (info@, klantenservice of de naam van een winkel) telt voor de organisatie, niet als persoon, ook niet nadat je ernaar hebt geschreven.

## Iemands pagina

Bovenaan staan de foto, naam, functietitel, organisatie en locatie, plus één regel over hoe je contact hebt ("Dagelijks contact · laatste contact gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Ouder contact wordt als datum weergegeven. Beweeg de aanwijzer erover om de exacte datum te zien. Daaronder:

- **Contact**: telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of te schrijven, of tik op **Kopiëren**. Ook de **Verjaardag** staat hier, met de bron erbij (Google Contacten, Google Agenda, Facebook, je notities of jij): zie [The Graph](graph.md#birthday).
- **Met jou**: wat iemand voor je is, als contact voor Werk of Privé, en je Family of Fleet, met **Bekijk in Fleet**.
- **Ook op**: de andere plekken waar je met iemand praat. **Slack** opent die persoon in Slack, of de nieuwste Slack-thread met die persoon.
- De **Personen** en **Projecten** waar iemand deel van uitmaakt, **Open tussen jullie** (beloftes over en weer, met **Als gedaan markeren** en **Laten vallen**) en de **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd wanneer duidelijk is dat ze bij dezelfde persoon horen, zoals een werkadres met iemands eigen adres in de CC. Ook wanneer iemand met wie je chat een gesprek boekt via de link die je diegene daar hebt gestuurd, en de bedrijfsnaam of achternaam overeenkomt.

Als je **Deze pagina kan niet worden geladen.** ziet, tik je op **Opnieuw proberen**. Blijft de melding staan, gebruik dan **Klopt er iets niet?** onderaan de pagina.

## Samenvatting

Een paar korte regels bovenaan iemands pagina over wat er is besloten, gevraagd, gepland of beloofd, met de namen van alle betrokkenen. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert elke regel eerst. Meestal gebeurt dat één keer per dag. Als er iets verandert in een kwestie met die persoon, zoals een nieuwe deadline of een ingetrokken verzoek, gebeurt dat binnen een paar uur.

Een vage regel wordt weggelaten. Als er niets concreets te zeggen is, is er geen samenvatting. Elke regel linkt naar de bron. Berichten van één dag worden samengevoegd onder één datum, met het aantal berichten erbij, en openen samen.

**Bewerken** om het op jouw manier te verwoorden. Als er nieuws is, toont The Machine een **Voorgestelde update** met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de samenvatting weer terug aan The Machine.

Meetingvoorbereidingen gebruiken de samenvatting, maar alleen de regels van de Werk- of Privé-kant van die to-do. De samenvatting blijft op je Machine. Je team ziet die nooit.

## Tijdlijn

Elke pagina van een persoon of organisatie heeft een tijdlijn, met het nieuwste bovenaan: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectwijzigingen. Met de filters bovenaan bekijk je één bron tegelijk. Met **Meer tonen** laad je oudere items.

Aankomende meetings staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. **Alles wat eraan komt tonen** laat de rest zien. Bij een meeting staat wie erbij was, met elke persoon één keer. Bij een meeting met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn van jou. De Graph van je team toont alleen wat volgens je deelregels zichtbaar is. Op een pagina voegt **Team** boven de tijdlijn gedeelde items van teamgenoten toe. Bij elk item staat van wie het komt. **Van mij** toont alleen jouw items.

### Reageren vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden, opent als chat zelf, vanuit de tijdlijn, Zoeken of het Postvak IN. Onderaan staat het invoerveld. Een chatantwoord gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en dergelijke. Een e-mail waarop je kunt antwoorden, opent als thread. Onder het nieuwste bericht staan **Antwoorden** en **Allen beantwoorden**. Je antwoord komt in die thread te staan, met **Aan** en **Onderwerp** ingevuld.

Klik of tik in het Postvak IN op een rij, of druk op Enter terwijl de rij geselecteerd is, om die op dezelfde manier te openen.

Een chat ziet eruit als in een chatapp. Bovenaan staan de foto of initialen van de persoon met het pictogram van de app, de naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om het bericht te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon voegt Enter een nieuwe regel toe. Het toetsenbord verschijnt pas als je op het veld tikt.

Op een telefoon opent een bericht op een eigen scherm. Tik linksboven op de terugpijl of gebruik de terugknop van je telefoon om terug te gaan naar de lijst waar je vandaan kwam.

Een e-mailantwoord ziet eruit als in een mailapp. Het onderwerp staat bovenaan en de thread staat eronder, zodat je die kunt lezen. Druk onder de thread op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. Gebruik de pijl naast **Aan** voor Cc en Bcc. Verwijder iemand met het × naast de naam, of typ een adres om iemand toe te voegen. Je handtekening komt onder je tekst en de e-mail waarop je antwoordt, wordt eronder geciteerd, zoals in mailapps. Druk op **•••** om de geciteerde e-mail te zien.

Druk op de paperclip om een bestand te versturen: in het WhatsApp-invoerveld of in de werkbalk van een e-mail. Op een telefoon maakt de camera ernaast een foto. Elk bestand verschijnt boven het invoerveld met een × om het te verwijderen. WhatsApp verstuurt één bestand per bericht. Je tekst komt eronder. Bij een e-mail kun je maximaal vijf bestanden toevoegen.

Druk onder de e-mailthread op **Doorsturen** om de e-mail naar iemand anders te sturen. Die wordt als nieuwe e-mail verstuurd, niet in de thread, met de e-mail en bijlagen onder je tekst. Verwijder een bijlage met de × ernaast.

Druk op het sterretje (**Maak een concept voor me**) om een concept te maken dat je kunt aanpassen. Er wordt niets verstuurd totdat je op versturen drukt. Het menu **⋮** rechtsboven bevat **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Ook bij een bericht waarop je niet kunt antwoorden staat **Openen in**.

Als je het venster sluit zonder het bericht te versturen, wordt je tekst bewaard voor de volgende keer. Het bericht verschijnt in Activiteit, net als elk bericht dat je verstuurt. Als het niet kan worden verstuurd, blijft het als to-do staan zodat je het van daaruit kunt versturen.

**Antwoorden** wordt alleen getoond als The Machine het antwoord kan versturen. Bij meetings, meldingen en gedeelde berichten van teamgenoten is die optie er niet.

## Werk en privé

De tabbladen **Werk** en **Privé** tonen personen op basis van hun Type, zoals vermeld op hun pagina. Jouw eigen keuze (**Bewerken**) gaat voor. Anders vallen je Family en Friends, en familieleden of vrienden van jou (zoals een vrouw of vader), onder Privé, ongeacht vanaf welk adres ze schrijven. Je team krijgt geen contacten uit Privé te zien.

## Iemand toevoegen

Kies **Nieuwe persoon** bovenaan Personen, of tik op **+** in de bovenbalk op een telefoon. Vul een naam in, en ook een e-mailadres en organisatie als je die weet. Als er al iemand in je Graph staat die erop lijkt, toont het formulier die persoon eerst, zodat je die pagina kunt openen. Met **Toevoegen** maak je de nieuwe pagina.

Iemand die je toevoegt, blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan de pagina kun je iemands naam, functietitel, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen wijzigen, net als wat die persoon voor je is en of die onder Werk of Privé valt. Het veld **Notities** is bedoeld voor dingen die je wilt onthouden. Notities blijven behouden bij het samenvoegen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** blijven de gegevens ongewijzigd.

Je wijzigingen blijven staan, ook als de gegevens opnieuw worden opgezocht, en na **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam leegmaakt, komt de naam uit de berichten terug.

Klik op iemands foto om die te wijzigen: kies **Afbeelding uploaden**, selecteer een gevonden foto of kies **Foto verwijderen**. De foto blijft op je Machine.

## Twee personen samenvoegen

Als twee personen mogelijk dezelfde zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Personen staat hoeveel mogelijke dubbels er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief alle berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze definitief apart. Je keuze wordt even bij het paar getoond, waarna het paar uit de lijst verdwijnt. De lijst verdwijnt zodra er niets meer te beoordelen is.

Iemand met een adres dat alleen lijkt op een adres dat je kent, zoals acme-corp.example tegenover acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om personen van twee verschillende domeinen samen te voegen, omdat iedereen die naam kan invullen. Twee adressen bij verschillende domeinen worden alleen als dezelfde persoon voorgesteld als er nog iets anders overeenkomt, zoals dezelfde personen of een klein project. Bij alleen een voornaam ("Sam" en "Sam Lee") is er meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt met een adres dat niet van jou is, wordt nooit als dezelfde persoon voorgesteld. Voeg in plaats daarvan je andere adressen toe onder Instellingen, [Je adressen](settings.md#your-addresses).

Als alleen de voornaam overeenkomt bij verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als ze hetzelfde telefoonnummer of LinkedIn-profiel hebben.

Als alleen de voornaam overeenkomt bij een meeting die vanuit een chat is gemaakt, of als het adres hoort bij iemand die je al kende en alleen de persoon in de chat zegt dat het adres van diegene is, wordt het je gevraagd. The Machine opent nooit een link om dat na te gaan.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit gekoppeld aan de personen die er via schrijven. Een werkcontact van buiten je bedrijf en een privéchat met alleen een naam als overeenkomst worden niet automatisch samengevoegd. Ze worden ter beoordeling getoond.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je als **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** maak je ze meteen weer allemaal ongedaan.

Wil je zelf twee personen samenvoegen, open dan een van de pagina's en kies **⋯**, **Zelfde persoon als…** en de andere persoon. Op de pagina van de samengevoegde persoon staat onder **Samengevoegd op basis van** waarom de personen zijn samengevoegd. Met **Ongedaan maken** maak je dat weer ongedaan.

## Iemand definitief verwijderen

Open op de pagina het menu ⋯ en kies **Definitief verwijderen…**. Kies daarna **Verwijderen**. De persoon en alles wat je Machine over die persoon weet, worden verwijderd: de vermelding, adressen, opgezochte gegevens, berichten die alleen tussen jullie zijn verstuurd en notities over die persoon.

To-do's waarbij die persoon betrokken is, blijven staan, maar de naam wordt eruit gehaald. De persoon wordt niet opnieuw toegevoegd, ook niet via een import of een Facebook-verjaardagsto-do met diens naam of adres. Dit kan niet ongedaan worden gemaakt.

## Niet bezorgd

Als een e-mail aan iemand niet kan worden bezorgd, staat bij het adres **Niet bezorgd** met de datum. Een ander adres van die persoon staat erboven. Nieuwe concepten worden nooit naar dit adres gestuurd als er een ander adres bekend is. Is dit het enige adres, dan waarschuwt het verzendscherm je, maar je kunt de e-mail nog steeds versturen.

Een e-mail telt als niet bezorgd als de mailserver meldt dat het adres niet bestaat, of na 3 tijdelijke fouten verspreid over een week. De melding verdwijnt als die persoon weer vanaf dat adres schrijft, of als een e-mail aan dat adres wel wordt bezorgd.

## Functietitel en foto

Bij personen met een bedrijfsadres worden een functietitel, foto, LinkedIn-profiel en stad opgezocht, net als bij [organisatiegegevens](organization-data.md). Op een gehoste Machine worden bij het opzoeken alleen de naam en het bedrijfsdomein gebruikt. Voor een foto ontvangt Gravatar een hash van het werkadres, nooit het adres zelf. Je kunt dit uitschakelen via **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Zo schakel je ook het [web zoeken voorafgaand aan een eerste meeting](calendar.md#ready-for-your-meetings) uit.

Met deze instelling schakel je ook het lezen van websites voorafgaand aan een eerste meeting en het zoeken op internet uit (zie [Klaar voor je meetings](calendar.md#ready-for-your-meetings)).

Als gegevens over iemand zijn gevonden, toont de pagina ook de biografie, sinds wanneer die persoon de huidige functie heeft en de twee functies daarvoor. Meetingvoorbereidingen gebruiken deze gegevens ook. De biografie wordt alleen gebruikt als iemand geen eigen biografie heeft.

Je contacten worden aangevuld met gegevens die ze al hebben gelezen: een functietitel, telefoonnummer en tijdzone uit Slack, een biografie en locatie uit X, een kopregel en foto van LinkedIn, functietitels uit Google Contacten en Salesflare, en een contactfoto uit Salesflare als Salesflare die zelf bewaart. Beweeg de aanwijzer over de regel onder iemands naam om te zien waar die vandaan komt.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functietitels en bedrijfsnamen van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Foto's van WhatsApp en Telegram worden toegevoegd via je WhatsApp-synchronisatie en Telegram-chatkoppeling: maximaal 50 per dag per app, alleen voor personen die al in je Graph staan. Er wordt niets naar hen verstuurd. Een import van Facebook-verjaardagen voegt bij het opslaan de profielfoto toe van iemand zonder foto ([Routines](routines.md)). Dit blijft allemaal op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld met iemands gedeelde gegevens. Foto's uit Google Contacten, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je naar jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Bij een import wordt je eigen rij overgeslagen.

Over jou toont je adressen met de bron van elk adres. Je kunt ze wijzigen in **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens met een teamgenoot of vriend te delen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor jou is

Rollen die je Machine in je berichten herkent, staan op iemands pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een functietitel. Iemand die zegt dat die je accountant of klant is, is niet genoeg. Daarvoor is ook iets van jouw kant nodig, zoals je eigen berichten of meetings met die persoon. Je hoeft niets te bevestigen. Klopt er iets niet? Pas het aan met **Bewerken** op de pagina, of met **⋯** op de regel onder **Recente wijzigingen**. The Machine leert van je aanpassingen.

## Wat The Machine over iemand weet

Feiten over iemand staan op diens pagina, onder **Bekend over**. Bij Leren staan de algemene feiten. Met **Toevoegen** voeg je een feit toe in je eigen woorden. Elk feit heeft een menu:

- **Bewerken** past het feit meteen aan.
- **Niet over** zet het weer terug naar een algemeen feit, onder **Leren**, **Feiten**.
- **Verwijderen** verwijdert het overal.

## Recente wijzigingen

**Recente wijzigingen**, ingeklapt vlak boven de tijdlijn van een persoon, organisatie of project, toont wat je Machine aan hen heeft gewijzigd of over hen heeft geleerd: een rol, waar iemand werkt, hoe twee personen aan elkaar verwant zijn, een feit of een projectwijziging. Bij elke regel staan de datum en de bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet, dan kun je die meteen aanpassen via **⋯**: **Bewerken**, **Verwijderen**, **Niet over** of **Ongedaan maken** om een project terug te zetten naar de vorige plek. Er worden drie regels getoond. Met **Meer tonen** zie je de rest.

Bij iemand die je Machine vandaag heeft bijgewerkt, staat een stip in de lijst Personen. Bovenaan de lijst staat **4 personen bijgewerkt vandaag**, met hun namen erbij. Zie [The Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over die persoon, organisatie of dat project.
