---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de eigen browser van je Machine terwijl je bent ingelogd. Antwoorden worden pas verstuurd nadat je ze goedkeurt.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 13113164f80d026a
---
## Wat het leest

Je LinkedIn-berichten. Je Machine leest ze af en toe tijdens je wakkere uren in zijn eigen browser, terwijl je bent ingelogd. Hij markeert niets als gelezen. Ook antwoorden in gesprekken die je hebt gearchiveerd en berichtverzoeken komen binnen. Spam wordt overgeslagen.

In de [Inbox](inbox.md) markeert **Gelezen** het laatste bericht dat LinkedIn als gelezen doorgeeft. Je Machine gebruikt alleen leesbevestigingen die LinkedIn tijdens de normale synchronisatie doorgeeft. Als LinkedIn geen leesbevestiging deelt, verschijnt er geen markering **Gelezen**.

## Functies en bedrijven

Je Machine houdt ook de functies en bedrijven van je LinkedIn-connecties up-to-date bij mensen die al in je Graph staan, op basis van je lijst met Koppelingen. Hij opent hun profielen niet en voegt geen nieuwe mensen toe. Als iemands functie of bedrijf verandert, staat dat in zijn tijdlijn, bijvoorbeeld: "Nu Head of Sales bij Acme, was Sales Lead bij Acme".

De functie komt uit het kopje van hun profiel, zoals "Head of Sales bij Acme" of "VP Sales and Strategy", nooit uit een slogan. Je Machine vindt ze via hun profiellink, of op basis van hun naam en bedrijf. Als er geen bedrijf is om mee te vergelijken, is een volledige naam voldoende als maar één persoon in je Graph die naam heeft. Op hun pagina staat ook sinds wanneer je met ze verbonden bent.

Je Machine leest heel langzaam: één pagina per keer, met een paar minuten ertussen, enkele tientallen pagina's per dag en alleen overdag. Ongeveer 3.000 connecties kosten zo'n vier dagen. Als LinkedIn tegenwerkt, stopt je Machine tot de volgende dag.

## Wat het kan versturen

Een antwoord in [Inbox](inbox.md) wanneer je op **Versturen** drukt, of een bericht dat je goedkeurt bij een to-do. Antwoorden in Inbox worden op volgorde verstuurd via de browser van je Machine, waarin je bent ingelogd. Tijdens het lezen van oudere berichten kan je Machine op de achtergrond een browsertab hergebruiken. Als LinkedIn een antwoord niet bevestigt, controleert je Machine of het is verstuurd zonder het opnieuw te versturen.

Als een concept aan een profiel is geadresseerd, bevat het verzendvoorbeeld een link naar de openbare gebruikersnaam van de ontvanger. Is die gebruikersnaam onbekend, dan staat er **LinkedIn-profiel**.

Het welkomstbericht hieronder volgt zijn eigen schema nadat je de teksten hebt goedgekeurd.

LinkedIn biedt hiervoor geen officiële manier. Lezen en af en toe een bericht versturen dat je hebt goedgekeurd, levert zeer waarschijnlijk geen problemen op. Massaal of automatisch berichten versturen kan ertoe leiden dat een account wordt geblokkeerd.

Reacties verschijnen bij het bericht waarop ze betrekking hebben. Gebruik LinkedIn zelf om op een bericht te reageren. Deze koppeling kan geen reacties versturen.

## Welkomstbericht op LinkedIn

Nog niet beschikbaar op elke Machine. Het verwelkomt mensen die door een van je connecties worden toegevoegd, als een registratiestap in Zapier: eerst een connectieverzoek met een notitie, daarna een bericht 2 uur nadat ze het verzoek accepteren en nog een bericht 3 dagen later.

1. Open de LinkedIn-kaart onder **Koppelingen** en druk op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet `first_name` tussen accolades in een van de drie velden om de voornaam van de persoon in te voegen. De teller voor de notitie schat de lengte met een lange voornaam.
3. Stel de dagelijkse limiet voor uitnodigingen in. Kies onder **Voegt mensen toe** de sleutel die mensen toevoegt. Heb je geen sleutel voor lezen en bewerken? Volg dan **Sleutel toevoegen** naar **Instellingen** en **Apps**.
4. Druk op **Goedkeuren en inschakelen**.

Vanaf dat moment verstuurt je Machine deze berichten automatisch tijdens je werkuren. Hij slaat mensen over met wie je al verbonden bent of aan wie je al een uitnodiging hebt gestuurd. Ook stopt hij voor iemand zodra diegene je een bericht stuurt of een andere naam op zijn profiel heeft staan. Elke uitnodiging en elk bericht verschijnt in Activiteit.

Als je een tekst wijzigt, wordt het versturen gepauzeerd totdat je opnieuw goedkeurt. Voorzichtig pauzeert het versturen ook. Dat gebeurt ook als LinkedIn je Machine uitlogt of om een beveiligingscontrole vraagt. Op de kaart staat waarom. **Pauzeren** en **Stoppen** staan op de kaart.

De sleutel start dit voor iemand met de tool `start_linkedin_welcome`, met diens `name` en `linkedin_url`.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies LinkedIn.
2. Kies **Werk** (met het bijbehorende bedrijf) of **Privé** en druk op **Koppelen**.
3. Druk op **Inloggen op LinkedIn** en log in via de browser van je Machine. De koppeling wordt automatisch gemaakt zodra je bent ingelogd.

Op een gehoste Machine werkt je installatiepagina op app.themachine.computer/setup ook: ga naar **Meer bronnen**, open LinkedIn en log in wanneer daarom wordt gevraagd. Druk daarna op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, bekijk dan [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

De eerste keer dat je Machine inlogt, stuurt LinkedIn vaak een code per e-mail. Typ de code in het inlogvenster onder **Code** en druk op **Inloggen**. De pagina blijft staan terwijl je de code invoert.

Als LinkedIn teruggaat naar het begin of er na twee minuten niets gebeurt, wacht dan een minuut en druk op **Opnieuw proberen**. Als LinkedIn een robotcontrole toont, voltooi die dan in de browser van je Machine.

## De koppeling verwijderen

- In het dashboard: open **Koppelingen**, open LinkedIn en kies **Details** en daarna **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft staan.
- Op een gehoste Machine kun je ook naast LinkedIn op je installatiepagina op **Verwijderen** drukken.

## Uitloggen bij LinkedIn

Open in LinkedIn Instellingen, Inloggen en beveiliging en Waar je bent ingelogd. Log daar de sessie van de browser van je Machine uit.
