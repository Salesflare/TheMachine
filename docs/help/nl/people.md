---
title: Personen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f8fedb30a059c70b
---
Iedereen met wie je contact hebt, met de mensen met wie je het meest contact hebt bovenaan. Ze komen uit je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen niemand toe zolang je niet terugschrijft. Ze staan onder Verborgen afzenders, onder de lijst. Met Weergeven als persoon voeg je iemand toe. Velden, tags en import werken hetzelfde in alle drie de lijsten. Elke lijst heeft eigen filters: zie [The Graph](graph.md).

Een gedeelde inbox (info@, klantenservice, de naam van een winkel) telt voor de organisatie, niet als persoon, ook nadat je ernaar hebt geschreven.

## Pagina van iemand

Bovenaan staan de foto, naam, functie, organisatie en plaats, plus één regel over jullie contact ("Dagelijks contact · laatste contact gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Ouder contact wordt weergegeven als een datum. Beweeg de muisaanwijzer erover voor de exacte datum. Daaronder:

- **Contact**: telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of schrijven, of **Kopiëren** om het te kopiëren. Ook **Verjaardag** staat hier, met de bron erbij (Google-contacten, Google Calendar, Facebook, je notities of jij): zie [The Graph](graph.md#birthday).
- **Met jou**: wat iemand voor je is, of diegene een werk- of privécontact is en bij je familie of Fleet hoort, met **Bekijk in Fleet**.
- **Ook op**: de andere plekken waar je met iemand praat. **Slack** opent die persoon in Slack, of je nieuwste Slack-thread met die persoon.
- **Personen** en **Projecten** waar iemand deel van uitmaakt, **Open tussen jullie** (beloftes van beide kanten, met **Als gedaan markeren** en **Laten vallen**) en de **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd als duidelijk is dat het om dezelfde persoon gaat, bijvoorbeeld een werkadres met het eigen adres van die persoon in de cc. Ook als iemand met wie je chat een gesprek boekt via de link die je hebt gestuurd, en de bedrijfsnaam of achternaam overeenkomt.

Staat er **Deze pagina kan niet worden geladen.**, tik dan op **Opnieuw proberen**. Blijft die melding staan, gebruik dan **Klopt er iets niet?** onderaan de pagina.

## Samenvatting

Bovenaan iemands pagina staan een paar korte regels over wat er is besloten, gevraagd, gepland of beloofd, met vermelding van iedereen. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert elke regel eerst. Meestal gebeurt dat eenmaal per dag. Als er iets verandert in een kwestie met die persoon, zoals een nieuwe deadline of een ingetrokken verzoek, gebeurt het binnen een paar uur.

Een vage regel wordt weggelaten. Als er niets specifieks te melden is, is er geen samenvatting. Elke regel linkt naar de bron. Berichten van één dag delen één datum en tonen het aantal berichten. Je kunt ze samen openen.

Met **Bewerken** schrijf je de samenvatting op jouw manier. Als er nieuws is, toont The Machine een **Voorgestelde update** met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je het schrijven weer uit handen.

De voorbereiding op meetings gebruikt de samenvatting, maar alleen de regels van de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team kan die niet zien.

## Tijdlijn

Elke pagina van een persoon of organisatie heeft een tijdlijn, met het nieuwste bovenaan: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectupdates. De chips bovenaan tonen steeds één bron. Met **Meer tonen** laad je oudere items.

Meetings die nog moeten plaatsvinden staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting staat wie erbij was, elke persoon één keer. Bij een meeting met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn van jou. De Graph van je team toont alleen wat je deelregels toestaan. Met **Team** boven de tijdlijn op een pagina zie je wat teamgenoten hebben gedeeld, met bij elk item wie het heeft gedeeld. **Van mij** toont alleen je eigen items.

### Antwoorden vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden, opent als chat zelf vanuit de tijdlijn, Zoeken of de Inbox, met onderaan een invoerveld. Een antwoord op een chat gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en dergelijke. Een e-mail waarop je kunt antwoorden, opent als thread, met **Antwoorden**, **Allen beantwoorden** en **Doorsturen** onder het nieuwste bericht. Je antwoord komt in die thread te staan, met **Aan** en **Onderwerp** ingevuld.

Een lange e-mailthread opent met het nieuwste bericht bovenaan en toont het eerste en laatste bericht. Klik tussen die berichten op **eerdere berichten** om de rest te zien.

Klik op de foto of naam bij een chat om die persoon in de Graph te openen. Klik op de regel onder de naam, of onder het onderwerp van een e-mail, voor **Gespreksinformatie**: de personen, organisaties, projecten en to-do's. Elk item opent zijn eigen pagina. Met Terug keer je terug naar het gesprek. Klik op de naam van een afzender in een e-mailthread om die persoon ook te openen. Personen die de Graph nog niet kent, worden zonder link weergegeven.

Klik of tik in de Inbox op een regel, of druk erop op Enter, om die op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met Omhoog en Omlaag ga je naar andere gesprekken.

Een chat ziet eruit als in een chatapp. Bovenaan staan de foto of initialen van de persoon met het pictogram van de app, de naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon maakt Enter een nieuwe regel en opent het toetsenbord pas als je op het veld tikt.

Op een telefoon opent een bericht op een eigen scherm. Tik linksboven op de pijl om terug te gaan, of gebruik de Terug-knop van je telefoon. Je keert terug naar de lijst op de plek waar je was.

Een e-mailantwoord ziet eruit als in een mailapp. Het onderwerp staat bovenaan en de thread komt eerst, zodat je die kunt lezen. Druk eronder op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. Gebruik de pijl naast **Aan** voor Cc en Bcc. Verwijder iemand met het ×-teken, of typ een adres om iemand toe te voegen. Je handtekening komt onder je tekst en de e-mail waarop je antwoordt, wordt eronder geciteerd, zoals in mailapps. Druk op **•••** om die te bekijken.

Druk op de paperclip om een bestand te versturen: in het WhatsApp-invoerveld of in de werkbalk van een e-mail. Op een telefoon maakt de camera ernaast een foto. De camera verdwijnt tijdelijk terwijl je typt. Elk bestand staat boven het vak, met een × om het te verwijderen. WhatsApp staat één bestand per bericht toe en je tekst komt eronder. In een e-mail kun je maximaal vijf bestanden toevoegen.

Druk onder de thread van een e-mail op **Doorsturen** om de e-mail naar iemand anders te sturen. Die wordt als nieuwe e-mail verstuurd, niet in de thread, met de e-mail en bijlagen onder je tekst. Verwijder een bijlage met het ×-teken.

Druk op het sterretje (**Maak een concept voor me**) voor een concept dat je kunt aanpassen. Er wordt niets verstuurd tot je op de verzendknop drukt. In het menu **⋮** rechtsboven staan **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, staat daar ook **Openen in**.

Als je het venster sluit zonder het bericht te versturen, blijft je tekst bewaard voor de volgende keer. Het verschijnt in Activiteit, net als elk bericht dat je verstuurt. Als het bericht niet kan worden verstuurd, blijft het in een to-do staan, zodat je het van daaruit kunt versturen.

**Antwoorden** wordt alleen getoond als The Machine het antwoord kan versturen. Bij meetings, meldingen en berichten die teamgenoten hebben gedeeld, is dat niet mogelijk.

## Werk en Privé

De tabbladen **Werk** en **Privé** tonen personen op basis van hun Type, dat op hun pagina staat. Jouw eigen keuze (**Bewerken**) gaat voor. Anders vallen je familie en vrienden, en mensen die familie of vrienden van je zijn (een vrouw, een vader), onder Privé, ongeacht vanaf welk adres ze schrijven. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Met **Nieuwe persoon** bovenaan Personen, of **+** in de bovenbalk op een telefoon, voeg je iemand toe. Vul een naam in, en eventueel een e-mailadres en organisatie. Als er al iemand in je Graph staat die erop lijkt, toont het formulier die persoon eerst, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Een persoon die je toevoegt, blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan de pagina verander je de naam, functie, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen van iemand, wat diegene voor je is en of diegene onder Werk of Privé valt. Het veld **Notities** is voor alles wat je wilt onthouden. Notities blijven behouden bij samenvoegen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Je wijzigingen blijven behouden, ook als de gegevens opnieuw worden opgezocht en bij **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam wist, wordt de naam uit de berichten weer ingevuld.

Klik op de foto om die te wijzigen: **Afbeelding uploaden**, kies een gevonden foto van die persoon of **Foto verwijderen**. De foto blijft op je Machine.

## Twee personen samenvoegen

Als twee personen mogelijk dezelfde persoon zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Personen staat hoeveel mogelijke dubbelen er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, met al hun berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze voorgoed apart. Je antwoord wordt even bij het paar getoond, waarna het uit de lijst verdwijnt. De lijst verdwijnt als er niets meer te vragen is.

Iemand met een adres dat alleen lijkt op dat van een bekende, zoals acme-corp.example en acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om personen op verschillende domeinen samen te voegen, omdat iedereen een naam kan intypen. Twee adressen op verschillende domeinen worden alleen als dezelfde persoon voorgesteld als er iets anders is dat ze aan elkaar koppelt, zoals dezelfde personen of een klein project. Voor alleen een voornaam ("Sam" en "Sam Lee") is meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt op een adres dat niet van jou is, wordt nooit als dezelfde persoon voorgesteld. Voeg in plaats daarvan je andere adressen toe onder Instellingen, [Je adressen](settings.md#your-addresses).

Als alleen de voornaam overeenkomt op verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als ze hetzelfde telefoonnummer of LinkedIn-profiel hebben.

Als alleen de voornaam overeenkomt bij een meeting die vanuit een chat is aangemaakt, of als het adres van iemand is die je al kende en alleen de persoon in de chat zegt dat het adres van diegene is, krijg je de vraag of het om dezelfde persoon gaat. The Machine opent nooit een link om dat te controleren.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit samengevoegd met de personen die er berichten via versturen. Een werkcontact van buiten je bedrijf en een privéchat met alleen een naam gemeen worden niet automatisch samengevoegd. Ze worden als vraag vermeld.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je als **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** maak je ze meteen allemaal weer ongedaan.

Wil je zelf twee personen samenvoegen? Open een van de personen, kies **⋯**, **Zelfde persoon als…** en selecteer de andere persoon. Op de pagina van een samengevoegde persoon staat onder **Samengevoegd vanuit** waarom de personen zijn samengevoegd, met **Ongedaan maken** om ze weer te splitsen.

## Iemand definitief verwijderen

Open op de pagina het menu ⋯ en kies **Definitief verwijderen…**, en daarna **Verwijderen**. Hiermee verwijder je die persoon en wat je Machine over die persoon weet: de vermelding, adressen, opgezochte gegevens, berichten die alleen tussen jullie zijn uitgewisseld en notities over die persoon.

To-do's waarbij die persoon betrokken is, blijven staan, maar de naam wordt verwijderd. De persoon wordt niet opnieuw toegevoegd, ook niet via een import of een to-do voor verjaardagen van Facebook met diens naam of adres. Dit kan niet ongedaan worden gemaakt.

## Niet bezorgd

Als een e-mail aan iemand niet wordt bezorgd, staat er bij het adres **Niet bezorgd** met de datum. Een ander adres van die persoon komt dan eerst. Nieuwe concepten worden nooit naar dat adres gestuurd als er een ander adres bekend is. Is het het enige adres, dan waarschuwt het venster voor versturen je. Je kunt de e-mail nog steeds versturen.

Een e-mail telt als niet bezorgd als de mailserver aangeeft dat het adres niet bestaat, of na 3 tijdelijke fouten in een week. De melding verdwijnt als die persoon weer vanaf dat adres schrijft, of als een e-mail naar dat adres wordt bezorgd.

## Functie en foto

Mensen met een bedrijfsadres krijgen een functie, foto, LinkedIn en plaats. Die gegevens worden opgezocht zoals [organisatiegegevens](organization-data.md). Op een gehoste Machine worden alleen hun naam en bedrijfsdomein opgezocht. Voor een foto krijgt Gravatar een hash van hun werkadres, nooit het adres zelf. Zet dit uit onder **Instellingen**, bij Beveiliging: **Werkcontacten opzoeken**.

Zo stop je ook het [zoeken op internet vóór een eerste meeting](calendar.md#ready-for-your-meetings).

Met die instelling stop je ook het lezen van websites vóór een eerste meeting en het zoeken op internet (zie [Klaar voor je meetings](calendar.md#ready-for-your-meetings)).

Als er gegevens zijn gevonden, toont de pagina ook hun profieltekst, hoelang ze hun huidige functie hebben en de twee functies daarvoor. Ook de voorbereiding gebruikt deze gegevens. De profieltekst wordt alleen gebruikt als iemand geen eigen bio heeft.

Je contacten worden aangevuld met gegevens die ze al hebben gelezen: een functie, telefoonnummer en tijdzone van Slack, een bio en plaats van X, een kopregel en foto van LinkedIn, functies van Google-contacten en Salesflare, en een foto van een contact uit Salesflare als Salesflare die zelf heeft opgeslagen. Beweeg de muisaanwijzer over de regel onder hun naam om te zien waar die vandaan komt.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functies en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Foto's van WhatsApp en Telegram komen via je WhatsApp-synchronisatie en je Telegram-chatskoppeling: maximaal 50 per dag per dienst, alleen voor mensen die al in je Graph staan. Er wordt niets naar hen verstuurd. Een Facebook-import van verjaardagen voegt de profielfoto toe van iemand zonder foto wanneer je die opslaat ([Routines](routines.md)). Alles blijft op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld met de gedeelde vermelding van een persoon. Foto's van Google-contacten, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je naar jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Bij een import wordt je eigen rij overgeslagen.

Onder Over jou staan je adressen en de bron van elk adres. Je kunt ze wijzigen onder **Instellingen**, bij Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens met een teamgenoot of vriend te delen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine in je berichten herkent, staan op iemands pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een functie. Alleen zeggen dat iemand je accountant of klant is, is niet genoeg. Dat moet ook blijken uit jouw kant, bijvoorbeeld uit je eigen berichten of meetings met die persoon. Je hoeft nergens op te wachten. Klopt het niet? Pas het aan met **Bewerken** op de pagina, of met **⋯** op de regel onder **Recente wijzigingen**. Je Machine leert van je aanpassingen.

## Wat je Machine over iemand weet

Feiten over iemand staan op diens pagina onder **Bekend over**. Onder Leren staan de algemene feiten. Met **Toevoegen** voeg je er zelf een toe, in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** pas je het meteen aan.
- Met **Niet over deze persoon** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

## Recente wijzigingen

Onder **Recente wijzigingen**, ingeklapt net boven de tijdlijn van een persoon, organisatie of project, staat wat je Machine over die persoon, organisatie of dat project heeft gewijzigd of geleerd: een rol, waar iemand werkt, hoe twee personen met elkaar verbonden zijn, een feit of een projectupdate. Elke regel toont de datum en bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet? Pas die meteen aan met **⋯**: **Bewerken**, **Verwijderen**, **Niet over deze persoon** of **Ongedaan maken** om een project terug te zetten naar de vorige plek. Er worden drie regels getoond. Met **Meer tonen** zie je de rest.

Bij iemand die je Machine vandaag heeft bijgewerkt, staat een stip in de lijst Personen. Bovenaan de lijst staat **Vandaag 4 personen bijgewerkt** met hun namen. Zie [The Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over die persoon, organisatie of dat project.
