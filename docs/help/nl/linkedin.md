---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de eigen browser van je Machine terwijl je bent ingelogd. Antwoorden worden pas verstuurd nadat je ze goedkeurt.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 53b043f7998fb2b5
---
## Wat hij leest

Je LinkedIn-berichten. Je Machine leest ze af en toe in zijn eigen browser, terwijl je bent ingelogd, op momenten dat je wakker bent. Hij markeert niets als gelezen. Ook berichten uit gearchiveerde gesprekken en berichtverzoeken komen binnen. Spam blijft buiten beeld.

In de [Inbox](inbox.md) markeert **Gelezen** het laatste bericht dat LinkedIn als gelezen heeft gemeld. Je Machine gebruikt alleen leesbevestigingen die LinkedIn tijdens de gebruikelijke synchronisatie doorgeeft. Als LinkedIn geen bevestiging deelt, verschijnt er geen markering **Gelezen**.

## Functies en bedrijven

Je Machine houdt ook de functies en bedrijven van je LinkedIn-connecties up-to-date bij mensen die al in je Graph staan, op basis van je lijst met Koppelingen. Hij bekijkt hun profielen niet en voegt geen nieuwe mensen toe. Als iemands functie of bedrijf verandert, staat dat op hun tijdlijn, bijvoorbeeld: "Nu Head of Sales bij Acme, was Sales Lead bij Acme".

De functie komt uit hun kopregel, zoals "Head of Sales bij Acme" of "VP Sales and Strategy", en nooit uit een slogan. Je Machine vindt mensen via de link naar hun profiel, of op basis van hun naam en bedrijf. Als er geen bedrijf is om mee te vergelijken, is een volledige naam genoeg als maar één persoon in je Graph die naam heeft. Op hun pagina staat ook sinds wanneer jullie verbonden zijn.

Je Machine leest heel langzaam: één pagina tegelijk, met telkens een paar minuten ertussen, een paar dozijn pagina's per dag en alleen overdag. Ongeveer 3.000 connecties kosten zo'n vier dagen. Als LinkedIn tegenwerkt, stopt hij tot de volgende dag.

## Wat hij kan versturen

Een antwoord in de [Inbox](inbox.md) wanneer je op **Versturen** drukt, of een bericht dat je goedkeurt bij een to-do. Antwoorden in de Inbox worden op volgorde verstuurd via de browser waarin je Machine is ingelogd. Tijdens het lezen van oudere berichten kan hij daarvoor op de achtergrond een tabblad hergebruiken. Als LinkedIn een antwoord niet bevestigt, controleert je Machine of het is verstuurd, zonder het opnieuw te versturen.

Als een concept aan een profiel is gericht, verwijst het verzendvoorbeeld naar de openbare gebruikersnaam van de ontvanger of toont het **LinkedIn-profiel** als de gebruikersnaam onbekend is.

De LinkedIn-welkomstberichten hieronder volgen hun eigen schema nadat je de teksten hebt goedgekeurd.

LinkedIn biedt geen officiële manier om dit te doen. Lezen en af en toe een bericht versturen dat je hebt goedgekeurd, veroorzaakt zeer waarschijnlijk geen problemen. Bij massaal of geautomatiseerd versturen kan een account worden geblokkeerd.

## LinkedIn-welkomstberichten

Nog niet beschikbaar op elke Machine. De functie verwelkomt mensen die door een van je connecties worden toegevoegd, als een aanmeldstap in Zapier: eerst een connectieverzoek met een notitie, daarna een bericht 2 uur nadat ze het verzoek accepteren en nog een bericht 3 dagen later.

1. Open de LinkedIn-kaart bij **Koppelingen** en druk op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet in een van de drie vakken `first_name` tussen accolades om de voornaam van de persoon in te voegen. De teller bij de notitie schat de lengte op basis van een lange voornaam.
3. Stel de dagelijkse limiet voor uitnodigingen in. Kies onder **Voegt mensen toe** de sleutel waarmee mensen worden toegevoegd. Heb je geen sleutel voor lezen en bewerken? Volg dan **Sleutel toevoegen** naar **Instellingen** > **Apps**.
4. Druk op **Goedkeuren en inschakelen**.

Daarna verstuurt de functie deze berichten automatisch tijdens je werkuren. Mensen met wie je al verbonden bent of die je al hebt uitgenodigd, worden overgeslagen. De functie stopt voor iemand zodra diegene je schrijft of er een andere naam op het profiel staat. Elke uitnodiging en elk bericht verschijnt bij Activiteit.

Als je een tekst wijzigt, wordt de functie gepauzeerd totdat je opnieuw goedkeurt. Careful pauzeert de functie ook. Dat gebeurt ook als LinkedIn je Machine uitlogt of om een beveiligingscontrole vraagt. Op de kaart staat waarom. **Pauzeren** en **Stoppen** vind je op de kaart.

De sleutel start dit voor iemand met de tool `start_linkedin_welcome` en geeft diegene `name` en `linkedin_url`.

## Koppelen

1. Open in het dashboard **Koppelingen**, ga naar **Chat** en kies LinkedIn.
2. Kies **Werk** (met het bijbehorende bedrijf) of **Privé** en druk daarna op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in via de browser van je Machine. Zodra je bent ingelogd, wordt de koppeling automatisch gemaakt.

Op een gehoste Machine kun je ook naar je installatiepagina op app.themachine.computer/setup gaan: open **Meer bronnen**, open LinkedIn en log in wanneer daarom wordt gevraagd. Druk daarna op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, lees dan [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

De eerste keer dat je Machine inlogt, stuurt LinkedIn vaak een code per e-mail. Vul die in het inlogvenster in bij **Code** en druk op **Inloggen**. De pagina blijft staan terwijl je de code invoert.

Als LinkedIn teruggaat naar het begin of er na twee minuten niets gebeurt, wacht dan een minuut en druk op **Opnieuw proberen**. Als LinkedIn een robotcontrole toont, rond die dan af in de browser van je Machine.

## Verwijderen

- In het dashboard: open **Koppelingen**, open LinkedIn, ga naar **Details** en druk op **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast LinkedIn drukken op je installatiepagina.

## Je Machine uitloggen bij LinkedIn

Open in LinkedIn Instellingen, Inloggen en beveiliging, Waar je bent ingelogd. Log daar de sessie van de browser van je Machine uit.
