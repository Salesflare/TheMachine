---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de eigen browser van je Machine, waar je bent ingelogd. Hij reageert pas nadat je dit hebt goedgekeurd.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 0a794613ad97357f
---
## Wat hij leest

Je LinkedIn-berichten. Je Machine leest ze af en toe in zijn eigen browser, waar jij bent ingelogd, wanneer je wakker bent. Hij markeert niets als gelezen. Ook reacties in gesprekken die je hebt gearchiveerd en berichtverzoeken komen binnen. Spam blijft buiten beeld.

Bestanden, foto's, GIF's, video's en spraakberichten staan onder het bericht in [Inbox](inbox.md) en bij to-do's. Tik op een bijlage om het gesprek in LinkedIn te openen. Beoordelaars en gekoppelde AI's kunnen zien wat er is bijgevoegd. Je Machine downloadt de bijlagen niet.

Bestanden tonen hun naam en grootte als LinkedIn die gegevens doorgeeft. Gedeelde berichten, profielen en doorgestuurde berichten krijgen een label als LinkedIn hun titel meestuurt.

Als je Machine een LinkedIn-bericht eerst via [Android-meldingen](android.md) binnenkrijgt, kan hij LinkedIn overdag eerder controleren. Per koppeling voert hij hoogstens één extra controle per vijf minuten uit. Is de browser bezet, dan probeert hij het kort daarna opnieuw. Het volledige bericht vervangt het voorbeeld in [Inbox](inbox.md).

In [Inbox](inbox.md) geeft **Gelezen** aan welk laatste bericht LinkedIn als gelezen markeert. Je Machine gebruikt alleen leesbevestigingen die LinkedIn tijdens de gewone synchronisatie doorgeeft. Geeft LinkedIn geen bevestiging door, dan verschijnt er geen markering **Gelezen**.

## Functies en bedrijven

Je Machine houdt ook de functies en bedrijven van je LinkedIn-connecties up-to-date bij de mensen die al in je Graph staan, op basis van je lijst met connecties. Hij opent hun profielen niet en voegt geen nieuwe mensen toe. Verandert iemands functie of bedrijf, dan verschijnt dat in de tijdlijn, bijvoorbeeld: "Nu Head of Sales bij Acme, was Sales Lead bij Acme".

De functie komt uit iemands kopregel, zoals "Head of Sales at Acme" of "VP Sales and Strategy", nooit uit een slogan. Je Machine vindt mensen via hun profiellink, of op basis van hun naam en bedrijf. Als er geen bedrijf is om mee te vergelijken, volstaat een volledige naam die maar bij één persoon in je Graph hoort. Op hun pagina staat ook hoelang jullie al connecties zijn.

Je Machine leest heel langzaam: één pagina tegelijk, met minuten ertussen, enkele tientallen pagina's per dag en alleen overdag. Ongeveer 3.000 connecties kosten zo'n vier dagen. Als LinkedIn bezwaar maakt, stopt hij tot de volgende dag.

## Wat hij kan versturen

Een reactie in [Inbox](inbox.md), of een bericht dat je goedkeurt bij een to-do. Een reactie wordt verstuurd zodra je op **Versturen** drukt, vanuit Inbox of een to-do. Reacties worden op volgorde verstuurd via de browser van je Machine, waar jij bent ingelogd. Reacties kunnen op de achtergrond een tabblad hergebruiken terwijl je Machine oudere berichten leest. Bevestigt LinkedIn een reactie niet, dan controleert je Machine of die is verstuurd, zonder hem opnieuw te versturen.

Als een concept aan een profiel is gericht, linkt het verzendvoorbeeld naar de openbare gebruikersnaam van de ontvanger. Is die onbekend, dan staat er **LinkedIn-profiel**.

De LinkedIn-welkomstberichten hieronder volgen hun eigen schema zodra je de teksten goedkeurt.

LinkedIn biedt geen officiële manier om dit te doen. Lezen en af en toe een bericht versturen dat je hebt goedgekeurd, veroorzaken zeer waarschijnlijk geen problemen. Massaal of geautomatiseerd berichten versturen kan ertoe leiden dat een account wordt geblokkeerd.

Reacties verschijnen bij het bericht waarop ze zijn geplaatst. Beweeg de muis over een bericht of houd het ingedrukt om vanuit je gekoppelde LinkedIn-account te reageren. Kies dezelfde emoji opnieuw om de reactie te verwijderen.

## LinkedIn-welkomstberichten

De preset **Nieuwe aanmeldingen verwelkomen** in LinkedIn-reeksen verwelkomt mensen die door een van je connecties worden toegevoegd, net als een aanmeldstap in Zapier: eerst een connectieverzoek met een notitie, dan twee uur nadat die is geaccepteerd een bericht en drie dagen later nog een.

Gebruik **Nieuwe aanmeldingen verwelkomen** in **LinkedIn-reeksen** om dit in te stellen. Zijn reeksen uitgeschakeld, gebruik dan de losse welkomstberichten:

1. Open op de LinkedIn-kaart in **Koppelingen** **LinkedIn-welkomstberichten** en druk op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet `first_name` tussen accolades in een van de drie velden om de voornaam van de persoon in te voegen. De teller voor de notitie schat de lengte op basis van een lange voornaam.
3. Stel de dagelijkse uitnodigingslimiet in. Kies onder **Voegt mensen toe** de sleutel die mensen toevoegt. Heb je geen sleutel voor lezen en bewerken, volg dan **Sleutel toevoegen** bij **Instellingen**, **Apps**.
4. Druk op **Goedkeuren en inschakelen**.

Daarna verstuurt hij deze berichten automatisch tijdens je werkuren. Mensen met wie je al verbonden bent of die je al hebt uitgenodigd, slaat hij over. Hij stopt voor iemand zodra die persoon je schrijft of het profiel een andere naam heeft. Elke uitnodiging en elk bericht verschijnt in Activiteit.

Als je een tekst wijzigt, wordt de reeks gepauzeerd tot je opnieuw goedkeurt. Voorzichtigheid pauzeert de reeks ook, net als wanneer LinkedIn je Machine uitlogt of om een beveiligingscontrole vraagt. **LinkedIn-welkomstberichten** op de kaart geeft dan aan dat je actie nodig is en waarom. Je kunt de reeks ook **Pauzeren** of **Stoppen**.

De sleutel start dit voor iemand met de tool `start_linkedin_welcome`, en geeft daarbij `name` en `linkedin_url` door.

## LinkedIn-reeksen

LinkedIn-reeksen zijn beschikbaar zodra je LinkedIn koppelt. Elke nieuwe reeks blijft uitgeschakeld tot je hem goedkeurt. Heb je de welkomstberichten al ingesteld, dan blijven de teksten, mensen en goedkeuring behouden.

Open op de LinkedIn-kaart in **Koppelingen** **LinkedIn-reeksen**. Als het onderdeel is dichtgeklapt, zie je hoeveel reeksen aanstaan of zijn gepauzeerd en wanneer het volgende bericht wordt verstuurd. Het wordt vanzelf geopend als een reeks je aandacht nodig heeft. Anders blijft het zoals je het hebt achtergelaten.

Druk op **Nieuwe reeks** en kies een van de drie opties:

- **Bestaande connecties een bericht sturen (2 berichten)**: eerst een bericht en later nog een.
- **Connectieverzoek of bericht sturen, bedanken na acceptatie**: een stap **Bericht of uitnodiging**, gevolgd door een bedankje binnen een uur nadat de uitnodiging is geaccepteerd.
- **Nieuwe aanmeldingen verwelkomen**: de LinkedIn-welkomstberichten.

Elke stap is een uitnodiging, een connectieverzoek met eventueel een notitie, of een bericht. Een stap **Bericht of uitnodiging** heeft één tekst. Die wordt als bericht verstuurd naar iemand met wie je verbonden bent, en als notitie bij het connectieverzoek naar iemand anders. De teller eronder laat dus zien hoeveel ruimte er voor de notitie is. Op het moment van versturen wordt bepaald welke optie geldt: wie intussen met je verbonden is, krijgt het bericht.

Een stap na acceptatie volgt vanzelf. Voor elke andere stap kun je kiezen of die naar iedereen gaat, alleen naar mensen met wie je verbonden bent of alleen naar mensen met wie je niet verbonden bent. De stap kan meteen gaan, een aantal minuten, uren of dagen na de vorige stap, of nadat de uitnodiging is geaccepteerd. Je kunt stappen toevoegen, verwijderen en verplaatsen.

Zet `first_name`, `name`, `company` of `personal_line` tussen accolades om deze gegevens in te vullen. Iemand voor wie een waarde onbekend is, wordt overgeslagen. De reden staat in de lijst.

Druk op **Goedkeuren en inschakelen**. De reeks wordt eerst opgeslagen. Kan hij om een bepaalde reden niet worden ingeschakeld, dan laat het venster zien wat je moet aanpassen, bij het bijbehorende veld. Je teksten blijven opgeslagen. Een placeholder moet tussen accolades staan: `first_name` zonder accolades wordt als woord verstuurd en is daarom niet toegestaan. Als je het venster sluit terwijl er niet-opgeslagen wijzigingen zijn, wordt eerst om bevestiging gevraagd.

Als je een tekst of stap wijzigt, wordt de reeks gepauzeerd tot je opnieuw goedkeurt.

Een limiet die hoger is dan die van je account, wordt niet geaccepteerd. Verhoog de limiet eerst via **Limieten** op de LinkedIn-kaart.

Druk onder **Mensen** op **Mensen toevoegen** en plak LinkedIn-profiellinks, één per regel, of kies **Een CSV uploaden** met per regel een link, naam en bedrijf. Je kunt maximaal 500 mensen tegelijk toevoegen. In de lijst zie je de stap en status van elke persoon. Met **Stoppen** beëindig je iemands reeks. Met **Verwijderen** haal je iemand uit de reeks.

In de lijst staat wanneer een stap is overgeslagen omdat niet aan de voorwaarde is voldaan, bijvoorbeeld "Stap 1 overgeslagen: niet verbonden". Er is dan niets voor die stap verstuurd. Iemand die is toegevoegd zonder de persoonlijke regel die nodig is voor diens berichten, krijgt meteen de melding **Geen persoonlijke regel: voeg er een toe om te versturen**.

Een reeks voor iemand stopt zodra die persoon je schrijft, al is uitgenodigd, niet kan worden gevonden of een andere naam op het profiel heeft, of zodra je op **Stoppen** drukt.

Een verkorte voornaam geldt als dezelfde naam, zoals Alex voor Alexander of Bob voor Robert. De berichten gebruiken de naam waarmee iemand is toegevoegd. Is iemand gestopt omdat de profielnaam anders is, voeg die persoon dan opnieuw toe met de naam op het profiel. De reeks gaat verder vanaf het punt waarop die is gestopt. Eerder verstuurde berichten worden niet opnieuw verstuurd.

### Een persoonlijke regel

Zet `personal_line` tussen accolades in een uitnodigingsnotitie of bericht om voor elke persoon iets anders te zeggen. Onder de notitie laat het venster zien hoeveel tekens er nog over zijn.

Degene die de persoon toevoegt, schrijft de regel: jij, in een CSV met de koptekst `link,name,company,personal_line`, of een sleutel, voor elke persoon afzonderlijk. Je keurt de teksten eromheen één keer goed. De regel zelf wordt verstuurd zoals die is geschreven, zonder aparte goedkeuring.

Bij **Mensen** zie je de berichten van elke persoon zoals ze worden verstuurd, met de persoonlijke regel vetgedrukt. Eerst zie je wie als eerste een regel nodig heeft, daarna wie er aan de beurt is. Druk verderop op **Berichten weergeven**. Met **Regel bewerken** wijzig je de regel zolang die nog niet is verstuurd. De reeks loopt gewoon door. Met **Stoppen** beëindig je de reeks voor die persoon. Iemand zonder regel wordt overgeslagen. Druk op **Regel schrijven** om die persoon verder te laten gaan. In Activiteit zie je wat er is verstuurd.

Een regel is één regel gewone tekst van maximaal 300 tekens, zonder placeholders of links. In een uitnodigingsnotitie moet de regel samen met de rest binnen LinkedIn's limiet van 200 tekens passen. Dit wordt gecontroleerd wanneer je de regel toevoegt.

### Limieten en verzendtijden

**Limieten** in de lijst met reeksen gelden voor je hele LinkedIn-account, voor alle reeksen samen. Reacties vanuit Inbox tellen mee:

- Connectieverzoeken: 20 per dag, 5 per uur
- Berichten: 50 per dag, 10 per uur

Elke reeks heeft ook een eigen dagelijkse en uurlijkse limiet voor nieuwe mensen. Die ligt nooit hoger dan de limiet van het account.

Een reeks spreidt berichten over de verzendtijden. Standaard zijn dat je werkuren, tenzij je andere tijden kiest. Zelfs een stap die meteen moet worden verstuurd, wacht tot de verzendtijden en limieten dat toelaten. Elke reeks toont wanneer het volgende bericht gepland staat.

Bij **Mensen** staat alleen bij de persoon die als volgende aan de beurt is "Verstuurt om". Voor latere personen staat een schatting, afgerond op vijf minuten voor vandaag of morgen, en verder weg alleen de weekdag. Schattingen kunnen veranderen als mensen reageren of uitnodigingen accepteren, of als andere berichten de accountlimieten gebruiken. Voor iemand die nog een regel nodig heeft, wacht op acceptatie of pas veel later aan de beurt is, staat geen schatting.

### Mensen toevoegen met je API-sleutel

Zapier, Make of je eigen script kan mensen toevoegen met een sleutel voor lezen en bewerken. Druk in de reeks onder **Wie mensen kan toevoegen** op **Nieuwe sleutel**. Er wordt een sleutel voor lezen en bewerken gemaakt die naar de reeks is genoemd, een jaar geldig is en meteen is geselecteerd. Kopieer de sleutel direct: hij wordt maar één keer getoond. Sla de reeks op, of keur hem opnieuw goed als hij al aanstaat. Een sleutel die je hebt gemaakt via **Instellingen**, **Apps**, staat ook in dezelfde lijst. Verstuur daarna één verzoek per persoon:

- `POST` naar het `/mcp`-adres van je Machine, met de header `Authorization: Bearer` en je sleutel, en `Content-Type: application/json`.
- De inhoud: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` en `personal_line` zijn optioneel. Laat `personal_line` weg als de teksten die niet gebruiken. Als ze die wel gebruiken, wordt iemand zonder die waarde overgeslagen en staat dat in het antwoord.
- Iemand twee keer toevoegen verandert niets, ook de persoonlijke regel niet.
- Een sleutel kan maximaal 500 mensen per dag toevoegen. Iemand die al in de reeks staat, telt niet mee. Bij overschrijding vermeldt het antwoord wanneer je het opnieuw kunt proberen.

`list_linkedin_sequences` geeft de namen van je reeksen. `needs_personal_line` geeft die voor een reeks waarvan de teksten dat gebruiken. Een gekoppelde AI in Ask kan dezelfde twee tools gebruiken. AI's die zijn gekoppeld met lees- en schrijfrechten, zoals ChatGPT of Claude, staan ook onder **Wie mensen kan toevoegen**. Als het selectievakje is aangevinkt, kunnen ze op dezelfde manier mensen toevoegen.

## Koppelen

1. Open in het dashboard **Koppelingen**, vervolgens **Chat**, en kies LinkedIn.
2. Kies **Werk** (met het bijbehorende bedrijf) of **Privé**, en druk daarna op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in via de browser van je Machine. Zodra je bent ingelogd, wordt de koppeling automatisch gemaakt.

Op een gehoste Machine kun je ook naar je installatiepagina op app.themachine.computer/setup gaan: open **Meer bronnen**, kies LinkedIn, log in wanneer daarom wordt gevraagd en druk op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, bekijk dan [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

LinkedIn stuurt vaak een code per e-mail wanneer je Machine voor het eerst inlogt. Typ de code in het inlogvenster onder **Code** en druk op **Inloggen**. De pagina blijft staan terwijl je de code invoert.

Als LinkedIn teruggaat naar het begin, of als er twee minuten niets gebeurt, wacht dan een minuut en druk op **Opnieuw proberen**. Als LinkedIn een robotcontrole toont, voltooi die dan in de browser van je Machine.

## Verwijderen

- In het dashboard: open **Koppelingen**, open LinkedIn, kies **Details** en vervolgens **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft binnengehaald, blijft staan.
- Op een gehoste Machine kun je LinkedIn ook verwijderen door op je installatiepagina naast de koppeling op **Verwijderen** te drukken.

## Uitloggen bij LinkedIn

Open in LinkedIn Instellingen, Inloggen en beveiliging, Waar je bent ingelogd. Meld je daar af bij de sessie van de browser van je Machine.
