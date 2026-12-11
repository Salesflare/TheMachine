---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de eigen browser van je Machine, waar je bent ingelogd. Hij verstuurt pas antwoorden nadat je ze hebt goedgekeurd.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 3584d889370abf25
---
## Wat hij leest

Je LinkedIn-berichten. Je Machine leest ze af en toe tijdens je wakkere uren in zijn eigen browser, waar je bent ingelogd. Hij markeert niets als gelezen. Berichten in gesprekken die je hebt gearchiveerd en berichtverzoeken komen ook binnen. Spam blijft buiten beschouwing.

In de [Inbox](inbox.md) markeert **Gelezen** het laatste bericht dat LinkedIn als gelezen aangeeft. Je Machine gebruikt alleen leesbevestigingen die LinkedIn tijdens de normale synchronisatie doorgeeft. Als LinkedIn geen leesbevestiging deelt, verschijnt er geen markering **Gelezen**.

## Functies en bedrijven

Je Machine houdt ook de functies en bedrijven van je LinkedIn-connecties in je lijst met connecties up-to-date voor de mensen die al in je Graph staan. Hij opent hun profielen niet en voegt geen nieuwe mensen toe. Als iemands functie of bedrijf verandert, zie je dat op hun tijdlijn, bijvoorbeeld: "Nu Head of Sales bij Acme, was Sales Lead bij Acme".

De functie komt uit hun kopregel, zoals "Head of Sales bij Acme" of "VP Sales and Strategy", nooit uit een slogan. Je Machine vindt ze via hun profiellink of op basis van hun naam en bedrijf. Als er geen bedrijf is om mee te vergelijken, volstaat een volledige naam die maar bij één persoon in je Graph hoort. Op hun pagina zie je ook sinds wanneer je met ze verbonden bent.

Je Machine leest heel langzaam: één pagina per keer, met minuten ertussen, een paar dozijn pagina's per dag, en alleen overdag. Ongeveer 3.000 connecties kosten zo'n vier dagen. Als LinkedIn tegenwerkt, stopt hij tot de volgende dag.

## Wat hij kan versturen

Een antwoord in [Inbox](inbox.md) als je op **Versturen** drukt, of een bericht dat je goedkeurt bij een to-do. Antwoorden in Inbox worden op volgorde verstuurd via de browser van je Machine, waar je bent ingelogd. Als LinkedIn een antwoord niet bevestigt, controleert je Machine of het is aangekomen zonder het opnieuw te versturen.

De LinkedIn-welkomstberichten hieronder worden volgens hun eigen schema verstuurd nadat je de teksten hebt goedgekeurd.

LinkedIn biedt hiervoor geen officiële manier. Berichten lezen en af en toe een bericht versturen dat je hebt goedgekeurd, leidt zeer waarschijnlijk niet tot problemen. Massaal of automatisch berichten versturen kan ertoe leiden dat een account wordt geblokkeerd.

## LinkedIn-welkomstberichten

Nog niet beschikbaar op elke Machine. Je Machine verwelkomt mensen die door een van je connecties worden toegevoegd, zoals een aanmeldstap in Zapier: eerst een connectieverzoek met een notitie, daarna een bericht 2 uur nadat ze het verzoek accepteren en nog een bericht 3 dagen later.

1. Druk op de LinkedIn-kaart bij **Koppelingen** op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet first_name tussen accolades op de plek waar hun voornaam moet komen. Verder verandert er niets.
3. Kies hoeveel uitnodigingen er per dag verstuurd mogen worden en welke sleutel mensen toevoegt (**Instellingen**, **Apps**, **Sleutel toevoegen**, met Read & edit).
4. Druk op **Goedkeuren en inschakelen**.

Daarna verstuurt je Machine deze berichten zelf, tijdens je werkuren. Hij slaat mensen over met wie je al verbonden bent of aan wie je al een uitnodiging hebt gestuurd. Ook stopt hij voor iemand als die persoon je schrijft of als er een andere naam op diens profiel staat. Elke uitnodiging en elk bericht verschijnt bij Activiteit.

Als je een tekst wijzigt, wordt de verzending gepauzeerd totdat je de tekst opnieuw goedkeurt. Ook **Pauzeren** zet de verzending stil. Dat gebeurt ook als LinkedIn je Machine afmeldt of om een veiligheidscontrole vraagt. Op de kaart staat waarom. **Pauzeren** en **Stoppen** staan op de kaart.

De sleutel start de tool voor iemand met `start_linkedin_welcome` en geeft die persoon `name` en `linkedin_url`.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies LinkedIn.
2. Kies **Werk** (met het bijbehorende bedrijf) of **Privé** en druk daarna op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in via de browser van je Machine. Zodra je bent ingelogd, wordt de koppeling automatisch gemaakt.

Op een gehoste Machine kun je ook naar je installatiepagina op app.themachine.computer/setup gaan: open **Meer bronnen**, open LinkedIn, log in wanneer daarom wordt gevraagd en druk daarna op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine afmeldt, lees dan [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

De eerste keer dat je Machine inlogt, stuurt LinkedIn vaak een code per e-mail. Typ die in het inlogvenster onder **Code** en druk op **Inloggen**. De pagina blijft open terwijl je de code invoert.

Als LinkedIn teruggaat naar het begin of er na twee minuten niets gebeurt, wacht dan een minuut en druk op **Opnieuw proberen**. Als LinkedIn een robotcontrole toont, rond die dan af in de browser van je Machine.

## Verwijderen

- In het dashboard: open **Koppelingen**, open LinkedIn, kies **Details** en daarna **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft binnengehaald, blijft staan.
- Op een gehoste Machine kun je LinkedIn ook verwijderen door op je installatiepagina op **Verwijderen** ernaast te drukken.

## Uitloggen op LinkedIn

Open in LinkedIn Instellingen, Inloggen en beveiliging, Waar je bent ingelogd en log de sessie van de browser van je Machine uit.
