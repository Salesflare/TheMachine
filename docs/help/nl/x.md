---
title: X
area: connections
summary: Je vermeldingen, antwoorden en privéberichten op X, gelezen in de eigen browser van je Machine. Er wordt pas iets verstuurd nadat je het hebt goedgekeurd.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: fb0c25064edfc2fe
---
## Wat het leest

Je vermeldingen, antwoorden en privéberichten op X, in de eigen browser van je Machine, terwijl je bent ingelogd. Hij markeert niets als gelezen en kan versleutelde X Chat niet lezen.

## Wat het kan versturen

Een privébericht wanneer je in [Inbox](inbox.md) op **Versturen** drukt, of een antwoord of privébericht dat je goedkeurt bij een to-do. Je Machine gebruikt het account dat aan het gesprek is gekoppeld en wacht als hij nog van account wisselt vanwege een ander X-verzoek.

X stapt over op een nieuwe webapp voor accounts. Als die voor jouw account beschikbaar is, kunnen antwoorden nog niet via je Machine worden verstuurd. Een antwoord dat je goedkeurt, wordt dan tegengehouden voordat het wordt geplaatst. Je krijgt hiervan een melding. Privéberichten worden wel verstuurd.

Dit loopt niet via de officiële API van X. Lezen en af en toe een antwoord versturen dat je hebt goedgekeurd, veroorzaakt zeer waarschijnlijk geen problemen. Massaal of automatisch versturen kan ertoe leiden dat een account wordt geblokkeerd.

Gebruik X zelf om op een privébericht te reageren. Deze koppeling kan geen reacties versturen.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup en ga naar **Meer bronnen**.
2. Open X, vul je gebruikersnaam in zonder @ en log in bij X in de browser van je Machine wanneer daarom wordt gevraagd. Druk daarna op **Koppelen**.

Op je eigen computer:

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies X.
2. Kies **Werk** met het bijbehorende bedrijf, of **Privé**. Vul je gebruikersnaam in zonder @ en druk op **Koppelen**.
3. Druk op **Inloggen bij X** en log in in de browser van je Machine. De koppeling wordt vanzelf gemaakt zodra je bent ingelogd.

Of voer `assistant connect x` uit in een terminal.

Als X je Machine uitlogt, lees dan [Uitgelogd bij een site](signed-out.md).

## Verwijderen

- In het dashboard: open **Koppelingen**, open X, kies **Details** en daarna **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op je installatiepagina op **Verwijderen** naast X drukken.

## Uitloggen bij X

Open in X **Instellingen**, **Beveiliging en accounttoegang**, **Apps en sessies**, **Sessies** en log de sessie van de browser van je Machine uit.
