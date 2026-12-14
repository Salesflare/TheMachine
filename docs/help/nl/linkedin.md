---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de eigen browser van je Machine, waarin je bent ingelogd. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 4b79ce58bc211945
---
## Wat hij leest

Je LinkedIn-berichten. Je Machine leest ze af en toe in zijn eigen browser, waarin je bent ingelogd, op momenten dat je wakker bent. Hij markeert niets als gelezen. Ook antwoorden in gesprekken die je hebt gearchiveerd en berichtverzoeken worden meegenomen. Spam wordt overgeslagen.

In de [Inbox](inbox.md) markeert **Gelezen** het laatste bericht dat LinkedIn als gelezen aangeeft. Je Machine gebruikt alleen leesbevestigingen die LinkedIn tijdens de normale synchronisatie doorgeeft. Als LinkedIn geen leesbevestiging doorgeeft, verschijnt er geen markering **Gelezen**.

## Functies en bedrijven

Je Machine houdt ook de functies en bedrijven van je LinkedIn-connecties bij in Graph, op basis van je lijst met Koppelingen. Hij opent hun profielen niet en voegt geen nieuwe mensen toe. Als iemands functie of bedrijf verandert, staat dat op de tijdlijn, bijvoorbeeld: "Nu Head of Sales bij Acme, was Sales Lead bij Acme".

De functie komt uit het kopje van iemands profiel, zoals "Head of Sales bij Acme" of "VP Sales and Strategy", nooit uit een slogan. Je Machine vindt iemand via de profiellink of op basis van naam en bedrijf. Als er geen bedrijf is om mee te vergelijken, is een volledige naam genoeg als maar één persoon in Graph die naam heeft. Op hun pagina staat ook sinds wanneer je met hen verbonden bent.

Je Machine leest heel langzaam: één pagina tegelijk, met minuten ertussen, een paar dozijn pagina's per dag en alleen overdag. Ongeveer 3.000 connecties lezen duurt zo'n vier dagen. Als LinkedIn ingrijpt, stopt hij tot de volgende dag.

## Wat hij kan versturen

Een antwoord in [Inbox](inbox.md) of een bericht dat je goedkeurt bij een to-do. Een antwoord wordt verstuurd zodra je op **Versturen** drukt, vanuit Inbox of een to-do. Antwoorden worden op volgorde verstuurd via de browser van je Machine, waarin je bent ingelogd. Terwijl je Machine oudere berichten leest, kan hij op de achtergrond hetzelfde tabblad gebruiken om antwoorden te versturen. Als LinkedIn een antwoord niet bevestigt, controleert je Machine of het is verstuurd zonder het opnieuw te versturen.

Als een concept aan een profiel is gericht, bevat het verzendvoorbeeld een link naar de openbare gebruikersnaam van de ontvanger. Is die gebruikersnaam onbekend, dan staat er **LinkedIn-profiel**.

Het LinkedIn-welkomstbericht hieronder volgt zijn eigen schema nadat je de teksten hebt goedgekeurd.

LinkedIn biedt hiervoor geen officiële manier. Lezen en af en toe een bericht versturen dat je hebt goedgekeurd, levert zeer waarschijnlijk geen problemen op. Massaal of geautomatiseerd berichten versturen kan ertoe leiden dat een account wordt geblokkeerd.

Reacties verschijnen bij het bericht waarop ze zijn geplaatst. Gebruik LinkedIn zelf om op een bericht te reageren. Deze koppeling kan geen reacties versturen.

## Welkomstberichten op LinkedIn

Nog niet beschikbaar op elke Machine. Je Machine verwelkomt mensen die door een van je connecties worden toegevoegd, zoals een aanmeldstap in Zapier: eerst een connectieverzoek met een notitie, daarna een bericht 2 uur nadat ze het verzoek accepteren en nog een bericht 3 dagen later.

1. Druk op de LinkedIn-kaart in **Koppelingen** op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet in een van de drie tekstvakken `first_name` tussen accolades om de voornaam van de persoon in te voegen. De teller voor de notitie schat de lengte op basis van een lange voornaam.
3. Stel de dagelijkse uitnodigingslimiet in. Kies onder **Voegt mensen toe** de sleutel waarmee mensen worden toegevoegd. Heb je geen sleutel met lees- en bewerkrechten? Volg dan **Sleutel toevoegen** naar **Instellingen** en **Apps**.
4. Druk op **Goedkeuren en inschakelen**.

Daarna verstuurt je Machine deze berichten automatisch tijdens je werkuren. Hij slaat mensen over met wie je al verbonden bent of die je al hebt uitgenodigd. Ook stopt hij met berichten sturen naar iemand die jou een bericht stuurt of van wie de profielnaam verandert. Elke uitnodiging en elk bericht verschijnt bij Activiteit.

Als je een tekst wijzigt, wordt de functie gepauzeerd totdat je opnieuw goedkeurt. Voorzichtig gebruik pauzeert de functie ook. Dat gebeurt eveneens als LinkedIn je Machine uitlogt of om een beveiligingscontrole vraagt. Op de kaart staat waarom. De knoppen **Pauzeren** en **Stoppen** staan op de kaart.

De sleutel start dit voor iemand met de tool `start_linkedin_welcome` en geeft diens `name` en `linkedin_url` mee.

## Koppelen

1. Open in het dashboard **Koppelingen**, ga naar **Chat** en kies LinkedIn.
2. Kies **Werk** (met het bijbehorende bedrijf) of **Privé** en druk op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in via de browser van je Machine. Zodra je bent ingelogd, wordt de koppeling automatisch gemaakt.

Gebruik je een gehoste Machine, dan kun je ook naar je installatiepagina op app.themachine.computer/setup gaan: open **Meer bronnen**, open LinkedIn, log in wanneer daarom wordt gevraagd en druk op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, lees dan [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

De eerste keer dat je Machine inlogt, stuurt LinkedIn vaak een code per e-mail. Vul die in het inlogvenster in onder **Code** en druk op **Inloggen**. De pagina blijft open terwijl je de code invoert.

Als LinkedIn teruggaat naar het begin of er na twee minuten niets gebeurt, wacht dan een minuut en druk op **Opnieuw proberen**. Als LinkedIn een robotcontrole toont, rond die dan af in de browser van je Machine.

## Koppeling verwijderen

- In het dashboard: open **Koppelingen**, open LinkedIn en ga naar **Details**. Druk daarna op **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft staan.
- Gebruik je een gehoste Machine, dan kun je ook op **Verwijderen** naast LinkedIn op je installatiepagina drukken.

## Uitloggen bij LinkedIn

Open in LinkedIn Instellingen, Inloggen en beveiliging en Waar je bent ingelogd. Log daar de sessie van de browser van je Machine uit.
