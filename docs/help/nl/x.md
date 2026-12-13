---
title: X
area: connections
summary: Je vermeldingen, antwoorden en privéberichten op X, gelezen in de eigen browser van je Machine. Er wordt pas iets verstuurd nadat je het hebt goedgekeurd.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: a92b40a9e9adfc4b
---
## Wat hij leest

Je vermeldingen, antwoorden en privéberichten op X, in de eigen browser van je Machine, terwijl je bent ingelogd. Hij markeert niets als gelezen en kan versleutelde X Chat niet lezen.

## Wat hij kan versturen

Een privébericht als je op **Versturen** drukt in [Inbox](inbox.md), of een antwoord of privébericht dat je goedkeurt bij een to-do. Je Machine gebruikt het account dat aan het gesprek is gekoppeld en wacht als hij nog van account wisselt voor een ander verzoek van X.

X stapt over op een nieuwe webapp voor accounts. Als die voor jouw account beschikbaar is, kunnen antwoorden nog niet via je Machine worden verstuurd. Een antwoord dat je goedkeurt, wordt dan niet geplaatst en je krijgt daar een melding van. Privéberichten worden nog wel verstuurd.

Dit gaat niet via de officiële API van X. Lezen en af en toe een antwoord versturen dat je hebt goedgekeurd, veroorzaakt vrijwel nooit problemen. Je account kan wel worden geblokkeerd als je veel berichten verstuurt of dit geautomatiseerd doet.

Reacties verschijnen bij het privébericht waarop ze betrekking hebben. Reageer op een privébericht via X zelf. Deze koppeling kan geen reacties versturen.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup en ga naar **Meer bronnen**.
2. Open X, typ je gebruikersnaam zonder @ en log in op X in de browser van je Machine wanneer daarom wordt gevraagd. Druk daarna op **Koppelen**.

Op je eigen computer:

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies X.
2. Kies **Werk** met de bedrijfsnaam of **Privé**, typ je gebruikersnaam zonder @ en druk op **Koppelen**.
3. Druk op **Inloggen bij X** en log in in de browser van je Machine. De koppeling wordt automatisch gemaakt zodra je bent ingelogd.

Of voer `assistant connect x` uit in een terminal.

Als X je Machine uitlogt, lees dan [Uitgelogd bij een site](signed-out.md).

## De koppeling verwijderen

- In het dashboard: open **Koppelingen**, open X, kies **Details** en daarna **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** drukken naast X op je installatiepagina.

## Uitloggen op X

Open op X Instellingen, Beveiliging en accounttoegang, Apps en sessies, Sessies en log de sessie van de browser van je Machine uit.
