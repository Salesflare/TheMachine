---
title: Mensen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: edd8dfe2d33fc455
---
Iedereen met wie je contact hebt, op volgorde van hoe vaak je contact hebt, van je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen niemand toe totdat je terugschrijft. Ze staan onder Verborgen afzenders, onder de lijst. Met **Als persoon weergeven** voeg je iemand toe. Velden, tags en import werken op alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters: zie [The Graph](graph.md).

Een gedeelde inbox (info@, klantenservice, de naam van een winkel) telt voor de organisatie, niet als persoon. Ook niet nadat je ernaar hebt gemaild.

## Pagina van iemand

Bovenaan staan de foto, naam, functie, organisatie en locatie, met één regel over hoe je contact hebt ("Dagelijks contact · laatst gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Ouder contact wordt als datum weergegeven. Beweeg de aanwijzer erover voor de exacte datum. Daaronder vind je:

- **Contact**: telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of een bericht te sturen, of tik op **Kopiëren**. Hier staat ook hun **Verjaardag**, met de bron erbij (Google Contacts, Google Calendar, Facebook, je notities of jij): zie [The Graph](graph.md#birthday).
- **Met jou**: wat voor relatie je met iemand hebt, als werk- of privécontact, en je Family of Fleet, met **Bekijk in Fleet**.
- **Ook op**: de andere plekken waar je met iemand praat. **Slack** opent die persoon in Slack, of je nieuwste Slack-thread met die persoon.
- **Personen** en **Projecten** waar ze deel van uitmaken, **Open tussen jullie** (beloftes van beide kanten, met **Als gedaan markeren** en **Laten vallen**), en hun **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd als duidelijk is dat het om dezelfde persoon gaat, bijvoorbeeld een werkmailadres met hun eigen adres in cc. Of als iemand met wie je chat een gesprek boekt via de link die je diegene daar hebt gestuurd, en hun bedrijf of achternaam overeenkomt.

Als een pagina de melding **Deze pagina kan niet worden geladen.** toont, tik je op **Opnieuw proberen**. Blijft de melding staan, tik dan onderaan de pagina op **Klopt er iets niet?**.

## Samenvatting

Een paar korte regels bovenaan iemands pagina. Ze beschrijven wat er is besloten, gevraagd, gepland of beloofd, en noemen iedereen bij naam. The Machine herschrijft de samenvatting als er iets nieuws is, alleen voor mensen met wie je echt contact hebt. Elke regel wordt eerst gecontroleerd. Meestal gebeurt dat één keer per dag. Als er iets verandert tussen jou en die persoon, zoals een nieuwe deadline of een ingetrokken verzoek, gebeurt het binnen een paar uur.

Een vage regel wordt weggelaten. Als er niets concreets te zeggen is, is er geen samenvatting. Elke regel verwijst naar de bron. Berichten van één dag delen één datum, met het aantal berichten erbij, en worden samen geopend.

Tik op **Bewerken** om de tekst aan te passen. Als er nieuws is, toont The Machine een **Voorgestelde update** met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de tekst weer aan The Machine.

Voorbereidingen voor meetings gebruiken de samenvatting, maar alleen de regels van de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team kan hem niet zien.

## Tijdlijn

Elke pagina van een persoon en organisatie heeft een tijdlijn, met de nieuwste items bovenaan: e-mails, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectwijzigingen. Met de chips bovenaan kies je één bron tegelijk. Met **Meer tonen** laad je oudere items.

Meetings die nog moeten plaatsvinden staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting zie je wie erbij was, elke persoon één keer. Bij meetings met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn van jou. De Graph van je team toont alleen wat je deelregels toestaan. Op een pagina voeg je met **Team** boven de tijdlijn gedeelde informatie van teamgenoten toe. Bij elk item staat van wie het komt. Met **Van mij** zie je alleen je eigen items.

### Antwoorden vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden, opent als chat zelf vanuit de tijdlijn, Zoeken, de Inbox of een to-do, met het invoerveld onderaan. Een antwoord gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en dergelijke.

Een e-mail waarop je kunt antwoorden, opent als thread, met het nieuwste bericht geopend. Daaronder staan **Antwoorden**, **Allen beantwoorden** en **Doorsturen**. Je antwoord komt in die thread terecht, met **Aan** en **Onderwerp** ingevuld.

Bovenaan een e-mailthread staat het onderwerp groot. Elk bericht staat in een kaart, met het nieuwste bovenaan het scherm. Oudere berichten zijn ingeklapt tot één regel. Tik erop om ze te openen. Ongelezen berichten blijven open. Bij een lange thread zie je het eerste en laatste bericht. Klik op **meer berichten** om de rest te bekijken. Tik onder de afzender op **aan …** voor Van, Aan, Cc en de datum. Bijlagen worden weergegeven als kaarten die je kunt openen of downloaden.

Tik bovenaan een chat of e-mail, zoals in WhatsApp, op **Gespreksinformatie**. Daar vind je met wie je praat, hun nummer of adres en het kanaal, **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (**Afgeronde tonen** voor voltooide to-do's), foto's, bestanden en links uit de berichten, de personen en alle organisaties die de Graph voor hen heeft, met hun domeinen.

Elk item opent een eigen pagina. Met Terug ga je terug naar Gespreksinformatie op de plek waar je was, en daarna naar het gesprek. Klik op de naam van een afzender in een e-mailthread om die persoon ook te openen. Personen die de Graph nog niet kent, worden zonder link weergegeven.

Bij een groep, kanaal of e-mail aan meerdere mensen staat de groep bovenaan, onder de eigen naam (een Slack-kanaal als #naam), niet onder de naam of foto van degene die het laatst schreef. Een Telegram-groep toont daar zijn eigen foto. De informatie toont eerst iedereen die er heeft geschreven, met de nieuwste bovenaan. Daarna volgen de overige leden van WhatsApp, Telegram of Slack, op naam. Bij elk bericht staat de foto van de afzender of hun initialen.

Klik of tik in de Inbox op een regel, of druk erop op Enter, om het gesprek op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met Omhoog en Omlaag ga je naar andere gesprekken. Ook een gesprek waarop je hier niet kunt antwoorden, wordt op die manier geopend, zodat je het kunt lezen. Onderaan staat waarom je niet kunt antwoorden, bijvoorbeeld omdat het je eigen bericht in een Slack-kanaal is. Antwoorden vanuit hier gaan namelijk naar één persoon.

Een chat ziet eruit als een chatapp. Bovenaan staan de foto of initialen van de persoon met het pictogram van de app, hun naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verzendknop om het bericht te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon voegt Enter een nieuwe regel toe. Het toetsenbord wordt alleen geopend als je op het veld tikt.

Op een telefoon opent een bericht als een apart scherm. Tik linksboven op de pijl Terug of gebruik Terug op je telefoon om terug te gaan naar de lijst op de plek waar je was.

Een e-mailantwoord ziet eruit als in Gmail. Druk op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. De cursor staat dan in je tekst. Met het pictogram vóór de namen wissel je tussen de drie opties. Kies **Van** als je meer dan één adres hebt. Met de pijl naast **Aan** toon je Bcc en het onderwerp. Tik op een naam voor het bijbehorende adres, of op de × om de naam te verwijderen. Je handtekening en de geciteerde e-mail staan onder je tekst, achter **•••**.

Op een computer opent je antwoord als kaart onder het laatste bericht, met de thread erboven en je foto ernaast. De namen staan op één regel. Klik erop om Aan, Cc en Bcc te wijzigen.

Met het menu aan het begin wissel je tussen Antwoorden, Allen beantwoorden en Doorsturen. Je vindt er ook **Onderwerp bewerken** en **Openen in apart venster**. Daarmee wordt je antwoord in een apart venster geopend.

Druk op Ctrl+Enter of ⌘Enter om te versturen. Met Esc sluit je de kaart en bewaar je wat je hebt geschreven als concept. Met het prullenbakpictogram verwijder je het concept. Je kunt dit een paar seconden ongedaan maken met **Ongedaan maken**.

Op een telefoon, of na **Openen in apart venster**, ga je met de pijl Terug terug naar de thread. Wat je hebt geschreven, blijft als concept onderaan staan. Kies **Concept verwijderen** onder ⋮ om het te verwijderen.

Druk op de paperclip om een bestand te versturen: in het WhatsApp-veld of bovenaan een e-mailantwoord. Op een telefoon maakt de camera ernaast een foto. In een chat schuift die opzij terwijl je typt. Je kunt bestanden versturen via WhatsApp en e-mail. In andere chats kun je alleen tekst versturen. Elk bestand staat boven het invoerveld, met een × om het te verwijderen. Via WhatsApp kun je één bestand per bericht versturen. De tekst die je typt, komt eronder. In een e-mail kun je maximaal vijf bestanden toevoegen.

Druk onder een e-mailthread op **Doorsturen** om de e-mail naar iemand anders te sturen. De e-mail wordt als een nieuwe e-mail verstuurd, niet in de thread, met de e-mail en bijlagen onder je tekst. Verwijder een bijlage met de ×.

Druk op het sterretje (**Maak een concept voor me**) om een concept te laten maken dat je kunt aanpassen. Er wordt niets verstuurd totdat je op versturen drukt. Het menu **⋮** rechtsboven bevat **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, staan daar ook **Gespreksinformatie** en **Openen in**.

Als je het venster sluit zonder te versturen, wordt je tekst bewaard voor de volgende keer. Hij verschijnt in Activiteit zoals elk bericht dat je verstuurt. Als een bericht niet kan worden verstuurd, blijft het als to-do staan. Je kunt het dan vanaf daar versturen.

**Antwoorden** wordt alleen getoond op plekken waar The Machine het antwoord kan versturen. Bij meetings, meldingen en gedeelde berichten van teamgenoten is dat niet mogelijk.

## Werk en Privé

De tabbladen **Werk** en **Privé** tonen mensen op basis van hun type, zoals dat op hun pagina staat. De keuze die jij maakt (**Bewerken**) gaat voor. Anders zijn je Family en Friends, en familie of vrienden voor jou (een vrouw, een vader), privécontacten, ongeacht vanaf welk adres ze schrijven. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Kies **Nieuwe persoon** bovenaan Personen, of **+** in de bovenbalk op een telefoon. Vul een naam in, en eventueel een e-mailadres en organisatie. Als iemand met die gegevens al in je Graph staat, toont het formulier die persoon als eerste, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt, blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan hun pagina kun je hun naam, functie, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen wijzigen, en aangeven wat voor relatie je met die persoon hebt en of het om Werk of Privé gaat. Het veld **Notities** is voor alles wat je wilt onthouden. Notities blijven staan na samenvoegen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** laat je alles zoals het was.

Je wijzigingen blijven bewaard, ook als de gegevens opnieuw worden opgezocht en na **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Als je de naam wist, wordt de naam uit hun berichten weer ingevuld.

Klik op de foto om die te wijzigen: kies **Afbeelding uploaden**, selecteer een foto die voor die persoon is gevonden of kies **Foto verwijderen**. Snijd de foto bij voordat je hem opslaat: versleep de foto in de cirkel en zoom in of uit met de schuifregelaar, het muiswiel of een knijpbeweging. Zoom uit totdat de hele foto past. Grote telefoonfoto's worden voor je verkleind en rechtop gezet. Met **Opslaan** wordt de nieuwe foto overal bijgewerkt. De foto blijft op je Machine staan.

## Twee personen samenvoegen

Als twee personen mogelijk dezelfde zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Personen staat hoeveel mogelijke dubbele personen er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief al hun berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze voorgoed apart. Je antwoord wordt even bij het paar getoond, waarna het paar uit de lijst verdwijnt. De lijst verdwijnt zodra er niets meer te controleren is.

Iemand met een adres dat alleen lijkt op dat van iemand die je kent, zoals acme-corp.example tegenover acmecorp.example, wordt nooit als dezelfde persoon voorgesteld. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om twee personen van verschillende domeinen samen te voegen, omdat iedereen die naam kan gebruiken. Twee adressen op verschillende domeinen worden alleen voorgesteld als er nog iets anders is dat ze aan elkaar koppelt, zoals dezelfde personen of een klein project. Bij alleen een voornaam ("Sam" en "Sam Lee") is er meer nodig: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt met een adres dat niet van jou is, wordt nooit als dezelfde persoon voorgesteld. Voeg in plaats daarvan je andere adressen toe via **Instellingen**, [Je adressen](settings.md#your-addresses).

Als alleen de voornaam overeenkomt bij verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als ze hetzelfde telefoonnummer of LinkedIn-profiel hebben.

Als alleen de voornaam overeenkomt bij een meeting die vanuit een chat is aangemaakt, of als het adres van iemand is die je al kende en alleen de persoon in de chat zegt dat het adres van hen is, wordt het je gevraagd. The Machine opent nooit een link om dit te controleren.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit samengevoegd met de personen die via dat adres schrijven. Een werkcontact van buiten je bedrijf en een privéchat met alleen een naam als overeenkomst worden niet automatisch samengevoegd. Ze worden als vraag weergegeven.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je met **Niet dezelfde** hebt gemarkeerd. Met **Ongedaan maken** maak je ze direct weer ongedaan.

Wil je zelf twee personen samenvoegen, open dan een van hun pagina's en kies **⋯**, **Zelfde persoon als…** en de andere persoon. Op de pagina van de samengevoegde persoon staat onder **Samengevoegd vanuit** waarom de personen zijn samengevoegd. Met **Ongedaan maken** maak je de samenvoeging weer ongedaan.

## Iemand definitief verwijderen

Open op hun pagina het menu ⋯ en kies **Definitief verwijderen…**. Kies daarna **Verwijderen**. Hiermee verwijder je die persoon en alles wat je Machine over hen weet: hun vermelding, adressen, opgezochte gegevens, berichten die alleen tussen jullie twee zijn uitgewisseld en notities over die persoon.

To-do's waarbij die persoon betrokken is, blijven staan, maar hun naam wordt eruit verwijderd. Ze worden niet opnieuw toegevoegd, ook niet via een import of een Facebook-verjaardagsto-do met hun naam of adres. Dit kun je niet ongedaan maken.

## Teruggestuurd

Als een e-mail aan iemand wordt teruggestuurd, staat **Teruggestuurd** bij hun adres, met de datum. Een ander adres van die persoon komt bovenaan te staan. Nieuwe concepten worden nooit naar het teruggestuurde adres verstuurd als er een ander adres bekend is. Is dit het enige adres, dan waarschuwt het verzendscherm je, maar kun je de e-mail nog steeds versturen.

Een e-mail telt als teruggestuurd als de mailserver zegt dat het adres niet bestaat, of na drie tijdelijke fouten binnen een week. De melding verdwijnt als die persoon weer vanaf dat adres schrijft, of als een e-mail naar dat adres wordt bezorgd.

## Functie en foto

Bij mensen met een bedrijfsadres worden hun functie, foto, LinkedIn en stad opgezocht, zoals bij [organisatiegegevens](organization-data.md). Op een gehoste Machine worden alleen hun naam en bedrijfsdomein gebruikt voor de zoekopdracht. Voor een foto krijgt Gravatar een hash van hun werkadres, nooit het adres zelf. Schakel dit uit via **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Daarmee wordt ook [het web doorzoeken vóór een eerste meeting](calendar.md#ready-for-your-meetings) uitgeschakeld.

Met die instelling wordt ook het lezen van websites vóór een eerste meeting en het doorzoeken van het web uitgeschakeld (zie [Klaar voor je meetings](calendar.md#ready-for-your-meetings)).

Als er gegevens zijn gevonden, toont hun pagina ook hun beschrijving, sinds wanneer ze hun huidige functie hebben en de twee functies daarvoor. Ook voorbereidingen gebruiken deze gegevens. De beschrijving wordt alleen gebruikt als iemand geen eigen bio heeft.

Je contacten worden aangevuld met gegevens die al zijn gelezen: een functie, telefoonnummer en tijdzone van Slack; een bio en locatie van X; een kopregel en foto van LinkedIn; functies van Google Contacts en Salesflare; en een contactfoto van Salesflare als Salesflare die zelf heeft opgeslagen. Beweeg de aanwijzer over de regel onder hun naam om te zien waar de informatie vandaan komt.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functies en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- en Telegram-foto's komen binnen via je WhatsApp-synchronisatie en je Telegram-chatskoppeling: maximaal 50 per dag van elk, alleen voor mensen die al in je Graph staan. Er wordt niets naar hen verstuurd. Als je iemand zonder foto opslaat via een Facebook-verjaardagsimport, wordt hun profielfoto toegevoegd ([Routines](routines.md)). Alles blijft op je Machine staan.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld bij het gedeelde profiel van die persoon. Foto's van Google Contacts, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je naar jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Bij een import wordt je eigen regel overgeslagen.

Onder Over jou staan je adressen en de bron van elk adres. Je wijzigt ze via **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens naar een teamgenoot of vriend te sturen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor jou is

Rollen die je Machine in je berichten herkent, staan op hun pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een functietitel. Als iemand zegt dat die je boekhouder of klant is, is dat niet genoeg. Ook jouw kant is nodig, zoals je eigen berichten of meetings met die persoon. Je hoeft niets te bevestigen. Klopt het niet? Met **Bewerken** op hun pagina pas je de rol aan, of kies je **⋯** bij de regel onder **Recente wijzigingen**. Je Machine leert van je wijzigingen.

## Wat je Machine over iemand weet

Feiten over iemand staan op hun pagina onder **Bekend over**. Onder **Leren** staan algemene feiten. Met **Toevoegen** voeg je een feit toe in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** pas je het direct aan.
- Met **Niet over deze persoon** maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

## Recente wijzigingen

Onder **Recente wijzigingen**, ingeklapt vlak boven de tijdlijn van een persoon, organisatie of project, staan veranderingen en nieuwe inzichten van je Machine: een rol, waar iemand werkt, de relatie tussen twee personen, een feit of een projectwijziging. Bij elke regel staan de datum en bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet? Met **⋯** pas je die meteen aan: **Bewerken**, **Verwijderen**, **Niet over deze persoon** of **Ongedaan maken** om een project terug te zetten. Er worden drie regels getoond. Met **Meer tonen** zie je de rest.

Bij iemand die je Machine vandaag heeft bijgewerkt, staat een kleine stip in de lijst Personen. Bovenaan de lijst zie je **4 personen vandaag bijgewerkt** met hun namen. Zie [The Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over die persoon, organisatie of dat project.
