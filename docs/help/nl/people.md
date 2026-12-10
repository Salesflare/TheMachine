---
title: Mensen
area: graph
summary: Iedereen met wie je contact hebt: hun pagina, samenvatting en tijdlijn, en hoe je iemand toevoegt, bewerkt, samenvoegt of verwijdert.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2622d9fafc928b59
---
Iedereen met wie je contact hebt, op volgorde van wie je het meest spreekt, op basis van je berichten en meetings. Nieuwsbrieven, ontvangstbewijzen en andere mailings voegen pas iemand toe als je terugschrijft. Ze staan onder Verborgen afzenders, onder de lijst. Met Weergeven als persoon voeg je iemand toe. Velden, tags en importeren werken voor alle drie de lijsten hetzelfde. Elke lijst heeft eigen filters: zie [The Graph](graph.md).

Een gedeelde inbox (info@, klantenservice, de naam van een winkel) telt mee voor de organisatie, niet als persoon, ook nadat je ernaar hebt geschreven.

## Pagina van iemand

Bovenaan staan hun foto, naam, titel, organisatie en plaats, met één regel over jullie contact ("Dagelijks contact · laatst contact gisteren · volgende meeting di 27 okt"). Recent contact wordt weergegeven als "zojuist", "3 uur geleden", "gisteren" of "3 dagen geleden". Ouder contact wordt als datum getoond. Beweeg de aanwijzer erover voor de exacte datum. Daaronder:

- **Contact**: hun telefoonnummers en e-mailadressen. Tik op een nummer of adres om te bellen of te schrijven, of **Kopiëren**. Hun **Verjaardag** staat hier ook, met de bron (Google Contacten, Google Calendar, Facebook, je notities of jij): zie [The Graph](graph.md#birthday).
- **Met jou**: wat ze voor je zijn, Werk- of Privécontact, en je familie of Fleet, met **Bekijk in Fleet**.
- **Ook op**: de andere plekken waar je met ze praat. **Slack** opent hun profiel in Slack of jullie nieuwste Slack-gesprek.
- **Mensen** en **Projecten** waar ze bij horen, **Open tussen jullie** (beloftes over en weer, met **Als gedaan markeren** en **Laten vallen**) en hun **Tijdlijn**.

Adressen en chats van iemand worden automatisch samengevoegd als duidelijk is dat het om één persoon gaat, bijvoorbeeld een werkadres met hun eigen adres in de cc. Dat gebeurt ook als iemand met wie je chat een gesprek boekt via de link die je stuurde, en hun bedrijf of achternaam overeenkomt.

Als een pagina de melding **Deze pagina kan niet worden geladen.** toont, tik je op **Opnieuw proberen**. Blijft de melding verschijnen, gebruik dan **Klopt er iets niet?** onderaan de pagina.

## Samenvatting

Een paar korte regels bovenaan iemands pagina: wat er is besloten, gevraagd, gepland of beloofd, met alle namen erbij. The Machine schrijft de samenvatting opnieuw als er iets nieuws is, alleen voor mensen met wie je echt contact hebt, en controleert elke regel eerst. Meestal gebeurt dat één keer per dag, en binnen een paar uur als er iets verandert in een zaak met die persoon, zoals een nieuwe deadline of een ingetrokken verzoek.

Een vage regel wordt weggelaten. Als er niets concreets te melden is, is er geen samenvatting. Elke regel linkt naar de bron. Berichten van één dag worden gegroepeerd onder één datum, met het aantal erbij, en openen samen.

**Bewerken** om het op jouw manier te verwoorden. Als er nieuws is, toont The Machine een **Voorgestelde update** met **Gebruiken** en **Mijn versie houden**. Met **Laat The Machine het schrijven** geef je de samenvatting weer uit handen.

De voorbereiding voor meetings gebruikt de samenvatting, alleen de regels van de kant van die to-do (Werk of Privé). De samenvatting blijft op je Machine. Je team ziet hem nooit.

## Tijdlijn

Elke pagina van een persoon of organisatie heeft een tijdlijn, met het nieuwste bovenaan: e-mail, meetings en hun Zoom-samenvattingen, Intercom-gesprekken (met **Openen in Intercom**), WhatsApp-, Telegram-, Slack-, LinkedIn- en X-chats, to-do's, beloftes en projectupdates. De filters bovenaan tonen één bron tegelijk. Met **Meer tonen** laad je oudere items.

Aankomende meetings staan bovenaan onder **Binnenkort**, met de eerstvolgende bovenaan. Met **Alles wat eraan komt tonen** zie je de rest. Bij een meeting staat wie erbij was, met elke persoon één keer. Bij een meeting met notities of een transcript staat **Notities** of **Transcript**. Klik erop om ze te lezen.

Je tijdlijnen zijn van jou. De Graph van je team toont alleen wat je deelinstellingen toestaan. Op een pagina toont **Team** boven de tijdlijn wat teamgenoten hebben gedeeld, met bij elk item van wie het komt. Met **Van mij** zie je alleen je eigen items.

### Antwoorden vanuit de tijdlijn

Klik op een bericht om het te lezen. Een chat waarop je kunt antwoorden, opent als chat zelf vanuit de tijdlijn, Zoeken of de Inbox, met onderaan een tekstvak. Je antwoord gaat naar dezelfde chat op LinkedIn, WhatsApp, Slack en dergelijke. Een e-mail waarop je kunt antwoorden, opent als thread, met **Antwoorden**, **Allen beantwoorden** en **Doorsturen** onder het nieuwste bericht. Je antwoord komt in die thread. **Aan** en **Onderwerp** zijn al ingevuld.

Een lange e-mailthread opent met het nieuwste bericht bovenaan en toont het eerste en laatste bericht. Klik tussen de berichten op **eerdere berichten** om de rest te zien.

Tik bovenaan een chat of e-mail, zoals in WhatsApp, op **Gespreksinformatie** voor met wie je praat, hun nummer of adres en het kanaal, **Profiel** en **Nieuwe to-do**. Daaronder staan de to-do's (**Voltooide tonen** voor afgeronde to-do's), de foto's, bestanden en links in de berichten, de personen en alle organisaties die de Graph aan hen koppelt, met hun domeinen.

Elk item opent een eigen pagina. Met Terug ga je terug naar Gespreksinformatie op de plek waar je was, en daarna naar het gesprek. Klik op de naam van een afzender in een e-mailthread om ook diens pagina te openen. Mensen die de Graph nog niet kent, worden zonder link weergegeven.

Bij een groep, kanaal of e-mail aan meerdere mensen staat de groep bovenaan onder de eigen naam (een Slack-kanaal als #naam), niet onder de naam of foto van degene die het laatst schreef. Een Telegram-groep toont daar zijn eigen foto. De informatie vermeldt iedereen die erin heeft geschreven, nieuwste eerst, gevolgd door de overige leden van WhatsApp, Telegram of Slack, op naam. Bij elk bericht staat de foto van de afzender of diens initialen.

Klik of tik in de Inbox op een rij, of druk op Enter terwijl de rij geselecteerd is, om het gesprek op dezelfde manier te openen. Op een breed scherm blijft de lijst links staan en opent het gesprek ernaast. Met Omhoog en Omlaag ga je tussen gesprekken.

Een chat ziet eruit als in een chatapp. Bovenaan staan de foto of initialen van de persoon met het pictogram van de app, hun naam en daaronder de app. Het gesprek vult het scherm, met het nieuwste bericht onderaan. Scrol omhoog voor oudere berichten. Typ in het veld onderaan. Druk op Enter of de ronde verstuurknop om te versturen, of op Shift+Enter voor een nieuwe regel. Op een telefoon maakt Enter een nieuwe regel en opent het toetsenbord pas als je op het veld tikt.

Op een telefoon opent een bericht op een eigen scherm. Tik linksboven op de pijl Terug of gebruik de Terug-knop van je telefoon om terug te gaan naar de lijst op de plek waar je was.

Een e-mailantwoord ziet eruit als in een e-mailapp. Het onderwerp staat bovenaan en de thread staat eerst, zodat je die kunt lezen. Druk eronder op **Antwoorden**, **Allen beantwoorden** of **Doorsturen** om te schrijven. Gebruik de pijl naast **Aan** voor Cc en Bcc. Verwijder iemand met diens × of typ een adres om iemand toe te voegen. Je handtekening staat onder je tekst en de e-mail waarop je antwoordt wordt eronder geciteerd, zoals in e-mailapps. Druk op **•••** om die te zien.

Druk op de paperclip om een bestand te versturen: in het WhatsApp-veld of in de werkbalk van een e-mail. Op een telefoon maakt de camera ernaast een foto. In een chat verdwijnt de camera tijdelijk terwijl je typt. Bestanden kun je versturen via WhatsApp en e-mail. Andere chats versturen alleen tekst. Elk bestand verschijnt boven het vak met een × om het te verwijderen. WhatsApp staat één bestand per bericht toe. De tekst die je typt komt eronder. Bij een e-mail kun je maximaal vijf bestanden toevoegen.

Druk onder de thread van een e-mail op **Doorsturen** om die naar iemand anders te sturen. De e-mail wordt als nieuw bericht verstuurd, niet in de thread, met de e-mail en bijlagen onder je tekst. Verwijder een bijlage met de ×.

Druk op het sterretje (**Maak een concept voor me**) om een concept te maken dat je kunt aanpassen. Er wordt niets verstuurd totdat je op de verstuurknop drukt. In het menu **⋮** rechtsboven staan **Gespreksinformatie**, **Openen in** de app (WhatsApp, Gmail en dergelijke) en **Later versturen**. Bij een bericht waarop je niet kunt antwoorden, staan daar ook **Gespreksinformatie** en **Openen in**.

Als je het venster sluit zonder te versturen, wordt je tekst bewaard voor de volgende keer. De tekst verschijnt in Activiteit, net als elk bericht dat je verstuurt. Als het bericht niet kan worden verstuurd, blijft het in een to-do staan, zodat je het daar kunt versturen.

**Antwoorden** wordt alleen getoond als The Machine het antwoord kan versturen. Bij meetings, meldingen en gedeelde berichten van teamgenoten is dat niet mogelijk.

## Werk en Privé

De tabbladen **Werk** en **Privé** tonen mensen op basis van hun type, dat op hun pagina staat. Je eigen keuze (**Bewerken**) gaat voor. Anders vallen je familie en vrienden, en familie of vrienden van jou (een vrouw, een vader), onder Privé, ongeacht vanaf welk adres ze schrijven. Je team krijgt je privécontacten nooit te zien.

## Iemand toevoegen

Met **Nieuwe persoon** bovenaan Mensen of **+** in de bovenbalk op een telefoon voeg je iemand toe. Vul een naam in, en ook een e-mailadres en organisatie als je die weet. Als er al iemand in je Graph staat die erop lijkt, toont het formulier die persoon eerst, zodat je die pagina kunt openen. Met **Toevoegen** open je de nieuwe pagina.

Iemand die je toevoegt, blijft staan, ook als er nog geen berichten zijn. Het eerste bericht wordt aan die persoon gekoppeld.

## Iemand bewerken

Met **Bewerken** bovenaan hun pagina wijzig je hun naam, titel, organisatie, locatie, LinkedIn, telefoonnummers en e-mailadressen, wat ze voor je zijn en of het een werk- of privécontact is. Het veld **Notities** is voor alles wat je wilt onthouden. Notities blijven staan na het samenvoegen. Met **Opslaan** bewaar je de wijzigingen. Met **Annuleren** maak je ze ongedaan.

Je wijzigingen blijven staan, ook wanneer hun gegevens opnieuw worden opgezocht en na **Samenvoegen** en **Ongedaan maken**. Maak een veld leeg om de opgezochte waarde weer te gebruiken. Maak de naam leeg om de naam uit hun berichten terug te zetten.

Klik op hun foto om die te wijzigen: **Afbeelding uploaden**, een gevonden foto kiezen of **Foto verwijderen**. De foto blijft op je Machine.

## Twee personen samenvoegen

Als twee personen mogelijk dezelfde zijn, vraagt hun pagina of het om dezelfde persoon gaat. Bovenaan Mensen staat hoeveel mogelijke dubbels er zijn. Met **Nakijken** open je ze onder **Zelfde persoon?**. Met **Samenvoegen** voeg je ze samen, inclusief al hun berichten, notities, rollen en projecten. Met **Niet dezelfde** houd je ze voorgoed apart. Je keuze wordt even bij het paar getoond, waarna het uit de lijst verdwijnt. De lijst verdwijnt zodra er niets meer te controleren is.

Iemand met een adres dat alleen lijkt op dat van een bekende, zoals acme-corp.example in plaats van acmecorp.example, wordt nooit voorgesteld als dezelfde persoon. Alleen jij kunt die persoon een rol geven.

Een naam alleen is nooit genoeg om mensen op twee verschillende domeinen samen te voegen, want iedereen kan een naam invullen. Twee adressen op verschillende domeinen worden alleen voorgesteld als er nog iets anders overeenkomt, zoals dezelfde mensen of een klein project. Bij alleen een voornaam, zoals "Sam" en "Sam Lee", moet er meer overeenkomen: hetzelfde bedrijf, telefoonnummer of LinkedIn-profiel.

Iemand die jouw naam gebruikt met een adres dat niet van jou is, wordt nooit voorgesteld. Voeg in plaats daarvan je andere adressen toe onder Instellingen, [Je adressen](settings.md#your-addresses).

Als alleen een voornaam overeenkomt op verschillende domeinen, zoals "Sam" en "Sam Lee", worden ze alleen voorgesteld als ook het telefoonnummer of LinkedIn-profiel overeenkomt.

Als alleen een voornaam overeenkomt bij een meeting die vanuit een chat is aangemaakt, of als het adres is van iemand die je al kende en alleen de persoon in de chat zegt dat het hun adres is, wordt het je gevraagd. The Machine opent nooit een link om dit uit te zoeken.

Een gedeeld adres, zoals info@ of een mailinglijst, wordt nooit samengevoegd met de mensen die er via schrijven. Een werkcontact buiten je bedrijf en een privéchat met alleen een naam als overeenkomst worden niet automatisch samengevoegd. Ze worden ter controle getoond.

Met **Alles samenvoegen** voeg je alle paren in de lijst tegelijk samen, behalve de paren die je op **Niet dezelfde** hebt gezet. Met **Ongedaan maken** direct daarna splits je ze allemaal weer.

Wil je zelf twee personen samenvoegen, open dan een van hen en kies **⋯**, **Zelfde persoon als…** en de andere persoon. Op de pagina van een samengevoegde persoon staat onder **Samengevoegd vanuit** waarom de personen zijn samengevoegd, met **Ongedaan maken** om ze weer te splitsen.

## Iemand definitief verwijderen

Open op hun pagina het menu ⋯ en kies **Definitief verwijderen…** en daarna **Verwijderen**. Hiermee verwijder je die persoon en wat je Machine over hen weet: hun vermelding, adressen, opgezochte gegevens, berichten die alleen tussen jullie zijn uitgewisseld en notities over hen.

To-do's waarbij ze betrokken zijn, blijven staan, maar hun naam wordt verwijderd. Ze worden niet opnieuw toegevoegd, ook niet via een import of een Facebook-verjaardagsto-do met hun naam of adres. Dit kun je niet ongedaan maken.

## Niet bezorgd

Als een e-mail aan iemand niet wordt bezorgd, staat **Niet bezorgd** bij hun adres, met de datum. Een ander adres van die persoon staat erboven. Nieuwe concepten worden nooit naar dit adres verstuurd als er een ander adres bekend is. Is dit het enige adres, dan waarschuwt het verzendvenster je, maar je kunt de e-mail nog steeds versturen.

Een mislukte bezorging wordt geregistreerd als de mailserver zegt dat het adres niet bestaat, of na 3 tijdelijke fouten binnen een week. De melding verdwijnt als die persoon weer vanaf dat adres schrijft of als een e-mail naar dat adres wel wordt bezorgd.

## Functietitel en foto

Bij mensen met een bedrijfsadres worden hun functietitel, foto, LinkedIn en stad opgezocht, zoals bij [organisatiegegevens](organization-data.md). Bij een gehoste Machine worden alleen hun naam en bedrijfsdomein opgezocht. Gravatar ontvangt voor een foto een hash van hun werkadres, nooit het adres zelf. Zet dit uit in **Instellingen**, onder Beveiliging: **Werkcontacten opzoeken**.

Hiermee wordt ook het [web zoeken vóór een eerste meeting](calendar.md#ready-for-your-meetings) uitgeschakeld.

Met deze instelling schakel je ook het lezen van websites vóór een eerste meeting en het zoeken op internet uit (zie [Klaar voor je meetings](calendar.md#ready-for-your-meetings)).

Als hun gegevens zijn gevonden, toont hun pagina ook hun tekst over zichzelf, hoelang ze hun huidige functie hebben en hun twee vorige functies. Ook meetingvoorbereidingen gebruiken deze gegevens. De tekst over zichzelf wordt alleen gebruikt als ze geen eigen bio hebben.

Je contacten worden aangevuld met gegevens die ze al hebben gedeeld: een titel, telefoonnummer en tijdzone uit Slack, een bio en plaats uit X, een kopregel en foto uit LinkedIn, functietitels uit Google Contacten en Salesflare, en een contactfoto uit Salesflare als Salesflare die zelf bewaart. Beweeg de aanwijzer over de regel onder hun naam om te zien waar de gegevens vandaan komen.

Outlook voegt foto's toe van collega's bij je organisatie en van je Outlook-contacten, plus de functietitels en bedrijven van je contacten ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- en Telegram-foto's komen binnen via je WhatsApp-synchronisatie en je Telegram-chatkoppeling: maximaal 50 per dag per app, alleen voor mensen die al in je Graph staan. Er wordt niets naar hen verstuurd. Een Facebook-verjaardagenimport voegt de profielfoto toe van iemand zonder foto wanneer je die opslaat ([Routines](routines.md)). Alles blijft op je Machine.

In de [Team-Graph](team-graph.md) van een Werk-Fleet wordt een kleine kopie van een werkfoto gedeeld met iemands gedeelde profiel. Foto's uit Google Contacten, WhatsApp, Telegram of Facebook, en foto's die je hebt gewijzigd of verwijderd, worden nooit gedeeld.

## Over jou

Je eigen adressen en telefoonnummers, ook aliassen, zijn altijd van jou en nooit van iemand in je Graph. Als je naar jezelf zoekt of iemand toevoegt met een van je adressen, wordt **Over jou** geopend. Bij een import wordt je eigen rij overgeslagen.

Over jou toont je adressen en waar ze vandaan komen. Wijzig ze in **Instellingen**, onder Account. Kies **Mijn contactgegevens delen** om je eigen contactgegevens naar een teamgenoot of vriend te sturen. Zie [Een contact delen](share-contact.md).

## Wat iemand voor je is

Rollen die je Machine in je berichten herkent, staan op hun pagina onder **Voor jou**, met alleen de woorden die de rol aangeven, zoals een titel. Alleen zeggen dat iemand je boekhouder of klant is, is niet genoeg. Daarvoor is ook informatie van jouw kant nodig, zoals je eigen berichten of meetings met die persoon. Je hoeft daar niet op te wachten. Klopt het niet? Pas het aan met **Bewerken** op hun pagina of met **⋯** op de regel onder **Recente wijzigingen**. The Machine leert van je wijzigingen.

## Wat The Machine over iemand weet

Feiten over iemand staan op hun pagina onder **Bekend over**. Onder Leren staan de algemene feiten. Met **Toevoegen** voeg je er zelf een toe, in je eigen woorden. Elk feit heeft een menu:

- Met **Bewerken** pas je het direct aan.
- Met **Niet over** die persoon maak je er weer een algemeen feit van, onder **Leren**, **Feiten**.
- Met **Verwijderen** verwijder je het overal.

## Recente wijzigingen

**Recente wijzigingen**, ingeklapt net boven de tijdlijn van een persoon, organisatie of project, toont wat je Machine over hen heeft gewijzigd of geleerd: een rol, waar iemand werkt, hoe twee mensen verwant zijn, een feit of een projectupdate. Elke regel toont de datum en de bron. Tik op de bron om het bericht te lezen.

Klopt een regel niet? Met **⋯** pas je die direct aan: **Bewerken**, **Verwijderen**, **Niet over** die persoon of **Ongedaan maken** om een project terug te zetten naar de vorige status. Er worden drie regels getoond. Met **Meer tonen** zie je de rest.

Bij iemand die je Machine vandaag heeft bijgewerkt, staat een kleine stip in de lijst Mensen. Bovenaan de lijst worden ze vermeld onder **Vandaag 4 mensen bijgewerkt**. Zie [The Graph](graph.md).

## Een to-do over iemand

Met **Nieuwe to-do** in het menu **⋯** van een persoon, organisatie of project maak je een to-do over die persoon, organisatie of dat project.
