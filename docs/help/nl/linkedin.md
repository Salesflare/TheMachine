---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de eigen browser van je Machine, waar je bent ingelogd. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 00be4c664004ad20
---
## Wat er wordt gelezen

Je LinkedIn-berichten. Je Machine leest ze af en toe, tijdens je actieve uren, in zijn eigen browser waarin je bent ingelogd. Hij markeert niets als gelezen. Ook antwoorden in gesprekken die je hebt gearchiveerd en berichtverzoeken komen binnen. Spam blijft buiten beeld.

In de [Inbox](inbox.md) geeft **Gelezen** aan welk laatste bericht LinkedIn als gelezen meldt. The Machine gebruikt alleen leesbevestigingen die LinkedIn tijdens de gewone synchronisatie doorgeeft. Als LinkedIn geen leesbevestiging doorgeeft, wordt **Gelezen** niet weergegeven.

## Functies en bedrijven

Ook houdt hij de functies en bedrijven van je LinkedIn-connecties in je **Graph** up-to-date, voor de mensen die al in je Graph staan en op je lijst met connecties voorkomen. Hij opent hun profielen niet en voegt geen nieuwe mensen toe. Als iemands functie of bedrijf verandert, zie je dat op de tijdlijn, bijvoorbeeld: "Nu Head of Sales bij Acme, was Sales Lead bij Acme".

De functie komt uit iemands kopregel, zoals "Head of Sales bij Acme" of "VP Sales and Strategy", en is nooit een slogan. Hij vindt mensen via hun profiellink, of op basis van hun naam en bedrijf. Als er geen bedrijf is om mee te vergelijken, is een volledige naam genoeg, zolang die maar bij één persoon in je Graph hoort. Op hun pagina staat ook sinds wanneer je met ze verbonden bent.

Hij leest heel langzaam: één pagina tegelijk, met minuten ertussen, een paar dozijn pagina's per dag, alleen overdag. Voor ongeveer 3.000 connecties zijn zo'n vier dagen nodig. Als LinkedIn tegenwerkt, stopt hij tot de volgende dag.

## Wat er kan worden verstuurd

Een antwoord in de [Inbox](inbox.md), of een bericht dat je goedkeurt via een to-do. Een antwoord wordt gestart zodra je op **Versturen** drukt, vanuit de Inbox of een to-do. Antwoorden worden op volgorde verstuurd via de browser van je Machine waarin je bent ingelogd. Antwoorden kunnen op de achtergrond hetzelfde tabblad gebruiken terwijl je Machine oudere berichten leest. Als LinkedIn een antwoord niet bevestigt, controleert je Machine of het is verstuurd, zonder het opnieuw te versturen.

Als een concept aan een profiel is gericht, bevat het verzendvoorbeeld een link naar de openbare gebruikersnaam van de ontvanger. Is die gebruikersnaam onbekend, dan zie je **LinkedIn-profiel**.

De LinkedIn-welkomstberichten hieronder volgen hun eigen schema nadat je de teksten hebt goedgekeurd.

LinkedIn biedt hier geen officiële manier voor. Lezen en af en toe een bericht versturen dat je hebt goedgekeurd, levert zeer waarschijnlijk geen problemen op. Met massaal of automatisch versturen kan een account worden geblokkeerd.

Reacties worden weergegeven bij het bericht waarop ze zijn geplaatst. Gebruik LinkedIn zelf om op een bericht te reageren. Deze koppeling kan geen reacties versturen.

## LinkedIn-welkomstberichten

Nog niet beschikbaar op elke Machine. Met deze functie verwelkomt hij mensen die door een connectie van jou worden toegevoegd, vergelijkbaar met een aanmeldstap in Zapier: eerst een connectieverzoek met een notitie, daarna een bericht 2 uur nadat ze het verzoek accepteren en nog een bericht 3 dagen later.

1. Open op de LinkedIn-kaart in **Koppelingen** de optie **LinkedIn-welkomstberichten** en druk op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet `first_name` tussen accolades in een van de drie tekstvakken om de voornaam van de persoon in te voegen. De teller voor de notitie schat de lengte op basis van een lange voornaam.
3. Stel de dagelijkse limiet voor uitnodigingen in. Kies onder **Voegt mensen toe** de sleutel waarmee mensen worden toegevoegd. Heb je geen sleutel met lees- en schrijfrechten, volg dan de stappen bij **Sleutel toevoegen** onder **Instellingen**, **Apps**.
4. Druk op **Goedkeuren en inschakelen**.

Daarna verstuurt hij deze berichten automatisch tijdens je werkuren. Mensen met wie je al verbonden bent of die je al hebt uitgenodigd, worden overgeslagen. Ook stopt hij voor iemand die jou een bericht stuurt of wiens profiel een andere naam heeft. Elke uitnodiging en elk bericht wordt weergegeven bij Activiteit.

Als je een tekst wijzigt, wordt de functie gepauzeerd totdat je opnieuw goedkeurt. Ook voorzichtig gebruik pauzeert de functie. Dat gebeurt ook als LinkedIn je Machine uitlogt of om een beveiligingscontrole vraagt. Op de kaart staat dan bij **LinkedIn-welkomstberichten** dat je actie nodig is en waarom. Je kunt de functie ook **Pauzeren** of **Stoppen**.

De sleutel start de functie voor iemand met de tool `start_linkedin_welcome` en geeft die persoon de waarden `name` en `linkedin_url`.

## LinkedIn-reeksen

Nog niet beschikbaar op elke Machine. Als deze functie beschikbaar is, wordt de LinkedIn-welkomstreeks hierboven een van je reeksen, met de teksten, mensen en goedkeuring zoals die waren. Een reeks stuurt de goedgekeurde stappen automatisch naar elke persoon die je toevoegt, binnen de ingestelde limieten.

Open op de LinkedIn-kaart in **Koppelingen** de optie **LinkedIn-reeksen**. Als de lijst is ingeklapt, zie je hoeveel reeksen actief of gepauzeerd zijn en wanneer het volgende bericht wordt verstuurd. De lijst wordt automatisch geopend als een reeks je aandacht nodig heeft. Anders blijft de lijst zoals je die hebt achtergelaten.

Druk op **Nieuwe reeks** en kies een van de drie opties:

- **Bestaande connecties een bericht sturen (2 berichten)**: een bericht, gevolgd door een tweede bericht later.
- **Connectieverzoek of bericht sturen, bedanken na acceptatie**: een bericht als je al verbonden bent; anders een connectieverzoek met een notitie en een bedankje binnen een uur nadat het verzoek is geaccepteerd.
- **Nieuwe aanmeldingen verwelkomen**: de LinkedIn-welkomstberichten.

Elke stap is een uitnodiging, een connectieverzoek met optionele notitie, of een bericht. Elke stap kan naar iedereen worden gestuurd, alleen naar mensen met wie je verbonden bent of alleen naar mensen met wie je niet verbonden bent. Je kunt de stap meteen laten versturen, of een aantal minuten, uren of dagen na de vorige stap of nadat het verzoek is geaccepteerd. Je kunt stappen toevoegen, verwijderen en verplaatsen.

Zet `first_name`, `name`, `company` of `personal_line` tussen accolades om ze in te vullen. Iemand voor wie een waarde ontbreekt, wordt overgeslagen. De reden staat in de lijst.

Druk op **Goedkeuren en inschakelen**. De reeks wordt eerst opgeslagen. Als iets inschakelen in de weg staat, zie je in het venster wat je moet aanpassen en bij welk veld. Je teksten blijven opgeslagen. Een tijdelijke aanduiding moet accolades hebben: `first_name` zonder accolades zou als woord worden verstuurd en wordt daarom niet geaccepteerd. Als je het venster sluit terwijl er niet-opgeslagen wijzigingen zijn, wordt eerst om bevestiging gevraagd.

Als je een tekst of stap wijzigt, wordt de reeks gepauzeerd totdat je opnieuw goedkeurt.

Een limiet boven die van je account wordt niet geaccepteerd. Verhoog de limiet eerst via **Limieten** op de LinkedIn-kaart.

Druk onder **Mensen** op **Mensen toevoegen** en plak LinkedIn-profiellinks, één per regel. Je kunt ook **Een CSV uploaden** met per regel een link, naam en bedrijf. Je kunt maximaal 500 mensen tegelijk toevoegen. In de lijst zie je de stap en status van elke persoon. Met **Stoppen** beëindig je de reeks voor iemand. Met **Verwijderen** haal je iemand uit de reeks.

De reeks voor iemand stopt als die persoon jou een bericht stuurt, al is uitgenodigd, niet kan worden gevonden, een andere naam op het profiel heeft of als je op **Stoppen** drukt.

Een verkorte voornaam telt als dezelfde naam, zoals Alex voor Alexander of Bob voor Robert. In berichten wordt de naam gebruikt waarmee iemand is toegevoegd. Is iemand gestopt omdat de naam op het profiel anders is, voeg die persoon dan opnieuw toe met de naam op het profiel. De reeks gaat verder vanaf het punt waar die is gestopt. Eerder verstuurde berichten worden niet opnieuw verstuurd.

### Een persoonlijke regel

Zet `personal_line` tussen accolades in een uitnodigingsnotitie of bericht om voor elke persoon iets anders te schrijven. Onder de notitie zie je in het venster hoeveel tekens je nog kunt gebruiken.

Degene die de persoon toevoegt, schrijft de regel: jij, in een CSV met de koptekst `link,name,company,personal_line`, of een sleutel, samen met elke persoon. Je keurt de teksten eromheen één keer goed. De regel zelf wordt precies zo verstuurd als die is geschreven, zonder aparte goedkeuring.

Bij **Mensen** zie je de berichten voor elke persoon zoals ze worden verstuurd, met hun regel vetgedrukt. Bovenaan staat wie als eerste een regel nodig heeft, daarna wie aan de beurt is. Druk verderop op **Berichten weergeven**. Met **Regel bewerken** wijzig je de regel totdat die is verstuurd. De reeks loopt ondertussen door. Met **Stoppen** beëindig je de reeks voor die persoon. Iemand zonder regel wordt overgeslagen. Druk op **Regel schrijven** om de reeks voor die persoon voort te zetten. Activiteit laat zien wat er is verstuurd.

Een regel bestaat uit één regel gewone tekst van maximaal 300 tekens, zonder tijdelijke aanduidingen of links. In een uitnodigingsnotitie moet de regel samen met de rest binnen de limiet van 200 tekens van LinkedIn passen. Dit wordt gecontroleerd wanneer je de regel toevoegt.

### Limieten en verzendtijden

De **Limieten** in de lijst met reeksen gelden voor je hele LinkedIn-account en dus voor alle reeksen. Antwoorden vanuit de Inbox tellen mee:

- Connectieverzoeken: 20 per dag, 5 per uur
- Berichten: 50 per dag, 10 per uur

Elke reeks heeft ook een eigen dagelijkse en uurlijkse limiet voor nieuwe mensen. Deze limieten zijn nooit hoger dan die van je account.

Een reeks verstuurt berichten tijdens de ingestelde verzendtijden. Standaard zijn dat je werkuren, tenzij je andere tijden kiest. De berichten worden gelijkmatig over die uren verspreid, zodat ze nooit in korte tijd achter elkaar worden verstuurd. Ook een stap die meteen moet worden verstuurd, wacht tot de verzendtijden beginnen. Buiten die tijden zie je bij iemand "Wordt om 09:00 verstuurd". Bij een overschreden limiet zie je "Wacht op de uurlimiet" of "Wacht op de limiet van morgen". Er wordt niets overgeslagen. Elke reeks laat zien wanneer het volgende bericht is gepland.

### Mensen toevoegen met je API-sleutel

Zapier, Make of je eigen script kan mensen toevoegen met een sleutel met lees- en schrijfrechten. Maak een sleutel aan via **Instellingen**, **Apps**, vink de sleutel aan onder **Mensen toevoegen met je API-sleutel** in de reeks en keur de reeks opnieuw goed. Verstuur daarna één verzoek per persoon:

- `POST` naar het `/mcp`-adres van je Machine, met de header `Authorization: Bearer` en je sleutel, en `Content-Type: application/json`.
- De inhoud: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` en `personal_line` zijn optioneel. Laat `personal_line` weg als de teksten deze niet gebruiken. Als de teksten die wel gebruiken, wordt iemand bij wie die ontbreekt overgeslagen. Het antwoord vermeldt dat.
- Iemand twee keer toevoegen heeft geen effect, net als diens regel.
- Een sleutel kan maximaal 500 mensen per dag toevoegen. Iemand die al in de reeks staat, telt niet mee. Als je dit aantal overschrijdt, staat in het antwoord wanneer je weer mensen kunt toevoegen.

`list_linkedin_sequences` geeft de namen van je reeksen en `needs_personal_line` geeft die van een reeks waarvan de teksten deze gebruiken. Een gekoppelde AI in Ask kan dezelfde twee tools gebruiken.

## Koppelen

1. Open in het dashboard **Koppelingen**, ga naar **Chat** en kies LinkedIn.
2. Kies **Werk** (met het bijbehorende bedrijf) of **Privé** en druk op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in via de browser van je Machine. De koppeling wordt automatisch gemaakt zodra je bent ingelogd.

Op een gehoste Machine kun je ook naar app.themachine.computer/setup gaan. Open **Meer bronnen**, kies LinkedIn en log in wanneer daarom wordt gevraagd. Druk daarna op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, bekijk dan [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

De eerste keer dat je Machine inlogt, stuurt LinkedIn vaak een code per e-mail. Typ die in het inlogvenster onder **Code** en druk op **Inloggen**. De pagina blijft staan terwijl je de code invoert.

Als LinkedIn teruggaat naar het begin of er na twee minuten niets gebeurt, wacht dan een minuut en druk op **Opnieuw proberen**. Als LinkedIn een robotcontrole weergeeft, rond die dan af in de browser van je Machine.

## De koppeling verwijderen

- In het dashboard: open **Koppelingen**, kies LinkedIn en ga naar **Details**. Druk daarna op **Ontkoppelen**. Je Machine stopt met lezen. Alles wat al is binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** drukken naast LinkedIn op je installatiepagina.

## Uitloggen op LinkedIn

Open in LinkedIn Instellingen, Inloggen en beveiliging, Waar je bent ingelogd. Log daar uit bij de sessie van de browser van je Machine.
