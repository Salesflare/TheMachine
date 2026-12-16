---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de browser van je Machine, waar je bent ingelogd. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: d1de85cbbf8f6f49
---
## Wat er wordt gelezen

Je LinkedIn-berichten. Je Machine leest ze af en toe tijdens je werkuren in zijn eigen browser, waar je bent ingelogd. Hij markeert niets als gelezen. Ook antwoorden in gesprekken die je hebt gearchiveerd en berichtverzoeken komen binnen. Spam blijft buiten beeld.

Als je Machine eerst via [Android-meldingen](android.md) een LinkedIn-bericht ontvangt, kan hij tijdens je werkuren LinkedIn eerder controleren. Per koppeling doet hij maximaal één extra controle per vijf minuten. Als de browser bezig is, probeert hij het kort daarna opnieuw. Het volledige bericht vervangt het voorbeeld in de [Inbox](inbox.md).

In de [Inbox](inbox.md) geeft **Gelezen** aan welk laatste bericht LinkedIn als gelezen meldt. Je Machine gebruikt alleen leesbevestigingen die LinkedIn tijdens de gewone synchronisatie doorgeeft. Als LinkedIn geen leesbevestiging deelt, wordt **Gelezen** niet weergegeven.

## Functies en bedrijven

Je Machine houdt ook de functies en bedrijven van je LinkedIn-connecties up-to-date voor de mensen die al in je Graph staan, op basis van je lijst met connecties. Hij opent hun profielen niet en voegt geen nieuwe mensen toe. Als iemands functie of bedrijf verandert, zie je dat op hun tijdlijn, bijvoorbeeld: "Nu Head of Sales bij Acme, was Sales Lead bij Acme".

De functie komt uit hun kopregel, zoals "Head of Sales bij Acme" of "VP Sales and Strategy", en is nooit een slogan. Je Machine vindt ze via hun profiellink, of op basis van hun naam en bedrijf. Als er geen bedrijf is om te vergelijken, is een volledige naam die maar één persoon in je Graph heeft genoeg. Op hun pagina zie je ook sinds wanneer jullie connecties zijn.

Je Machine leest heel langzaam: één pagina tegelijk, met minuten ertussen, een paar dozijn pagina's per dag en alleen overdag. Ongeveer 3.000 connecties verwerken duurt zo'n vier dagen. Als LinkedIn tegenwerkt, stopt hij tot de volgende dag.

## Wat je Machine kan versturen

Een antwoord in de [Inbox](inbox.md), of een bericht dat je goedkeurt voor een to-do. Een antwoord wordt gestart zodra je op **Versturen** drukt, vanuit de Inbox of een to-do. Antwoorden worden op volgorde verstuurd via de browser van je Machine, waar je bent ingelogd. Tijdens het lezen van oudere berichten kan hij daarvoor een tabblad op de achtergrond hergebruiken. Als LinkedIn een antwoord niet bevestigt, controleert je Machine of het is verstuurd zonder het opnieuw te versturen.

Als een concept aan een profiel is gericht, bevat het verzendvoorbeeld een link naar de openbare gebruikersnaam van de ontvanger. Is die gebruikersnaam onbekend, dan zie je **LinkedIn-profiel**.

De LinkedIn-welkomstberichten hieronder volgen hun eigen schema nadat je de teksten hebt goedgekeurd.

LinkedIn biedt geen officiële manier om dit te doen. Lezen en af en toe een bericht versturen dat je hebt goedgekeurd, leidt zeer waarschijnlijk niet tot problemen. Bij massaal of automatisch versturen kan een account worden geblokkeerd.

Reacties staan bij het bericht waarop ze zijn geplaatst. Beweeg de muis over een bericht of houd het ingedrukt om met je gekoppelde LinkedIn-account te reageren. Kies dezelfde emoji opnieuw om de reactie te verwijderen.

## LinkedIn-welkomstberichten

Nog niet beschikbaar op elke Machine. Met deze functie verwelkomt je Machine mensen die door een van je connecties worden toegevoegd, zoals bij een aanmeldstap in Zapier: eerst een connectieverzoek met een bericht, dan twee uur nadat ze het verzoek accepteren een bericht en drie dagen later nog een.

1. Open op de LinkedIn-kaart in **Koppelingen** **LinkedIn-welkomstberichten** en druk op **Instellen**.
2. Schrijf het bericht en de twee berichten. Zet `first_name` tussen accolades in een van de drie vakken om de voornaam van de persoon in te voegen. De teller bij het connectieverzoek schat de lengte met een lange voornaam.
3. Stel de dagelijkse limiet voor uitnodigingen in. Kies onder **Voegt mensen toe** de sleutel waarmee mensen worden toegevoegd. Heb je geen sleutel met lees- en bewerkingsrechten? Volg dan **Sleutel toevoegen** naar **Instellingen** en **Apps**.
4. Druk op **Goedkeuren en inschakelen**.

Daarna verstuurt je Machine deze berichten automatisch tijdens je werkuren. Hij slaat mensen over met wie je al connecties hebt of die je al hebt uitgenodigd. Hij stopt voor iemand zodra diegene je schrijft of een andere naam op het profiel heeft staan. Elke uitnodiging en elk bericht wordt weergegeven bij Activiteit.

Als je een tekst wijzigt, wordt de functie gepauzeerd tot je de tekst opnieuw goedkeurt. Ook bij voorzichtig gebruik wordt de functie gepauzeerd, net als wanneer LinkedIn je Machine uitlogt of om een beveiligingscontrole vraagt. Op de kaart staat dan bij **LinkedIn-welkomstberichten** dat je actie nodig is en waarom. Je kunt de functie ook **Pauzeren** of **Stoppen**.

De sleutel start de functie voor iemand met de tool `start_linkedin_welcome`, met `name` en `linkedin_url`.

## LinkedIn-reeksen

Nog niet beschikbaar op elke Machine. Waar deze functie beschikbaar is, wordt de LinkedIn-welkomstfunctie hierboven een van je reeksen, met dezelfde teksten, mensen en goedkeuring. Een reeks verstuurt automatisch de stappen die je hebt goedgekeurd naar elke persoon die je toevoegt, binnen de ingestelde limieten.

Open op de LinkedIn-kaart in **Koppelingen** **LinkedIn-reeksen**. Ingeklapt zie je hoeveel reeksen actief of gepauzeerd zijn en wanneer het volgende bericht wordt verstuurd. De lijst wordt vanzelf geopend als een reeks je aandacht nodig heeft. Anders blijft hij zoals je hem hebt achtergelaten.

Druk op **Nieuwe reeks** en kies een van de drie opties:

- **Bestaande connecties een bericht sturen (2 berichten)**: eerst een bericht, later gevolgd door een tweede.
- **Connectieverzoek of bericht sturen, bedanken na acceptatie**: een stap **Bericht of uitnodiging**, gevolgd door een bedankje binnen een uur nadat de uitnodiging is geaccepteerd.
- **Nieuwe aanmeldingen verwelkomen**: de LinkedIn-welkomstberichten.

Elke stap is een uitnodiging, een connectieverzoek met eventueel een bericht, of een bericht. Een stap **Bericht of uitnodiging** heeft één tekst: naar iemand met wie je connecties hebt, gaat die als bericht. Naar iemand anders gaat die als bericht bij het connectieverzoek. De teller eronder laat daarom zien hoeveel ruimte er is voor het bericht bij het verzoek. Je Machine bepaalt bij het versturen welke van de twee het wordt. Iemand die in de tussentijd met jou connecties heeft gemaakt, krijgt het bericht.

Een stap die volgt op acceptatie, wordt vanzelf na acceptatie verstuurd. Voor elke andere stap kun je instellen dat die naar iedereen gaat, alleen naar mensen met wie je connecties hebt of alleen naar mensen met wie je geen connecties hebt. De stap wordt direct verstuurd, of enkele minuten, uren of dagen na de vorige stap of nadat de uitnodiging is geaccepteerd. Je kunt stappen toevoegen, verwijderen en verplaatsen.

Zet `first_name`, `name`, `company` of `personal_line` tussen accolades om ze in te vullen. Iemand voor wie een waarde onbekend is, wordt overgeslagen. De reden staat in de lijst.

Druk op **Goedkeuren en inschakelen**. Eerst wordt de reeks opgeslagen. Als er iets is waardoor de reeks niet kan worden ingeschakeld, zie je in het venster wat je moet aanpassen en bij welk veld. Je teksten blijven opgeslagen. Een tijdelijke aanduiding moet accolades hebben: `first_name` zonder accolades zou als dat woord worden verstuurd en wordt daarom niet geaccepteerd. Als je het venster sluit terwijl er niet-opgeslagen wijzigingen zijn, wordt eerst om bevestiging gevraagd.

Als je een tekst of stap wijzigt, wordt de reeks gepauzeerd tot je hem opnieuw goedkeurt.

Een limiet boven de limiet van je account wordt niet geaccepteerd. Verhoog eerst de limiet via **Limieten** op de LinkedIn-kaart.

Druk onder **People** op **Mensen toevoegen** en plak LinkedIn-profiellinks, één per regel, of kies **Een CSV uploaden** met per regel een link, naam en bedrijf. Je kunt maximaal 500 mensen tegelijk toevoegen. In de lijst zie je voor elke persoon de stap en status. **Stoppen** beëindigt de reeks voor een persoon. Met **Verwijderen** haal je die persoon uit de reeks.

In de lijst staat wanneer een stap is overgeslagen omdat de voorwaarde niet van toepassing was, bijvoorbeeld: "Stap 1 overgeslagen: geen connectie". Er is dan niets verstuurd voor die stap. Als de teksten van iemand die je hebt toegevoegd een persoonlijke regel nodig hebben, maar die ontbreekt, zie je meteen **Geen persoonlijke regel: voeg er een toe om te versturen**.

De reeks voor iemand stopt als diegene je schrijft, al is uitgenodigd, niet kan worden gevonden of een andere naam op het profiel heeft staan, of als je op **Stoppen** drukt.

Een verkorte voornaam geldt als dezelfde naam, zoals Alex voor Alexander of Bob voor Robert. De berichten gebruiken de naam waarmee de persoon is toegevoegd. Als de reeks voor iemand is gestopt omdat het profiel een andere naam heeft, voeg die persoon dan opnieuw toe met de naam op het profiel. De reeks gaat verder vanaf het punt waarop die was gestopt. Eerder verstuurde berichten worden niet opnieuw verstuurd.

### Een eigen regel

Zet `personal_line` tussen accolades in een bericht bij een uitnodiging of in een bericht om voor elke persoon iets anders te zeggen. Onder het bericht laat het venster zien hoeveel tekens er nog voor de regel over zijn.

De persoon die iemand toevoegt, schrijft de regel: jij, in een CSV met de kop `link,name,company,personal_line`, of een sleutel, voor elke persoon. Je keurt de teksten eromheen één keer goed. De regel zelf wordt verstuurd zoals die is geschreven, zonder aparte goedkeuring.

Bij **People** zie je de berichten voor elke persoon zoals ze worden verstuurd, met de persoonlijke regel vetgedrukt. Eerst zie je wie als eerste een regel nodig heeft, daarna wie aan de beurt is. Druk verderop op **Berichten weergeven**. Met **Regel bewerken** kun je de regel wijzigen tot die is verstuurd. De reeks blijft gewoon actief. Met **Stoppen** beëindig je de reeks voor die persoon. Iemand zonder regel wordt overgeslagen. Druk op **Regel schrijven** om de reeks voor die persoon voort te zetten. Activiteit laat zien wat er is verstuurd.

Een regel is één regel gewone tekst van maximaal 300 tekens, zonder tijdelijke aanduidingen of links. In een bericht bij een uitnodiging moet de tekst samen met de rest binnen LinkedIns limiet van 200 tekens passen. Dat wordt gecontroleerd wanneer je de regel toevoegt.

### Limieten en verstuururen

**Limieten** in de lijst met reeksen gelden voor je hele LinkedIn-account, voor alle reeksen samen. Antwoorden in de Inbox tellen mee:

- Connectieverzoeken: 20 per dag, 5 per uur
- Berichten: 50 per dag, 10 per uur

Elke reeks heeft ook een eigen dagelijkse en uurlijkse limiet voor nieuwe mensen, die nooit hoger mag zijn dan de limiet van je account.

Een reeks verstuurt berichten tijdens de ingestelde verstuururen. Standaard zijn dat je werkuren, tenzij je andere tijden kiest. De berichten worden gelijkmatig over die uren verspreid, zodat ze nooit in één keer worden verstuurd. Ook een stap die meteen zou worden verstuurd, wacht op die uren. Buiten die uren zie je bij een persoon: "Wordt om 09:00 verstuurd". Als een limiet is bereikt, zie je "Wacht op de uurlimiet" of "Wacht op de limiet van morgen". Er gaat niets verloren. Elke reeks laat zien wanneer het volgende bericht gepland staat.

### Mensen toevoegen met je API-sleutel

Zapier, Make of je eigen script kan mensen toevoegen met een sleutel met lees- en bewerkingsrechten. Druk in de reeks onder **Wie mensen kan toevoegen** op **Nieuwe sleutel**. Er wordt een sleutel met lees- en bewerkingsrechten aangemaakt, met de naam van de reeks. De sleutel is één jaar geldig en wordt aangevinkt. Kopieer de sleutel meteen: hij wordt maar één keer getoond. Sla de reeks op, of keur hem opnieuw goed als hij actief is. Een sleutel die je hebt gemaakt via **Instellingen** en **Apps** staat ook in dezelfde lijst. Verstuur daarna één verzoek per persoon:

- `POST` naar het adres `/mcp` van je Machine, met de header `Authorization: Bearer` en je sleutel, en `Content-Type: application/json`.
- De inhoud: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` en `personal_line` zijn optioneel. Laat `personal_line` weg als de teksten die niet gebruiken. Als de teksten die wel gebruiken, wordt iemand voor wie die waarde ontbreekt overgeslagen. Het antwoord vermeldt dat.
- Iemand twee keer toevoegen verandert niets, ook de persoonlijke regel niet.
- Een sleutel kan maximaal 500 mensen per dag toevoegen. Iemand die al in de reeks staat, telt niet mee. Daarna vermeldt het antwoord wanneer je weer mensen kunt toevoegen.

`list_linkedin_sequences` geeft de namen van je reeksen en `needs_personal_line` geeft de namen van de mensen in een reeks waarvan de teksten die gebruiken. Een AI die is gekoppeld aan Ask kan dezelfde twee tools gebruiken. AI's die zijn gekoppeld met lees- en bewerkingsrechten, zoals ChatGPT of Claude, staan ook onder **Wie mensen kan toevoegen**. Als ze zijn aangevinkt, kunnen ze op dezelfde manier mensen toevoegen.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies LinkedIn.
2. Kies **Werk** (met het bedrijf) of **Privé** en druk op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in via de browser van je Machine. Zodra je bent ingelogd, wordt de koppeling vanzelf gemaakt.

Op een gehoste Machine kun je ook naar je installatiepagina op app.themachine.computer/setup gaan. Open **Meer bronnen**, kies LinkedIn en log in wanneer daarom wordt gevraagd. Druk daarna op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, lees dan [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

De eerste keer dat je Machine inlogt, stuurt LinkedIn vaak een code per e-mail. Typ die in het inlogvenster onder **Code** en druk op **Inloggen**. De pagina blijft staan terwijl je de code invoert.

Als LinkedIn teruggaat naar het begin of er na twee minuten niets gebeurt, wacht dan een minuut en druk op **Opnieuw proberen**. Als LinkedIn een robotcontrole toont, rond die dan af in de browser van je Machine.

## De koppeling verwijderen

- In het dashboard: open **Koppelingen**, kies LinkedIn en ga naar **Details**. Druk daarna op **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast LinkedIn op je installatiepagina drukken.

## Uitloggen op LinkedIn

Open in LinkedIn Instellingen, Inloggen en beveiliging, Waar je bent ingelogd. Log daar uit bij de sessie van de browser van je Machine.
