---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, af en toe gelezen in de eigen browser van je Machine, waar je bent ingelogd. Antwoorden worden pas verstuurd nadat je ze goedkeurt.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: ada624dcd6942f0d
---
## Wat er wordt gelezen

Je LinkedIn-berichten. Je Machine leest ze af en toe in zijn eigen browser, waar je bent ingelogd, zolang je wakker bent. Hij markeert niets als gelezen. Berichten in gesprekken die je hebt gearchiveerd en berichtverzoeken komen ook binnen. Spam blijft buiten beeld.

In het [Inbox](inbox.md) markeert **Gelezen** het laatste bericht dat LinkedIn als gelezen doorgeeft. Je Machine gebruikt alleen leesbevestigingen die LinkedIn tijdens de gewone synchronisatie doorgeeft. Als LinkedIn geen leesbevestiging deelt, verschijnt er geen markering **Gelezen**.

## Functies en bedrijven

Je Machine houdt ook de functies en bedrijven van je LinkedIn-connecties in je lijst met **Koppelingen** up-to-date voor mensen die al in je Graph staan. Hij opent hun profielen niet en voegt geen nieuwe mensen toe. Als iemands functie of bedrijf verandert, staat dat op de tijdlijn, bijvoorbeeld: "Nu Head of Sales bij Acme, was Sales Lead bij Acme".

De functie komt uit het kopje van hun profiel, bijvoorbeeld "Head of Sales bij Acme" of "VP Sales and Strategy", en niet uit een slogan. Je Machine vindt ze via de link naar hun profiel, of op basis van hun naam en bedrijf. Als er geen bedrijf is om mee te vergelijken, is een volledige naam genoeg als maar één persoon in je Graph die naam heeft. Op hun pagina staat ook sinds wanneer jullie connecties zijn.

Je Machine leest heel langzaam: één pagina per keer, met minuten ertussen, enkele tientallen pagina's per dag en alleen overdag. Voor ongeveer 3.000 connecties duurt dit zo'n vier dagen. Als LinkedIn tegenwerkt, stopt je Machine tot de volgende dag.

## Wat je Machine kan versturen

Een antwoord in het [Inbox](inbox.md) wanneer je op **Versturen** drukt, of een bericht dat je goedkeurt bij een to-do. Antwoorden in het Postvak IN worden op volgorde verstuurd via de browser waarin je Machine is ingelogd. Je Machine kan daarvoor op de achtergrond een tabblad hergebruiken terwijl hij oudere berichten leest. Als LinkedIn een antwoord niet bevestigt, controleert je Machine of het is verstuurd zonder het opnieuw te versturen.

De LinkedIn-welkomstberichten hieronder worden volgens hun eigen schema verstuurd nadat je de teksten hebt goedgekeurd.

LinkedIn biedt hiervoor geen officiële manier. Lezen en af en toe een bericht versturen dat je hebt goedgekeurd, veroorzaakt vrijwel zeker geen problemen. Met massaal of geautomatiseerd versturen kan je account worden geblokkeerd.

## Welkomstberichten op LinkedIn

Nog niet beschikbaar op alle Machines. Je Machine verwelkomt mensen die door een van je connecties worden toegevoegd, zoals een aanmeldstap in Zapier: eerst een connectieverzoek met een notitie, daarna een bericht 2 uur nadat ze het verzoek accepteren en nog een bericht 3 dagen later.

1. Druk op de LinkedIn-kaart in **Koppelingen** op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet in een van de drie velden `first_name` tussen accolades om de voornaam van de persoon in te voegen. De teller bij de notitie schat de lengte op basis van een lange voornaam.
3. Stel de dagelijkse limiet voor uitnodigingen in. Kies onder **Voegt mensen toe** de sleutel waarmee mensen worden toegevoegd. Heb je geen sleutel voor lezen en bewerken? Volg dan **Sleutel toevoegen** naar **Instellingen** en **Apps**.
4. Druk op **Goedkeuren en inschakelen**.

Vanaf dat moment verstuurt je Machine deze berichten automatisch tijdens je werkuren. Hij slaat mensen over met wie je al connecties hebt of die je al hebt uitgenodigd. Hij stopt voor iemand zodra die persoon je schrijft of een andere naam op het profiel heeft staan. Elke uitnodiging en elk bericht verschijnt bij Activiteit.

Als je een tekst wijzigt, wordt deze gepauzeerd totdat je hem opnieuw goedkeurt. Voorzichtig pauzeert het proces ook. Dat gebeurt ook als LinkedIn je Machine uitlogt of om een beveiligingscontrole vraagt. Op de kaart staat waarom. **Pauzeren** en **Stoppen** staan op de kaart.

De sleutel start het proces voor iemand met de tool `start_linkedin_welcome`, en geeft diegene `name` en `linkedin_url`.

## Koppelen

1. Open in het dashboard **Koppelingen**, vervolgens **Chat**, en kies LinkedIn.
2. Kies **Werk** (met het bijbehorende bedrijf) of **Privé** en druk op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in via de browser van je Machine. Zodra je bent ingelogd, wordt LinkedIn automatisch gekoppeld.

Op een gehoste Machine werkt je installatiepagina op app.themachine.computer/setup ook: ga naar **Meer bronnen**, open LinkedIn, log in wanneer daarom wordt gevraagd en druk op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, lees dan [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

LinkedIn mailt vaak een code wanneer je Machine voor het eerst inlogt. Typ de code in het inlogvenster onder **Code** en druk op **Inloggen**. De pagina blijft staan terwijl je typt.

Als LinkedIn teruggaat naar het begin of er na twee minuten niets gebeurt, wacht dan een minuut en druk op **Opnieuw proberen**. Als LinkedIn een robotcontrole toont, rond die dan af in de browser van je Machine.

## Ontkoppelen

- In het dashboard: open **Koppelingen**, open LinkedIn, kies **Details** en druk op **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook op je installatiepagina naast LinkedIn op **Verwijderen** drukken.

## Uitloggen op LinkedIn

Open in LinkedIn Instellingen, Inloggen en beveiliging, Waar je bent ingelogd en log de sessie van de browser van je Machine uit.
