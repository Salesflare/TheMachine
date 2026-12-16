---
title: X
area: connections
summary: Je vermeldingen, antwoorden en privéberichten op X, gelezen in de eigen browser van je Machine. Er wordt pas iets verstuurd nadat je het hebt goedgekeurd.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: bdd4089feebbc102
---
## Wat wordt gelezen

Je vermeldingen, antwoorden en privéberichten op X, in de eigen browser van je Machine, waar je bent ingelogd met jouw account. Er wordt niets als gelezen gemarkeerd en versleutelde X Chat kan niet worden gelezen.

Een bericht van [Android-meldingen](android.md) kan de volgende controle tijdens je wakkere uren vervroegen. Als het overeenkomt met een chat in [Inbox](inbox.md), wordt er een voorbeeld getoond totdat het volledige bericht binnenkomt.

## Wat kan worden verstuurd

Een privébericht als je in [Inbox](inbox.md) op **Versturen** drukt, of een antwoord of privébericht dat je goedkeurt bij een to-do. Je Machine gebruikt het account dat aan het gesprek is gekoppeld en wacht als het nog van account wisselt voor een ander X-verzoek.

X verplaatst accounts naar een nieuwe webapp. Als jouw account die al heeft, kunnen antwoorden nog niet via je Machine worden verstuurd. Een antwoord dat je goedkeurt, wordt dan niet geplaatst en je krijgt daar een melding van. Privéberichten worden nog wel verstuurd.

Dit werkt niet via de officiële API van X. Lezen en af en toe een antwoord versturen dat je hebt goedgekeurd, leidt zeer waarschijnlijk niet tot problemen. Door grote hoeveelheden berichten te versturen of berichten automatisch te versturen, kan een account worden geblokkeerd.

Reacties worden getoond bij het privébericht waarop ze zijn geplaatst. Reageer op een privébericht via X zelf. Via deze koppeling kun je geen reacties versturen.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup en ga naar **Meer bronnen**.
2. Open X, vul je gebruikersnaam in zonder @, log in op X in de browser van je Machine wanneer daarom wordt gevraagd en druk daarna op **Koppelen**.

Op je eigen computer:

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies X.
2. Kies **Werk** met het bijbehorende bedrijf, of **Privé**, vul je gebruikersnaam in zonder @ en druk op **Koppelen**.
3. Druk op **Inloggen bij X** en log in in de browser van je Machine. De koppeling wordt automatisch gemaakt zodra je bent ingelogd.

Of voer `assistant connect x` uit in een terminal.

Als X je Machine uitlogt, bekijk dan [Uitgelogd bij een site](signed-out.md).

## Verwijderen

- In het dashboard: open **Koppelingen**, kies X, ga naar **Details** en druk op **Ontkoppelen**. Er worden dan geen berichten meer gelezen. Wat al is binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** ernaast drukken op je installatiepagina.

## Uitloggen bij X

Open in X Instellingen, Beveiliging en accounttoegang, Apps en sessies, en Sessies. Log daar de sessie van de browser van je Machine uit.
