---
title: Mensen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 8e72a089933355cf
---
Iedereen met wie je contact hebt, op volgorde van hoe vaak jullie contact hebben, uit je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen niemand toe totdat je terugschrijft. Ze staan onder Verborgen afzenders, onder de lijst. Met Weergeven als persoon voeg je iemand toe. Velden, tags en import werken hetzelfde in alle drie de lijsten, en elke lijst heeft eigen filters: zie [The Graph](graph.md).

Een gedeelde inbox (info@, klantenservice, de naam van een winkel) hoort bij de organisatie, niet bij een persoon, ook niet nadat je ernaartoe hebt geschreven.

## Iemands pagina

Bovenaan staan de foto, naam, functietitel, organisatie en locatie, gevolgd door één regel over jullie contact ("Dagelijks contact · laatste contact gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Ouder contact wordt als datum weergegeven. Beweeg de aanwijzer erover voor de exacte datum. Daaronder:

- **Contact**: telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of te schrijven, of **Kopiëren** om het te kopiëren. Ook de **Verjaardag** staat hier, met de bron erbij (Google-contacten, Google Calendar, Facebook, je notities of jij): zie [The Graph](graph.md#birthday).
- **Met jou**: wat iemand voor je is, een Werk- of Privécontact en je Family of Fleet, met **Bekijk in Fleet**.
- **Ook op**: de andere plekken waar je met die persoon praat. **Slack** opent die persoon in Slack, of je nieuwste Slack-thread met die persoon.
- De **People** en **Projects** waar die persoon deel van uitmaakt, **Open tussen jullie** (beloftes over en weer, met **Als gedaan markeren** en **Laten vallen**) en de **Tijdlijn**.

Adressen en chats van dezelfde persoon worden automatisch samengevoegd wanneer duidelijk is dat het om één persoon gaat, bijvoorbeeld een werkadres met het eigen adres in de CC. Ook wanneer iemand met wie je chat een gesprek boekt via de link die je diegene daar hebt gestuurd, en de bedrijfsnaam of achternaam overeenkomt.

Als de melding **Deze pagina kan niet worden geladen.** verschijnt, tik je op **Opnieuw proberen**. Blijft de melding verschijnen, gebruik dan **Klopt er iets niet?** onderaan de pagina.

## Samenvatting

Een paar korte regels bovenaan iemands pagina: wat er is besloten, gevraagd, gepland of beloofd, met vermelding van iedereen. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert elke regel eerst. Meestal gebeurt dit één keer per dag. Als er iets verandert in een kwestie met die persoon, zoals een nieuwe deadline of een ingetrokken verzoek, gebeurt dit binnen een paar uur.

Een vage regel wordt weggelaten. Als er niets specifieks te zeggen is, is er geen samenvatting. Elke regel linkt naar de bron. Berichten van één dag delen één datum met het aantal berichten, en kunnen samen worden geopend.

**Bewerken** om het in je eigen woorden te zetten. Als er nieuws is, toont The Machine een **Voorgestelde update** met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de tekst weer uit handen.

De voorbereiding van meetings gebruikt de samenvatting, alleen de regels van de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team ziet hem nooit.

## Tijdlijn

Elke pagina van een persoon of organisatie heeft een tijdlijn, met het nieuwste bovenaan: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), chats via WhatsApp, Telegram, Slack, LinkedIn en X, to-do's, beloftes en projectupdates. Met de chips bovenaan kies je één bron tegelijk. Met **Meer tonen** laad je oudere items.

Aankomende meetings staan bovenaan onder **Binnenkort**, van eerstvolgende naar latere. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting staat wie erbij was, elke persoon één keer. Bij een meeting met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn van jou. De Graph van je team toont alleen wat je deelinstellingen toestaan. Met **Team** boven de tijdlijn op een pagina zie je wat teamgenoten hebben gedeeld, met bij elk item wie het heeft gedeeld. **Van mij** toont alleen jouw items.

### Antwoorden vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden, opent als chat zelf, vanuit de tijdlijn, Zoeken of de Inbox, met het invoerveld onderaan. Een chatantwoord gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en vergelijkbare apps. Een e-mail waarop je kunt antwoorden, opent als thread, met **Antwoorden**, **Allen beantwoorden** en **Doorsturen** onder het nieuwste bericht. Je antwoord komt in die thread terecht, met **Aan** en **Onderwerp** ingevuld.

Een lange e-mailthread opent met het nieuwste bericht bovenaan en toont het eerste en laatste bericht. Klik op **eerdere berichten** ertussen om de rest te zien.

Tik ergens bovenaan een chat of e-mail, zoals in WhatsApp, voor **Gespreksinformatie**: eerst de to-do's, gevolgd door de mensen, organisaties en projecten. Elk onderdeel opent de eigen pagina. Met Terug ga je terug naar het gesprek. Klik op de naam van een afzender in een e-mailthread om die persoon ook te openen. Mensen die The Graph nog niet kent, worden zonder link weergegeven.

Bij een groep, kanaal of e-mail aan meerdere mensen staat de groep bovenaan, niet de foto van één groepslid. In de informatie staan alle mensen die erin hebben geschreven. Bij elk bericht staat de foto of de initialen van de afzender.

Klik of tik in de Inbox op een rij, of druk erop op Enter, om het op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met Omhoog en Omlaag ga je naar andere gesprekken.

Een chat ziet eruit als een chatapp. Bovenaan staan de foto of initialen van de persoon met het appicoon, de naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon voegt Enter een nieuwe regel toe en wordt het toetsenbord alleen geopend als je op het veld tikt.

Op een telefoon opent een bericht in een eigen scherm. Tik linksboven op de pijl terug of gebruik de terugknop van je telefoon om terug te gaan naar de lijst waar je vandaan kwam.

Een e-mailantwoord ziet eruit als in een mailapp. Het onderwerp staat bovenaan en de thread staat eerst, zodat je die kunt lezen. Druk eronder op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. Gebruik de pijl naast **Aan** voor CC en BCC. Verwijder iemand met het ×-teken naast diens naam, of typ een adres om iemand toe te voegen. Je handtekening komt onder je tekst en de e-mail waarop je antwoordt, wordt eronder geciteerd, zoals in mailapps. Druk op **•••** om die te bekijken.

Druk op de paperclip om een bestand te versturen: in het WhatsApp-veld of in de werkbalk van een e-mail. Op een telefoon maakt de camera ernaast een foto. In een chat maakt die plaats terwijl je typt. Bestanden kun je versturen via WhatsApp en e-mail. Andere chats versturen alleen tekst. Elk bestand staat boven het invoerveld, met een × om het te verwijderen. WhatsApp accepteert één bestand per bericht. De tekst die je typt, komt eronder. Aan een e-mail kun je maximaal vijf bestanden toevoegen.

Druk onder de e-mailthread op **Doorsturen** om de e-mail naar iemand anders te sturen. Die wordt als nieuwe e-mail verstuurd, niet in de thread, met de e-mail en bijlagen onder je tekst. Verwijder een bijlage met het ×-teken ernaast.

Druk op het sterretje (**Maak een concept voor me**) om een concept te maken dat je kunt aanpassen. Er wordt niets verstuurd totdat je op de verzendknop drukt. Het menu **⋮** rechtsboven bevat **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en vergelijkbare apps) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, staan daar ook **Gespreksinformatie** en **Openen in**.

Als je het venster sluit zonder te versturen, wordt je tekst bewaard voor de volgende keer. De tekst verschijnt in Activiteit, net als elk bericht dat je verstuurt. Als een bericht niet kan worden verstuurd, blijft het als to-do staan, zodat je het daar kunt versturen.

**Antwoorden** wordt alleen getoond als The Machine het antwoord kan versturen. Meetings, meldingen en berichten die teamgenoten hebben gedeeld, hebben die optie niet.

## Werk en Privé

De tabbladen **Werk** en **Privé** tonen mensen op basis van hun type, dat op hun pagina staat. Je eigen keuze (**Bewerken**) heeft voorrang. Anders vallen je Family en Friends, en familie of vrienden voor jou (een vrouw, een vader), onder Privé, ongeacht vanaf welk adres ze schrijven. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Met **Nieuwe persoon** bovenaan People, of **+** in de bovenbalk op een telefoon, voeg je iemand toe. Vul een naam in en, als je die hebt, een e-mailadres en organisatie. Als er al iemand in je Graph staat die erop lijkt, toont het formulier die persoon eerst, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt, blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan de pagina kun je iemands naam, functietitel, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen wijzigen, aangeven wat iemand voor je is en Werk of Privé kiezen. Het veld **Notities** is bedoeld voor informatie die je wilt onthouden. Notities blijven behouden bij samenvoegen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Je wijzigingen blijven bewaard, ook als de gegevens opnieuw worden opgezocht en na **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam leegmaakt, wordt de naam uit diens berichten weer ingevuld.

Klik op de foto om die te wijzigen: **Afbeelding uploaden**, een gevonden foto kiezen of **Foto verwijderen**. De foto blijft op je Machine.

## Twee mensen samenvoegen

Als twee mensen misschien dezelfde persoon zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan People staat hoeveel mogelijke dubbelen er zijn. Met **Nakijken** bekijk je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief al hun berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze definitief gescheiden. Je keuze wordt even bij het paar getoond, waarna het paar uit de lijst verdwijnt. De lijst verdwijnt zodra er niets meer te beoordelen is.

Iemand met een adres dat alleen lijkt op een adres dat je kent, zoals acme-corp.example en acmecorp.example, wordt nooit voorgesteld als dezelfde persoon. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om mensen op twee domeinen samen te voegen, want iedereen kan die invullen. Twee adressen op verschillende domeinen worden alleen als mogelijke match getoond als er nog iets anders overeenkomt, zoals dezelfde mensen of een klein project. Bij alleen een voornaam ("Sam" en "Sam Lee") is er meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt met een adres dat niet van jou is, wordt nooit voorgesteld als dezelfde persoon. Voeg in plaats daarvan je andere adressen toe onder Instellingen, [Je adressen](settings.md#your-addresses).

Als alleen een voornaam overeenkomt op verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als hetzelfde telefoonnummer of LinkedIn-profiel overeenkomt.

Als alleen een voornaam overeenkomt met iemand in een meeting die vanuit een chat is aangemaakt, of als het adres hoort bij iemand die je al kende en alleen de persoon in de chat zegt dat het adres van diegene is, wordt het je gevraagd. The Machine opent nooit een link om dit te controleren.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit gekoppeld aan de mensen die er berichten mee versturen. Een werkcontact van buiten je bedrijf en een privéchat met alleen een overeenkomstige naam worden niet automatisch samengevoegd. Ze worden als vraag getoond.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je als **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** splits je ze direct daarna weer allemaal op.

Wil je zelf twee mensen samenvoegen, open dan een van de pagina's en kies **⋯**, **Zelfde persoon als…** en de andere persoon. Op de pagina van een samengevoegde persoon staat onder **Samengevoegd uit** waarom de mensen zijn samengevoegd, met **Ongedaan maken** om ze weer te splitsen.

## Iemand definitief verwijderen

Open het menu ⋯ op de pagina en kies **Definitief verwijderen…**. Kies daarna **Verwijderen**. De persoon en alles wat je Machine over diegene weet, worden verwijderd: de contactpersoon, adressen, opgezochte gegevens, berichten die alleen tussen jullie zijn uitgewisseld en notities over die persoon.

To-do's waarbij die persoon betrokken is, blijven staan, maar diens naam wordt verwijderd. De persoon wordt niet opnieuw toegevoegd, ook niet door een import of een to-do voor Facebook-verjaardagen met diens naam of adres. Dit kun je niet ongedaan maken.

## Teruggestuurd

Als een e-mail aan iemand wordt teruggestuurd, staat bij het adres **Teruggestuurd** met de datum. Een ander adres van die persoon wordt dan als eerste getoond. Nieuwe concepten worden nooit naar dat adres verstuurd als er een ander adres bekend is. Als dit het enige adres is, krijg je een waarschuwing voordat je de e-mail verstuurt. Je kunt de e-mail wel versturen.

Een e-mail wordt als teruggestuurd beschouwd als de mailserver zegt dat het adres niet bestaat, of na 3 tijdelijke fouten verspreid over een week. De melding verdwijnt als die persoon weer vanaf dat adres schrijft of als een e-mail naar dat adres wordt afgeleverd.

## Functietitel en foto

Bij mensen met een bedrijfsadres worden een functietitel, foto, LinkedIn en stad opgezocht, zoals [organisatiegegevens](organization-data.md). Op een gehoste Machine worden alleen de naam en het bedrijfsdomein opgezocht. Gravatar krijgt voor een foto een hash van het werkadres, nooit het adres zelf. Schakel dit uit in **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Hiermee stop je ook het [web zoeken vóór een eerste meeting](calendar.md#ready-for-your-meetings).

Met deze instelling stop je ook het lezen van websites vóór een eerste meeting en het zoeken op internet (zie [Klaar voor je meetings](calendar.md#ready-for-your-meetings)).

Als de gegevens zijn opgezocht, toont de pagina ook de over-tekst, hoelang iemand de huidige functie heeft en de twee functies daarvoor. De voorbereiding gebruikt die gegevens ook, maar alleen de over-tekst als iemand geen eigen biografie heeft.

Je contacten worden verder aangevuld met informatie die ze al hebben gelezen: een functietitel, telefoonnummer en tijdzone uit Slack, een biografie en locatie uit X, een kopregel en foto van LinkedIn, functietitels uit Google-contacten en Salesflare, en een contactfoto uit Salesflare als die daar zelf is opgeslagen. Beweeg de aanwijzer over de regel onder de naam om te zien waar de informatie vandaan komt.

Outlook voegt de foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functietitels en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Foto's uit WhatsApp en Telegram komen via je WhatsApp-synchronisatie en Telegram-chatsverbinding: maximaal 50 per dag van elke dienst, alleen voor mensen die al in je Graph staan. Er wordt niets naar hen verstuurd. Een Facebook-verjaardagsimport voegt de profielfoto toe van iemand zonder foto wanneer je die opslaat ([Routines](routines.md)). Alles blijft op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld met het gedeelde profiel van iemand. Foto's uit Google-contacten, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook je aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Bij een import wordt je eigen rij overgeslagen.

Onder Over jou staan je adressen en waar ze vandaan komen. Je wijzigt ze in **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens met een teamgenoot of vriend te delen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine in je berichten herkent, staan op diens pagina onder **Voor jou**, met alleen de woorden waaruit de rol blijkt, zoals een functietitel. Als iemand zegt dat die je accountant of klant is, is dat niet genoeg. Daarvoor is ook informatie van jouw kant nodig, zoals je eigen berichten of meetings met die persoon. Je hoeft niets te bevestigen. Klopt er iets niet? Met **Bewerken** op diens pagina of **⋯** op de regel onder **Recente wijzigingen** kun je dit aanpassen. The Machine leert van je wijzigingen.

## Wat The Machine over iemand weet

Feiten over iemand staan op diens pagina onder **Bekend over**. Onder Leren staan de algemene feiten. Met **Toevoegen** voeg je er zelf een toe, in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** pas je het feit meteen aan.
- Met **Niet over** die persoon maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

## Recente wijzigingen

Onder **Recente wijzigingen**, ingeklapt vlak boven de tijdlijn van een persoon, organisatie of project, staan wijzigingen en nieuwe inzichten van je Machine: een rol, waar iemand werkt, hoe twee mensen aan elkaar verwant zijn, een feit of een projectupdate. Bij elke regel staan de datum en bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet, dan kun je die meteen aanpassen via **⋯**: **Bewerken**, **Verwijderen**, **Niet over** die persoon of **Ongedaan maken** om een project terug te zetten naar de vorige plek. Er worden drie regels getoond. Met **Meer tonen** zie je de rest.

Bij iemand die je Machine vandaag heeft bijgewerkt, staat een stip in de lijst People. Bovenaan de lijst staat **Vandaag 4 mensen bijgewerkt**, met de namen erbij. Zie [The Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over die persoon, organisatie of dat project.
