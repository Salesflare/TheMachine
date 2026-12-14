---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de eigen browser van je Machine terwijl je bent ingelogd. Antwoorden pas nadat je ze hebt goedgekeurd.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: da88eff9942fa35b
---
## Wat de koppeling leest

Je LinkedIn-berichten. Je Machine leest ze af en toe tijdens je wakkere uren in zijn eigen browser, waarin je bent ingelogd. Hij markeert niets als gelezen. Ook antwoorden in gesprekken die je hebt gearchiveerd en berichtenverzoeken komen binnen. Spam wordt buiten beschouwing gelaten.

In de [Inbox](inbox.md) markeert **Gelezen** het laatste bericht waarvan LinkedIn meldt dat het is gelezen. Je Machine gebruikt alleen leesbevestigingen die LinkedIn tijdens de gewone synchronisatie doorgeeft. Als LinkedIn geen leesbevestiging doorgeeft, verschijnt er geen markering **Gelezen**.

## Functies en bedrijven

Je Machine houdt ook de functies en bedrijven van je LinkedIn-contacten in je Graph actueel, op basis van je lijst met Koppelingen. Hij opent hun profielen niet en voegt geen nieuwe mensen toe. Als iemands functie of bedrijf verandert, verschijnt dat op hun tijdlijn, bijvoorbeeld: "Nu Head of Sales bij Acme, was Sales Lead bij Acme".

De functie komt uit hun kopregel, bijvoorbeeld "Head of Sales bij Acme" of "VP Sales and Strategy", nooit uit een slogan. Je Machine vindt ze via hun profiellink, of op basis van hun naam en bedrijf. Als er geen bedrijf is om mee te vergelijken, volstaat een volledige naam die maar bij één persoon in je Graph hoort. Op hun pagina staat ook hoelang jullie al verbonden zijn.

Je Machine leest heel langzaam: één pagina per keer, met minuten ertussen, een paar dozijn pagina's per dag en alleen overdag. Ongeveer 3.000 contacten uitlezen duurt zo'n vier dagen. Als LinkedIn tegenwerkt, stopt hij tot de volgende dag.

## Wat je Machine kan versturen

Een antwoord in [Inbox](inbox.md), of een bericht dat je goedkeurt bij een to-do. Een antwoord wordt verstuurd zodra je op **Versturen** drukt, zowel vanuit Inbox als bij een to-do. Antwoorden worden op volgorde verstuurd via de browser waarin je Machine is ingelogd. Tijdens het lezen van oudere berichten kunnen antwoorden op de achtergrond hetzelfde tabblad gebruiken. Als LinkedIn een antwoord niet bevestigt, controleert je Machine of het is aangekomen zonder het opnieuw te versturen.

Als een concept aan een profiel is gericht, linkt het verzendvoorbeeld naar de openbare gebruikersnaam van de ontvanger. Als die onbekend is, staat er **LinkedIn-profiel**.

De LinkedIn-welkomstberichten hieronder worden volgens hun eigen schema verstuurd nadat je de teksten hebt goedgekeurd.

LinkedIn biedt geen officiële manier om dit te doen. Berichten lezen en af en toe een bericht versturen dat je hebt goedgekeurd, levert zeer waarschijnlijk geen problemen op. Door grote aantallen berichten automatisch te versturen kan een account worden geblokkeerd.

Reacties verschijnen bij het bericht waarop ze zijn geplaatst. Reageer op een bericht via LinkedIn zelf. Deze koppeling kan geen reacties versturen.

## Welkomstberichten op LinkedIn

Nog niet beschikbaar op elke Machine. Met deze functie verwelkomt je Machine de mensen die een van je connecties toevoegt, zoals een aanmeldstap in Zapier: eerst een connectieverzoek met een notitie, daarna een bericht 2 uur nadat ze het verzoek accepteren en nog een bericht 3 dagen later.

1. Druk op de LinkedIn-kaart in **Koppelingen** op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet in een van de drie velden `first_name` tussen accolades om de voornaam van de persoon in te voegen. De teller voor de notitie schat de lengte op basis van een lange voornaam.
3. Stel de dagelijkse limiet voor uitnodigingen in. Kies onder **Voegt mensen toe** de sleutel waarmee mensen worden toegevoegd. Heb je geen sleutel met lees- en bewerkingsrechten, volg dan **Sleutel toevoegen** naar **Instellingen** en **Apps**.
4. Druk op **Goedkeuren en inschakelen**.

Daarna verstuurt je Machine deze berichten automatisch tijdens je werkuren. Hij slaat mensen over met wie je al verbonden bent of die je al hebt uitgenodigd. Hij stopt voor iemand zodra die je schrijft of een andere naam op het profiel heeft staan. Elke uitnodiging en elk bericht verschijnt in Activiteit.

Als je een tekst wijzigt, wordt de functie gepauzeerd totdat je de tekst opnieuw goedkeurt. Ook **Pauzeren** onderbreekt de functie. Dat gebeurt eveneens als LinkedIn je Machine uitlogt of om een beveiligingscontrole vraagt. Op de kaart staat waarom. **Pauzeren** en **Stoppen** vind je op de kaart.

De sleutel start de functie voor iemand met de tool `start_linkedin_welcome`, met `name` en `linkedin_url`.

## LinkedIn-reeksen

Nog niet beschikbaar op elke Machine. Waar deze functie beschikbaar is, wordt de LinkedIn-welkomstfunctie hierboven een van je reeksen, met dezelfde teksten, mensen en goedkeuringen. Een reeks verstuurt de stappen die je hebt goedgekeurd automatisch naar elke persoon die je toevoegt, binnen de ingestelde limieten.

Druk op de LinkedIn-kaart in **Koppelingen**, onder **LinkedIn-reeksen**, op **Nieuwe reeks**. Kies een van de drie opties:

- **Bericht aan bestaande connecties (2 berichten)**: eerst een bericht, daarna nog een bericht.
- **Verbinding maken of een bericht sturen, bedanken na acceptatie**: een bericht als jullie al verbonden zijn. Zo niet, dan wordt een connectieverzoek met een notitie verstuurd, gevolgd door een bedankje binnen een uur nadat ze het verzoek hebben geaccepteerd.
- **Nieuwe aanmeldingen verwelkomen**: de LinkedIn-welkomstfunctie.

Elke stap is een uitnodiging, een connectieverzoek met optionele notitie of een bericht. Je kunt instellen of de stap naar iedereen gaat, alleen naar mensen met wie je verbonden bent of alleen naar mensen met wie je niet verbonden bent. Je kunt de stap meteen laten versturen, of een aantal minuten, uren of dagen na de vorige stap of nadat iemand het verzoek heeft geaccepteerd. Je kunt stappen toevoegen, verwijderen en verplaatsen. Zet `first_name`, `name` of `company` tussen accolades om ze in te vullen. Iemand zonder bekende waarde voor een van deze velden wordt overgeslagen. De reden staat in de lijst.

Druk op **Goedkeuren en inschakelen**. Als je een tekst of stap wijzigt, wordt de reeks gepauzeerd totdat je die opnieuw goedkeurt.

Druk onder **Mensen** op **Mensen toevoegen** en plak LinkedIn-profielen, één per regel, of kies **Een CSV uploaden** met per regel een link, naam en bedrijf. In de lijst zie je de stap en status van elke persoon. Met **Stoppen** beëindig je de reeks voor iemand. Met **Verwijderen** haal je iemand uit de reeks.

De reeks voor iemand stopt zodra die je schrijft, al is uitgenodigd, niet wordt gevonden op LinkedIn of zodra je op **Stoppen** drukt.

### Limieten en verzenduren

De **Limieten** in de lijst met reeksen gelden voor je hele LinkedIn-account, voor alle reeksen samen. Antwoorden vanuit Inbox tellen ook mee:

- Connectieverzoeken: 20 per dag, 5 per uur
- Berichten: 50 per dag, 10 per uur

Elke reeks heeft ook een eigen dagelijkse en uurlijkse limiet voor nieuwe mensen. Die is nooit hoger dan de limiet voor je account.

Een reeks verstuurt berichten tijdens de ingestelde verzenduren. Dat zijn je werkuren, tenzij je andere uren kiest. De berichten worden gelijkmatig over die uren verspreid, zodat ze nooit in korte tijd achter elkaar worden verstuurd. Ook een stap die meteen moet worden verstuurd, wacht tot de verzenduren. Buiten die uren staat er bij iemand "Wordt verstuurd om 09:00". Als een limiet is bereikt, staat er "Wacht op de uurlimiet" of "Wacht op de limiet voor morgen". Er wordt niets overgeslagen. Elke reeks toont wanneer het volgende bericht gepland staat.

### Mensen toevoegen met je API-sleutel

Zapier, Make of je eigen script kan mensen toevoegen met een sleutel met lees- en bewerkingsrechten. Maak een sleutel aan via **Instellingen** en **Apps**, vink hem aan onder **Mensen toevoegen met je API-sleutel** in de reeks en keur de reeks opnieuw goed. Verstuur daarna één verzoek per persoon:

- `POST` naar het `/mcp`-adres van je Machine, met de header `Authorization: Bearer` en je sleutel, en `Content-Type: application/json`.
- De body: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company"}}}`
- `name` en `company` zijn optioneel. Iemand twee keer toevoegen verandert niets.

`list_linkedin_sequences` geeft de namen van je reeksen. Een gekoppelde AI in Ask kan dezelfde twee tools gebruiken.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies LinkedIn.
2. Kies **Werk** (met het bijbehorende bedrijf) of **Privé** en druk op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in via de browser van je Machine. De koppeling wordt automatisch gemaakt zodra je bent ingelogd.

Op een gehoste Machine kun je ook naar je installatiepagina op app.themachine.computer/setup gaan: open **Meer bronnen**, kies LinkedIn en log in wanneer daarom wordt gevraagd. Druk daarna op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, bekijk dan [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

De eerste keer dat je Machine inlogt, stuurt LinkedIn vaak een code per e-mail. Vul die in het inlogvenster in onder **Code** en druk op **Inloggen**. De pagina blijft staan terwijl je de code invult.

Als LinkedIn teruggaat naar het begin of er na twee minuten niets gebeurt, wacht dan een minuut en druk op **Opnieuw proberen**. Als LinkedIn een robotcontrole toont, rond die dan af in de browser van je Machine.

## De koppeling verwijderen

- In het dashboard: open **Koppelingen**, kies LinkedIn, open **Details** en druk op **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op je installatiepagina naast de koppeling op **Verwijderen** drukken.

## Uitloggen bij LinkedIn

Open in LinkedIn Instellingen, Inloggen en beveiliging en Waar je bent ingelogd. Log daar uit bij de sessie van de browser van je Machine.
