---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de eigen browser van je Machine, waar je bent ingelogd. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 36d0692b0a6698c9
---
## Wat er wordt gelezen

Je LinkedIn-berichten. Je Machine leest ze af en toe tijdens je wakkere uren in zijn eigen browser, waar je bent ingelogd. Hij markeert niets als gelezen. Ook antwoorden in gesprekken die je hebt gearchiveerd en berichtverzoeken komen binnen. Spam blijft buiten beeld.

Als je Machine eerst een LinkedIn-bericht ontvangt via [Android-meldingen](android.md), kan hij LinkedIn tijdens je wakkere uren eerder controleren. Per account doet hij maximaal één extra controle per vijf minuten. Als de browser bezet is, probeert hij het even later opnieuw. Het volledige bericht vervangt het voorbeeld in de [Inbox](inbox.md).

In de [Inbox](inbox.md) geeft **Gelezen** aan dat LinkedIn het laatste bericht als gelezen heeft gemeld. Je Machine gebruikt alleen leesbevestigingen die LinkedIn tijdens de normale synchronisatie doorgeeft. Als LinkedIn geen leesbevestiging deelt, verschijnt er geen markering **Gelezen**.

## Functies en bedrijven

Je Machine houdt ook de functies en bedrijven van je LinkedIn-connecties up-to-date bij mensen die al in je Graph staan, op basis van je connectielijst. Hij opent hun profielen niet en voegt geen nieuwe mensen toe. Als iemands functie of bedrijf verandert, zie je dat op de tijdlijn, bijvoorbeeld: "Nu Head of Sales bij Acme, was Sales Lead bij Acme".

De functie komt uit hun kopregel, zoals "Head of Sales bij Acme" of "VP Sales and Strategy", nooit uit een slogan. Je Machine vindt mensen via hun profiellink of op basis van hun naam en bedrijf. Zonder bedrijf om mee te vergelijken is een volledige naam die maar één persoon in je Graph heeft genoeg. Op hun pagina zie je ook hoelang je al met ze verbonden bent.

Je Machine leest heel langzaam: één pagina tegelijk, met minuten ertussen, een paar dozijn pagina's per dag en alleen overdag. Voor ongeveer 3.000 connecties zijn zo'n vier dagen nodig. Als LinkedIn bezwaar maakt, stopt hij tot de volgende dag.

## Wat je Machine kan versturen

Een antwoord in de [Inbox](inbox.md) of een bericht dat je goedkeurt op een to-do. Een antwoord wordt verstuurd zodra je op **Versturen** drukt, zowel vanuit de Inbox als vanuit een to-do. Antwoorden worden op volgorde verstuurd via de browser van je Machine, waar je bent ingelogd. Antwoorden kunnen op de achtergrond een browsertab hergebruiken terwijl je Machine oudere berichten leest. Als LinkedIn een antwoord niet bevestigt, controleert je Machine of het is verstuurd, zonder het opnieuw te versturen.

Als een concept aan een profiel is gericht, bevat het verzendvoorbeeld een link naar de openbare gebruikersnaam van de ontvanger. Als die gebruikersnaam onbekend is, staat er **LinkedIn-profiel**.

De LinkedIn-welkomstberichten hieronder volgen hun eigen schema nadat je de teksten hebt goedgekeurd.

LinkedIn biedt geen officiële manier om dit te doen. Berichten lezen en af en toe een bericht versturen dat je hebt goedgekeurd, veroorzaakt zeer waarschijnlijk geen problemen. Massaal of automatisch versturen kan ertoe leiden dat een account wordt geblokkeerd.

Reacties verschijnen bij het bericht waar ze bij horen. Beweeg de muisaanwijzer over een bericht of houd het ingedrukt om vanuit je gekoppelde LinkedIn-account te reageren. Kies dezelfde emoji opnieuw om de reactie te verwijderen.

## LinkedIn-welkomstberichten

Nog niet beschikbaar op elke Machine. Met deze functie verwelkomt je Machine mensen die door een van je connecties worden toegevoegd, zoals een aanmeldingsstap in Zapier: eerst een connectieverzoek met een notitie, daarna een bericht 2 uur nadat ze het verzoek accepteren en nog een bericht 3 dagen later.

1. Open op de LinkedIn-kaart onder **Koppelingen** **LinkedIn-welkomstberichten** en druk op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet `first_name` tussen accolades in een van de drie vakken om de voornaam van de persoon in te voegen. De teller voor de notitie schat de lengte op basis van een lange voornaam.
3. Stel de dagelijkse limiet voor uitnodigingen in. Kies onder **Voegt mensen toe** de sleutel waarmee mensen worden toegevoegd. Heb je geen sleutel met lees- en bewerkingsrechten? Volg dan **Sleutel toevoegen** naar **Instellingen** en **Apps**.
4. Druk op **Goedkeuren en inschakelen**.

Daarna verstuurt je Machine deze berichten vanzelf tijdens je werkuren. Hij slaat mensen over met wie je al verbonden bent of die je al hebt uitgenodigd. Hij stopt voor iemand zodra diegene je schrijft of als het profiel een andere naam heeft. Elke uitnodiging en elk bericht staat in Activiteit.

Als je een tekst wijzigt, wordt de reeks gepauzeerd totdat je de tekst opnieuw goedkeurt. Voorzichtigheid pauzeert de reeks ook. Dat gebeurt eveneens als LinkedIn je Machine uitlogt of om een beveiligingscontrole vraagt. **LinkedIn-welkomstberichten** op de kaart geeft dan aan dat je iets moet doen en waarom. Je kunt de reeks ook **Pauzeren** of **Stoppen**.

De sleutel start de reeks voor iemand met de tool `start_linkedin_welcome`, met de waarden `name` en `linkedin_url`.

## LinkedIn-reeksen

Nog niet beschikbaar op elke Machine. Waar deze functie beschikbaar is, wordt de bovenstaande LinkedIn-welkomstreeks een van je reeksen, met de teksten, mensen en goedkeuring zoals die waren. Een reeks verstuurt de stappen die je hebt goedgekeurd vanzelf naar iedereen die je toevoegt, binnen de ingestelde limieten.

Open op de LinkedIn-kaart onder **Koppelingen** **LinkedIn-reeksen**. Ingeklapt zie je hoeveel reeksen actief of gepauzeerd zijn en wanneer het volgende bericht wordt verstuurd. De lijst wordt vanzelf geopend als een reeks je aandacht nodig heeft. Anders blijft hij zoals je hem hebt achtergelaten.

Druk op **Nieuwe reeks** en kies een van de drie opties:

- **Bestaande connecties een bericht sturen (2 berichten)**: eerst een bericht en later een tweede.
- **Connectieverzoek of bericht sturen, bedanken na acceptatie**: een stap **Bericht of uitnodiging**, gevolgd door een bedankje binnen een uur nadat ze je verzoek accepteren.
- **Nieuwe aanmeldingen verwelkomen**: de LinkedIn-welkomstberichten.

Elke stap is een uitnodiging, een connectieverzoek met een optionele notitie of een bericht. Een stap **Bericht of uitnodiging** heeft één tekst: voor iemand met wie je verbonden bent, wordt die als bericht verstuurd. Voor iemand anders wordt die de notitie bij het connectieverzoek. De teller eronder laat daarom zien hoeveel ruimte er is voor de notitie. Bij het versturen wordt bepaald welke versie wordt gebruikt. Als iemand tijdens het wachten een connectie met je is geworden, krijgt diegene het bericht.

Een stap die volgt op acceptatie, wordt direct daarna uitgevoerd. Elke andere stap kan naar iedereen gaan, alleen naar connecties of alleen naar mensen met wie je niet verbonden bent. Je kunt instellen dat die meteen wordt uitgevoerd, na een aantal minuten, uren of dagen, of na acceptatie. Voeg stappen toe, verwijder ze of wijzig de volgorde.

Zet `first_name`, `name`, `company` of `personal_line` tussen accolades om ze in te vullen. Iemand voor wie een waarde niet bekend is, wordt overgeslagen. De reden staat in de lijst.

Druk op **Goedkeuren en inschakelen**. De reeks wordt eerst opgeslagen. Als er iets is waardoor hij niet kan worden ingeschakeld, laat het venster zien wat je moet aanpassen en bij welk veld. Je teksten blijven opgeslagen. Een tijdelijke aanduiding moet accolades hebben: `first_name` zonder accolades zou als dat woord worden verstuurd en wordt daarom niet geaccepteerd. Als je het venster sluit terwijl er niet-opgeslagen wijzigingen zijn, wordt eerst om bevestiging gevraagd.

Als je een tekst of stap wijzigt, wordt de reeks gepauzeerd totdat je hem opnieuw goedkeurt.

Een limiet die hoger is dan de limiet van je account, wordt niet geaccepteerd. Verhoog de limiet eerst via **Limieten** op de LinkedIn-kaart.

Druk onder **Mensen** op **Mensen toevoegen** en plak LinkedIn-profiellinks, één per regel. Je kunt ook **Een CSV uploaden** met per regel een link, naam en bedrijf. Je kunt maximaal 500 mensen tegelijk toevoegen. De lijst toont de stap en status van elke persoon. Met **Stoppen** beëindig je de reeks voor iemand. Met **Verwijderen** haal je iemand eruit.

In de lijst staat wanneer een stap is overgeslagen omdat de voorwaarde niet van toepassing was, bijvoorbeeld "Stap 1 overgeslagen: niet verbonden". Er is dan niets verstuurd. Als iemand meteen een persoonlijke regel nodig heeft maar die ontbreekt, verschijnt **Geen persoonlijke regel: voeg er een toe om te versturen**.

De reeks voor iemand stopt als diegene je schrijft, al is uitgenodigd, niet kan worden gevonden of een andere naam op het profiel heeft, of als je op **Stoppen** drukt.

Een korte versie van een voornaam telt als dezelfde naam, zoals Alex voor Alexander of Bob voor Robert. In berichten wordt de naam gebruikt waarmee iemand is toegevoegd. Als de reeks voor iemand is gestopt omdat het profiel een andere naam heeft, voeg die persoon dan opnieuw toe met de naam op het profiel. De reeks gaat verder vanaf het punt waarop hij stopte. Er wordt niets opnieuw verstuurd.

### Een persoonlijke regel

Zet `personal_line` tussen accolades in een uitnodigingsnotitie of bericht om voor elke persoon iets anders te schrijven. Onder de notitie zie je in het venster hoeveel tekens er nog over zijn.

Degene die de persoon toevoegt, schrijft de regel: jij, in een CSV met de koptekst `link,name,company,personal_line`, of een sleutel, voor elke persoon. Je keurt de teksten eromheen één keer goed. De regel zelf wordt verstuurd zoals die is geschreven, zonder aparte goedkeuring.

Onder **Mensen** zie je de berichten voor elke persoon zoals ze worden verstuurd, met hun regel vetgedrukt. Eerst zie je wie als eerste een regel nodig heeft, daarna wie aan de beurt is. Druk verderop op **Berichten weergeven**. Met **Regel bewerken** wijzig je de regel totdat die is verstuurd. De reeks blijft ondertussen actief. Met **Stoppen** beëindig je de reeks voor die persoon. Iemand zonder regel wordt overgeslagen. Druk op **Regel schrijven** om verder te gaan. Activiteit laat zien wat er is verstuurd.

Een regel is één regel platte tekst van maximaal 300 tekens, zonder tijdelijke aanduidingen of links. In een uitnodigingsnotitie moet de regel samen met de rest binnen LinkedIns limiet van 200 tekens passen. Dat wordt gecontroleerd wanneer je de regel toevoegt.

### Limieten en verzendtijden

De **Limieten** in de lijst met reeksen gelden voor je hele LinkedIn-account, voor alle reeksen samen. Antwoorden in de Inbox tellen ook mee:

- Connectieverzoeken: 20 per dag, 5 per uur
- Berichten: 50 per dag, 10 per uur

Elke reeks heeft daarnaast een eigen dagelijkse en uurlijkse limiet voor nieuwe mensen, nooit hoger dan de limiet van het account.

Een reeks verstuurt berichten tijdens de ingestelde verzendtijden. Standaard zijn dat je werkuren, tenzij je andere tijden kiest. De berichten worden gelijkmatig over die uren verspreid, zodat ze nooit in korte tijd achter elkaar worden verstuurd. Ook een stap die meteen moet worden uitgevoerd, wacht op die uren. Buiten die uren staat er bij een persoon "Wordt verstuurd om 09:00". Als een limiet is bereikt, staat er "Wacht op de uurlimiet" of "Wacht op de limiet van morgen". Er wordt niets overgeslagen. Elke reeks toont wanneer het volgende bericht gepland staat.

### Mensen toevoegen met je API-sleutel

Zapier, Make of je eigen script kan mensen toevoegen met een sleutel met lees- en bewerkingsrechten. Druk in de reeks onder **Wie mensen kan toevoegen** op **Nieuwe sleutel**. Er wordt een sleutel met lees- en bewerkingsrechten gemaakt, genoemd naar de reeks en een jaar geldig. De sleutel wordt aangevinkt. Kopieer hem meteen: hij wordt maar één keer getoond. Sla de wijzigingen op, of keur de reeks opnieuw goed als die actief is. Een sleutel die je hebt gemaakt onder **Instellingen** en **Apps**, staat ook in dezelfde lijst. Verstuur daarna één verzoek per persoon:

- `POST` naar het `/mcp`-adres van je Machine, met de header `Authorization: Bearer` en je sleutel, en `Content-Type: application/json`.
- De inhoud: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` en `personal_line` zijn optioneel. Laat `personal_line` weg als de teksten die waarde niet gebruiken. Als ze die wel gebruiken, wordt iemand zonder waarde overgeslagen en vermeldt het antwoord dat.
- Iemand twee keer toevoegen verandert niets, ook de persoonlijke regel niet.
- Met een sleutel kun je maximaal 500 mensen per dag toevoegen. Mensen die al in de reeks staan, tellen niet mee. Daarna vermeldt het antwoord wanneer je weer mensen kunt toevoegen.

`list_linkedin_sequences` geeft de namen van je reeksen en `needs_personal_line` geeft die van de reeksen waarvan de teksten die waarde gebruiken. Een gekoppelde AI in Ask kan dezelfde twee tools gebruiken. AI's die met lees- en bewerkingsrechten zijn gekoppeld, zoals ChatGPT of Claude, staan ook onder **Wie mensen kan toevoegen**. Als je ze aanvinkt, kunnen ze op dezelfde manier mensen toevoegen.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies LinkedIn.
2. Kies **Werk** (met het bijbehorende bedrijf) of **Privé** en druk op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in via de browser van je Machine. Je Machine wordt vanzelf gekoppeld zodra je bent ingelogd.

Op een gehoste Machine werkt je installatiepagina op app.themachine.computer/setup ook. Ga naar **Meer bronnen**, open LinkedIn en log in wanneer daarom wordt gevraagd. Druk daarna op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, lees dan [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

De eerste keer dat je Machine inlogt, stuurt LinkedIn vaak een code per e-mail. Typ die in het inlogvenster onder **Code** en druk op **Inloggen**. De pagina blijft staan terwijl je typt.

Als LinkedIn teruggaat naar het begin of er na twee minuten niets gebeurt, wacht dan een minuut en druk op **Opnieuw proberen**. Als LinkedIn een robotcontrole toont, rond die dan af in de browser van je Machine.

## Loskoppelen

- In het dashboard: open **Koppelingen**, open LinkedIn en kies **Details** en daarna **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast LinkedIn drukken op je installatiepagina.

## Uitloggen op LinkedIn

Open in LinkedIn Instellingen, Aanmelden en beveiliging, Waar je bent aangemeld en log de sessie van de browser van je Machine uit.
