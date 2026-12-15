---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de eigen browser van je Machine, waar je bent ingelogd. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: e5172dc8dbd27851
---
## Wat het leest

Je LinkedIn-berichten. Je Machine leest ze af en toe tijdens je werkuren in zijn eigen browser, waar je bent ingelogd. Hij markeert niets als gelezen. Ook antwoorden in gesprekken die je hebt gearchiveerd en berichtverzoeken komen binnen. Spam blijft buiten beeld.

In de [Inbox](inbox.md) markeert **Gelezen** het laatste bericht dat LinkedIn als gelezen aangeeft. The Machine gebruikt alleen ontvangstbevestigingen die LinkedIn tijdens de gewone synchronisatie doorgeeft. Als LinkedIn geen ontvangstbevestiging deelt, verschijnt er geen markering **Gelezen**.

## Functies en bedrijven

Ook houdt hij de functies en bedrijven van je LinkedIn-connecties in je Graph up-to-date, op basis van je lijst met Koppelingen. Hij opent hun profielen niet en voegt geen nieuwe mensen toe. Als iemands functie of bedrijf verandert, zie je dat in de tijdlijn, bijvoorbeeld: "Nu Head of Sales bij Acme, was Sales Lead bij Acme".

De functie komt uit hun kopregel, bijvoorbeeld "Head of Sales bij Acme" of "VP Sales and Strategy", nooit uit een slogan. Hij vindt mensen via hun profiellink of op basis van hun naam en bedrijf. Als er geen bedrijf is om mee te vergelijken, is een volledige naam genoeg als maar één persoon in je Graph die naam heeft. Op hun pagina zie je ook sinds wanneer jullie gekoppeld zijn.

Hij leest heel langzaam: één pagina per keer, met een paar minuten ertussen, enkele tientallen pagina's per dag en alleen overdag. Ongeveer 3.000 connecties lezen duurt zo'n vier dagen. Als LinkedIn bezwaar maakt, stopt hij tot de volgende dag.

## Wat hij kan versturen

Een antwoord in [Inbox](inbox.md), of een bericht dat je goedkeurt via een to-do. Een antwoord wordt verstuurd zodra je op **Versturen** drukt, vanuit Inbox of een to-do. Antwoorden worden op volgorde verstuurd via de browser waarin je Machine is ingelogd. Antwoorden kunnen op de achtergrond hetzelfde browsertabblad gebruiken terwijl je Machine oudere berichten leest. Als LinkedIn een antwoord niet bevestigt, controleert je Machine of het is verstuurd, zonder het nogmaals te versturen.

Als een concept aan een profiel is gericht, linkt het verzendvoorbeeld naar de openbare gebruikersnaam van de ontvanger. Is die onbekend, dan staat er **LinkedIn-profiel**.

De LinkedIn-welkomstberichten hieronder worden volgens hun eigen schema verstuurd nadat je de teksten hebt goedgekeurd.

LinkedIn biedt hiervoor geen officiële manier. Lezen en af en toe een bericht versturen dat je hebt goedgekeurd, levert waarschijnlijk geen problemen op. Massaal of geautomatiseerd berichten versturen kan ertoe leiden dat een account wordt geblokkeerd.

Reacties worden weergegeven bij het bericht waarop ze zijn geplaatst. Reageer op een bericht via LinkedIn zelf. Deze koppeling kan geen reacties versturen.

## LinkedIn-welkomstberichten

Nog niet beschikbaar op elke Machine. Met deze functie verwelkomt je Machine mensen die door een van je connecties worden toegevoegd, net als een aanmeldstap in Zapier: eerst een connectieverzoek met een notitie, dan 2 uur na acceptatie een bericht en 3 dagen later nog een.

1. Open op de LinkedIn-kaart in **Koppelingen** **LinkedIn-welkomstberichten** en druk op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet in een van de drie velden `first_name` tussen accolades om de voornaam van de persoon in te voegen. De teller bij de notitie schat de lengte op basis van een lange voornaam.
3. Stel de dagelijkse limiet voor uitnodigingen in. Kies onder **Voegt mensen toe** de sleutel waarmee mensen worden toegevoegd. Heb je geen sleutel met lees- en schrijfrechten, volg dan **Sleutel toevoegen** naar **Instellingen** en **Apps**.
4. Druk op **Goedkeuren en inschakelen**.

Daarna verstuurt hij de berichten automatisch tijdens je werkuren. Hij slaat mensen over met wie je al bent gekoppeld of die je al hebt uitgenodigd. Hij stopt voor iemand zodra die persoon je schrijft of er een andere naam op het profiel staat. Elke uitnodiging en elk bericht verschijnt in Activiteit.

Als je een tekst wijzigt, wordt de functie gepauzeerd totdat je opnieuw goedkeurt. Ook voorzichtig gebruik pauzeert de functie. Dat gebeurt eveneens als LinkedIn je Machine uitlogt of om een beveiligingscontrole vraagt. Op de kaart staat dan bij **LinkedIn-welkomstberichten** dat hij je nodig heeft, met de reden erbij. Je kunt de functie ook **Pauzeren** of **Stoppen**.

De sleutel start de functie voor iemand met de tool `start_linkedin_welcome`, en geeft die persoon `name` en `linkedin_url`.

## LinkedIn-reeksen

Nog niet beschikbaar op elke Machine. Waar de functie beschikbaar is, wordt LinkedIn-welkomstberichten hierboven een van je reeksen, met dezelfde teksten, mensen en goedkeuring. Een reeks verstuurt de stappen die je hebt goedgekeurd automatisch naar iedereen die je toevoegt, binnen de ingestelde limieten.

Open op de LinkedIn-kaart in **Koppelingen** **LinkedIn-reeksen**. Als de lijst is ingeklapt, zie je hoeveel reeksen actief of gepauzeerd zijn en wanneer het volgende bericht wordt verstuurd. De lijst wordt vanzelf geopend wanneer een reeks je nodig heeft. Anders blijft hij zoals je hem hebt achtergelaten.

Druk op **Nieuwe reeks** en kies een van de drie opties:

- **Bestaande connecties een bericht sturen (2 berichten)**: eerst een bericht, later gevolgd door een tweede.
- **Connectieverzoek of bericht sturen, bedanken na acceptatie**: stuur een bericht als jullie al gekoppeld zijn. Anders stuur je een connectieverzoek met een notitie en binnen een uur na acceptatie een bedankje.
- **Nieuwe aanmeldingen verwelkomen**: de LinkedIn-welkomstberichten.

Elke stap is een uitnodiging, een connectieverzoek met optionele notitie of een bericht. Elke stap kan naar iedereen gaan, alleen naar mensen met wie je gekoppeld bent of alleen naar mensen met wie je niet gekoppeld bent. Je kunt een stap meteen laten versturen, een aantal minuten, uren of dagen na de vorige stap, of na acceptatie. Je kunt stappen toevoegen, verwijderen en verplaatsen.

Zet `first_name`, `name`, `company` of `personal_line` tussen accolades om ze in te vullen. Iemand voor wie een waarde ontbreekt, wordt overgeslagen. De reden staat in de lijst.

Druk op **Goedkeuren en inschakelen**. De reeks wordt eerst opgeslagen. Als iets het inschakelen tegenhoudt, laat het venster zien wat je moet aanpassen en bij welk veld. Je teksten blijven opgeslagen. Een tijdelijke aanduiding moet tussen accolades staan: `first_name` zonder accolades zou als dat woord worden verstuurd en wordt daarom niet geaccepteerd. Als je het venster sluit terwijl er niet-opgeslagen wijzigingen zijn, wordt eerst om bevestiging gevraagd.

Als je een tekst of stap wijzigt, wordt de reeks gepauzeerd totdat je opnieuw goedkeurt.

Een limiet boven de limiet van je account wordt niet geaccepteerd. Verhoog die eerst via **Limieten** op de LinkedIn-kaart.

Druk onder **Mensen** op **Mensen toevoegen** en plak LinkedIn-profiellinks, één per regel. Je kunt ook **Een CSV uploaden** met per regel een link, naam en bedrijf. Je kunt maximaal 500 mensen tegelijk toevoegen. In de lijst zie je de stap en status van elke persoon. **Stoppen** beëindigt de reeks voor één persoon. Met **Verwijderen** haal je iemand eruit.

Een reeks voor iemand stopt zodra die persoon je schrijft, al is uitgenodigd, niet kan worden gevonden of als je op **Stoppen** drukt.

### Een persoonlijke regel

Zet `personal_line` tussen accolades in een uitnodigingsnotitie of bericht om voor elke persoon een andere tekst te gebruiken. Onder de notitie laat het venster zien hoeveel tekens er nog over zijn.

Degene die de persoon toevoegt, schrijft de regel: jij, in een CSV met de koptekst `link,name,company,personal_line`, of een sleutel, voor elke persoon afzonderlijk. Je keurt de omringende teksten één keer goed. De regel zelf wordt verstuurd zoals die is geschreven, zonder aparte goedkeuring.

Bij **Mensen** zie je welke berichten naar elke persoon worden verstuurd, met de persoonlijke regel vetgedrukt. Eerst zie je wie als eerste een regel nodig heeft, daarna wie aan de beurt is. Druk verder naar beneden op **Berichten weergeven**. Met **Regel bewerken** wijzig je de regel totdat die is verstuurd. De reeks loopt ondertussen door. Met **Stoppen** beëindig je de reeks voor die persoon. Iemand zonder regel wordt overgeslagen. Druk op **Regel schrijven** om die persoon verder te laten gaan. In Activiteit zie je wat er is verstuurd.

Een regel bestaat uit één tekstregel van maximaal 300 tekens, zonder tijdelijke aanduidingen of links. In een uitnodigingsnotitie moet de regel samen met de rest binnen LinkedIns limiet van 200 tekens passen. Dat wordt gecontroleerd wanneer je de regel toevoegt.

### Limieten en verzendtijden

**Limieten** in de lijst met reeksen gelden voor je hele LinkedIn-account, voor alle reeksen samen. Antwoorden vanuit Inbox tellen ook mee:

- Connectieverzoeken: 20 per dag, 5 per uur
- Berichten: 50 per dag, 10 per uur

Elke reeks heeft ook een eigen dagelijkse en uurlijkse limiet voor nieuwe mensen. Die mag nooit hoger zijn dan de limiet van je account.

Een reeks verstuurt berichten tijdens de ingestelde verzendtijden. Standaard zijn dat je werkuren, maar je kunt andere tijden kiezen. De berichten worden gelijkmatig over die uren verspreid, zodat ze nooit in korte tijd achter elkaar worden verstuurd. Ook een stap die meteen moet worden verstuurd, wacht op die tijden. Buiten die tijden staat er bij iemand "Wordt om 09:00 verstuurd". Als een limiet is bereikt, staat er "Wacht op de uurlimiet" of "Wacht op de limiet van morgen". Er wordt niets overgeslagen. Bij elke reeks zie je wanneer het volgende bericht gepland staat.

### Mensen toevoegen met je API-sleutel

Zapier, Make of je eigen script kan mensen toevoegen met een sleutel met lees- en schrijfrechten. Maak een sleutel aan via **Instellingen** en **Apps**, vink de sleutel aan onder **Mensen toevoegen met je API-sleutel** in de reeks en keur de reeks opnieuw goed. Verstuur daarna één verzoek per persoon:

- `POST` naar het `/mcp`-adres van je Machine, met de header `Authorization: Bearer` en je sleutel, en `Content-Type: application/json`.
- De inhoud: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` en `personal_line` zijn optioneel. Laat `personal_line` weg als de teksten die niet gebruiken. Gebruiken ze die wel, dan wordt iemand bij wie de waarde ontbreekt overgeslagen en vermeldt het antwoord dat.
- Iemand twee keer toevoegen verandert niets, ook de persoonlijke regel niet.
- Een sleutel kan maximaal 500 mensen per dag toevoegen. Mensen die al in de reeks staan, tellen niet mee. Daarna vermeldt het antwoord wanneer je weer mensen kunt toevoegen.

`list_linkedin_sequences` geeft de namen van je reeksen. `needs_personal_line` geeft informatie over een reeks waarvan de teksten die gebruiken. Een gekoppelde AI in Ask kan dezelfde twee tools gebruiken.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies LinkedIn.
2. Kies **Werk** (met je bedrijf) of **Privé** en druk daarna op **Koppelen**.
3. Druk op **Inloggen** bij LinkedIn en log in via de browser van je Machine. De koppeling wordt automatisch gemaakt zodra je bent ingelogd.

Op een gehoste Machine kun je ook naar je installatiepagina op app.themachine.computer/setup gaan: open **Meer bronnen**, kies LinkedIn en log in wanneer daarom wordt gevraagd. Druk daarna op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, lees dan [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

De eerste keer dat je Machine inlogt, stuurt LinkedIn vaak een code per e-mail. Typ de code in het inlogvenster onder **Code** en druk op **Inloggen**. De pagina blijft open terwijl je de code invoert.

Als LinkedIn teruggaat naar het begin of er na twee minuten niets gebeurt, wacht dan een minuut en druk op **Opnieuw proberen**. Als LinkedIn een robotcontrole laat zien, voer die dan uit in de browser van je Machine.

## De koppeling verwijderen

- In het dashboard: open **Koppelingen**, kies LinkedIn, druk op **Details** en daarna op **Ontkoppelen**. De berichten worden niet meer gelezen. Wat al is binnengehaald, blijft staan.
- Op een gehoste Machine kun je de koppeling ook verwijderen via **Verwijderen** ernaast op je installatiepagina.

## Uitloggen via LinkedIn

Open in LinkedIn Instellingen, Inloggen en beveiliging, Waar je bent ingelogd en log de sessie van de browser van je Machine uit.
