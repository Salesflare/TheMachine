---
title: LinkedIn
area: connections
summary: Je LinkedIn-berichten, gelezen in de browser van je Machine terwijl je bent ingelogd. Er wordt pas geantwoord nadat je dat goedkeurt.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 85753d5501fe6ba0
---
## Wat er wordt gelezen

Je LinkedIn-berichten. Je Machine leest ze af en toe overdag in zijn eigen browser, terwijl je bent ingelogd. Hij markeert niets als gelezen. Ook berichten in gesprekken die je hebt gearchiveerd en berichtverzoeken worden meegenomen. Spam blijft buiten beeld.

In de [Inbox](inbox.md) markeert **Gelezen** het laatste bericht waarvan LinkedIn meldt dat het is gelezen. Je Machine gebruikt alleen leesbevestigingen die LinkedIn doorgeeft tijdens de gebruikelijke synchronisatie. Als LinkedIn geen leesbevestiging doorgeeft, verschijnt er geen markering **Gelezen**.

## Functies en bedrijven

Je Machine houdt ook de functies en bedrijven van je LinkedIn-connecties in je Connections-lijst up-to-date voor de mensen die al in je Graph staan. Hij opent hun profielen niet en voegt geen nieuwe mensen toe. Als iemands functie of bedrijf verandert, wordt dat vermeld in diens tijdlijn, bijvoorbeeld: "Nu Head of Sales bij Acme, was Sales Lead bij Acme".

De functie komt uit hun kopregel, bijvoorbeeld "Head of Sales bij Acme" of "VP Sales and Strategy", nooit uit een slogan. Je Machine vindt mensen via hun profiellink, of op basis van hun naam en bedrijf. Als er geen bedrijf is om mee te vergelijken, volstaat een volledige naam die maar bij één persoon in je Graph voorkomt. Op hun pagina zie je ook sinds wanneer je met ze verbonden bent.

Je Machine leest heel langzaam: één pagina tegelijk, met een paar minuten ertussen, enkele tientallen pagina's per dag en alleen overdag. Ongeveer 3.000 connecties lezen duurt zo'n vier dagen. Als LinkedIn bezwaar maakt, stopt je Machine tot de volgende dag.

## Wat er kan worden verstuurd

Een antwoord in de [Inbox](inbox.md) wanneer je op **Versturen** drukt, of een bericht dat je goedkeurt bij een to-do. Antwoorden in de Inbox worden op volgorde verstuurd via de browser waarin je Machine bent ingelogd. Je Machine kan daarvoor op de achtergrond een tabblad hergebruiken terwijl hij oudere berichten leest. Als LinkedIn een antwoord niet bevestigt, controleert je Machine of het is verstuurd zonder het opnieuw te versturen.

Als een concept aan een profiel is gericht, linkt het verzendvoorbeeld naar de openbare gebruikersnaam van de ontvanger. Als die gebruikersnaam onbekend is, toont het **LinkedIn-profiel**.

De LinkedIn-welkomstberichten hieronder volgen hun eigen schema nadat je de teksten hebt goedgekeurd.

LinkedIn biedt geen officiële manier om dit te doen. Lezen en af en toe een bericht versturen dat je hebt goedgekeurd, leidt zeer waarschijnlijk niet tot problemen. Bij grote hoeveelheden of automatisch versturen kan een account worden geblokkeerd.

Gebruik LinkedIn zelf om op een bericht te reageren. Deze koppeling kan geen reacties versturen.

## Welkomstberichten op LinkedIn

Nog niet beschikbaar op elke Machine. Je Machine verwelkomt de mensen die een connectie van jou toevoegt, zoals een registratiestap in Zapier: eerst een connectieverzoek met een notitie, daarna een bericht 2 uur nadat het verzoek is geaccepteerd en nog een bericht 3 dagen later.

1. Open de LinkedIn-kaart bij **Koppelingen** en druk op **Instellen**.
2. Schrijf de notitie en de twee berichten. Zet in een van de drie vakken `first_name` tussen accolades om de voornaam van de persoon in te voegen. De teller voor de notitie schat de lengte op basis van een lange voornaam.
3. Stel de dagelijkse uitnodigingslimiet in. Kies onder **Voegt mensen toe** de sleutel waarmee mensen worden toegevoegd. Heb je geen sleutel voor lezen en bewerken? Volg dan **Sleutel toevoegen** naar **Instellingen** en **Apps**.
4. Druk op **Goedkeuren en inschakelen**.

Daarna verstuurt je Machine deze berichten automatisch tijdens je werkuren. Hij slaat mensen over met wie je al verbonden bent of aan wie je al een uitnodiging hebt gestuurd. Ook stopt hij voor iemand die je schrijft of van wie de profielnaam is veranderd. Elke uitnodiging en elk bericht verschijnt bij Activiteit.

Als je een tekst wijzigt, wordt de functie gepauzeerd totdat je opnieuw goedkeurt. Ook de modus Voorzichtig pauzeert de functie. Dat gebeurt ook als LinkedIn je Machine uitlogt of om een beveiligingscontrole vraagt. Op de kaart staat waarom. **Pauzeren** en **Stoppen** staan op de kaart.

De sleutel start dit voor iemand met de tool `start_linkedin_welcome`, met diens `name` en `linkedin_url`.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies LinkedIn.
2. Kies **Werk** (met het bijbehorende bedrijf) of **Privé** en druk op **Koppelen**.
3. Druk op **Inloggen bij LinkedIn** en log in via de browser van je Machine. Zodra je bent ingelogd, wordt de koppeling automatisch gemaakt.

Op een gehoste Machine werkt je installatiepagina op app.themachine.computer/setup ook: ga naar **Meer bronnen**, open LinkedIn, log in wanneer daarom wordt gevraagd en druk daarna op **Koppelen**. Op je eigen computer doet `assistant connect linkedin` hetzelfde in een terminal.

Een tweede LinkedIn-account krijgt een eigen browser. Als LinkedIn je Machine uitlogt, lees dan [Uitgelogd bij een site](signed-out.md).

## Als LinkedIn om een code vraagt

De eerste keer dat je Machine inlogt, stuurt LinkedIn vaak een code per e-mail. Typ die in het inlogvenster onder **Code** en druk op **Inloggen**. De pagina blijft staan terwijl je typt.

Als LinkedIn teruggaat naar het begin of er na twee minuten niets gebeurt, wacht dan een minuut en druk op **Opnieuw proberen**. Als LinkedIn een robotcontrole toont, rond die dan af in de browser van je Machine.

## De koppeling verwijderen

- In het dashboard: open **Koppelingen**, open LinkedIn, kies **Details** en daarna **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft bewaard.
- Op een gehoste Machine kun je ook op **Verwijderen** drukken naast LinkedIn op je installatiepagina.

## Uitloggen op LinkedIn

Open in LinkedIn Instellingen, Inloggen en beveiliging, Waar je bent ingelogd en log uit bij de sessie van de browser van je Machine.
