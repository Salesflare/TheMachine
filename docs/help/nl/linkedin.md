---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de ingelogde browser van je Machine. Antwoorden worden pas verstuurd nadat je ze goedkeurt.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 39e672638573ec11
---
## Wat hij leest

Je LinkedIn-berichten. Je Machine leest ze af en toe, tijdens je actieve uren, in zijn eigen browser terwijl je bent ingelogd. Hij markeert niets als gelezen. Ook berichten uit gearchiveerde gesprekken en berichtverzoeken komen binnen. Spam blijft buiten beeld.

## Functies en bedrijven

Hij houdt ook de functies en bedrijven van je LinkedIn-connecties up-to-date voor de mensen die al in je Graph staan, op basis van je lijst met connecties. Hij opent hun profielen niet en voegt geen nieuwe mensen toe. Als iemands functie of bedrijf verandert, zie je dat op hun tijdlijn, bijvoorbeeld: "Nu Head of Sales bij Acme, was Sales Lead bij Acme".

De functie komt uit hun kopregel, zoals "Head of Sales at Acme" of "VP Sales and Strategy", en is nooit een slogan. Hij vindt mensen op basis van hun profiellink of hun naam en bedrijf. Als er geen bedrijf is om mee te vergelijken, is een volledige naam die maar bij één persoon in je Graph voorkomt genoeg. Op hun pagina zie je ook sinds wanneer jullie connecties zijn.

Hij leest alles heel langzaam: één pagina tegelijk, met een paar minuten ertussen, enkele tientallen pagina's per dag en alleen overdag. Zo'n 3.000 connecties kosten ongeveer vier dagen. Als LinkedIn tegenwerkt, stopt hij tot de volgende dag.

## Wat hij kan versturen

Een antwoord op een bericht of een nieuw bericht aan een profiel dat je noemt, maar alleen nadat je het bij de to-do goedkeurt. Tot die tijd maakt hij alleen concepten. De enige uitzondering is het welkomstbericht op LinkedIn hieronder, nadat je de teksten hebt goedgekeurd.

LinkedIn biedt hier geen officiële manier voor. Berichten lezen en af en toe een bericht versturen dat je hebt goedgekeurd, levert vrijwel zeker geen problemen op. Massaal of automatisch berichten versturen kan ertoe leiden dat een account wordt geblokkeerd.

## Welkomstberichten op LinkedIn

Nog niet beschikbaar op elke Machine. Hij verwelkomt mensen die door een connectie van jou worden toegevoegd, zoals een aanmeldingsstap in Zapier: eerst een connectieverzoek met een notitie, dan een bericht 2 uur nadat ze het verzoek accepteren en nog een bericht 3 dagen later.

1. Open de LinkedIn-kaart bij **Koppelingen** en druk op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet first_name tussen accolades op de plek waar hun voornaam moet komen. Verder verandert er niets.
3. Kies hoeveel uitnodigingen er per dag mogen worden verstuurd en welke sleutel mensen toevoegt (**Instellingen**, **Apps**, **Sleutel toevoegen**, met Read & edit).
4. Druk op **Goedkeuren en inschakelen**.

Vanaf dan verstuurt hij deze berichten automatisch tijdens je werkuren. Hij slaat mensen over met wie je al verbonden bent of aan wie je al een uitnodiging hebt gestuurd. Ook stopt hij voor iemand zodra die je schrijft of een andere naam op zijn profiel heeft staan. Elke uitnodiging en elk bericht verschijnt in Activiteit.

Als je een tekst wijzigt, wordt dit gepauzeerd totdat je opnieuw goedkeurt. Ook de instelling Voorzichtig pauzeert het, net als wanneer LinkedIn je Machine uitlogt of om een beveiligingscontrole vraagt. Op de kaart zie je waarom. **Pauzeren** en **Stoppen** staan op de kaart.

Met de sleutel start je dit voor iemand met de tool `start_linkedin_welcome`, met diens `name` en `linkedin_url`.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies LinkedIn.
2. Kies **Werk** (met het bijbehorende bedrijf) of **Privé** en druk op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in via de browser van je Machine. Zodra je bent ingelogd, wordt de koppeling automatisch gemaakt.

Op een gehoste Machine kun je ook naar je installatiepagina op app.themachine.computer/setup gaan: open **Meer bronnen**, kies LinkedIn, log in wanneer daarom wordt gevraagd en druk daarna op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, lees dan [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

De eerste keer dat je Machine inlogt, stuurt LinkedIn vaak een code per e-mail. Typ de code in het inlogvenster bij **Code** en druk op **Inloggen**. De pagina blijft staan terwijl je typt.

Als LinkedIn teruggaat naar het begin of er twee minuten lang niets gebeurt, wacht dan een minuut en druk op **Opnieuw proberen**. Als LinkedIn een robotcontrole toont, rond die dan af in de browser van je Machine.

## Ontkoppelen

- In het dashboard: open **Koppelingen**, kies LinkedIn en ga naar **Details**. Druk daarna op **Ontkoppelen**. Hij stopt met lezen. Wat hij al heeft opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op je installatiepagina naast LinkedIn op **Verwijderen** drukken.

## Uitloggen op LinkedIn

Open in LinkedIn Instellingen, Inloggen en beveiliging, Waar je bent ingelogd en log uit bij de sessie van de browser van je Machine.
