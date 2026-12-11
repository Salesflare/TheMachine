---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de eigen browser van je Machine, waar je bent ingelogd. Antwoorden pas nadat je ze goedkeurt.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: fadbdf30eeb5ae97
---
## Wat er wordt gelezen

Je LinkedIn-berichten. Je Machine leest ze af en toe in zijn eigen browser, waar je bent ingelogd. Hij markeert niets als gelezen. Ook antwoorden in gesprekken die je hebt gearchiveerd en berichtverzoeken komen binnen. Spam blijft buiten beeld.

## Functietitels en bedrijven

Je Machine houdt ook de functietitels en bedrijven van je LinkedIn-connecties in de lijst **Koppelingen** bij. Dat doet hij voor mensen die al in je Graph staan. Hij opent hun profielen niet en voegt geen nieuwe mensen toe. Verandert iemands functietitel of bedrijf, dan zie je dat in hun tijdlijn, bijvoorbeeld: "Nu hoofd Verkoop bij Acme, was verkoopmanager bij Acme".

De functietitel komt uit hun kopregel, zoals "Hoofd Verkoop bij Acme" of "VP Verkoop en Strategie", nooit uit een slogan. Je Machine vindt ze via hun profiellink of op basis van hun naam en bedrijf. Als er geen bedrijf is om mee te vergelijken, is een volledige naam genoeg als die maar bij één persoon in je Graph hoort. Op hun pagina staat ook hoelang jullie al connecties zijn.

Je Machine leest heel langzaam: één pagina per keer, met minuten ertussen, een paar dozijn pagina's per dag en alleen overdag. Ongeveer 3.000 connecties lezen duurt zo'n vier dagen. Als LinkedIn tegenwerkt, stopt je Machine tot de volgende dag.

## Wat je Machine kan versturen

Een antwoord in [Inbox](inbox.md) als je op **Versturen** drukt, of een bericht dat je goedkeurt bij een to-do. Antwoorden in Inbox worden op volgorde verstuurd via de browser van je Machine waarin je bent ingelogd. Bevestigt LinkedIn een antwoord niet, dan controleert je Machine of het is verstuurd, zonder het opnieuw te versturen.

Het LinkedIn-welkomstbericht hieronder volgt zijn eigen schema nadat je de teksten hebt goedgekeurd.

LinkedIn biedt geen officiële manier om dit te doen. Berichten lezen en af en toe een bericht versturen dat je hebt goedgekeurd, levert vrijwel zeker geen problemen op. Bij massaal of automatisch versturen kan een account worden geblokkeerd.

## Welkomstbericht op LinkedIn

Nog niet beschikbaar op elke Machine. Je Machine verwelkomt mensen die een van je connecties toevoegt, zoals een registratiestap in Zapier: eerst een connectieverzoek met een notitie, daarna een bericht 2 uur nadat ze het verzoek hebben geaccepteerd en nog een bericht 3 dagen later.

1. Open de LinkedIn-kaart onder **Koppelingen** en druk op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet first_name tussen accolades op de plek waar hun voornaam moet komen. Verder verandert er niets.
3. Kies hoeveel uitnodigingen er per dag mogen worden verstuurd en welke sleutel mensen toevoegt (**Instellingen**, **Apps**, **Sleutel toevoegen**, met Read & edit).
4. Druk op **Goedkeuren en inschakelen**.

Vanaf dat moment verstuurt je Machine deze berichten automatisch tijdens je werkuren. Hij slaat mensen over met wie je al connecties bent of die je al hebt uitgenodigd. Hij stopt voor iemand zodra diegene je schrijft of een andere naam op het profiel heeft staan. Elke uitnodiging en elk bericht staat in Activity.

Als je een tekst wijzigt, wordt de functie gepauzeerd totdat je opnieuw goedkeurt. De functie wordt ook gepauzeerd als je Machine voorzichtig is, als LinkedIn je Machine uitlogt of als LinkedIn om een beveiligingscontrole vraagt. Op de kaart staat waarom. **Pauzeren** en **Stoppen** staan op de kaart.

De sleutel start het voor iemand met de tool `start_linkedin_welcome`, met diens `name` en `linkedin_url`.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies LinkedIn.
2. Kies **Werk** (met het bijbehorende bedrijf) of **Privé** en druk daarna op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in in de browser van je Machine. Zodra je bent ingelogd, wordt de koppeling automatisch gemaakt.

Op een gehoste Machine werkt je installatiepagina op app.themachine.computer/setup ook: ga naar **Meer bronnen**, open LinkedIn, log in wanneer daarom wordt gevraagd en druk daarna op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, lees dan [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

LinkedIn e-mailt vaak een code wanneer je Machine voor het eerst inlogt. Typ die in het inlogvenster onder **Code** en druk op **Inloggen**. De pagina blijft staan terwijl je typt.

Gaat LinkedIn terug naar het begin of gebeurt er twee minuten lang niets, wacht dan een minuut en druk op **Opnieuw proberen**. Toont LinkedIn een robotcontrole, rond die dan af in de browser van je Machine.

## De koppeling verwijderen

- In het dashboard: open **Koppelingen**, open LinkedIn, kies **Details** en daarna **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast LinkedIn op je installatiepagina drukken.

## Uitloggen bij LinkedIn

Open in LinkedIn Instellingen, Inloggen en beveiliging, Waar je bent ingelogd en log uit bij de sessie van de browser van je Machine.
