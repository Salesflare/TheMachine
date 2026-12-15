---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de eigen browser van je Machine, waar je bent ingelogd. Je Machine antwoordt pas nadat je dat hebt goedgekeurd.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 872f6de61a76c8b5
---
## Wat er wordt gelezen

Je LinkedIn-berichten. Je Machine leest ze af en toe overdag in zijn eigen browser, waar je bent ingelogd. Hij markeert niets als gelezen. Ook antwoorden in gearchiveerde gesprekken en berichtverzoeken komen binnen. Spam blijft buiten beeld.

In de [Inbox](inbox.md) geeft **Gelezen** aan welk laatste bericht LinkedIn als gelezen meldt. Je Machine gebruikt alleen leesbevestigingen die LinkedIn tijdens de normale synchronisatie doorgeeft. Als LinkedIn geen bevestiging doorgeeft, verschijnt er geen markering **Gelezen**.

## Functies en bedrijven

Je Machine houdt ook de functies en bedrijven van je LinkedIn-connecties in je Connections-lijst bij voor mensen die al in je Graph staan. Hij bekijkt hun profielen niet en voegt geen nieuwe mensen toe. Als iemands functie of bedrijf verandert, zie je dat in de tijdlijn, bijvoorbeeld: "Nu hoofd Verkoop bij Acme, was verkoopmanager bij Acme".

De functie komt uit de kopregel van iemands profiel, zoals "Hoofd Verkoop bij Acme" of "VP Verkoop en Strategie", en nooit uit een slogan. Je Machine vindt iemand via de profiellink, of via de naam en het bedrijf. Als er geen bedrijf is om te vergelijken, is een volledige naam genoeg als die maar bij één persoon in je Graph hoort. Op de profielpagina staat ook hoelang je al verbonden bent.

Je Machine leest heel langzaam: één pagina tegelijk, met minuten ertussen, een paar dozijn pagina's per dag en alleen overdag. Zo'n 3.000 connecties doornemen duurt ongeveer vier dagen. Als LinkedIn bezwaar maakt, stopt hij tot de volgende dag.

## Wat je Machine kan versturen

Een antwoord in de [Inbox](inbox.md), of een bericht dat je goedkeurt bij een to-do. Een antwoord wordt verstuurd zodra je op **Versturen** drukt, vanuit de Inbox of een to-do. Antwoorden worden op volgorde verstuurd met de browser van je Machine, waar je bent ingelogd. Je Machine kan daarvoor op de achtergrond een tabblad hergebruiken terwijl hij oudere berichten leest. Als LinkedIn een antwoord niet bevestigt, controleert je Machine of het is verstuurd zonder het nog een keer te versturen.

Als een concept voor een profiel bedoeld is, bevat het verzendvoorbeeld een link naar de openbare gebruikersnaam van de ontvanger, of de melding **LinkedIn-profiel** als de gebruikersnaam onbekend is.

De LinkedIn-welkomstberichten hieronder worden volgens hun eigen schema verstuurd nadat je de teksten hebt goedgekeurd.

LinkedIn biedt hier geen officiële manier voor. Lezen en af en toe een bericht versturen dat je hebt goedgekeurd, levert waarschijnlijk geen problemen op. Massaal of automatisch berichten versturen kan ervoor zorgen dat een account wordt geblokkeerd.

Reacties verschijnen bij het bericht waarop ze zijn geplaatst. Gebruik LinkedIn zelf om op een bericht te reageren. Deze koppeling kan geen reacties versturen.

## LinkedIn-welkomstberichten

Nog niet beschikbaar op alle Machines. Met deze functie verwelkomt je Machine mensen die door een van je connecties zijn toegevoegd, zoals een aanmeldstap in Zapier: eerst een connectieverzoek met een notitie, dan twee uur nadat ze het verzoek accepteren een bericht, en drie dagen later nog een.

1. Open op de LinkedIn-kaart in **Koppelingen** **LinkedIn-welkomstberichten** en druk op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet in een van de drie tekstvelden `first_name` tussen accolades om de voornaam van iemand in te voegen. De teller voor de notitie schat de lengte met een lange voornaam.
3. Stel de dagelijkse limiet voor uitnodigingen in. Kies onder **Voegt mensen toe** de sleutel waarmee mensen worden toegevoegd. Heb je geen sleutel met lees- en bewerkingsrechten, volg dan **Sleutel toevoegen** naar **Instellingen** en **Apps**.
4. Druk op **Goedkeuren en inschakelen**.

Vanaf dat moment verstuurt je Machine deze berichten automatisch tijdens je werkuren. Hij slaat mensen over met wie je al verbonden bent of die je al hebt uitgenodigd. Als iemand je een bericht stuurt of een andere naam op zijn profiel heeft, stopt je Machine voor die persoon. Elke uitnodiging en elk bericht verschijnt in Activiteit.

Als je een tekst wijzigt, wordt de reeks gepauzeerd totdat je hem opnieuw goedkeurt. Ook als je Machine voorzichtig wordt, wordt de reeks gepauzeerd. Hetzelfde geldt als LinkedIn je Machine uitlogt of om een beveiligingscontrole vraagt. Op de kaart staat dan bij **LinkedIn-welkomstberichten** dat je actie nodig is, en waarom. Je kunt de reeks ook **Pauzeren** of **Stoppen**.

De sleutel start de reeks voor iemand met de tool `start_linkedin_welcome`, met diens `name` en `linkedin_url`.

## LinkedIn-reeksen

Nog niet beschikbaar op alle Machines. Als deze functie beschikbaar is, wordt de LinkedIn-welkomstreeks hierboven een van je reeksen, met de bestaande teksten, mensen en goedkeuring. Een reeks verstuurt automatisch de goedgekeurde stappen naar elke persoon die je toevoegt, binnen de ingestelde limieten.

Open op de LinkedIn-kaart in **Koppelingen** **LinkedIn-reeksen**. Als de lijst is ingeklapt, zie je hoeveel reeksen actief of gepauzeerd zijn en wanneer de volgende wordt verstuurd. De lijst wordt vanzelf geopend als een reeks je aandacht nodig heeft. Anders blijft hij zoals je hem hebt achtergelaten.

Druk op **Nieuwe reeks** en kies een van de drie opties:

- **Bestaande connecties een bericht sturen (2 berichten)**: een bericht, gevolgd door een tweede bericht.
- **Connectieverzoek of bericht sturen, bedanken na acceptatie**: een stap **Bericht of uitnodiging** en een bedankje binnen een uur nadat iemand het verzoek accepteert.
- **Nieuwe aanmeldingen verwelkomen**: de LinkedIn-welkomstreeks.

Elke stap is een uitnodiging, een connectieverzoek met een optionele notitie of een bericht. Een stap **Bericht of uitnodiging** heeft één tekst: die wordt als bericht verstuurd naar iemand met wie je verbonden bent en als notitie bij het connectieverzoek naar iemand anders. Daarom laat de teller eronder zien hoeveel ruimte er is voor de notitie. Je Machine bepaalt bij het versturen welke van de twee het wordt. Als iemand intussen met jou verbonden is, krijgt diegene het bericht.

Een stap die volgt op het accepteren van een verzoek, wordt vanzelf daarna uitgevoerd. Elke andere stap kan naar iedereen gaan, alleen naar mensen met wie je verbonden bent of alleen naar mensen met wie je niet verbonden bent. Je kunt instellen dat de stap meteen wordt uitgevoerd, een aantal minuten, uren of dagen na de vorige stap, of nadat iemand het verzoek accepteert. Je kunt stappen toevoegen, verwijderen en verplaatsen.

Zet `first_name`, `name`, `company` of `personal_line` tussen accolades om ze in te vullen. Mensen voor wie een waarde niet bekend is, worden overgeslagen. De reden staat in de lijst.

Druk op **Goedkeuren en inschakelen**. De reeks wordt eerst opgeslagen. Als er iets is waardoor de reeks niet kan worden ingeschakeld, zie je in het venster wat je moet aanpassen, bij het betreffende veld. Je teksten blijven opgeslagen. Een tijdelijke aanduiding moet tussen accolades staan: `first_name` zonder accolades zou als dat woord worden verstuurd en wordt daarom niet geaccepteerd. Als je het venster sluit terwijl er niet-opgeslagen wijzigingen zijn, wordt eerst om bevestiging gevraagd.

Als je een tekst of stap wijzigt, wordt de reeks gepauzeerd totdat je hem opnieuw goedkeurt.

Een limiet die hoger is dan de limiet van je account, wordt niet geaccepteerd. Verhoog eerst de limiet met **Limieten** op de LinkedIn-kaart.

Druk onder **Mensen** op **Mensen toevoegen** en plak LinkedIn-profiellinks, één per regel, of **Een CSV uploaden** met per regel een link, naam en bedrijf. Je kunt maximaal 500 mensen tegelijk toevoegen. In de lijst zie je de stap en status van elke persoon. Met **Stoppen** beëindig je de reeks voor iemand. Met **Verwijderen** haal je iemand uit de reeks.

In de lijst staat wanneer een stap is overgeslagen omdat de voorwaarde niet van toepassing was, bijvoorbeeld "Stap 1 overgeslagen: niet verbonden". Er is dan niets verstuurd. Als de berichten van iemand een persoonlijke regel nodig hebben maar die ontbreekt, verschijnt meteen **Geen persoonlijke regel: voeg er een toe om te versturen**.

Je Machine stopt voor iemand als diegene je een bericht stuurt, al is uitgenodigd, niet wordt gevonden, een andere naam op het profiel heeft of als je op **Stoppen** drukt.

Een verkorte voornaam telt als dezelfde naam, zoals Alex voor Alexander of Bob voor Robert. In berichten wordt de naam gebruikt waarmee iemand is toegevoegd. Als een reeks voor iemand is gestopt omdat diegene een andere naam op het profiel heeft, voeg die persoon dan opnieuw toe met de naam op het profiel. De reeks gaat verder vanaf het punt waar hij stopte. Eerder verstuurde berichten worden niet opnieuw verstuurd.

### Een persoonlijke regel

Zet `personal_line` tussen accolades in een notitie bij een uitnodiging of in een bericht om voor elke persoon iets anders te zeggen. Onder de notitie laat het venster zien hoeveel tekens er nog over zijn.

Degene die de persoon toevoegt, schrijft de regel: jij, in een CSV met de koptekst `link,name,company,personal_line`, of een sleutel die voor elke persoon een regel meestuurt. Je keurt de teksten eromheen één keer goed. De regel zelf wordt verstuurd zoals die is geschreven, zonder aparte goedkeuring.

Bij **Mensen** zie je hoe de berichten van elke persoon worden verstuurd, met hun regel vetgedrukt. Eerst staan de mensen die een regel nodig hebben, daarna de anderen. Druk verderop op **Berichten weergeven**. Met **Regel bewerken** wijzig je een regel totdat die is verstuurd. De reeks loopt ondertussen door. Met **Stoppen** beëindig je de reeks voor die persoon. Mensen zonder regel worden overgeslagen. Druk op **Regel schrijven** om hun reeks te hervatten. In Activiteit zie je wat er is verstuurd.

Een regel is één regel gewone tekst van maximaal 300 tekens, zonder tijdelijke aanduidingen of links. In een notitie bij een uitnodiging moet de regel samen met de rest binnen LinkedIns limiet van 200 tekens passen. Dat wordt gecontroleerd wanneer je de regel toevoegt.

### Limieten en verzendtijden

**Limieten** in de lijst met reeksen gelden voor je hele LinkedIn-account, voor alle reeksen samen. Antwoorden vanuit de Inbox tellen ook mee:

- Connectieverzoeken: 20 per dag, 5 per uur
- Berichten: 50 per dag, 10 per uur

Elke reeks heeft ook een eigen dagelijkse en uurlijkse limiet voor nieuwe mensen. Die kan nooit hoger zijn dan de limiet voor je account.

Een reeks verstuurt berichten tijdens de ingestelde verzendtijden. Standaard zijn dat je werkuren, maar je kunt andere tijden kiezen. De berichten worden gelijkmatig over die uren verspreid, zodat ze nooit in één keer worden verstuurd. Ook een stap die meteen moet worden uitgevoerd, wacht tot de verzendtijden. Buiten die tijden zie je bij iemand bijvoorbeeld "Wordt verstuurd om 09:00". Bij een overschreden limiet zie je "Wacht op de uurlimiet" of "Wacht op de limiet van morgen". Er gaat niets verloren. Elke reeks toont wanneer het volgende bericht volgens de planning wordt verstuurd.

### Mensen toevoegen met je API-sleutel

Zapier, Make of je eigen script kan mensen toevoegen met een sleutel met lees- en bewerkingsrechten. Druk in de reeks onder **Wie mensen kan toevoegen** op **Nieuwe sleutel**. Er wordt een sleutel met lees- en bewerkingsrechten aangemaakt, genoemd naar de reeks, die een jaar geldig is. Het selectievakje wordt aangevinkt. Kopieer de sleutel meteen: hij wordt maar één keer getoond. Sla de reeks op, of keur hem opnieuw goed als hij actief is. Een sleutel die je hebt gemaakt via **Instellingen** en **Apps**, staat ook in dezelfde lijst. Stuur daarna één verzoek per persoon:

- `POST` naar het `/mcp`-adres van je Machine, met de header `Authorization: Bearer` en je sleutel, en `Content-Type: application/json`.
- De hoofdtekst: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` en `personal_line` zijn optioneel. Laat `personal_line` weg als de teksten die niet gebruiken. Zo wel, dan wordt iemand voor wie die waarde ontbreekt overgeslagen en staat dat in het antwoord.
- Iemand twee keer toevoegen verandert niets, ook de persoonlijke regel niet.
- Een sleutel kan maximaal 500 mensen per dag toevoegen. Mensen die al in de reeks staan, tellen niet mee. Daarna vermeldt het antwoord wanneer je weer mensen kunt toevoegen.

`list_linkedin_sequences` geeft de namen van je reeksen. `needs_personal_line` geeft de namen van reeksen waarvan de teksten die gebruiken. Een gekoppelde AI in Ask kan dezelfde twee tools gebruiken. AI's die zijn gekoppeld met lees- en bewerkingsrechten, zoals ChatGPT of Claude, staan ook onder **Wie mensen kan toevoegen**. Als het selectievakje is aangevinkt, kunnen ze op dezelfde manier mensen toevoegen.

## Koppelen

1. Open in het dashboard **Koppelingen**, dan **Chat**, en kies LinkedIn.
2. Kies **Werk** (met je bedrijf) of **Privé**, en druk daarna op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in via de browser van je Machine. Zodra je bent ingelogd, wordt LinkedIn automatisch gekoppeld.

Op een gehoste Machine kun je ook naar je installatiepagina op app.themachine.computer/setup gaan: open **Meer bronnen**, kies LinkedIn en log in wanneer daarom wordt gevraagd. Druk daarna op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, lees dan [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

De eerste keer dat je Machine inlogt, stuurt LinkedIn vaak een code via e-mail. Typ die in het inlogvenster onder **Code** en druk op **Inloggen**. De pagina blijft open terwijl je de code invoert.

Als LinkedIn teruggaat naar het begin of er na twee minuten niets gebeurt, wacht dan een minuut en druk op **Opnieuw proberen**. Als LinkedIn een robotcontrole toont, voltooi die dan in de browser van je Machine.

## Koppeling verwijderen

- In het dashboard: open **Koppelingen**, kies LinkedIn, **Details** en daarna **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast LinkedIn op je installatiepagina drukken.

## Uitloggen bij LinkedIn

Open in LinkedIn Instellingen, Inloggen en beveiliging, Waar je bent ingelogd en log uit bij de sessie van de browser van je Machine.
