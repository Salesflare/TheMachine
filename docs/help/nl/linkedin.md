---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de eigen browser van je Machine, waar je bent ingelogd. Antwoorden worden pas verstuurd nadat je ze goedkeurt.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 5c1d33bb537cbeb2
---
## Wat er wordt gelezen

Je LinkedIn-berichten. Je Machine leest ze af en toe tijdens je actieve uren in zijn eigen browser, waar je bent ingelogd. Hij markeert niets als gelezen. Ook antwoorden in gesprekken die je hebt gearchiveerd en berichtverzoeken komen binnen. Spam blijft buiten beeld.

Bestanden, foto's, GIF's, video's en spraakberichten staan onder het bericht in [Inbox](inbox.md) en bij to-do's. Tik op een bijlage om het gesprek in LinkedIn te openen. Reviews en gekoppelde AI's kunnen zien wat er is bijgevoegd. Je Machine downloadt de bijlagen niet.

Als LinkedIn de naam en grootte van een bestand doorgeeft, worden die weergegeven. Gedeelde berichten, profielen en doorgestuurde berichten krijgen een label met hun titel als LinkedIn die meestuurt.

Als je Machine een LinkedIn-bericht eerst via [Android-meldingen](android.md) ontvangt, kan hij tijdens je actieve uren eerder bij LinkedIn controleren. Per koppeling doet hij hooguit één extra controle per vijf minuten. Als de browser bezig is, probeert hij het kort daarna opnieuw. Het volledige bericht vervangt de preview in [Inbox](inbox.md).

In [Inbox](inbox.md) geeft **Gelezen** aan welk laatste bericht LinkedIn als gelezen meldt. Je Machine gebruikt alleen leesbevestigingen die LinkedIn tijdens de normale synchronisatie doorgeeft. Als LinkedIn geen leesbevestiging deelt, wordt **Gelezen** niet weergegeven.

## Functies en bedrijven

Je Machine houdt ook de functies en bedrijven van je LinkedIn-connecties in je connectielijst bij, voor mensen die al in je Graph staan. Hij opent hun profielen niet en voegt geen nieuwe mensen toe. Als iemands functie of bedrijf verandert, wordt dat op de tijdlijn vermeld, bijvoorbeeld ‘Nu Head of Sales bij Acme, was Sales Lead bij Acme’.

De functie komt uit hun kopregel, bijvoorbeeld ‘Head of Sales bij Acme’ of ‘VP Sales and Strategy’, nooit uit een slogan. Je Machine vindt ze via hun profiellink of op basis van hun naam en bedrijf. Als er geen bedrijf is om mee te vergelijken, is een volledige naam voldoende als maar één persoon in je Graph die heeft. Op hun pagina staat ook hoelang je al verbonden bent.

Je Machine leest heel langzaam: één pagina tegelijk, met minuten ertussen, enkele tientallen pagina's per dag en alleen overdag. Ongeveer 3.000 connecties kosten zo'n vier dagen. Als LinkedIn de toegang beperkt, stopt hij tot de volgende dag.

## Wat er kan worden verstuurd

Een antwoord in [Inbox](inbox.md), of een bericht dat je goedkeurt via een to-do. Een antwoord wordt gestart zodra je op **Versturen** drukt, zowel vanuit Postvak IN als vanuit een to-do. Antwoorden worden op volgorde verstuurd via de browser van je Machine, waar je bent ingelogd. Terwijl je Machine oudere berichten leest, kunnen antwoorden op de achtergrond hetzelfde tabblad gebruiken. Als LinkedIn een antwoord niet bevestigt, controleert je Machine of het is verstuurd, zonder het opnieuw te versturen.

Als een concept aan een profiel is gericht, linkt het verzendvoorbeeld naar de openbare gebruikersnaam van de ontvanger. Als die niet bekend is, wordt **LinkedIn-profiel** weergegeven.

Na je goedkeuring verstuurt de LinkedIn-welkomstfunctie hieronder berichten volgens een eigen planning.

LinkedIn biedt hier geen officiële manier voor. Lezen en af en toe een bericht versturen dat je hebt goedgekeurd, veroorzaken waarschijnlijk geen problemen. Massaal of automatisch versturen kan ertoe leiden dat een account wordt geblokkeerd.

Reacties worden weergegeven bij het bericht waarop ze staan. Beweeg de aanwijzer over een bericht of houd het ingedrukt om vanuit je gekoppelde LinkedIn-account te reageren. Kies dezelfde emoji opnieuw om je reactie te verwijderen.

## LinkedIn-welkomstberichten

De vooraf ingestelde optie **Nieuwe aanmeldingen verwelkomen** in LinkedIn-reeksen verwelkomt mensen die door een van je connecties worden toegevoegd. Het werkt als een aanmeldingsstap in Zapier: eerst een connectieverzoek met een notitie, dan twee uur na acceptatie een bericht en drie dagen later nog een.

Gebruik **Nieuwe aanmeldingen verwelkomen** in **LinkedIn-reeksen** om dit in te stellen. Als reeksen zijn uitgeschakeld, gebruik je de afzonderlijke welkomstfunctie:

1. Open op de LinkedIn-kaart in **Koppelingen** **LinkedIn-welkomstberichten** en druk op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet `first_name` tussen accolades in een van de drie velden om de voornaam van de persoon in te voegen. De teller van de notitie schat de lengte op basis van een lange voornaam.
3. Stel de dagelijkse limiet voor uitnodigingen in. Kies onder **Voegt mensen toe** de sleutel die mensen toevoegt. Heb je geen sleutel met lees- en bewerkingsrechten? Volg dan **Sleutel toevoegen** in **Instellingen**, **Apps**.
4. Druk op **Goedkeuren en inschakelen**.

Daarna verstuurt de functie deze berichten automatisch tijdens je werkuren. Hij slaat mensen over met wie je al verbonden bent of die je al hebt uitgenodigd. Ook stopt hij voor iemand die je een bericht stuurt of wiens profiel een andere naam heeft. Elke uitnodiging en elk bericht wordt weergegeven bij Activiteit.

Als je een tekst wijzigt, wordt de functie gepauzeerd tot je opnieuw goedkeurt. Ook Careful pauzeert de functie, net als wanneer LinkedIn je Machine uitlogt of om een beveiligingscontrole vraagt. **LinkedIn-welkomstberichten** op de kaart geeft dan aan dat je actie nodig is en waarom. Je vindt er ook **Pauzeren** en **Stoppen**.

De sleutel start de functie voor iemand met de tool `start_linkedin_welcome`, met diens `name` en `linkedin_url`.

## LinkedIn-reeksen

LinkedIn-reeksen zijn beschikbaar zodra je LinkedIn koppelt. Elke nieuwe reeks blijft uitgeschakeld tot je die goedkeurt. Als je de welkomstfunctie al hebt ingesteld, blijven de teksten, mensen en goedkeuring daarvan behouden.

Open op de LinkedIn-kaart in **Koppelingen** **LinkedIn-reeksen**. Als de lijst is ingeklapt, zie je hoeveel reeksen actief of gepauzeerd zijn en wanneer het volgende bericht wordt verstuurd. De lijst wordt automatisch geopend wanneer een reeks je aandacht nodig heeft. Anders blijft hij zoals je hem hebt achtergelaten.

Als de browser van je Machine bezig is of opnieuw wordt gestart, wacht een reeks en probeert het daarna automatisch opnieuw. De reeks wordt alleen gepauzeerd als jij iets moet doen. Open hem met **Bewerken** om te zien waarom en druk op **Hervatten** zodra het is opgelost.

Druk op **Nieuwe reeks** en kies een van de drie opties:

- **Bestaande connecties een bericht sturen (2 berichten)**: eerst een bericht, later gevolgd door een tweede.
- **Connectieverzoek of bericht sturen, bedanken na acceptatie**: een stap **Bericht of uitnodiging**, gevolgd door een bedankje binnen een uur nadat iemand het verzoek accepteert.
- **Nieuwe aanmeldingen verwelkomen**: de LinkedIn-welkomstfunctie.

Elke stap is een uitnodiging, een connectieverzoek met een optionele notitie of een bericht. Een stap **Bericht of uitnodiging** heeft één tekst. Die wordt als bericht verstuurd naar iemand met wie je verbonden bent, en als notitie bij het connectieverzoek naar alle anderen. De teller eronder geeft daarom aan hoeveel ruimte er is voor de notitie. Bij het versturen wordt bepaald welke van de twee het is. Iemand die tijdens het wachten met je verbonden raakt, krijgt het bericht.

Een stap na acceptatie volgt vanzelf op de vorige stap. Voor elke andere stap kun je instellen dat die naar iedereen gaat, alleen naar connecties of alleen naar mensen met wie je niet verbonden bent. De stap wordt direct verstuurd, na een aantal minuten, uren of dagen vanaf de vorige stap, of na acceptatie. Je kunt stappen toevoegen, verwijderen en verplaatsen.

Zet `first_name`, `name`, `company` of `personal_line` tussen accolades om ze in te vullen. Iemand voor wie een waarde onbekend is, wordt overgeslagen. De reden staat in de lijst.

Druk op **Goedkeuren en inschakelen**. De wijzigingen worden eerst opgeslagen. Als er iets moet worden aangepast voordat de reeks kan worden ingeschakeld, zie je in het venster wat je moet oplossen en om welk veld het gaat. Je teksten blijven opgeslagen. Een tijdelijke aanduiding moet accolades hebben: `first_name` zou zonder accolades letterlijk als dat woord worden verstuurd en wordt daarom niet geaccepteerd. Als je het venster sluit terwijl er niet-opgeslagen wijzigingen zijn, wordt eerst om bevestiging gevraagd.

Als je een tekst of stap wijzigt, wordt de reeks gepauzeerd tot je die opnieuw goedkeurt.

Een limiet die hoger is dan die van je account, wordt niet geaccepteerd. Verhoog de limiet eerst met **Limieten** op de LinkedIn-kaart.

Druk onder **Mensen** op **Mensen toevoegen** en plak LinkedIn-profiellinks, één per regel. Je kunt ook **Een CSV uploaden** met per regel een link, naam en bedrijf. Je kunt maximaal 500 mensen tegelijk toevoegen. De lijst toont de stap en status van elke persoon. **Stoppen** beëindigt de reeks voor één persoon. Met **Verwijderen** haal je die persoon uit de reeks.

In de lijst staat wanneer een stap is overgeslagen omdat de voorwaarde niet van toepassing was, bijvoorbeeld ‘Stap 1 overgeslagen: niet verbonden’. Er is dan niets verstuurd. Als iemand is toegevoegd zonder een persoonlijke regel die nodig is voor diens berichten, wordt meteen **Geen persoonlijke regel: voeg er een toe om te versturen** weergegeven.

De reeks stopt voor iemand als die je een bericht stuurt, al is uitgenodigd, niet wordt gevonden, een andere naam op het profiel heeft of als je op **Stoppen** drukt.

Een korte vorm van een voornaam telt als dezelfde naam, zoals Alex voor Alexander of Bob voor Robert. In berichten wordt de naam gebruikt waarmee iemand is toegevoegd. Als de reeks is gestopt omdat de profielnaam anders is, voeg je die persoon opnieuw toe met de naam op het profiel. De reeks gaat verder vanaf het punt waarop die was gestopt. Eerder verstuurde berichten worden niet opnieuw verstuurd.

### Een persoonlijke regel

Zet `personal_line` tussen accolades in een uitnodigingsnotitie of bericht om voor elke persoon iets anders te zeggen. Onder de notitie zie je in het venster hoeveel tekens er nog over zijn.

Wie de persoon toevoegt, schrijft de regel: jij, in een CSV met de kop `link,name,company,personal_line`, of een sleutel, voor elke persoon. Je keurt de teksten eromheen één keer goed. De regel zelf wordt verstuurd zoals die is geschreven, zonder aparte goedkeuring.

Onder **Mensen** zie je de berichten voor elke persoon zoals ze worden verstuurd, met de persoonlijke regel vetgedrukt. Eerst zie je wie als eerste een regel nodig heeft, daarna wie aan de beurt is. Druk verderop op **Berichten weergeven**. Met **Regel bewerken** wijzig je de regel tot die is verstuurd, terwijl de reeks doorloopt. Met **Stoppen** beëindig je de reeks voor die persoon. Iemand zonder regel wordt overgeslagen. Druk op **Regel schrijven** om die persoon verder te laten gaan. Activiteit laat zien wat er is verstuurd.

Een regel is één regel gewone tekst van maximaal 300 tekens, zonder tijdelijke aanduidingen of links. In een uitnodigingsnotitie moet die samen met de rest binnen de limiet van 200 tekens van LinkedIn passen. Dat wordt gecontroleerd wanneer je de regel toevoegt.

### Limieten en verzendtijden

De **Limieten** in de lijst met reeksen gelden voor je hele LinkedIn-account en voor alle reeksen. Antwoorden in Postvak IN tellen ook mee:

- Connectieverzoeken: 20 per dag, 5 per uur
- Berichten: 50 per dag, 10 per uur

Elke reeks heeft ook een eigen dagelijkse en uurlimiet voor nieuwe mensen. Die limieten zijn nooit hoger dan die van je account.

Een reeks verspreidt de berichten over de verzendtijden. Dat zijn je werkuren, tenzij je andere tijden kiest. Ook een stap die meteen wordt verstuurd, wacht op de juiste verzendtijd en limieten. Bij elke reeks zie je wanneer het volgende bericht volgens de planning wordt verstuurd.

In **Mensen** heeft alleen de persoon die als volgende aan de beurt is de melding ‘Wordt verstuurd om’. Voor latere personen zie je een schatting, afgerond op vijf minuten voor vandaag of morgen en verder weg alleen op de weekdag. De schatting kan veranderen als mensen antwoorden of verzoeken accepteren, of als andere berichten de accountlimieten gebruiken. Voor iemand die nog een regel nodig heeft, op acceptatie wacht of pas veel later aan de beurt is, wordt geen schatting weergegeven.

### Mensen toevoegen met je API-sleutel

Zapier, Make of je eigen script kan mensen toevoegen met een sleutel met lees- en bewerkingsrechten. Druk in de reeks onder **Wie mensen kan toevoegen** op **Nieuwe sleutel**. Hiermee wordt een sleutel met lees- en bewerkingsrechten aangemaakt, genoemd naar de reeks en geldig voor een jaar. De sleutel wordt aangevinkt. Kopieer hem meteen, want hij wordt maar één keer getoond. Sla op, of keur de reeks opnieuw goed als die actief is. Een sleutel die je hebt gemaakt in **Instellingen**, **Apps** staat ook in dezelfde lijst. Verstuur daarna één verzoek per persoon:

- `POST` naar het `/mcp`-adres van je Machine, met de header `Authorization: Bearer` en je sleutel, en `Content-Type: application/json`.
- De inhoud: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` en `personal_line` zijn optioneel. Laat `personal_line` weg als de teksten die niet gebruiken. Als de teksten die wel gebruiken, wordt iemand zonder waarde overgeslagen en staat dat in het antwoord.
- Iemand twee keer toevoegen verandert niets, ook de persoonlijke regel niet.
- Een sleutel kan maximaal 500 mensen per dag toevoegen. Iemand die al in de reeks staat, telt niet mee. Als je de limiet overschrijdt, staat in het antwoord wanneer je het weer kunt proberen.

`list_linkedin_sequences` geeft de namen van je reeksen. `needs_personal_line` geeft de mensen in een reeks waarvan de teksten die tijdelijke aanduiding gebruiken. Een gekoppelde AI kan dezelfde twee tools gebruiken in Ask. AI's die zijn gekoppeld met lees- en bewerkingsrechten, zoals ChatGPT of Claude, staan ook onder **Wie mensen kan toevoegen**. Als ze zijn aangevinkt, kunnen ze op dezelfde manier mensen toevoegen.

## Koppelen

1. Open **Koppelingen** in het dashboard, daarna **Chat**, en kies LinkedIn.
2. Kies **Werk** (met de bedrijfsnaam) of **Privé** en druk op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in via de browser van je Machine. Zodra je bent ingelogd, wordt LinkedIn automatisch gekoppeld.

Op een gehoste Machine kun je ook naar je installatiepagina op app.themachine.computer/setup gaan: open **Meer bronnen**, open LinkedIn en log in wanneer daarom wordt gevraagd. Druk daarna op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, lees je [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

De eerste keer dat je Machine inlogt, stuurt LinkedIn vaak een code per e-mail. Typ die in het inlogvenster onder **Code** en druk op **Inloggen**. De pagina blijft staan terwijl je de code invoert.

Als LinkedIn teruggaat naar het begin of er na twee minuten niets gebeurt, wacht je een minuut en druk je op **Opnieuw proberen**. Als LinkedIn een robotcontrole toont, voer je die uit in de browser van je Machine.

## Ontkoppelen

- In het dashboard: open **Koppelingen**, open LinkedIn en kies **Details**, daarna **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast LinkedIn op je installatiepagina drukken.

## Uitloggen bij LinkedIn

Open in LinkedIn Instellingen, Aanmelden en beveiliging, Waar je bent aangemeld. Meld de sessie van de browser van je Machine af.
