---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de eigen browser van je Machine terwijl hij op jouw account is ingelogd. Hij antwoordt pas nadat je akkoord hebt gegeven.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: f8232df6843b2bc8
---
## Wat hij leest

Je LinkedIn-berichten. Je Machine leest ze af en toe tijdens je wakkere uren in zijn eigen browser, terwijl hij is ingelogd op jouw account. Hij markeert niets als gelezen. Ook antwoorden in gesprekken die je hebt gearchiveerd en berichtenverzoeken komen binnen. Spam blijft buiten beeld.

In de [Inbox](inbox.md) markeert **Gelezen** het laatste bericht dat LinkedIn als gelezen aangeeft. Je Machine gebruikt alleen leesbevestigingen die LinkedIn tijdens de gewone synchronisatie doorgeeft. Als LinkedIn geen leesbevestiging doorgeeft, verschijnt er geen markering **Gelezen**.

## Functies en bedrijven

Je Machine houdt ook de functies en bedrijven van je LinkedIn-connecties bij, voor mensen die al in je Graph staan. Hij haalt die gegevens op uit je lijst met Koppelingen. Hij opent geen profielen en voegt geen nieuwe mensen toe. Als iemands functie of bedrijf verandert, verschijnt dat op hun tijdlijn, bijvoorbeeld: "Nu Head of Sales bij Acme, was Sales Lead bij Acme".

De functie komt uit hun kopregel, bijvoorbeeld "Head of Sales bij Acme" of "VP Sales and Strategy", nooit uit een slogan. Je Machine vindt ze via hun profiellink, of via hun naam en bedrijf. Als er geen bedrijf is om mee te vergelijken, is een volledige naam genoeg als die maar bij één persoon in je Graph voorkomt. Op hun pagina staat ook hoelang jullie al connecties zijn.

Je Machine leest heel langzaam: één pagina tegelijk, met een paar minuten ertussen, een paar dozijn pagina's per dag en alleen overdag. Het duurt ongeveer vier dagen om zo'n 3.000 connecties te verwerken. Als LinkedIn bezwaar maakt, stopt hij tot de volgende dag.

## Wat hij kan versturen

Een antwoord in de [Inbox](inbox.md) wanneer je op **Versturen** drukt, of een bericht dat je goedkeurt via een to-do. Je Machine verstuurt Inbox-antwoorden op volgorde, met de browser waarin hij is ingelogd. Als LinkedIn een antwoord niet bevestigt, controleert je Machine of het is verstuurd, zonder het opnieuw te versturen.

De LinkedIn-welkomstfunctie hieronder volgt zijn eigen schema nadat je de berichten hebt goedgekeurd.

LinkedIn biedt geen officiële manier om dit te doen. Berichten lezen en af en toe een bericht versturen dat je hebt goedgekeurd, leidt zeer waarschijnlijk niet tot problemen. Massaal of automatisch berichten versturen kan ertoe leiden dat een account wordt geblokkeerd.

## LinkedIn-welkomstfunctie

Nog niet beschikbaar op elke Machine. De functie heet mensen welkom die door een van je connecties worden toegevoegd, zoals een inschrijvingsstap in Zapier: eerst een connectieverzoek met een notitie, dan een bericht 2 uur nadat het verzoek is geaccepteerd en nog een bericht 3 dagen later.

1. Druk op de LinkedIn-kaart bij **Koppelingen** op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet in een van de drie velden `first_name` tussen accolades om de voornaam van de persoon in te voegen. De teller bij de notitie schat de lengte op basis van een lange voornaam.
3. Stel de dagelijkse uitnodigingslimiet in. Kies bij **Voegt mensen toe** de sleutel waarmee mensen worden toegevoegd. Heb je geen sleutel voor lezen en bewerken? Volg dan **Sleutel toevoegen** naar **Instellingen** en **Apps**.
4. Druk op **Goedkeuren en inschakelen**.

Daarna verstuurt hij deze berichten automatisch tijdens je werkuren. Hij slaat mensen over met wie je al connecties bent of aan wie je al een uitnodiging hebt gestuurd. Hij stopt voor iemand als diegene je een bericht stuurt of als er een andere naam op diens profiel staat. Elke uitnodiging en elk bericht verschijnt bij Activiteit.

Als je een tekst wijzigt, wordt de functie gepauzeerd totdat je opnieuw goedkeurt. Ook **Pauzeren** pauzeert de functie. Dat gebeurt ook als LinkedIn je Machine afmeldt of om een beveiligingscontrole vraagt. Op de kaart staat waarom. **Pauzeren** en **Stoppen** staan op de kaart.

De sleutel start dit voor iemand met de tool `start_linkedin_welcome` en geeft toegang tot diens `name` en `linkedin_url`.

## Koppelen

1. Open in het dashboard **Koppelingen**, dan **Chat**, en kies LinkedIn.
2. Kies **Werk** (met het bijbehorende bedrijf) of **Privé**, en druk dan op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in via de browser van je Machine. Zodra je bent ingelogd, wordt de koppeling automatisch gemaakt.

Op een gehoste Machine werkt je installatiepagina op app.themachine.computer/setup ook: ga naar **Meer bronnen**, open LinkedIn, log in wanneer daarom wordt gevraagd en druk dan op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine afmeldt, bekijk dan [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

LinkedIn mailt vaak een code wanneer je Machine voor het eerst inlogt. Typ de code in het inlogvenster bij **Code** en druk op **Inloggen**. De pagina blijft staan terwijl je typt.

Als LinkedIn teruggaat naar het begin, of als er twee minuten niets gebeurt, wacht dan een minuut en druk op **Opnieuw proberen**. Als LinkedIn een robotcontrole toont, rond die dan af in de browser van je Machine.

## Verwijderen

- In het dashboard: open **Koppelingen**, open LinkedIn, kies **Details** en daarna **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft staan.
- Op een gehoste Machine kun je LinkedIn ook verwijderen via **Verwijderen** ernaast op je installatiepagina.

## Afmelden bij LinkedIn

Open in LinkedIn Instellingen, Inloggen en beveiliging, Waar je bent ingelogd en meld de sessie van de browser van je Machine af.
