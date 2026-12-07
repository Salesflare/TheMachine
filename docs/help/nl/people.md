---
title: Personen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2056ed69c6a019dd
---
Iedereen met wie je contact hebt, van meest naar minst dichtbij, op basis van je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen pas iemand toe als je terugschrijft. Ze staan onder Verborgen afzenders, onder de lijst. Met Weergeven als persoon voeg je iemand toe. Velden, tags en import werken voor alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters: zie [The Graph](graph.md).

Een gedeelde inbox (info@, klantenservice, de eigen naam van een winkel) telt mee voor de organisatie, niet als persoon, ook niet nadat je ernaar hebt geschreven.

## Pagina van iemand

Bovenaan staan de foto, naam, functietitel, organisatie en locatie, plus één regel over jullie contact ("Dagelijks contact · laatste contact gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Ouder contact wordt als datum weergegeven. Beweeg de aanwijzer erover voor de exacte datum. Daaronder vind je:

- **Contact**: telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of te schrijven, of **Kopiëren**. Ook de **Verjaardag** staat hier, met de bron erbij (Google-contacten, Google Calendar, Facebook, je notities of jij): zie [The Graph](graph.md#birthday).
- **Met jou**: wat iemand voor je is, een werk- of privécontact, en je Family of Fleet, met **Bekijk in Fleet**.
- **Ook op**: de andere plekken waar je met iemand praat. **Slack** opent die persoon in Slack of de nieuwste Slack-chat met die persoon.
- De **Personen** en **Projecten** waar iemand bij hoort, **Open tussen jullie** (beloftes over en weer, met **Als gedaan markeren** en **Laten vallen**) en de **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd als duidelijk is dat het om dezelfde persoon gaat, bijvoorbeeld een werkmail met het eigen adres in de cc. Dat gebeurt ook als iemand met wie je chat een gesprek boekt via de link die je hebt gestuurd, en de bedrijfsnaam of achternaam overeenkomt.

Staat er **Deze pagina kan niet worden geladen.**, tik dan op **Opnieuw proberen**. Blijft die melding staan, gebruik dan **Klopt er iets niet?** onderaan de pagina.

## Samenvatting

Een paar korte regels bovenaan iemands pagina over wat er is besloten, gevraagd, gepland of beloofd, met alle betrokkenen bij naam. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt. Hij controleert elke regel eerst. Meestal gebeurt dat één keer per dag. Als er iets verandert, zoals een nieuwe deadline of een ingetrokken verzoek, gebeurt het binnen een paar uur.

Een vage regel wordt weggelaten. Als er niets concreets te zeggen is, is er geen samenvatting. Elke regel linkt naar de bron. Berichten van één dag delen één datum met het aantal berichten en worden samen geopend.

**Bewerken** laat je de samenvatting in je eigen woorden zetten. Als er nieuws is, toont The Machine een **Voorgestelde update** met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de samenvatting weer aan The Machine.

Voorbereidingen voor meetings gebruiken de samenvatting, maar alleen de regels van de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team kan hem niet zien.

## Tijdlijn

Elke pagina van een persoon of organisatie heeft een tijdlijn, met het nieuwste bovenaan: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectupdates. Met de chips bovenaan kies je één bron tegelijk. **Meer tonen** laadt oudere items.

Meetings die nog moeten plaatsvinden staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting staat wie erbij was, elke persoon één keer. Bij een meeting met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn privé. De Graph van je team toont alleen wat je deelinstellingen toestaan. Met **Team** boven de tijdlijn zie je op een pagina wat teamgenoten hebben gedeeld. Bij elk item staat van wie het komt. **Van mij** toont alleen jouw items.

## Werk en Privé

Op de tabbladen **Werk** en **Privé** staan mensen op basis van hun Type, dat op hun pagina staat. Jouw keuze (**Bewerken**) gaat voor. Anders zijn je Family en Friends, en familie of vrienden voor jou (zoals een vrouw of vader), privécontacten, ongeacht vanaf welk adres ze schrijven. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Kies **Nieuwe persoon** bovenaan Personen, of **+** in de bovenbalk op je telefoon. Vul een naam in, en eventueel een e-mailadres en organisatie. Staat iemand die erop lijkt al in je Graph, dan toont het formulier die persoon eerst, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan de pagina wijzig je iemands naam, functietitel, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen, wat die persoon voor je is en of het om Werk of Privé gaat. Het veld **Notities** is bedoeld voor dingen die je wilt onthouden. Notities blijven behouden bij het samenvoegen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Je wijzigingen blijven staan als de gegevens opnieuw worden opgezocht, en ook na **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam leegmaakt, wordt de naam uit de berichten teruggezet.

Klik op de foto om die te wijzigen: **Afbeelding uploaden**, kies een gevonden foto of **Foto verwijderen**. De foto blijft op je Machine.

## Twee personen samenvoegen

Als twee personen misschien dezelfde zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Personen staat hoeveel mogelijke dubbelen er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief alle berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze voorgoed apart. Je keuze wordt even bij het paar getoond, waarna het uit de lijst verdwijnt. De lijst verdwijnt zodra er niets meer te beoordelen is.

Iemand met een adres dat alleen lijkt op een adres dat je kent, zoals acme-corp.example en acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om personen op twee domeinen samen te voegen, want iedereen kan dezelfde naam invoeren. Twee adressen op verschillende domeinen worden alleen voorgesteld als er nog iets anders overeenkomt, zoals dezelfde personen of een klein project. Bij alleen een voornaam ("Sam" en "Sam Lee") is meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt met een adres dat niet van jou is, wordt nooit voorgesteld. Voeg in plaats daarvan je andere adressen toe onder Instellingen, [Je adressen](settings.md#your-addresses).

Als alleen een voornaam overeenkomt op verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als ook het telefoonnummer of LinkedIn-profiel overeenkomt.

Als alleen een voornaam overeenkomt bij een meeting die vanuit een chat is aangemaakt, of als het adres van iemand is die je al kende en alleen de persoon in de chat zegt dat het adres van diegene is, wordt het je gevraagd. The Machine opent nooit een link om dit te controleren.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit gekoppeld aan de mensen die via dat adres schrijven. Een werkcontact van buiten je bedrijf en een privéchat met alleen een naam die overeenkomt, worden niet automatisch samengevoegd. Ze worden ter beoordeling getoond.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je als **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** maak je ze direct weer allemaal los.

Wil je zelf twee personen samenvoegen, open dan een van hun pagina's. Kies **⋯**, **Zelfde persoon als…** en selecteer de andere persoon. Op de pagina van een samengevoegde persoon staat onder **Samengevoegd vanuit** waarom ze zijn samengevoegd. Met **Ongedaan maken** maak je ze weer los.

## Iemand definitief verwijderen

Open op de pagina het menu ⋯ en kies **Definitief verwijderen…**. Kies daarna **Verwijderen**. De persoon en alles wat je Machine over die persoon weet, worden verwijderd: de vermelding, adressen, opgezochte gegevens, berichten die alleen tussen jullie zijn uitgewisseld en notities over die persoon.

To-do's waar die persoon bij betrokken is, blijven staan, maar de naam wordt verwijderd. De persoon wordt niet opnieuw toegevoegd, ook niet via een import of een Facebook-verjaardagsto-do met diens naam of adres. Dit kan niet ongedaan worden gemaakt.

## Teruggestuurd

Als een e-mail aan iemand wordt teruggestuurd, staat **Teruggestuurd** met de datum bij het adres. Een ander adres van die persoon komt dan bovenaan te staan. Nieuwe concepten worden nooit naar het teruggestuurde adres gestuurd als er een ander adres bekend is. Is dit het enige adres, dan waarschuwt het verstuurvenster je, maar je kunt de e-mail nog steeds versturen.

Een e-mail telt als teruggestuurd als de mailserver meldt dat het adres niet bestaat, of na 3 tijdelijke fouten binnen een week. De melding verdwijnt als die persoon weer vanaf dat adres schrijft of als een e-mail naar dat adres wordt afgeleverd.

## Functietitel en foto

Bij mensen met een zakelijk adres worden een functietitel, foto, LinkedIn en woonplaats opgezocht, net als [organisatiegegevens](organization-data.md). Op een gehoste Machine worden daarvoor alleen hun naam en het domein van hun bedrijf gebruikt. Voor een foto krijgt Gravatar een hash van hun zakelijke adres, nooit het adres zelf. Schakel dit uit via **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Hierdoor wordt ook het [web zoeken vóór een eerste meeting](calendar.md#ready-for-your-meetings) uitgeschakeld.

Met die instelling wordt ook de website niet meer gelezen vóór een eerste meeting en wordt het webzoeken uitgeschakeld (zie [Klaar voor je meetings](calendar.md#ready-for-your-meetings)).

Als de gegevens zijn opgezocht, toont hun pagina ook hun beschrijving, sinds wanneer ze hun huidige functie hebben en hun twee vorige functies. Voorbereidingen gebruiken die gegevens ook. De beschrijving wordt alleen gebruikt als ze zelf geen bio hebben.

Je contacten worden aangevuld met informatie die ze al hebben gedeeld: een functietitel, telefoonnummer en tijdzone uit Slack, een bio en locatie uit X, een kopregel en foto van LinkedIn, functietitels uit Google-contacten en Salesflare, en een profielfoto uit Salesflare als die daar is opgeslagen. Beweeg de aanwijzer over de regel onder hun naam om te zien waar de informatie vandaan komt.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functietitels en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Foto's van WhatsApp en Telegram komen binnen via je WhatsApp-synchronisatie en je Telegram-chatskoppeling: maximaal 50 per dag per dienst, alleen voor mensen die al in je Graph staan. Er wordt niets naar hen verstuurd. Bij een Facebook-verjaardagsimport wordt de profielfoto toegevoegd van iemand die nog geen foto heeft, zodra je die opslaat ([Routines](routines.md)). Alles blijft op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een zakelijke foto gedeeld bij iemands gedeelde profiel. Foto's uit Google-contacten, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Bij een import wordt je eigen rij overgeslagen.

Onder Over jou staan je adressen en de bron van elk adres. Wijzig ze in **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je contactgegevens naar een teamgenoot of vriend te sturen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine in je berichten herkent, staan op iemands pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een functietitel. Als iemand zegt dat diegene je accountant of klant is, is dat niet genoeg. Daarvoor is ook informatie van jouw kant nodig, zoals je eigen berichten of meetings met die persoon. Je hoeft dit niet zelf te bevestigen. Klopt het niet? Pas het aan met **Bewerken** op de pagina, of met **⋯** op de regel onder **Recente wijzigingen**. The Machine leert van je wijzigingen.

## Wat het over iemand weet

Feiten over iemand staan op de pagina onder **Bekend over**. Onder Leren staan de algemene feiten. Met **Toevoegen** voeg je een feit toe in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** wijzig je het meteen.
- Met **Niet over** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

## Recente wijzigingen

Onder **Recente wijzigingen**, ingeklapt net boven de tijdlijn van een persoon, organisatie of project, staat wat je Machine over die persoon, organisatie of dat project heeft gewijzigd of geleerd: een rol, waar iemand werkt, hoe twee personen met elkaar verbonden zijn, een feit of een projectverplaatsing. Bij elke regel staan de datum en de bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet? Met **⋯** kun je die meteen aanpassen: **Bewerken**, **Verwijderen**, **Niet over** of **Ongedaan maken** om een project terug te zetten. Je ziet drie regels. Met **Meer tonen** zie je de rest.

Iemand van wie je Machine vandaag gegevens heeft bijgewerkt, krijgt een stip in de lijst Personen. Bovenaan de lijst staat **4 personen vandaag bijgewerkt** met hun namen. Zie [The Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over die persoon, organisatie of dat project.
