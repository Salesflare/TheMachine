---
title: Mensen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: e85f06a458922f53
---
Iedereen met wie je contact hebt, van meest naar minst dichtbij, uit je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen pas iemand toe als je antwoordt. Ze staan onder Verborgen afzenders, onderaan de lijst. Met **Als persoon weergeven** voeg je iemand toe. Velden, tags en importeren werken voor alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters: zie [The Graph](graph.md).

Een gedeelde inbox (info@, klantenservice, de naam van een winkel) hoort bij de organisatie, niet bij een persoon. Ook niet als je ernaar schrijft.

## Pagina van iemand

Bovenaan staan de foto, naam, functie, organisatie en plaats, met één regel over jullie contact ("Dagelijks contact · laatst contact gisteren · volgende meeting di 27 okt"). Recent contact staat er als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Ouder contact staat er als datum. Beweeg de muis erover voor de precieze datum. Daaronder vind je:

- **Contact**: telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of schrijven, of **Kopiëren**. Ook de **Verjaardag** staat hier, met de bron erbij (Google-contacten, Google Calendar, Facebook, je notities of jij): zie [The Graph](graph.md#birthday).
- **Met jou**: wat iemand voor je is, of diegene een werk- of privécontact is en bij je familie of Fleet hoort, met **Bekijk in Fleet**.
- **Ook op**: de andere plekken waar je met iemand praat. Met **Slack** open je diegene in Slack of je nieuwste Slack-gesprek met diegene.
- De **Mensen** en **Projecten** waar diegene bij hoort, **Open tussen jullie** (beloftes over en weer, met **Als gedaan markeren** en **Laten vallen**) en de **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd als duidelijk is dat het om dezelfde persoon gaat, bijvoorbeeld als een werkadres samen met iemands eigen adres in de cc staat. Dat gebeurt ook als iemand met wie je chat een gesprek boekt via de link die je diegene stuurde, en de bedrijfsnaam of achternaam overeenkomt.

Staat er **Deze pagina kan niet worden geladen.**? Tik dan op **Opnieuw proberen**. Blijft die melding staan, tik dan onderaan de pagina op **Klopt er iets niet?**.

## Samenvatting

Bovenaan iemands pagina staan een paar korte regels over wat er is besloten, gevraagd, gepland of beloofd, met alle betrokkenen bij naam. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert eerst elke regel. Meestal gebeurt dat één keer per dag. Als er iets verandert, zoals een nieuwe deadline of een ingetrokken verzoek, gebeurt het binnen een paar uur.

Een vage regel wordt weggelaten. Is er niets concreets te melden, dan is er geen samenvatting. Elke regel linkt naar de bron. Berichten van één dag staan bij elkaar onder dezelfde datum, met het aantal erbij, en openen samen.

Met **Bewerken** schrijf je de samenvatting in je eigen woorden. Als er nieuws is, toont The Machine een **Voorgestelde update**, met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de samenvatting terug aan The Machine.

Meetingvoorbereidingen gebruiken de samenvatting, maar alleen de regels van de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team kan hem niet zien.

## Tijdlijn

Elke pagina van een persoon of organisatie heeft een tijdlijn, met het nieuwste bovenaan: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectupdates. De filters bovenaan tonen één bron tegelijk. Met **Meer tonen** laad je oudere items.

Meetings die nog moeten plaatsvinden staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting staat wie erbij was, elke persoon één keer. Bij een meeting met notities of een transcript staat **Notities** of **Transcript**. Klik erop om die te lezen.

Je tijdlijnen zijn alleen van jou: de Graph van je team toont alleen wat je deelregels toestaan. Op een pagina voegt **Team** boven de tijdlijn toe wat teamgenoten hebben gedeeld, met bij elk item van wie het komt. Met **Van mij** zie je alleen je eigen items.

### Antwoorden vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden, opent als chat zelf, vanuit de tijdlijn, Zoeken of de inbox, met het invoerveld onderaan. Je antwoord komt in dezelfde chat op LinkedIn, WhatsApp, Slack en dergelijke. Een e-mail waarop je kunt antwoorden, opent als gesprek, met het nieuwste bericht geopend. Daaronder staan **Antwoorden**, **Allen beantwoorden** en **Doorsturen**. Je antwoord komt in dat gesprek terecht, met **Aan** en **Onderwerp** ingevuld.

Bij een e-mailgesprek staat het onderwerp groot bovenaan. Elk bericht staat op een kaart, met het nieuwste bovenaan het scherm. Oudere berichten zijn ingeklapt tot één regel. Tik erop om ze te openen. Ongelezen berichten blijven open. Bij een lang gesprek zie je het eerste en laatste bericht. Klik op **oudere berichten** voor de rest. Tik onder de afzender op **aan …** voor Van, Aan, Cc en de datum. Bijlagen staan op kaarten die je kunt openen of downloaden.

Tik bovenaan een chat of e-mail, zoals in WhatsApp, voor **Gespreksinformatie**: met wie je praat, hun nummer of adres en het kanaal, **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (**Afgerond tonen** voor voltooide to-do's), de foto's, bestanden en links in de berichten, de personen en alle organisaties die de Graph voor hen heeft, met hun domeinen.

Elk item opent een eigen pagina. Met Terug ga je terug naar Gespreksinformatie op de plek waar je was, en daarna naar het gesprek. Klik in een e-mailgesprek op de naam van de afzender om diegene ook te openen. Personen die de Graph nog niet kent, hebben geen link.

Bij een groep, kanaal of e-mail aan meerdere mensen staat de groep bovenaan onder de eigen naam (een Slack-kanaal als #naam), niet onder de naam of foto van de laatste schrijver. Een Telegram-groep toont daar de eigen foto. De informatie toont eerst iedereen die er iets in heeft geschreven, van nieuwste naar oudste, en daarna de overige leden van WhatsApp, Telegram of Slack, op naam. Bij elk bericht staat de foto van de afzender of diens initialen.

Klik of tik in de inbox op een rij, of druk op Enter, om het op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met Omhoog en Omlaag ga je naar andere gesprekken.

Een chat ziet eruit als in een chatapp. Bovenaan staan de foto of initialen van de persoon met het pictogram van de app, de naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scrol omhoog voor oudere berichten. Typ onderaan in het veld. Druk op Enter of de ronde verzendknop om te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon voegt Enter een nieuwe regel toe. Het toetsenbord opent pas als je op het veld tikt.

Op een telefoon opent een bericht als een eigen scherm. Tik linksboven op de pijl terug of gebruik de terugknop van je telefoon om terug te gaan naar de lijst, op de plek waar je was.

Een e-mailantwoord ziet eruit als in Gmail. Druk op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. De cursor staat dan in je tekst. Met het pictogram vóór de namen wissel je tussen de drie opties. Kies **Van** als je meer dan één adres hebt. Met de pijl naast **Aan** toon je Bcc en het onderwerp. Tik op een naam voor het adres of op × om die te verwijderen. Je handtekening en de geciteerde e-mail staan onder je tekst, achter **•••**.

Met de pijl terug ga je terug naar het gesprek. Je tekst blijft als concept onderaan staan. Kies **Concept verwijderen** onder ⋮ om het te verwijderen.

Druk op de paperclip om een bestand te versturen: in het WhatsApp-veld of bovenaan een e-mailantwoord. Op een telefoon maakt de camera ernaast een foto. In een chat verdwijnt die tijdelijk terwijl je typt. Bestanden kun je versturen via WhatsApp en e-mail. Andere chats versturen alleen tekst. Elk bestand staat boven het vak met een × om het te verwijderen. WhatsApp verstuurt één bestand per bericht; wat je typt komt eronder. Bij e-mail kun je maximaal vijf bestanden toevoegen.

Druk onder een e-mailgesprek op **Doorsturen** om de e-mail naar iemand anders te sturen. Dat wordt een nieuwe e-mail, niet een bericht in het gesprek. De e-mail en bijlagen staan onder je tekst. Verwijder een bijlage met de ×.

Druk op de sterretjes (**Maak een concept voor me**) voor een concept dat je kunt aanpassen. Er wordt niets verstuurd totdat je op versturen drukt. Het menu **⋮** rechtsboven bevat **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, staan daar ook **Gespreksinformatie** en **Openen in**.

Als je het venster sluit zonder te versturen, blijft je tekst bewaard voor de volgende keer. Je ziet die in Activiteit, net als elk bericht dat je verstuurt. Als het bericht niet kan worden verstuurd, blijft het in een to-do staan. Van daaruit kun je het versturen.

**Antwoorden** wordt alleen getoond op plekken waar The Machine een antwoord kan versturen. Bij meetings, meldingen en gedeelde berichten van teamgenoten is dat niet mogelijk.

## Werk en Privé

De tabbladen **Werk** en **Privé** tonen mensen op basis van hun Type, zoals dat op hun pagina staat. Je eigen keuze (**Bewerken**) gaat voor. Anders vallen je familie en vrienden, en familie of vrienden van jou (een vrouw, een vader), onder Privé, welk adres ze ook gebruiken. Je team krijgt nooit privécontacten te zien.

## Iemand toevoegen

Met **Nieuwe persoon** bovenaan Mensen, of **+** in de bovenbalk op een telefoon, voeg je iemand toe. Vul een naam in en eventueel een e-mailadres en organisatie. Als iemand die erop lijkt al in je Graph staat, toont het formulier diegene eerst. Zo kun je die pagina openen in plaats van een nieuwe persoon toe te voegen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt blijft staan, ook als er nog geen berichten zijn. Het eerste bericht voegt diegene eraan toe.

## Iemand bewerken

Met **Bewerken** bovenaan iemands pagina wijzig je de naam, functie, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen, wat diegene voor je is en of het een werk- of privécontact is. Het veld **Notities** is voor alles wat je wilt onthouden. Notities blijven staan als je mensen samenvoegt. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Je wijzigingen blijven staan, ook als iemands gegevens opnieuw worden opgezocht en als je mensen **Samenvoegen** of **Ongedaan maken** kiest. Maak een veld leeg om de opnieuw opgezochte waarde te gebruiken. Als je de naam wist, wordt de naam uit diens berichten weer ingevuld.

Klik op iemands foto om die te wijzigen: **Afbeelding uploaden**, een gevonden foto kiezen of **Foto verwijderen**. Snijd de foto bij voordat je hem opslaat: versleep hem in de cirkel en zoom in of uit met de schuifregelaar, het muiswiel of knijpen. Zoom uit tot de hele foto erin past. Grote telefoonfoto's worden automatisch verkleind en rechtop gezet. Met **Opslaan** wordt de nieuwe foto meteen overal getoond. De foto blijft op je Machine.

## Twee mensen samenvoegen

Als twee personen misschien dezelfde persoon zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Mensen staat hoeveel mogelijke dubbelen er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief alle berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze voorgoed apart. Je antwoord wordt even bij het paar getoond. Daarna verdwijnt het uit de lijst. De lijst verdwijnt als er niets meer te vragen is.

Iemand met een adres dat alleen lijkt op dat van iemand die je kent, zoals acme-corp.example tegenover acmecorp.example, wordt nooit voorgesteld als dezelfde persoon. Alleen jij kunt diegene een rol geven.

Een naam alleen is nooit genoeg om mensen op twee domeinen samen te voegen, want iedereen kan een naam invullen. Twee adressen op verschillende domeinen worden alleen voorgesteld als iets anders ze met elkaar verbindt, zoals dezelfde personen of een klein project. Bij alleen een voornaam ("Sam" en "Sam Lee") is meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt met een adres dat niet van jou is, wordt nooit voorgesteld. Voeg in plaats daarvan je andere adressen toe onder Instellingen, [Je adressen](settings.md#your-addresses).

Als alleen een voornaam overeenkomt op verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als ook het telefoonnummer of LinkedIn-profiel hetzelfde is.

Als alleen een voornaam overeenkomt bij een meeting die vanuit een chat is aangemaakt, of als het adres hoort bij iemand die je al kende en alleen de persoon in de chat zegt dat het adres van diegene is, wordt het aan je gevraagd. The Machine opent nooit een link om dit te controleren.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit samengevoegd met de mensen die er via schrijven. Een werkcontact buiten je bedrijf en een privéchat met alleen een naam gemeen worden niet automatisch samengevoegd. Ze worden als vraag weergegeven.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je als **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** direct daarna splits je ze allemaal weer.

Je kunt twee mensen zelf samenvoegen: open een van hen, kies **⋯**, **Zelfde persoon als…** en selecteer de ander. Op de pagina van de samengevoegde persoon staat onder **Samengevoegd vanuit** waarom. Met **Ongedaan maken** splits je ze weer.

## Iemand definitief verwijderen

Open op iemands pagina het menu ⋯ en kies **Definitief verwijderen…**. Kies daarna **Verwijderen**. Hiermee verwijder je die persoon en wat je Machine over diegene weet: de vermelding, adressen, opgezochte gegevens, berichten die alleen tussen jullie zijn uitgewisseld en notities over diegene.

To-do's waar diegene bij betrokken is, blijven staan, maar de naam wordt verwijderd. Die persoon wordt niet opnieuw toegevoegd, ook niet via een import of een to-do voor Facebook-verjaardagen met diens naam of adres. Dit kun je niet ongedaan maken.

## Niet bezorgd

Als een e-mail aan iemand niet wordt bezorgd, staat **Niet bezorgd** bij het adres, met de datum. Een ander adres van die persoon komt dan bovenaan. Nieuwe concepten worden nooit naar dat adres gestuurd als er een ander adres bekend is. Is dit het enige adres, dan waarschuwt het verstuurvenster je, maar kun je de e-mail nog steeds versturen.

Een e-mail telt als niet bezorgd als de mailserver zegt dat het adres niet bestaat, of na 3 tijdelijke fouten verspreid over een week. De melding verdwijnt als die persoon opnieuw vanaf dat adres schrijft, of als een e-mail aan dat adres wel wordt bezorgd.

## Functie en foto

Bij mensen met een bedrijfsadres worden een functie, foto, LinkedIn-profiel en stad opgezocht, zoals bij [organisatiegegevens](organization-data.md). Op een gehoste Machine worden alleen hun naam en bedrijfsdomein opgezocht. Voor een foto krijgt Gravatar een hash van hun werkadres, nooit het adres zelf. Zet dit uit via **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Hiermee stop je ook het [web zoeken vóór een eerste meeting](calendar.md#ready-for-your-meetings).

Met deze instelling wordt ook het lezen van websites vóór een eerste meeting gestopt, net als het zoeken op internet (zie [Klaar voor je meetings](calendar.md#ready-for-your-meetings)).

Als de zoekopdracht informatie oplevert, toont de pagina ook iemands over-tekst, sinds wanneer diegene de huidige functie heeft en de twee functies daarvoor. Meetingvoorbereidingen lezen deze informatie ook. De over-tekst wordt alleen gebruikt als iemand geen eigen bio heeft.

Je contacten worden aangevuld met informatie die ze al hebben opgegeven: een functie, telefoonnummer en tijdzone uit Slack, een bio en plaats uit X, een kopregel en foto van LinkedIn, functies uit Google-contacten en Salesflare, en een contactfoto uit Salesflare als Salesflare die zelf bewaart. Beweeg de muis over de regel onder de naam om de bron te zien.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functies en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Foto's van WhatsApp en Telegram komen via je WhatsApp-synchronisatie en Telegram-chatkoppeling: maximaal 50 per dag van elke app, alleen voor mensen die al in je Graph staan. Er wordt niets naar hen verstuurd. Als je een Facebook-verjaardagenimport opslaat, wordt de profielfoto toegevoegd van iemand die nog geen foto heeft ([Routines](routines.md)). Dit blijft allemaal op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine versie van een werkfoto gedeeld met iemands gedeelde gegevens. Foto's uit Google-contacten, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je jezelf zoekt of iemand toevoegt met een van je adressen, opent **Over jou**. Bij een import wordt je eigen rij overgeslagen.

In Over jou staan je adressen met de bron van elk adres. Je kunt ze wijzigen in **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens met een teamgenoot of vriend te delen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine in je berichten leest, staan op iemands pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een functietitel. Als iemand zegt je accountant of klant te zijn, is dat niet genoeg. Daarvoor is ook iets van jouw kant nodig, zoals je eigen berichten of meetings met diegene. Je hoeft niets te bevestigen. Klopt er iets niet? Pas het aan met **Bewerken** op iemands pagina of met **⋯** bij de regel onder **Recente wijzigingen**. The Machine leert van je aanpassingen.

## Wat het over iemand weet

Feiten over iemand staan op diens pagina onder **Bekend over**. De algemene feiten staan onder Leren. Met **Toevoegen** voeg je een feit toe in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** pas je het direct aan.
- Met **Niet over** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

## Recente wijzigingen

**Recente wijzigingen** staat ingeklapt net boven de tijdlijn van een persoon, organisatie of project. Je ziet er wat je Machine over diegene of dat project heeft gewijzigd of geleerd: een rol, waar iemand werkt, de relatie tussen twee mensen, een feit of een projectupdate. Elke regel heeft een datum en bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet? Met **⋯** pas je die direct aan: **Bewerken**, **Verwijderen**, **Niet over** of **Ongedaan maken** om een project terug te zetten naar waar het stond. Er worden drie regels getoond. Met **Meer tonen** zie je de rest.

Bij iemand die je Machine vandaag heeft bijgewerkt, staat een stip in de lijst Mensen. Bovenaan de lijst staat **Vandaag 4 mensen bijgewerkt**, met hun namen erbij. Zie [The Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over diegene.
