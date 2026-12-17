---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de eigen browser van je Machine, waar je bent ingelogd. Hij verstuurt pas antwoorden nadat je ze hebt goedgekeurd.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 43ca56f62af73100
---
## Wat hij leest

Je LinkedIn-berichten. Je Machine leest ze af en toe tijdens je wakkere uren in zijn eigen browser, waar je bent ingelogd. Hij markeert niets als gelezen. Ook antwoorden in gesprekken die je hebt gearchiveerd en berichtverzoeken komen binnen. Spam blijft buiten beeld.

Als je Machine eerst een LinkedIn-bericht ontvangt via [Android-meldingen](android.md), kan hij LinkedIn tijdens je wakkere uren eerder controleren. Per koppeling doet hij maximaal één extra controle per vijf minuten. Als de browser bezig is, probeert hij het even later opnieuw. Het volledige bericht vervangt de voorbeeldtekst in de [Inbox](inbox.md).

In de [Inbox](inbox.md) geeft **Gelezen** aan welk laatste bericht LinkedIn als gelezen meldt. Je Machine gebruikt alleen leesbevestigingen die LinkedIn tijdens de gewone synchronisatie doorgeeft. Als LinkedIn geen leesbevestiging deelt, verschijnt er geen markering **Gelezen**.

## Functies en bedrijven

Hij houdt ook de functies en bedrijven van je LinkedIn-connecties in de lijst Koppelingen bij, voor mensen die al in je Graph staan. Hij opent hun profielen niet en voegt geen nieuwe mensen toe. Als iemands functie of bedrijf verandert, zie je dat op hun tijdlijn, bijvoorbeeld: "Nu Head of Sales bij Acme, was Sales Lead bij Acme".

De functie komt uit hun kopregel, zoals "Head of Sales bij Acme" of "VP Sales and Strategy", nooit uit een slogan. Hij zoekt ze op via hun profiellink, of op naam en bedrijf. Als er geen bedrijf is om mee te vergelijken, is het voldoende dat hun volledige naam bij maar één persoon in je Graph voorkomt. Op hun pagina staat ook hoelang je al met ze verbonden bent.

Hij leest heel langzaam: één pagina tegelijk, met minuten ertussen, een paar dozijn pagina's per dag en alleen overdag. Ongeveer 3.000 connecties kosten zo'n vier dagen. Als LinkedIn bezwaar maakt, stopt hij tot de volgende dag.

## Wat hij kan versturen

Een antwoord in de [Inbox](inbox.md), of een bericht dat je goedkeurt bij een to-do. Een antwoord wordt verstuurd zodra je op **Versturen** drukt, vanuit de Inbox of een to-do. Antwoorden worden op volgorde verstuurd via de browser van je Machine, waar je bent ingelogd. Bij het versturen van antwoorden kan hij op de achtergrond een tabblad hergebruiken terwijl je Machine oudere berichten leest. Als LinkedIn een antwoord niet bevestigt, controleert je Machine of het is verstuurd zonder het opnieuw te versturen.

Als een concept aan een profiel is gericht, linkt het verzendvoorbeeld naar de openbare gebruikersnaam van de ontvanger. Als die gebruikersnaam onbekend is, zie je **LinkedIn-profiel**.

De LinkedIn-welkomstberichten hieronder volgen hun eigen schema nadat je de teksten hebt goedgekeurd.

LinkedIn biedt geen officiële manier om dit te doen. Lezen en af en toe een bericht versturen dat je hebt goedgekeurd, leidt zeer waarschijnlijk niet tot problemen. Massaal of automatisch versturen kan ervoor zorgen dat een account wordt geblokkeerd.

Reacties verschijnen bij het bericht waarop ze zijn geplaatst. Beweeg de muis over een bericht of houd het ingedrukt om te reageren via je gekoppelde LinkedIn-account. Kies dezelfde emoji opnieuw om de reactie te verwijderen.

## LinkedIn-welkomstberichten

De preset **Nieuwe aanmeldingen verwelkomen** in LinkedIn-reeksen verwelkomt de mensen die een van je connecties toevoegt, zoals een aanmeldstap in Zapier: eerst een connectieverzoek met een notitie, daarna een bericht 2 uur nadat ze het verzoek hebben geaccepteerd en nog een bericht 3 dagen later.

Gebruik **Nieuwe aanmeldingen verwelkomen** in **LinkedIn-reeksen** om dit in te stellen. Als reeksen zijn uitgeschakeld, gebruik je de zelfstandige welkomstberichten:

1. Open op de LinkedIn-kaart in **Koppelingen** **LinkedIn-welkomstberichten** en druk op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet `first_name` tussen accolades in een van de drie velden om de voornaam van de persoon in te voegen. De teller voor de notitie schat de lengte met een lange voornaam.
3. Stel de dagelijkse uitnodigingslimiet in. Kies onder **Voegt mensen toe** de sleutel waarmee mensen worden toegevoegd. Heb je geen sleutel met lees- en bewerkingsrechten? Volg dan **Sleutel toevoegen** via **Instellingen** en **Apps**.
4. Druk op **Goedkeuren en inschakelen**.

Vanaf dat moment verstuurt hij deze berichten automatisch tijdens je werkuren. Hij slaat mensen met wie je al verbonden bent of die je al hebt uitgenodigd over. Ook stopt hij voor iemand zodra diegene je schrijft of een andere naam op het profiel heeft staan. Elke uitnodiging en elk bericht verschijnt bij Activiteit.

Als je een tekst wijzigt, wordt de reeks gepauzeerd tot je hem opnieuw goedkeurt. Ook voorzichtig handelen pauzeert de reeks. Dat gebeurt ook als LinkedIn je Machine uitlogt of om een beveiligingscontrole vraagt. **LinkedIn-welkomstberichten** op de kaart laat dan zien dat hij je nodig heeft en waarom. Je kunt de reeks ook **Pauzeren** of **Stoppen**.

De sleutel start de reeks voor iemand met de tool `start_linkedin_welcome`, met `name` en `linkedin_url`.

## LinkedIn-reeksen

LinkedIn-reeksen zijn beschikbaar zodra je LinkedIn koppelt. Elke nieuwe reeks blijft uitgeschakeld tot je hem goedkeurt. Als je de welkomstberichten al hebt ingesteld, blijven de teksten, mensen en goedkeuring behouden.

Open op de LinkedIn-kaart in **Koppelingen** **LinkedIn-reeksen**. Ingeklapt zie je hoeveel reeksen actief of gepauzeerd zijn en wanneer de volgende wordt verstuurd. De lijst wordt vanzelf geopend als een reeks je nodig heeft. Anders blijft hij zoals je hem hebt achtergelaten.

Druk op **Nieuwe reeks** en kies een van de drie startpunten:

- **Bestaande connecties een bericht sturen (2 berichten)**: een bericht, gevolgd door een tweede bericht.
- **Connectieverzoek of bericht sturen, bedanken na acceptatie**: een stap **Bericht of uitnodiging**, gevolgd door een bedankje binnen een uur nadat ze het verzoek hebben geaccepteerd.
- **Nieuwe aanmeldingen verwelkomen**: de LinkedIn-welkomstberichten.

Elke stap is een uitnodiging, een connectieverzoek met een optionele notitie of een bericht. Een stap **Bericht of uitnodiging** heeft één tekst: die wordt als bericht verstuurd naar iemand met wie je verbonden bent en als notitie bij het connectieverzoek naar iemand anders. De teller eronder laat dus zien hoeveel ruimte er is voor de notitie. Op het moment van versturen wordt bepaald welke van de twee het is. Iemand die intussen met je verbonden is, krijgt het bericht.

Een stap die volgt op acceptatie, wordt vanzelf na die acceptatie uitgevoerd. Elke andere stap gaat naar iedereen, alleen naar mensen met wie je verbonden bent of alleen naar mensen met wie je niet verbonden bent. Je kunt de stap meteen versturen, of een aantal minuten, uren of dagen na de vorige stap of na acceptatie. Je kunt stappen toevoegen, verwijderen en verplaatsen.

Zet `first_name`, `name`, `company` of `personal_line` tussen accolades om deze waarden in te vullen. Iemand voor wie een waarde onbekend is, wordt overgeslagen. De reden staat in de lijst.

Druk op **Goedkeuren en inschakelen**. De reeks wordt eerst opgeslagen. Als er iets is waardoor hij niet kan worden ingeschakeld, laat het venster zien wat je moet aanpassen en bij welk veld. Je teksten blijven opgeslagen. Een tijdelijke aanduiding moet accolades hebben: `first_name` zou anders als dat woord worden verstuurd en wordt daarom niet geaccepteerd. Als je het venster met niet-opgeslagen wijzigingen sluit, wordt eerst om bevestiging gevraagd.

Als je een tekst of stap wijzigt, wordt de reeks gepauzeerd tot je hem opnieuw goedkeurt.

Een limiet die hoger is dan die van je account wordt niet geaccepteerd. Verhoog de limiet eerst met **Limieten** op de LinkedIn-kaart.

Druk onder **Mensen** op **Mensen toevoegen** en plak LinkedIn-profiellinks, één per regel. Of **Een CSV uploaden** met per regel een link, naam en bedrijf. Je kunt maximaal 500 mensen tegelijk toevoegen. In de lijst zie je de stap en status van elke persoon. **Stoppen** beëindigt de reeks voor een persoon. Met **Verwijderen** haal je iemand uit de reeks.

In de lijst staat wanneer een stap is overgeslagen omdat de voorwaarde niet van toepassing was, bijvoorbeeld "Stap 1 overgeslagen: niet verbonden". Er is dan niets verstuurd. Als iemand is toegevoegd zonder de persoonlijke regel die nodig is voor de berichten, zie je meteen **Geen persoonlijke regel: voeg er een toe om te versturen**.

De reeks voor iemand stopt als diegene je schrijft, al is uitgenodigd, niet wordt gevonden, een andere naam op het profiel heeft staan of als je op **Stoppen** drukt.

Een verkorte voornaam telt als dezelfde naam, bijvoorbeeld Alex voor Alexander of Bob voor Robert. In hun berichten wordt de naam gebruikt waarmee ze zijn toegevoegd. Als iemand is gestopt omdat de naam op het profiel anders is, voeg je die persoon opnieuw toe met de naam op het profiel. De reeks gaat verder vanaf het punt waar hij is gestopt. Er wordt niets opnieuw verstuurd.

### Een persoonlijke regel

Zet `personal_line` tussen accolades in een uitnodigingsnotitie of bericht om voor elke persoon iets anders te zeggen. Onder de notitie zie je in het venster hoeveel tekens er nog over zijn.

Wie de persoon toevoegt, schrijft de regel: jij, in een CSV met de kop `link,name,company,personal_line`, of een sleutel, per persoon. Je keurt de teksten eromheen één keer goed. De regel zelf wordt verstuurd zoals die is geschreven, zonder aparte goedkeuring.

Bij **Mensen** zie je de berichten voor elke persoon zoals ze worden verstuurd, met hun regel vetgedrukt: eerst de persoon voor wie als eerste een regel nodig is, daarna wie volgt. Druk verderop op **Berichten weergeven**. Met **Regel bewerken** kun je de regel aanpassen tot hij is verstuurd. De reeks blijft ondertussen actief. Met **Stoppen** beëindig je de reeks voor die persoon. Iemand zonder regel wordt overgeslagen. Druk op **Regel schrijven** om de reeks voor die persoon voort te zetten. Bij Activiteit zie je wat er is verstuurd.

Een regel is één regel gewone tekst van maximaal 300 tekens, zonder tijdelijke aanduidingen of links. In een uitnodigingsnotitie moet de regel samen met de rest binnen de limiet van 200 tekens van LinkedIn passen. Dat wordt gecontroleerd wanneer je de regel toevoegt.

### Limieten en verzendtijden

**Limieten** in de lijst met reeksen gelden voor je hele LinkedIn-account, voor alle reeksen samen. Antwoorden vanuit de Inbox tellen ook mee:

- Connectieverzoeken: 20 per dag, 5 per uur
- Berichten: 50 per dag, 10 per uur

Elke reeks heeft ook een eigen dagelijkse en uurlijkse limiet voor nieuwe mensen. Die is nooit hoger dan de accountlimiet.

Een reeks verstuurt berichten tijdens de ingestelde verzendtijden. Standaard zijn dat je werkuren, tenzij je andere tijden kiest. Berichten worden gelijkmatig over die uren verspreid, zodat ze nooit in één keer worden verstuurd. Ook een stap die meteen moet worden verstuurd, wacht op die tijden. Buiten die tijden zie je bij iemand "Wordt om 09:00 verstuurd". Als een limiet is bereikt, zie je "Wacht op de uurlimiet" of "Wacht op de limiet van morgen". Er wordt niets overgeslagen. Elke reeks laat zien wanneer het volgende bericht gepland staat.

### Mensen toevoegen met je API-sleutel

Zapier, Make of je eigen script kan mensen toevoegen met een sleutel met lees- en bewerkingsrechten. Druk in de reeks onder **Wie mensen kan toevoegen** op **Nieuwe sleutel**. Er wordt een sleutel met lees- en bewerkingsrechten aangemaakt met de naam van de reeks. De sleutel is een jaar geldig en wordt aangevinkt. Kopieer de sleutel meteen: hij wordt maar één keer getoond. Sla de wijzigingen op of keur de reeks opnieuw goed als die actief is. Een sleutel die je hebt aangemaakt via **Instellingen** en **Apps** staat ook in dezelfde lijst. Verstuur daarna één verzoek per persoon:

- `POST` naar het `/mcp`-adres van je Machine, met de header `Authorization: Bearer` en je sleutel, en `Content-Type: application/json`.
- De inhoud: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` en `personal_line` zijn optioneel. Laat `personal_line` weg als de teksten die waarde niet gebruiken. Als ze die wel gebruiken, wordt iemand zonder die waarde overgeslagen en staat dat in het antwoord.
- Iemand twee keer toevoegen verandert niets, ook de persoonlijke regel niet.
- Een sleutel kan maximaal 500 mensen per dag toevoegen. Iemand die al in de reeks staat, telt niet mee. Als je daar overheen gaat, staat in het antwoord wanneer je het opnieuw kunt proberen.

`list_linkedin_sequences` geeft de namen van je reeksen. `needs_personal_line` geeft de namen van de reeksen waarvan de teksten die waarde gebruiken. Een gekoppelde AI in Ask kan dezelfde twee tools gebruiken. AI's die met lees- en bewerkingsrechten zijn gekoppeld, zoals ChatGPT of Claude, staan ook onder **Wie mensen kan toevoegen**. Als je ze aanvinkt, kunnen ze op dezelfde manier mensen toevoegen.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies LinkedIn.
2. Kies **Werk** (met het bedrijf) of **Privé** en druk daarna op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in via de browser van je Machine. De koppeling wordt automatisch gemaakt zodra je bent ingelogd.

Op een gehoste Machine kun je ook naar je installatiepagina op app.themachine.computer/setup gaan: open **Meer bronnen**, kies LinkedIn en log in wanneer daarom wordt gevraagd. Druk daarna op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, lees je [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

De eerste keer dat je Machine inlogt, stuurt LinkedIn vaak een code per e-mail. Typ de code in het inlogvenster bij **Code** en druk op **Inloggen**. De pagina blijft staan terwijl je typt.

Als LinkedIn teruggaat naar het begin of er na twee minuten niets gebeurt, wacht je een minuut en druk je op **Opnieuw proberen**. Als LinkedIn een robotcontrole laat zien, voltooi die dan in de browser van je Machine.

## Loskoppelen

- In het dashboard: open **Koppelingen**, open LinkedIn, kies **Details** en daarna **Ontkoppelen**. Hij stopt met lezen. Wat hij al heeft opgehaald, blijft bewaard.
- Op een gehoste Machine kun je ook op **Verwijderen** ernaast drukken op je installatiepagina.

## Uitloggen bij LinkedIn

Open in LinkedIn Instellingen, Inloggen en beveiliging, Waar je bent ingelogd, en log de sessie van de browser van je Machine uit.
