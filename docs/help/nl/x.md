---
title: X
area: connections
summary: Je vermeldingen, reacties en privéberichten op X, gelezen in de eigen browser van je Machine. Er wordt pas iets verstuurd nadat je het hebt goedgekeurd.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: 312c9243079d65e0
---
## Wat er wordt gelezen

Je vermeldingen, reacties en privéberichten op X, in de eigen browser van je Machine, terwijl je bent ingelogd. Hij markeert niets als gelezen en kan versleutelde X Chat niet lezen.

## Wat er kan worden verstuurd

Een privébericht wanneer je in [Inbox](inbox.md) op **Versturen** drukt, of een reactie of privébericht dat je goedkeurt bij een to-do. Je Machine gebruikt het account dat aan het gesprek is gekoppeld en wacht als hij voor een ander X-verzoek nog van account wisselt.

X stapt over op een nieuwe webapp. Als die voor jou beschikbaar is, kunnen reacties nog niet via je Machine worden verstuurd. Een reactie die je goedkeurt, wordt dan niet geplaatst en je krijgt daar een melding van. Privéberichten worden nog wel verstuurd.

Dit gaat niet via de officiële API van X. Lezen en af en toe een reactie versturen die je hebt goedgekeurd, leidt vrijwel zeker niet tot problemen. Massaal of automatisch versturen kan ervoor zorgen dat een account wordt geblokkeerd.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup en ga naar **More sources**.
2. Open X, vul je gebruikersnaam in zonder de @, log in bij X in de browser van je Machine wanneer daarom wordt gevraagd en druk op **Koppelen**.

Op je eigen computer:

1. Open **Koppelingen** in het dashboard, ga naar **Chat** en kies X.
2. Kies **Werk** voor je bedrijf of **Privé**, vul je gebruikersnaam in zonder de @ en druk op **Koppelen**.
3. Druk op **Inloggen bij X** en log in in de browser van je Machine. Zodra je bent ingelogd, wordt de koppeling automatisch gemaakt.

Je kunt ook `assistant connect x` uitvoeren in een terminal.

Als X je Machine uitlogt, lees dan [Uitgelogd bij een site](signed-out.md).

## Verwijderen

- In het dashboard: open **Koppelingen**, open X, ga naar **Details** en druk op **Ontkoppelen**. X wordt dan niet meer gelezen. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast X op je installatiepagina drukken.

## Uitloggen op X

Open in X Instellingen, Beveiliging en accounttoegang, Apps en sessies en Sessies. Log daarna de sessie van de browser van je Machine uit.
