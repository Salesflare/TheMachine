---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de eigen browser van je Machine terwijl je bent ingelogd. Berichten worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, machine/people/linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 9900d0d2cebeedc5
---
## Wat er wordt gelezen

Je LinkedIn-berichten. Je Machine leest ze af en toe tijdens je wakkere uren in zijn eigen browser, waarin je bent ingelogd. Hij markeert niets als gelezen. Ook antwoorden in gesprekken die je hebt gearchiveerd en berichtverzoeken komen binnen. Spam blijft buiten beeld.

Bestanden, foto's, GIF's, video's en spraakberichten staan onder het bericht in [Inbox](inbox.md) en bij to-do's. Tik op een bijlage om het gesprek in LinkedIn te openen. Reviews en gekoppelde AI's kunnen zien wat er als bijlage is toegevoegd. Je Machine downloadt de bijlagen niet.

Als LinkedIn de naam en grootte van een bestand doorgeeft, worden die getoond. Gedeelde berichten, profielen en doorgestuurde berichten krijgen een label met hun titel als LinkedIn die meestuurt.

Als je Machine een LinkedIn-bericht eerst ontvangt via [Android-meldingen](android.md), kan hij LinkedIn tijdens je wakkere uren eerder controleren. Per koppeling doet hij hoogstens één extra controle per vijf minuten. Als de browser bezig is, probeert hij het kort daarna opnieuw. Het volledige bericht vervangt de preview in [Inbox](inbox.md).

In [Inbox](inbox.md) markeert **Gelezen** het laatste bericht dat LinkedIn als gelezen aangeeft. Je Machine gebruikt alleen leesbevestigingen die LinkedIn tijdens de gewone synchronisatie doorgeeft. Als LinkedIn geen leesbevestiging deelt, wordt **Gelezen** niet getoond.

## Titels en bedrijven

Je Machine houdt ook de titels en bedrijven van je LinkedIn-connecties in de gaten voor de mensen die al in je Graph staan, op basis van je lijst met Koppelingen. Hij opent hun profielen niet en voegt geen nieuwe mensen toe. Als iemands titel of bedrijf verandert, staat dat op de tijdlijn, bijvoorbeeld: "Nu Head of Sales bij Acme, was Sales Lead bij Acme".

De titel komt uit hun kopregel, zoals "Head of Sales bij Acme" of "VP Sales and Strategy", en is nooit een slogan. Je Machine herkent mensen aan hun profiellink, of aan hun naam en bedrijf. Als er geen bedrijf is om mee te vergelijken, volstaat een volledige naam die maar bij één persoon in je Graph hoort. Op hun pagina staat ook hoelang je al met elkaar verbonden bent.

Je Machine leest heel langzaam: één pagina per keer, met minuten ertussen, een paar dozijn pagina's per dag en alleen overdag. Voor zo'n 3.000 connecties heeft hij ongeveer vier dagen nodig. Als LinkedIn tegenwerkt, stopt hij tot de volgende dag.

## Wat je Machine kan versturen

Een antwoord in [Inbox](inbox.md), of een bericht dat je goedkeurt bij een to-do. Een antwoord wordt verstuurd zodra je op **Versturen** drukt, vanuit Inbox of een to-do. Antwoorden worden op volgorde verstuurd via de browser van je Machine, waarin je bent ingelogd. Terwijl je Machine oudere berichten leest, kan hij antwoorden versturen via een tabblad op de achtergrond. Als LinkedIn een antwoord niet bevestigt, controleert je Machine of het is verstuurd, zonder het opnieuw te versturen.

Als een concept aan een profiel is gericht, linkt het verzendvoorbeeld naar de openbare gebruikersnaam van de ontvanger. Is die niet bekend, dan wordt **LinkedIn-profiel** getoond.

De LinkedIn-welkomstberichten hieronder volgen hun eigen schema nadat je de teksten hebt goedgekeurd.

LinkedIn biedt hiervoor geen officiële manier. Lezen en af en toe een bericht versturen dat je hebt goedgekeurd, levert zeer waarschijnlijk geen problemen op. Massaal of automatisch berichten versturen kan ervoor zorgen dat een account wordt geblokkeerd.

Reacties staan bij het bericht waarop ze zijn geplaatst. Beweeg de muis over een bericht of houd het ingedrukt om met je gekoppelde LinkedIn-account te reageren. Kies dezelfde emoji opnieuw om je reactie te verwijderen.

## LinkedIn-welkomstberichten

De preset **Nieuwe aanmeldingen verwelkomen** bij LinkedIn-reeksen heet mensen welkom die een connectie van jou toevoegt. Het werkt als een aanmeldstap in Zapier: eerst een connectieverzoek met een bericht, dan twee uur na acceptatie een bericht en drie dagen later nog een.

Gebruik **Nieuwe aanmeldingen verwelkomen** bij **LinkedIn-reeksen** om dit in te stellen. Als reeksen zijn uitgeschakeld, gebruik je de losse welkomstfunctie:

1. Open op de LinkedIn-kaart bij **Koppelingen** **LinkedIn-welkomstberichten** en druk op **Instellen**.
2. Schrijf het bericht en de twee andere berichten. Zet in een van de drie velden `first_name` tussen accolades om de voornaam van de persoon in te voegen. De teller bij het bericht schat de lengte met een lange voornaam.
3. Stel de dagelijkse uitnodigingslimiet in. Kies onder **Voegt mensen toe** de sleutel waarmee mensen worden toegevoegd. Heb je geen sleutel voor lezen en bewerken, volg dan **Sleutel toevoegen** naar **Instellingen**, **Apps**.
4. Druk op **Goedkeuren en inschakelen**.

Daarna verstuurt de functie de berichten automatisch tijdens je werkuren. Mensen met wie je al verbonden bent of die je al hebt uitgenodigd, worden overgeslagen. De berichten aan iemand stoppen als die persoon je schrijft of als er een andere naam op het profiel staat. Elke uitnodiging en elk bericht wordt weergegeven bij Activiteit.

Als je een tekst wijzigt, wordt de functie gepauzeerd totdat je opnieuw goedkeurt. De functie wordt ook gepauzeerd als je Machine je uitlogt bij LinkedIn of om een beveiligingscontrole vraagt. **LinkedIn-welkomstberichten** op de kaart laat dan zien dat je actie moet ondernemen en waarom. Je kunt de functie ook **Pauzeren** of **Stoppen**.

De sleutel start de functie voor iemand met de tool `start_linkedin_welcome`, met `name` en `linkedin_url`.

## LinkedIn-reeksen

LinkedIn-reeksen zijn beschikbaar zodra je LinkedIn koppelt. Elke nieuwe reeks blijft uitgeschakeld totdat je die goedkeurt. Heb je de welkomstfunctie al ingesteld, dan blijven de teksten, mensen en goedkeuring behouden.

Open op de LinkedIn-kaart bij **Koppelingen** **LinkedIn-reeksen**. Ingeklapt zie je hoeveel reeksen actief of gepauzeerd zijn en wanneer het volgende bericht wordt verstuurd. De lijst opent vanzelf als een reeks je aandacht nodig heeft. Anders blijft hij zoals je hem hebt achtergelaten.

Als de browser van je Machine bezig is of opnieuw wordt opgestart, wacht een reeks en probeert hij het vanzelf opnieuw. Een reeks wordt alleen gepauzeerd als jij iets moet doen. Open hem met **Bewerken** om te zien waarom en druk op **Hervatten** zodra het probleem is opgelost.

Druk op **Nieuwe reeks** en kies een van de drie opties:

- **Bestaande connecties een bericht sturen (2 berichten)**: een bericht, gevolgd door een tweede bericht.
- **Connectieverzoek of bericht sturen, bedanken na acceptatie**: een stap **Bericht of uitnodiging** en een bedankje binnen een uur nadat de uitnodiging is geaccepteerd.
- **Nieuwe aanmeldingen verwelkomen**: de LinkedIn-welkomstfunctie.

Elke stap is een uitnodiging, een connectieverzoek met een optioneel bericht of een bericht. Een stap **Bericht of uitnodiging** heeft één tekst: die wordt als bericht verstuurd naar iemand met wie je verbonden bent, en als bericht bij het connectieverzoek naar alle anderen. Daarom laat de teller eronder zien hoeveel ruimte er is voor het bericht bij het verzoek. Op het moment van versturen wordt bepaald welke versie wordt gebruikt. Wie intussen met je verbonden is, krijgt het bericht.

Een stap na acceptatie volgt vanzelf. Voor elke andere stap kun je instellen dat die naar iedereen gaat, alleen naar mensen met wie je verbonden bent of alleen naar mensen met wie je niet verbonden bent. De stap wordt meteen verstuurd, of een aantal minuten, uren of dagen na de vorige stap of nadat de uitnodiging is geaccepteerd. Je kunt stappen toevoegen, verwijderen en verplaatsen.

Zet `first_name`, `name`, `company` of `personal_line` tussen accolades om deze gegevens in te vullen. Iemand zonder bekende waarde voor een van die gegevens wordt overgeslagen. De reden staat in de lijst.

Druk op **Goedkeuren en inschakelen**. De reeks wordt eerst opgeslagen. Als er iets is waardoor de reeks niet kan worden ingeschakeld, laat het venster zien wat je moet aanpassen en bij welk veld. Je teksten blijven opgeslagen. Een placeholder moet tussen accolades staan: zonder accolades zou `first_name` als gewone tekst worden verstuurd, dus wordt die niet geaccepteerd. Als je het venster sluit met niet-opgeslagen wijzigingen, wordt eerst om bevestiging gevraagd.

Als je een tekst of stap wijzigt, wordt de reeks gepauzeerd totdat je die opnieuw goedkeurt.

Een limiet die hoger is dan de limiet van je account wordt niet geaccepteerd. Verhoog eerst de limiet via **Limieten** op de LinkedIn-kaart.

Druk onder **People** op **Mensen toevoegen** en plak LinkedIn-profiellinks, één per regel, of druk op **Een CSV uploaden** met per regel een link, naam en bedrijf. Je kunt maximaal 500 mensen tegelijk toevoegen. In de lijst zie je de stap en status van elke persoon. Met **Stoppen** beëindig je de reeks voor iemand. Met **Verwijderen** haal je die persoon uit de lijst.

In de lijst staat wanneer een stap is overgeslagen omdat de voorwaarde niet van toepassing was, bijvoorbeeld: "Stap 1 overgeslagen: niet verbonden". Er is dan niets verstuurd. Bij iemand die is toegevoegd zonder de persoonlijke regel die voor hun berichten nodig is, staat meteen **Geen persoonlijke regel: voeg er een toe om te versturen**.

Een reeks voor iemand stopt als die persoon je schrijft, al is uitgenodigd, niet wordt gevonden, een andere naam op het profiel heeft of als je op **Stoppen** drukt.

Een korte vorm van een voornaam telt als dezelfde naam, bijvoorbeeld Alex voor Alexander of Bob voor Robert. In berichten wordt de naam gebruikt waarmee iemand is toegevoegd. Als iemand is gestopt omdat er een andere naam op het profiel staat, voeg die persoon dan opnieuw toe met de naam op het profiel. De reeks gaat verder vanaf waar die was gestopt. Berichten die al zijn verstuurd, worden niet opnieuw verstuurd.

### Een persoonlijke regel

Zet `personal_line` tussen accolades in een uitnodigingsbericht of bericht om voor elke persoon iets anders te schrijven. Onder het bericht laat het venster zien hoeveel tekens er nog over zijn voor de persoonlijke regel.

De persoon die iemand toevoegt, schrijft de regel: jij, in een CSV met de kop `link,name,company,personal_line`, of een sleutel, voor elke persoon afzonderlijk. Je keurt de teksten eromheen één keer goed. De regel zelf wordt verstuurd zoals die is geschreven, zonder aparte goedkeuring.

Bij **People** zie je de berichten voor elke persoon zoals ze worden verstuurd, met de persoonlijke regel vetgedrukt. Eerst zie je wie als eerste een regel nodig heeft, daarna wie er aan de beurt is. Druk verderop op **Berichten weergeven**. Met **Regel bewerken** wijzig je de regel totdat die is verstuurd. De reeks loopt ondertussen door. Met **Stoppen** beëindig je de reeks voor die persoon. Iemand zonder regel wordt overgeslagen. Druk op **Regel schrijven** om die persoon weer verder te laten gaan. Bij Activiteit zie je wat er is verstuurd.

Een regel bestaat uit één regel gewone tekst van maximaal 300 tekens, zonder placeholders of links. In een uitnodigingsbericht moet de regel samen met de rest binnen LinkedIns limiet van 200 tekens passen. Dit wordt gecontroleerd wanneer je de regel toevoegt.

### Limieten en verzendtijden

De **Limieten** in de lijst met reeksen gelden voor je hele LinkedIn-account, voor alle reeksen samen. Antwoorden vanuit Inbox tellen ook mee:

- Connectieverzoeken: 20 per dag, 5 per uur
- Berichten: 50 per dag, 10 per uur

Elke reeks heeft ook eigen dagelijkse en uurlimieten voor nieuwe mensen. Die zijn nooit hoger dan de limieten van je account.

Een reeks spreidt berichten over de verzendtijden, standaard je werkuren tenzij je andere tijden kiest. Ook een stap die meteen moet worden verstuurd, wacht op de ingestelde tijden en limieten. Bij elke reeks zie je wanneer het volgende bericht gepland staat.

Bij **People** staat alleen bij de persoon die als volgende aan de beurt is wanneer die wordt verstuurd. Bij latere personen staat een schatting, afgerond op vijf minuten voor vandaag of morgen, en verder in de toekomst alleen de weekdag. Schattingen kunnen veranderen als mensen antwoorden of uitnodigingen accepteren, of als andere berichten de limieten van het account gebruiken. Voor iemand die nog een persoonlijke regel nodig heeft, op acceptatie wacht of pas veel later aan de beurt is, wordt geen schatting getoond.

### Mensen toevoegen met je API-sleutel

Zapier, Make of je eigen script kan mensen toevoegen met een sleutel voor lezen en bewerken. Druk in de reeks onder **Wie mensen kan toevoegen** op **Nieuwe sleutel**. Hiermee maak je een sleutel voor lezen en bewerken met de naam van de reeks, die een jaar geldig is, en wordt die aangevinkt. Kopieer de sleutel meteen: hij wordt maar één keer getoond. Sla op, of keur de reeks opnieuw goed als die actief is. Een sleutel die je hebt gemaakt via **Instellingen**, **Apps** staat ook in dezelfde lijst. Verstuur daarna één verzoek per persoon:

- `POST` naar het `/mcp`-adres van je Machine, met de header `Authorization: Bearer` en je sleutel, en `Content-Type: application/json`.
- De inhoud: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` en `personal_line` zijn optioneel. Laat `personal_line` weg als de teksten die niet gebruiken. Als de teksten die wel gebruiken, wordt iemand zonder deze waarde overgeslagen en vermeldt het antwoord dat.
- Als je iemand twee keer toevoegt, verandert er niets. Dat geldt ook voor hun persoonlijke regel.
- Met een sleutel kun je maximaal 500 mensen per dag toevoegen. Mensen die al in de reeks staan, tellen niet mee. Daarna vermeldt het antwoord wanneer je weer mensen kunt toevoegen.

`list_linkedin_sequences` geeft de namen van je reeksen. `needs_personal_line` geeft de persoonlijke regel voor een reeks waarvan de teksten die gebruiken. Een gekoppelde AI in Ask kan dezelfde twee tools gebruiken. AI's met een koppeling voor lezen en bewerken, zoals ChatGPT of Claude, staan ook onder **Wie mensen kan toevoegen**. Als de optie is aangevinkt, kunnen ze op dezelfde manier mensen toevoegen.

## Koppelen

1. Open in het dashboard **Koppelingen**, dan **Chat** en kies LinkedIn.
2. Kies **Werk** (met het bijbehorende bedrijf) of **Privé** en druk op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in via de browser van je Machine. Zodra je bent ingelogd, wordt de koppeling automatisch gemaakt.

Op een gehoste Machine kun je ook naar je installatiepagina op app.themachine.computer/setup gaan: open **Meer bronnen**, open LinkedIn, log in wanneer daarom wordt gevraagd en druk op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, bekijk dan [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

De eerste keer dat je Machine inlogt, stuurt LinkedIn vaak een code per e-mail. Voer die in het inlogvenster onder **Code** in en druk op **Inloggen**. De pagina blijft open terwijl je de code invoert.

Als LinkedIn teruggaat naar het begin, of er na twee minuten niets gebeurt, wacht dan een minuut en druk op **Opnieuw proberen**. Als LinkedIn een robotcontrole toont, voltooi die dan in de browser van je Machine.

## Ontkoppelen

- In het dashboard: open **Koppelingen**, open LinkedIn, kies **Details** en druk op **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook op je installatiepagina op **Verwijderen** naast LinkedIn drukken.

## Uitloggen bij LinkedIn

Open in LinkedIn Instellingen, Inloggen en beveiliging, Waar je bent ingelogd en log uit bij de sessie van de browser van je Machine.
