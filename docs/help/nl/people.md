---
title: Mensen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: da1345c41d6b01a7
---
Iedereen met wie je contact hebt, van meest naar minst nauw contact, op basis van je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen niemand toe totdat je antwoordt. Ze staan onder Verborgen afzenders, onderaan de lijst. Met **Tonen als persoon** voeg je iemand toe. Velden, tags en import werken in alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters: zie [The Graph](graph.md).

Een gedeelde inbox (info@, klantenservice, de naam van een winkel) telt voor de organisatie, niet als persoon, ook nadat je ernaar hebt geschreven.

## Pagina van iemand

Bovenaan staan de foto, naam, functie, organisatie en plaats, plus één regel over jullie contact ("Dagelijks contact · laatste contact gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Ouder contact wordt als datum weergegeven. Beweeg de muisaanwijzer erover voor de exacte datum. Daaronder:

- **Contact**: telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of te schrijven, of **Kopiëren** om het te kopiëren. De **Verjaardag** staat hier ook, met de bron erbij (Google-contacten, Google Calendar, Facebook, je notities of jij): zie [The Graph](graph.md#birthday).
- **Met jou**: wat diegene voor jou is, een werk- of privécontact, en je familie of Fleet, met **Bekijk in Fleet**.
- **Ook op**: de andere plekken waar je met diegene praat. **Slack** opent diegene in Slack of de nieuwste Slack-thread met diegene.
- De **Mensen** en **Projecten** waar diegene deel van uitmaakt, **Open tussen jullie** (beloftes over en weer, met **Als gedaan markeren** en **Laten vallen**) en de **Tijdlijn**.

Adressen en chats worden vanzelf aan elkaar gekoppeld als duidelijk is dat ze bij dezelfde persoon horen, bijvoorbeeld een werkadres met diens eigen adres in cc. Dat gebeurt ook als iemand met wie je chat een gesprek boekt via de link die je hebt gestuurd, en diens bedrijf of achternaam overeenkomt.

Als je de melding **Deze pagina kan niet worden geladen.** ziet, tik je op **Opnieuw proberen**. Blijft de melding staan, gebruik dan **Klopt er iets niet?** onderaan de pagina.

## Samenvatting

Een paar korte regels bovenaan iemands pagina. Ze beschrijven wat er is besloten, gevraagd, gepland of beloofd, en noemen iedereen bij naam. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt. Hij controleert elke regel eerst. Meestal gebeurt dat één keer per dag. Als er iets verandert, zoals een nieuwe deadline of een ingetrokken verzoek, gebeurt het binnen een paar uur.

Een vage regel wordt weggelaten. Als er niets concreets te melden is, is er geen samenvatting. Elke regel linkt naar de bron. Berichten van één dag delen één datum met het aantal berichten, en worden samen geopend.

Met **Bewerken** kun je de tekst aanpassen. Als er nieuws is, toont The Machine een **Voorgestelde update** met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je het schrijven weer aan The Machine over.

Voorbereidingen voor meetings gebruiken de samenvatting, maar alleen regels aan de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team kan hem niet zien.

## Tijdlijn

Elke pagina van een persoon en organisatie heeft een tijdlijn, met het nieuwste bovenaan: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectwijzigingen. Met de chips bovenaan bekijk je één bron tegelijk. Met **Meer tonen** laad je oudere items.

Meetings die nog moeten plaatsvinden staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting zie je wie erbij was, met elke persoon één keer. Bij een meeting met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn privé: de Graph van je team toont alleen wat je deelinstellingen toestaan. Op een pagina voegt **Team** boven de tijdlijn items toe die teamgenoten hebben gedeeld, met bij elk item wie het heeft gedeeld. **Van mij** toont alleen jouw items.

### Antwoorden vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat opent bij het nieuwste bericht. Scrol omhoog voor oudere berichten. Met **Antwoorden** onderaan open je daar een antwoordvenster. Een e-mailantwoord komt in dezelfde thread, met **Aan** en **Onderwerp** ingevuld. Een chatantwoord gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en vergelijkbare apps. Bij je eigen bericht staat **Opvolgen**.

Een chatantwoord ziet eruit als in een chatapp: de persoon of groep staat bovenaan, het gesprek vult het venster en de nieuwste berichten staan onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de verzendknop om het bericht te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon voegt Enter een nieuwe regel toe.

Op een telefoon opent een bericht op een eigen scherm. Tik linksboven op de pijl terug of gebruik de terugknop van je telefoon om terug te gaan naar de lijst waar je was.

Een e-mailantwoord ziet eruit als in een mailapp. Het onderwerp staat bovenaan en de thread staat erboven, zodat je die kunt lezen. Druk onder de thread op **Antwoorden** of **Allen beantwoorden** om te schrijven. Gebruik de pijl naast **Aan** voor cc en bcc. Verwijder iemand met diens ×, of typ een adres om iemand toe te voegen. Je handtekening komt onder je tekst. De e-mail waarop je antwoordt wordt eronder geciteerd, zoals in mailapps. Druk op **•••** om die te zien.

Druk op het sterretje (**Maak een concept voor me**) om een concept te maken dat je kunt aanpassen. Er wordt niets verstuurd totdat je op de verzendknop drukt. Voor **Later versturen** druk je op de pijl naast de verzendknop. Als je het venster sluit zonder te versturen, wordt je tekst bewaard voor de volgende keer. Het bericht verschijnt in Activiteit, net als elk bericht dat je verstuurt. Als het niet kan worden verstuurd, blijft het wachten in een to-do, zodat je het daarvandaan kunt versturen.

**Antwoorden** wordt alleen getoond op plekken waar The Machine een antwoord kan versturen. Bij meetings, meldingen en gedeelde berichten van teamgenoten is dat niet mogelijk.

## Werk en Privé

Op de tabbladen **Werk** en **Privé** staan mensen op basis van hun Type, dat op hun pagina staat. Je eigen keuze (**Bewerken**) heeft voorrang. Anders vallen je familie en vrienden, en familie of vrienden voor jou (zoals een vrouw of vader), onder Privé, ongeacht vanaf welk adres ze schrijven. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Gebruik **Nieuwe persoon** bovenaan Mensen, of **+** in de bovenbalk op een telefoon. Vul een naam in en eventueel een e-mailadres en organisatie. Als iemand met die gegevens al in je Graph staat, toont het formulier diegene eerst, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan de pagina kun je de naam, functie, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen wijzigen, net als wat diegene voor jou is en of het om Werk of Privé gaat. Het veld **Notities** is voor alles wat je wilt onthouden. Notities blijven behouden bij samenvoegen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Je wijzigingen blijven behouden, ook als de gegevens opnieuw worden opgezocht, en na **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam wist, wordt de naam uit diens berichten teruggezet.

Klik op de foto om die te wijzigen: **Afbeelding uploaden**, een gevonden foto kiezen of **Foto verwijderen**. De foto blijft op je Machine.

## Twee mensen samenvoegen

Als twee mensen mogelijk dezelfde persoon zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Mensen staat hoeveel mogelijke dubbelen er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief alle berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze definitief apart. Je antwoord wordt kort bij het paar getoond, waarna het paar uit de lijst verdwijnt. De lijst verdwijnt zodra er niets meer te beoordelen is.

Iemand met een adres dat alleen lijkt op een adres dat je kent, zoals acme-corp.example en acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt diegene een rol geven.

Een naam alleen is nooit genoeg om mensen van twee domeinen samen te voegen, omdat iedereen die naam kan gebruiken. Twee adressen op verschillende domeinen worden alleen als dezelfde persoon voorgesteld als er nog iets anders overeenkomt, zoals dezelfde mensen of een klein project. Bij alleen een voornaam ("Sam" en "Sam Lee") is meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt met een adres dat niet van jou is, wordt nooit voorgesteld als dezelfde persoon. Voeg je andere adressen toe via **Instellingen**, [Je adressen](settings.md#your-addresses).

Als alleen een voornaam overeenkomt op verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen als dezelfde persoon voorgesteld als ook het telefoonnummer of LinkedIn-profiel overeenkomt.

Als alleen een voornaam overeenkomt met een meeting die vanuit een chat is aangemaakt, of als het adres van iemand is die je al kende en alleen die persoon in de chat zegt dat het adres van hen is, wordt het je gevraagd. The Machine opent nooit een link om dit te controleren.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit gekoppeld aan de mensen die via dat adres schrijven. Een werkcontact van buiten je bedrijf en een persoonlijke chat met alleen een naam gemeen worden niet automatisch samengevoegd. Ze worden als vraag getoond.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je als **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** direct daarna maak je alle samenvoegingen weer ongedaan.

Wil je zelf twee mensen samenvoegen, open dan een van hun pagina's. Kies **⋯**, **Zelfde persoon als…** en selecteer de andere persoon. Op de pagina van een samengevoegde persoon staat onder **Samengevoegd op basis van** waarom ze zijn samengevoegd. Met **Ongedaan maken** splits je ze weer.

## Iemand definitief verwijderen

Open op de pagina het menu ⋯ en kies **Definitief verwijderen…**. Kies daarna **Verwijderen**. De persoon en alles wat je Machine over hen weet worden verwijderd: de vermelding, adressen, opgezochte gegevens, berichten die alleen tussen jullie zijn uitgewisseld en notities over die persoon.

To-do's waar diegene bij betrokken is blijven staan, maar de naam wordt verwijderd. De persoon wordt niet opnieuw toegevoegd, ook niet via een import of een Facebook-verjaardagsto-do met diens naam of adres. Dit kun je niet ongedaan maken.

## Teruggestuurd

Als een e-mail aan iemand wordt teruggestuurd, staat **Teruggestuurd** met de datum bij het adres. Een ander adres van die persoon komt bovenaan te staan. Nieuwe concepten worden nooit naar dat adres verstuurd als er een ander adres bekend is. Is dit het enige adres, dan waarschuwt het verstuurvenster je, maar je kunt de e-mail nog steeds versturen.

Een teruggestuurde e-mail telt mee als de mailserver aangeeft dat het adres niet bestaat, of na 3 tijdelijke fouten binnen een week. De melding verdwijnt als die persoon weer vanaf dat adres schrijft, of als een e-mail naar dat adres wel wordt afgeleverd.

## Functie en foto

Mensen met een bedrijfsadres krijgen een functie, foto, LinkedIn-profiel en plaats. Die worden opgezocht zoals [organisatiegegevens](organization-data.md). Op een gehoste Machine worden alleen hun naam en bedrijfsdomein gebruikt voor de zoekopdracht. Voor een foto krijgt Gravatar een hash van hun werkadres, nooit het adres zelf. Schakel dit uit via **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Hierdoor stopt ook het [zoeken op internet vóór een eerste meeting](calendar.md#ready-for-your-meetings).

Deze instelling stopt ook het lezen van websites vóór een eerste meeting en het zoeken op internet (zie [Klaar voor je meetings](calendar.md#ready-for-your-meetings)).

Als de gegevens zijn opgezocht, toont hun pagina ook hun biografie, hoe lang ze hun huidige functie hebben en de twee functies daarvoor. Ook de voorbereidingen gebruiken deze gegevens. De biografie wordt alleen gebruikt als diegene zelf geen biografie heeft.

Je contacten worden aangevuld met gegevens die al zijn opgezocht: een functie, telefoonnummer en tijdzone van Slack, een biografie en plaats van X, een kopregel en foto van LinkedIn, functies uit Google-contacten en Salesflare, en een contactfoto uit Salesflare als die daar zelf is opgeslagen. Beweeg de muisaanwijzer over de regel onder hun naam om te zien waar de informatie vandaan komt.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functies en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Foto's van WhatsApp en Telegram komen via je WhatsApp-synchronisatie en je Telegram-chatkoppeling: maximaal 50 per dag van elke app, alleen voor mensen die al in je Graph staan. Er wordt niets naar hen verstuurd. Een Facebook-verjaardagenimport voegt de profielfoto toe van iemand zonder foto wanneer je die opslaat ([Routines](routines.md)). Alles blijft op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld met iemands gedeelde gegevens. Foto's uit Google-contacten, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Bij een import wordt je eigen regel overgeslagen.

Bij Over jou staan je adressen en de bron van elk adres. Wijzig ze via **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens met een teamgenoot of vriend te delen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor jou is

Rollen die je Machine in je berichten herkent, staan op iemands pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een functietitel. Als iemand zegt je boekhouder of klant te zijn, is dat niet genoeg. Er moet ook informatie van jouw kant zijn, zoals je eigen berichten of meetings met die persoon. Je hoeft niets goed te keuren. Klopt het niet? Pas het aan met **Bewerken** op de pagina of met **⋯** bij de regel onder **Recente wijzigingen**. The Machine leert van je wijzigingen.

## Wat het over iemand weet

Feiten over iemand staan op diens pagina onder **Bekend over**. Onder Leren staan de algemene feiten. Met **Toevoegen** voeg je er zelf een toe, in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** pas je het direct aan.
- Met **Niet over deze persoon** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

## Recente wijzigingen

Onder **Recente wijzigingen**, boven de tijdlijn van een persoon, organisatie of project, staan dingen die je Machine over hen heeft gewijzigd of geleerd: een rol, waar iemand werkt, hoe twee mensen aan elkaar verwant zijn, een feit of een projectwijziging. Bij elke regel staan de datum en bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet? Met **⋯** kun je die meteen aanpassen: **Bewerken**, **Verwijderen**, **Niet over deze persoon** of **Ongedaan maken** om een project terug te zetten naar de vorige plek. Er worden drie regels getoond. Met **Meer tonen** zie je de rest.

Bij iemand die je Machine vandaag heeft bijgewerkt, staat een stip in de lijst Mensen. Bovenaan de lijst zie je **4 mensen vandaag bijgewerkt** met hun namen. Zie [The Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over diegene.
