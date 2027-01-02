---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten worden gelezen in de eigen browser van je Machine, waar je bent ingelogd. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, machine/people/linkedin_catch_up.py, machine/app/linkedin_catch_up.py, machine/people/linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 0bc5fd26d15bee23
---
## Wat er wordt gelezen

Je LinkedIn-berichten. Je Machine leest ze af en toe tijdens je actieve uren in zijn eigen browser, waar je bent ingelogd. Hij markeert niets als gelezen. Berichten in gesprekken die je hebt gearchiveerd en berichtverzoeken komen ook binnen. Spam wordt buitengehouden.

Bestanden, foto's, GIF's, video's en spraakberichten staan onder het bericht in [Inbox](inbox.md) en bij to-do's. Tik op een bijlage om het gesprek in LinkedIn te openen. Beoordelaars en gekoppelde AI's kunnen zien wat er is bijgevoegd. Je Machine downloadt de bijlagen niet.

Bestanden tonen hun naam en grootte als LinkedIn die gegevens doorgeeft. Gedeelde berichten, profielen en doorgestuurde berichten krijgen een label met hun titel als LinkedIn die meestuurt.

Als je Machine een LinkedIn-bericht eerst via [Android-meldingen](android.md) ontvangt, kan hij LinkedIn tijdens je actieve uren eerder controleren. Per koppeling doet hij maximaal één extra controle per vijf minuten. Als de browser bezig is, probeert hij het even later opnieuw. Het volledige bericht vervangt de preview in [Inbox](inbox.md).

In [Inbox](inbox.md) markeert **Gelezen** het laatste bericht dat LinkedIn als gelezen opgeeft. Je Machine gebruikt alleen leesbevestigingen die LinkedIn tijdens de normale synchronisatie doorgeeft. Als LinkedIn geen leesbevestiging deelt, verschijnt er geen markering **Gelezen**.

## Functies en bedrijven

Je Machine houdt ook de functies en bedrijven van je LinkedIn-connecties up-to-date bij de mensen die al in je Graph staan, op basis van je lijst met connecties. Hij opent hun profielen niet en voegt geen nieuwe mensen toe. Als iemands functie of bedrijf verandert, staat dat in de tijdlijn, bijvoorbeeld: "Nu Head of Sales bij Acme, was Sales Lead bij Acme". De eerste keer dat hij iemand leest, vult hij alleen diens gegevens in.

De functie komt uit de kopregel van het profiel, bijvoorbeeld "Head of Sales at Acme" of "VP Sales and Strategy", nooit uit een slogan. Je Machine vindt iemand via de profiellink of via naam en bedrijf. Als er geen bedrijf is om mee te vergelijken, volstaat een volledige naam die maar bij één persoon in je Graph voorkomt. Op de profielpagina staat ook hoelang je al verbonden bent.

Je Machine leest heel langzaam: één pagina per keer, met minuten ertussen, enkele tientallen pagina's per dag en alleen overdag. Ongeveer 3.000 connecties kosten zo'n vier dagen. Als LinkedIn bezwaar maakt, stopt hij tot de volgende dag.

## Functiewijzigingen en verjaardagen

Dit wordt nog getest en staat uit. Op een Machine die je zelf beheert, zet `linkedin_catch_up` in `config.json` dit aan.

Een keer per dag leest hij ook de pagina ‘Bijpraten’ van LinkedIn: wie van baan is veranderd en wie jarig is. Die informatie komt terecht bij mensen die al in je Graph staan. Werkjubilea worden niet meegenomen.

Een functiewijziging wordt alleen een to-do als iemand met wie je echt contact hebt naar een ander bedrijf is gegaan en je sindsdien niet met die persoon hebt gesproken. Je krijgt er een kort concept bij op de plek waar je meestal met die persoon schrijft. Het wordt pas verstuurd als jij dat doet. Dat gebeurt maximaal één keer per dag en twee keer per week, en de meeste weken helemaal niet.

Naar welk bedrijf iemand is gegaan, haalt hij uit de kopregel. Daardoor kan een to-do tot een week later volgen. De eerste keer dat hij de pagina leest, wordt er niets een to-do.

Als LinkedIn drie dagen achter elkaar geen toegang geeft, stopt hij met het lezen van die pagina. Op de LinkedIn-kaart onder **Koppelingen** staat dat dan, met **Weer inschakelen**. Vraagt LinkedIn je om in te loggen, dan wacht hij tot je dat hebt gedaan.

Een verjaardag telt mee voor de routine **Verjaardagen** in [Routines](routines.md), net als een verjaardag uit je agenda. Een verjaardag die je zelf hebt ingevuld, wordt nooit vervangen.

## Wat je Machine kan versturen

Een antwoord in [Inbox](inbox.md) of een bericht dat je goedkeurt bij een to-do. Een antwoord wordt gestart zodra je op **Versturen** drukt, zowel vanuit Inbox als vanuit een to-do. Antwoorden worden op volgorde verstuurd via de browser van je Machine, waar je bent ingelogd. Terwijl je Machine oudere berichten leest, kan hij op de achtergrond een tabblad hergebruiken. Als LinkedIn een antwoord niet bevestigt, controleert je Machine of het is verstuurd zonder het opnieuw te versturen.

Als een concept aan een profiel is gericht, linkt het verzendvoorbeeld naar de openbare gebruikersnaam van de ontvanger. Als die gebruikersnaam onbekend is, toont het **LinkedIn-profiel**.

De LinkedIn-welkomstberichten hieronder volgen hun eigen schema zodra je de teksten hebt goedgekeurd.

LinkedIn biedt geen officiële manier om dit te doen. Lezen en af en toe een bericht versturen dat je hebt goedgekeurd, veroorzaken zeer waarschijnlijk geen problemen. Massaal of automatisch berichten versturen kan ertoe leiden dat een account wordt geblokkeerd.

Reacties verschijnen bij het bericht waarop ze zijn geplaatst. Beweeg de muisaanwijzer over een bericht of houd het ingedrukt om met je gekoppelde LinkedIn-account een reactie toe te voegen. Druk daar op **Reactie verwijderen** om die ongedaan te maken.

## LinkedIn-welkomstberichten

De preset **Nieuwe aanmeldingen verwelkomen** in **LinkedIn-reeksen** verwelkomt de mensen die een connectie van je toevoegt, zoals een aanmeldstap in Zapier: eerst een connectieverzoek met een notitie, dan twee uur nadat ze het verzoek accepteren een bericht, en nog een bericht drie dagen later.

Gebruik **Nieuwe aanmeldingen verwelkomen** in **LinkedIn-reeksen** om dit in te stellen. Als reeksen zijn uitgeschakeld, gebruik je de losse welkomstfunctie:

1. Open op de LinkedIn-kaart in **Koppelingen** **LinkedIn-welkomstberichten** en druk op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet `first_name` tussen accolades in een van de drie velden om de voornaam van de persoon in te voegen. De teller bij de notitie schat de lengte op basis van een lange voornaam.
3. Stel de dagelijkse limiet voor uitnodigingen in. Kies onder **Voegt mensen toe** de sleutel waarmee mensen worden toegevoegd. Heb je geen sleutel voor lezen en bewerken? Volg dan **Sleutel toevoegen** via **Instellingen**, **Apps**.
4. Druk op **Goedkeuren en inschakelen**.

Daarna verstuurt je Machine deze berichten vanzelf tijdens je werkuren. Hij slaat mensen over met wie je al verbonden bent of die je al hebt uitgenodigd. Hij stopt voor iemand zodra die persoon je schrijft of als het profiel een andere naam heeft. Elke uitnodiging en elk bericht verschijnt in Activiteit.

Als je een tekst wijzigt, wordt de functie gepauzeerd totdat je opnieuw goedkeurt. De functie wordt ook gepauzeerd als voorzichtigheid geboden is, of als LinkedIn je Machine uitlogt of om een beveiligingscontrole vraagt. **LinkedIn-welkomstberichten** op de kaart geeft dan aan dat er actie van je nodig is, en waarom. Je kunt de functie ook **Pauzeren** of **Stoppen**.

De sleutel start de functie voor iemand met de tool `start_linkedin_welcome`, met diens `name` en `linkedin_url`.

## LinkedIn-reeksen

LinkedIn-reeksen zijn beschikbaar zodra je LinkedIn koppelt. Elke nieuwe reeks blijft uitgeschakeld totdat je die goedkeurt. Als je de welkomstfunctie al hebt ingesteld, blijven de teksten, mensen en goedkeuring ervan behouden.

Open op de LinkedIn-kaart in **Koppelingen** **LinkedIn-reeksen**. In de gesloten weergave staat hoeveel reeksen actief of gepauzeerd zijn en wanneer het volgende bericht wordt verstuurd. De weergave opent vanzelf als een reeks je aandacht nodig heeft. Anders blijft hij zoals je hem hebt achtergelaten.

Als de browser van je Machine bezig is of LinkedIn niet bereikbaar is, probeert een reeks het vanzelf opnieuw: na een halfuur, na twee uur en de volgende werkdag. Pas daarna wordt de reeks gepauzeerd. Er wordt nooit iets dubbel verstuurd. Als niet duidelijk is of iets is verstuurd, wordt het niet opnieuw verstuurd.

### Wanneer een reeks vanzelf stopt

Op een werkdag krijg je één to-do en melding met de naam van de reeks, de reden, het aantal mensen dat wacht en de knop waarmee je het oplost. Na drie werkdagen krijg je één herinnering. De to-do wordt automatisch gesloten zodra de reeks weer loopt. Je ziet het ook op de LinkedIn-regel onder **Koppelingen**, bijvoorbeeld: "2 reeksen gepauzeerd".

- LinkedIn was een werkdag lang niet bereikbaar: hij controleert het één keer per dag opnieuw en gaat verder zodra dat lukt. **Hervatten** probeert het meteen.
- Je bent uitgelogd bij LinkedIn: druk op **Inloggen bij LinkedIn**. Binnen een paar uur nadat je bent ingelogd, gaat de reeks vanzelf verder.
- De limiet van LinkedIn is bereikt: na een week gaat de reeks vanzelf verder. Eerst wordt de dagelijkse limiet van je account gehalveerd. Verhoog die daarna weer onder **Limieten**.
- LinkedIn vraagt om een beveiligingscontrole: druk op **LinkedIn openen**, rond de controle af en druk daarna op **Hervatten**. De reeks gaat nooit vanzelf verder. Alle reeksen voor dat LinkedIn-account wachten, net als het lezen van functiewijzigingen en verjaardagen, totdat LinkedIn weer normaal werkt.
- Bij een reeks die vanzelf verdergaat, staat wanneer dat gebeurt. Wil je de reeks uit laten staan totdat je op **Hervatten** drukt? Open de reeks met **Bewerken** en druk op **Gepauzeerd laten**.
- **Berichten versturen die je goedkeurt** is uitgeschakeld voor LinkedIn, onder **Details**. De functie wordt weer ingeschakeld zodra je die optie weer inschakelt.
- Het LinkedIn-account is niet meer gekoppeld: koppel LinkedIn opnieuw en keur de reeks daarna opnieuw goed via **Bewerken**.

Een reeks die je zelf hebt gepauzeerd, blijft gepauzeerd totdat je die hervat.

Als het profiel van één persoon steeds niet bereikbaar is, gaat de reeks verder zonder die persoon. Onder **Mensen** staat dan "Niet bereikbaar, 2 pogingen". Voeg de link opnieuw toe om het nog een keer te proberen.

Druk op **Nieuwe reeks** en kies een van de drie opties:

- **Bestaande connecties een bericht sturen (2 berichten)**: eerst een bericht, later gevolgd door een tweede.
- **Connectieverzoek of bericht sturen, bedanken na acceptatie**: een stap **Bericht of uitnodiging**, gevolgd door een bedankje binnen een uur nadat iemand je verzoek accepteert.
- **Nieuwe aanmeldingen verwelkomen**: de LinkedIn-welkomstberichten.

Elke stap is een uitnodiging, een connectieverzoek met een optionele notitie of een bericht. Een stap **Bericht of uitnodiging** heeft één tekst. Die wordt verstuurd als bericht naar iemand met wie je verbonden bent, en als notitie bij het connectieverzoek naar alle anderen. De teller eronder geeft daarom aan hoeveel ruimte er is voor de notitie. Dat wordt bepaald op het moment van versturen. Iemand die tijdens het wachten met je verbonden raakt, krijgt het bericht.

Een stap die volgt op acceptatie, gebeurt vanzelf na die acceptatie. Elke andere stap kan naar iedereen gaan, alleen naar connecties of alleen naar mensen met wie je nog niet verbonden bent. De stap kan direct worden verstuurd, of een aantal minuten, uren of dagen na de vorige stap of nadat iemand je verzoek accepteert. Je kunt stappen toevoegen, verwijderen en verplaatsen.

Zet `first_name`, `name`, `company` of `personal_line` tussen accolades om die waarden in te vullen. Iemand voor wie een waarde onbekend is, wordt overgeslagen. De reden staat in de lijst.

Druk op **Goedkeuren en inschakelen**. De reeks wordt eerst opgeslagen. Als er iets is waardoor de reeks niet kan worden ingeschakeld, laat het venster zien wat je moet aanpassen bij het bijbehorende veld. Je teksten blijven opgeslagen. Een tijdelijke aanduiding moet tussen accolades staan: `first_name` zonder accolades zou als woord worden verstuurd en wordt daarom niet geaccepteerd. Als je het venster sluit terwijl er niet-opgeslagen wijzigingen zijn, wordt eerst om bevestiging gevraagd.

Als je een tekst of stap wijzigt, wordt de reeks gepauzeerd totdat je die opnieuw goedkeurt.

Een limiet boven die van je account wordt niet geaccepteerd. Verhoog eerst de accountlimiet via **Limieten** op de LinkedIn-kaart.

Druk onder **Mensen** op **Mensen toevoegen** en plak LinkedIn-profiellinks, één per regel. Je kunt ook **Een CSV uploaden** met per regel een link, naam en bedrijf. Je kunt maximaal 500 mensen tegelijk toevoegen. De lijst toont de stap en status van elke persoon. **Stoppen** beëindigt de reeks voor één persoon. **Verwijderen** haalt die persoon uit de reeks.

In de lijst staat wanneer een stap is overgeslagen omdat de voorwaarde niet van toepassing was, bijvoorbeeld "Stap 1 overgeslagen: niet verbonden". Er is dan niets verstuurd. Bij iemand die is toegevoegd zonder de persoonlijke regel die nodig is voor diens berichten, verschijnt meteen **Geen persoonlijke regel: voeg er een toe om te versturen**.

Een reeks voor iemand stopt zodra die persoon je schrijft, al is uitgenodigd, niet wordt gevonden of een andere naam op het profiel heeft, of als je op **Stoppen** drukt.

Een verkorte voornaam telt als dezelfde naam, bijvoorbeeld Alex voor Alexander of Bob voor Robert. In berichten wordt de naam gebruikt waarmee iemand is toegevoegd. Als een reeks is gestopt omdat het profiel een andere naam heeft, voeg die persoon dan opnieuw toe met de naam op het profiel. De reeks gaat verder vanaf het punt waar die was gestopt. Berichten die al zijn verstuurd, worden niet opnieuw verstuurd.

### Een persoonlijke regel

Zet `personal_line` tussen accolades in een uitnodigingsnotitie of bericht om voor elke persoon iets anders te schrijven. Onder de notitie laat het venster zien hoeveel tekens er nog over zijn.

De persoon die iemand toevoegt, schrijft de regel: jij, in een CSV met de kop `link,name,company,personal_line`, of een sleutel waarmee mensen worden toegevoegd. Je keurt de teksten eromheen één keer goed. De regel zelf wordt verstuurd zoals die is geschreven, zonder aparte goedkeuring.

Bij **Mensen** zie je de berichten voor elke persoon zoals ze worden verstuurd, met hun regel vetgedrukt. Eerst zie je wie als eerste een regel nodig heeft, daarna wie aan de beurt is. Druk verderop op **Berichten weergeven**. Met **Regel bewerken** wijzig je de regel totdat die is verstuurd, terwijl de reeks doorloopt. **Stoppen** beëindigt de reeks voor die persoon. Iemand zonder regel wordt overgeslagen. Druk op **Regel schrijven** om die persoon verder te laten gaan. In Activiteit zie je wat er is verstuurd.

Een regel bestaat uit één regel gewone tekst van maximaal 300 tekens, zonder tijdelijke aanduidingen of links. In een uitnodigingsnotitie moet de regel samen met de rest binnen de LinkedIn-limiet van 200 tekens passen. Dat wordt gecontroleerd wanneer je de regel toevoegt.

### Limieten en verzendtijden

De **Limieten** in de lijst met reeksen gelden voor je hele LinkedIn-account, voor alle reeksen samen. Antwoorden vanuit Inbox tellen ook mee:

- Connectieverzoeken: 20 per dag, 5 per uur
- Berichten: 50 per dag, 10 per uur

Elke reeks heeft ook een eigen dagelijkse en uurlijkse limiet voor nieuwe mensen. Die kan nooit hoger zijn dan de accountlimiet.

Een reeks verspreidt berichten over de verzendtijden, standaard je werkuren tenzij je andere tijden kiest. Zelfs een stap die direct moet worden verstuurd, wacht op de ingestelde tijden en limieten. Bij elke reeks staat wanneer het volgende bericht gepland is.

Bij **Mensen** staat alleen bij de persoon die als volgende aan de beurt is wanneer diegene wordt verstuurd: "Wordt verstuurd om". Bij latere personen staat een schatting, afgerond op vijf minuten voor vandaag of morgen, en verder vooruit alleen de weekdag. Schattingen kunnen veranderen als mensen reageren of accepteren, of als andere berichten de accountlimieten gebruiken. Voor iemand die nog een regel nodig heeft, op acceptatie wacht of pas veel later aan de beurt is, staat geen schatting.

### Mensen toevoegen met je API-sleutel

Zapier, Make of je eigen script kan mensen toevoegen met een sleutel voor lezen en bewerken. Druk in de reeks onder **Wie mensen kan toevoegen** op **Nieuwe sleutel**. Er wordt een sleutel voor lezen en bewerken gemaakt met de naam van de reeks, geldig voor een jaar, en meteen aangevinkt. Kopieer de sleutel direct: hij wordt maar één keer getoond. Sla op, of keur de reeks opnieuw goed als die actief is. Een sleutel die je hebt gemaakt via **Instellingen**, **Apps**, staat ook in dezelfde lijst. Stuur daarna één aanvraag per persoon:

- `POST` naar het `/mcp`-adres van je Machine, met de header `Authorization: Bearer` en je sleutel, en `Content-Type: application/json`.
- De hoofdtekst: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` en `personal_line` zijn optioneel. Laat `personal_line` weg als de teksten die waarde niet gebruiken. Gebruiken ze die wel, dan wordt iemand zonder waarde overgeslagen en staat dat in het antwoord.
- Als je iemand twee keer toevoegt, verandert er niets, ook niet diens persoonlijke regel.
- Een sleutel kan maximaal 500 mensen per dag toevoegen. Mensen die al in de reeks staan, tellen niet mee. Daarna staat in het antwoord wanneer je weer mensen kunt toevoegen.

`list_linkedin_sequences` geeft de namen van je reeksen en `needs_personal_line` van een reeks waarvan de teksten die waarde gebruiken. Een gekoppelde AI in Ask kan dezelfde twee tools gebruiken. AI's die zijn gekoppeld met lees- en bewerktoegang, zoals ChatGPT of Claude, staan ook onder **Wie mensen kan toevoegen**. Als ze zijn aangevinkt, kunnen ze op dezelfde manier mensen toevoegen.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies LinkedIn.
2. Kies **Werk** (met het bijbehorende bedrijf) of **Privé**, en druk op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in via de browser van je Machine. Zodra je bent ingelogd, wordt de koppeling automatisch gemaakt.

Op een gehoste Machine kun je ook naar je installatiepagina op app.themachine.computer/setup gaan: open **Meer bronnen**, open LinkedIn, log in wanneer daarom wordt gevraagd en druk daarna op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, lees je [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

LinkedIn stuurt vaak een code per e-mail wanneer je Machine voor het eerst inlogt. Voer de code in het inlogvenster in bij **Code** en druk op **Inloggen**. De pagina blijft open terwijl je de code invoert.

Als LinkedIn teruggaat naar het begin, of als er twee minuten lang niets gebeurt, wacht dan een minuut en druk op **Opnieuw proberen**. Als LinkedIn een robotcontrole toont, rond die dan af in de browser van je Machine.

## De koppeling verwijderen

- In het dashboard: open **Koppelingen**, open LinkedIn, kies **Details** en daarna **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast LinkedIn op je installatiepagina drukken.

## Uitloggen via LinkedIn

Open in LinkedIn Instellingen, Aanmelden en beveiliging, Waar je bent aangemeld en meld de sessie van de browser van je Machine af.
