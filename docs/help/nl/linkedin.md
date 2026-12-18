---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de eigen browser van je Machine terwijl je bent ingelogd. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: dcd941fe557c4f75
---
## Wat er wordt gelezen

Je LinkedIn-berichten. Je Machine leest ze af en toe overdag in zijn eigen browser, terwijl je daar bent ingelogd. Hij markeert niets als gelezen. Berichten in gesprekken die je hebt gearchiveerd en berichtverzoeken komen ook binnen; spam niet.

Bestanden, foto's, GIF's, video's en spraakberichten worden onder het bericht weergegeven in [Inbox](inbox.md) en bij to-do's. Tik op een bijlage om het gesprek in LinkedIn te openen. Reviews en gekoppelde AI's kunnen zien wat er is bijgevoegd. Je Machine downloadt de bijlagen niet.

Bestanden tonen hun naam en grootte als LinkedIn die gegevens beschikbaar maakt. Gedeelde posts, profielen en doorgestuurde berichten krijgen een label als LinkedIn hun titel meestuurt.

Als je Machine een LinkedIn-bericht eerst via [Android-meldingen](android.md) ontvangt, kan hij LinkedIn overdag sneller controleren. Per connectie voert hij hooguit één extra controle per vijf minuten uit. Als de browser bezig is, probeert hij het kort daarna opnieuw. Het volledige bericht vervangt de voorbeeldweergave in [Inbox](inbox.md).

In [Inbox](inbox.md) geeft **Gelezen** aan welk laatste bericht LinkedIn als gelezen heeft gemeld. Je Machine gebruikt alleen leesbevestigingen die LinkedIn tijdens de gebruikelijke synchronisatie doorgeeft. Als LinkedIn geen leesbevestiging deelt, verschijnt er geen markering **Gelezen**.

## Functies en bedrijven

Je Machine houdt ook de functies en bedrijven van je LinkedIn-connecties up-to-date voor de mensen die al in je Graph staan, op basis van je lijst met connecties. Hij opent hun profielen niet en voegt geen nieuwe mensen toe. Als iemands functie of bedrijf verandert, zie je dat in de tijdlijn, bijvoorbeeld: "Nu Head of Sales bij Acme, hiervoor Sales Lead bij Acme".

De functie komt uit het kopje op hun profiel, zoals "Head of Sales bij Acme" of "VP Sales and Strategy", nooit uit een slogan. Je Machine herkent mensen aan hun profiellink, of aan hun naam en bedrijf. Als er geen bedrijf is om mee te vergelijken, is een volledige naam genoeg als die maar bij één persoon in je Graph voorkomt. Op de profielpagina staat ook sinds wanneer je met iemand bent verbonden.

Je Machine leest heel langzaam: één pagina tegelijk, met minuten ertussen, een paar dozijn pagina's per dag en alleen overdag. Ongeveer 3.000 connecties lezen duurt zo'n vier dagen. Als LinkedIn tegenwerkt, stopt hij tot de volgende dag.

## Wat je Machine kan versturen

Een antwoord in [Inbox](inbox.md), of een bericht dat je goedkeurt bij een to-do. Een antwoord wordt verstuurd zodra je op **Versturen** drukt, zowel vanuit Inbox als bij een to-do. Antwoorden worden op volgorde verstuurd via de browser waarin je Machine is ingelogd. Je Machine kan hiervoor op de achtergrond een tabblad blijven gebruiken terwijl hij oudere berichten leest. Als LinkedIn een antwoord niet bevestigt, controleert je Machine of het is verstuurd zonder het nog eens te versturen.

Als een concept aan een profiel is gericht, linkt het verzendvoorbeeld naar de openbare gebruikersnaam van de ontvanger of toont het **LinkedIn-profiel** als de gebruikersnaam onbekend is.

De LinkedIn-welkomstberichten hieronder volgen hun eigen planning zodra je de teksten hebt goedgekeurd.

LinkedIn biedt hiervoor geen officiële methode. Lezen en af en toe een bericht versturen dat je hebt goedgekeurd, levert waarschijnlijk geen problemen op. Massaal of automatisch berichten versturen kan ertoe leiden dat een account wordt geblokkeerd.

Reacties worden weergegeven bij het bericht waarop ze zijn geplaatst. Beweeg de aanwijzer over een bericht of houd het ingedrukt om met je gekoppelde LinkedIn-account te reageren. Kies dezelfde emoji opnieuw om je reactie te verwijderen.

## LinkedIn-welkomstberichten

De preset **Nieuwe aanmeldingen verwelkomen** in LinkedIn-reeksen verwelkomt de mensen die door een van je connecties worden toegevoegd, zoals een aanmeldingsstap in Zapier: eerst een connectieverzoek met een notitie, daarna een bericht 2 uur nadat ze het verzoek hebben geaccepteerd en nog een bericht 3 dagen later.

Gebruik **Nieuwe aanmeldingen verwelkomen** in **LinkedIn-reeksen** om dit in te stellen. Als reeksen zijn uitgeschakeld, gebruik je de zelfstandige welkomstberichten:

1. Open op de LinkedIn-kaart in **Koppelingen** **LinkedIn-welkomstberichten** en druk op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet `first_name` tussen accolades in een van de drie velden om de voornaam van de persoon in te voegen. De teller voor de notitie schat de lengte op basis van een lange voornaam.
3. Stel de dagelijkse uitnodigingslimiet in. Kies onder **Voegt mensen toe** de sleutel waarmee mensen worden toegevoegd. Als je geen sleutel met lees- en bewerkingsrechten hebt, volg je **Sleutel toevoegen** naar **Instellingen**, **Apps**.
4. Druk op **Goedkeuren en inschakelen**.

Vanaf dat moment verstuurt je Machine deze berichten vanzelf, tijdens je werkuren. Hij slaat mensen over met wie je al verbonden bent of aan wie je al een uitnodiging hebt gestuurd. Voor iemand stopt hij als diegene je schrijft of als het profiel een andere naam heeft. Elke uitnodiging en elk bericht wordt weergegeven bij Activiteit.

Als je een tekst wijzigt, wordt de reeks gepauzeerd totdat je die opnieuw goedkeurt. Je Machine pauzeert de reeks ook als LinkedIn hem uitlogt of om een beveiligingscontrole vraagt. **LinkedIn-welkomstberichten** op de kaart geeft dan aan dat je actie nodig is en waarom. Je vindt er ook **Pauzeren** en **Stoppen**.

De sleutel start de reeks voor iemand met de tool `start_linkedin_welcome`, met diens `name` en `linkedin_url`.

## LinkedIn-reeksen

LinkedIn-reeksen zijn beschikbaar zodra je LinkedIn koppelt. Elke nieuwe reeks blijft uitgeschakeld totdat je die goedkeurt. Als je de welkomstberichten al hebt ingesteld, blijven de teksten, mensen en goedkeuring daarvan behouden.

Open op de LinkedIn-kaart in **Koppelingen** **LinkedIn-reeksen**. Als de lijst is ingeklapt, zie je hoeveel reeksen actief of gepauzeerd zijn en wanneer de volgende wordt verstuurd. De lijst wordt vanzelf geopend als een reeks je aandacht nodig heeft. Anders blijft hij staan zoals je hem hebt achtergelaten.

Als de browser van je Machine bezig is of opnieuw wordt gestart, wacht een reeks en probeert hij het vanzelf opnieuw. De reeks wordt alleen gepauzeerd als je actie moet ondernemen. Open hem met **Bewerken** om te zien waarom en druk op **Hervatten** zodra het probleem is opgelost.

Druk op **Nieuwe reeks** en kies een van de drie opties:

- **Bestaande connecties een bericht sturen (2 berichten)**: eerst een bericht en later een tweede.
- **Connectieverzoek of bericht sturen, bedanken na acceptatie**: een stap **Bericht of uitnodiging**, gevolgd door een bedankje binnen een uur nadat de uitnodiging is geaccepteerd.
- **Nieuwe aanmeldingen verwelkomen**: de LinkedIn-welkomstberichten.

Elke stap is een uitnodiging, een connectieverzoek met een optionele notitie of een bericht. Een stap **Bericht of uitnodiging** bevat één tekst. Die wordt als bericht verstuurd naar iemand met wie je verbonden bent en als notitie bij het connectieverzoek naar iemand anders. De teller eronder laat daarom zien hoeveel ruimte er is voor de notitie. Op het moment van versturen wordt bepaald welke optie geldt. Iemand die tijdens het wachten met jou verbonden is geraakt, krijgt het bericht.

Een stap na acceptatie volgt vanzelf. Elke andere stap wordt verstuurd naar iedereen, alleen naar mensen met wie je verbonden bent of alleen naar mensen met wie je niet verbonden bent. Dat gebeurt meteen, een aantal minuten, uren of dagen na de vorige stap, of nadat de uitnodiging is geaccepteerd. Je kunt stappen toevoegen, verwijderen en verplaatsen.

Zet `first_name`, `name`, `company` of `personal_line` tussen accolades om ze in te vullen. Iemand voor wie een waarde onbekend is, wordt overgeslagen. De reden staat in de lijst.

Druk op **Goedkeuren en inschakelen**. De reeks wordt eerst opgeslagen. Als er iets is waardoor de reeks niet kan worden ingeschakeld, laat het venster zien wat je moet aanpassen en bij welk veld. Je teksten blijven opgeslagen. Een placeholder moet tussen accolades staan: `first_name` zonder accolades wordt als woord verstuurd en is daarom niet toegestaan. Als je het venster sluit terwijl er niet-opgeslagen wijzigingen zijn, wordt eerst om bevestiging gevraagd.

Als je een tekst of stap wijzigt, wordt de reeks gepauzeerd totdat je die opnieuw goedkeurt.

Een limiet die hoger is dan de limiet van je account, wordt niet geaccepteerd. Verhoog de limiet eerst via **Limieten** op de LinkedIn-kaart.

Druk onder **Mensen** op **Mensen toevoegen** en plak LinkedIn-profiellinks, één per regel. Je kunt ook **Een CSV uploaden** met per regel een link, naam en bedrijf. Je kunt maximaal 500 mensen tegelijk toevoegen. In de lijst zie je de stap en status van elke persoon. Met **Stoppen** beëindig je iemands reeks. Met **Verwijderen** haal je iemand uit de lijst.

In de lijst staat wanneer een stap is overgeslagen omdat niet aan de voorwaarde is voldaan, bijvoorbeeld "Stap 1 overgeslagen: niet verbonden". Er is dan niets verstuurd. Voor iemand die is toegevoegd zonder de persoonlijke regel die nodig is voor diens berichten, verschijnt meteen **Geen persoonlijke regel: voeg er een toe om te versturen**.

Voor iemand stopt de reeks als diegene je schrijft, al een uitnodiging heeft ontvangen, niet wordt gevonden of een andere naam op het profiel heeft, of als je op **Stoppen** drukt.

Een korte vorm van een voornaam telt als dezelfde naam, bijvoorbeeld Alex voor Alexander of Bob voor Robert. De berichten gebruiken de naam waarmee iemand is toegevoegd. Als een reeks is gestopt omdat het profiel een andere naam heeft, voeg je die persoon opnieuw toe met de naam op het profiel. De reeks gaat verder waar hij was gebleven. Eerder verstuurde berichten worden niet opnieuw verstuurd.

### Een persoonlijke regel

Zet `personal_line` tussen accolades in een uitnodigingsnotitie of bericht om elke persoon iets anders te sturen. Onder de notitie laat het venster zien hoeveel tekens er nog beschikbaar zijn.

Degene die de persoon toevoegt, schrijft de regel: jij, in een CSV met de kop `link,name,company,personal_line`, of een sleutel, met elke persoon. Je keurt de teksten eromheen één keer goed. De regel zelf wordt verstuurd zoals die is geschreven, zonder aparte goedkeuring.

Bij **Mensen** zie je de berichten van elke persoon zoals ze worden verstuurd, met de persoonlijke regel vetgedrukt. Eerst zie je wie er als eerste een regel nodig heeft, daarna wie aan de beurt is. Druk verderop op **Berichten weergeven**. Met **Regel bewerken** wijzig je de regel totdat die is verstuurd, terwijl de reeks doorloopt. Met **Stoppen** beëindig je de reeks voor die persoon. Iemand zonder regel wordt overgeslagen. Druk op **Regel schrijven** om de reeks voor die persoon voort te zetten. In Activiteit zie je wat er is verstuurd.

Een regel is één regel platte tekst van maximaal 300 tekens, zonder placeholders of links. In een uitnodigingsnotitie moet de regel samen met de rest binnen LinkedIns limiet van 200 tekens passen. Dit wordt gecontroleerd wanneer je de regel toevoegt.

### Limieten en verzendtijden

De **Limieten** in de lijst met reeksen gelden voor je hele LinkedIn-account en voor alle reeksen. Antwoorden vanuit Inbox tellen mee:

- Connectieverzoeken: 20 per dag, 5 per uur
- Berichten: 50 per dag, 10 per uur

Elke reeks heeft ook een eigen dagelijkse en uurlimiet voor nieuwe mensen. Die limieten kunnen nooit hoger zijn dan die voor je account.

Een reeks spreidt het versturen over de verzendtijden, standaard je werkuren tenzij je andere tijden kiest. Ook een stap die meteen moet worden verstuurd, wacht totdat de verzendtijden en limieten dat toelaten. Elke reeks toont wanneer het volgende bericht volgens de planning wordt verstuurd.

Bij **Mensen** zie je alleen bij de eerstvolgende persoon "Wordt verstuurd om". Bij latere personen zie je een schatting, afgerond op vijf minuten voor vandaag of morgen, en verder vooruit alleen de weekdag. Schattingen kunnen veranderen als mensen antwoorden of uitnodigingen accepteren, of als andere berichten de accountlimieten gebruiken. Voor iemand die nog een regel nodig heeft, wacht op acceptatie of pas veel later aan de beurt is, wordt geen schatting getoond.

### Mensen toevoegen met je API-sleutel

Zapier, Make of je eigen script kan mensen toevoegen met een sleutel met lees- en bewerkingsrechten. Druk in de reeks onder **Wie mensen kan toevoegen** op **Nieuwe sleutel**. Er wordt een sleutel met lees- en bewerkingsrechten aangemaakt die naar de reeks is vernoemd, één jaar geldig is en is geselecteerd. Kopieer de sleutel meteen: hij wordt maar één keer getoond. Sla op, of keur de reeks opnieuw goed als die is ingeschakeld. Een sleutel die je hebt aangemaakt via **Instellingen**, **Apps** staat ook in dezelfde lijst. Verstuur daarna één verzoek per persoon:

- `POST` naar het `/mcp`-adres van je Machine, met de header `Authorization: Bearer` en je sleutel, en `Content-Type: application/json`.
- De body: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` en `personal_line` zijn optioneel. Laat `personal_line` weg als de teksten er geen gebruik van maken. Als dat wel zo is, wordt iemand zonder waarde overgeslagen en vermeldt het antwoord dit.
- Iemand twee keer toevoegen verandert niets, ook de persoonlijke regel niet.
- Een sleutel kan maximaal 500 mensen per dag toevoegen. Iemand die al in de reeks staat, telt niet mee. Als je de limiet overschrijdt, vermeldt het antwoord wanneer je het opnieuw kunt proberen.

`list_linkedin_sequences` geeft de namen van je reeksen en `needs_personal_line` van een reeks waarvan de teksten dit gebruiken. Een gekoppelde AI in Ask kan dezelfde twee tools gebruiken. AI's met lees- en bewerkingsrechten, zoals ChatGPT of Claude, worden ook weergegeven onder **Wie mensen kan toevoegen**. Als ze zijn geselecteerd, kunnen ze op dezelfde manier mensen toevoegen.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies LinkedIn.
2. Kies **Werk** (met het bijbehorende bedrijf) of **Privé** en druk op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in via de browser van je Machine. Zodra je bent ingelogd, wordt LinkedIn vanzelf gekoppeld.

Op een gehoste Machine kun je ook naar je installatiepagina op app.themachine.computer/setup gaan: open **Meer bronnen**, kies LinkedIn en log in wanneer daarom wordt gevraagd. Druk daarna op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, lees je [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

LinkedIn e-mailt vaak een code wanneer je Machine voor het eerst inlogt. Typ de code in het inlogvenster onder **Code** en druk op **Inloggen**. De pagina blijft open terwijl je de code typt.

Als LinkedIn teruggaat naar het begin of er na twee minuten niets gebeurt, wacht je een minuut en druk je op **Opnieuw proberen**. Als LinkedIn een robotcontrole toont, rond je die af in de browser van je Machine.

## Ontkoppelen

- In het dashboard: open **Koppelingen**, kies LinkedIn, open **Details** en druk op **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft staan.
- Op een gehoste Machine kun je LinkedIn ook verwijderen via **Verwijderen** ernaast op je installatiepagina.

## Uitloggen bij LinkedIn

Open in LinkedIn Instellingen, Inloggen en beveiliging, Waar je bent ingelogd en log uit bij de sessie van de browser van je Machine.
