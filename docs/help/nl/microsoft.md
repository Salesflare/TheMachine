---
title: Microsoft Outlook en agenda
area: connections
summary: Outlook-mail en meetings voor Microsoft 365 en Outlook.com. Er wordt pas een e-mail verstuurd nadat je die hebt goedgekeurd.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: b22dcb908b65ee63
---
## Wat er wordt gelezen

- **Outlook**: al je e-mail, van de afgelopen 7 dagen wanneer je koppelt, en daarna alle nieuwe e-mail.
- **Outlook-agenda**: je meetings, alleen-lezen.

Nieuwe e-mail komt meestal binnen een minuut binnen: Microsoft laat de hostingdienst weten dat er nieuwe e-mail in je inbox staat, zonder de e-mail zelf mee te sturen. De hostingdienst laat je Machine vervolgens controleren. Als dit niet is ingesteld, controleert je Machine elke 5 minuten.

E-mail in Overige en nieuwsbrieven worden eerst kort bekeken: afzender, onderwerp en een paar woorden. Als iets belangrijk is, wordt de e-mail helemaal gelezen en kan die een to-do worden.

## Wat er kan worden verstuurd en aangepast

- Een e-mail vanuit een to-do, maar alleen nadat je die hebt goedgekeurd. De e-mail wordt verstuurd vanaf het eigen adres van de mailbox, niet vanaf een alias.
- Een antwoord komt in het Outlook-gesprek terecht van de e-mail waarop je reageert.
- Nadat een antwoord is verstuurd, worden de berichten in het gesprek een paar dagen verplaatst naar een map Snooze in Outlook (3 dagen, tenzij de to-do iets anders aangeeft). Daarna komen ze terug in je inbox, of eerder als iemand antwoordt. Ze blijven nooit weg tot na de deadline van de to-do. Je ziet dit in de controle voordat je de e-mail verstuurt.

De agenda wordt nooit aangepast.

## Foto's van collega's en contactpersonen

Microsoft wordt ook gevraagd om basisprofielen van mensen in je organisatie (naam, e-mailadres en foto) en je Outlook-contactpersonen te lezen. Je Machine gebruikt die alleen voor foto's, functietitels en bedrijven van mensen die al in je Graph staan, tot 200 foto's per dag. Als iemand geen foto heeft, wordt dit na 30 dagen opnieuw gecontroleerd.

De beheerder van je organisatie moet mogelijk toestemming geven voor foto's van collega's. Als dat niet gebeurt, wordt Outlook nog steeds gekoppeld, maar zonder deze foto's. Een account dat al eerder was gekoppeld, krijgt één to-do: druk op **Opnieuw koppelen** of op **Niet nodig** om de to-do definitief te sluiten. Een persoonlijk account (Outlook.com, Hotmail) heeft geen collega's, dus de to-do vraagt alleen om foto's van je contactpersonen.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Druk op **Microsoft koppelen** en log in.
3. Als Microsoft om toestemming van een beheerder vraagt, stuur je Microsoft 365-beheerder de link (**Link kopiëren**). Zodra die toestemming geeft, kan iedereen in je organisatie koppelen. Ben je zelf de beheerder? Druk dan op **Ik ben de beheerder: nu toestemming geven**.

Of open in het dashboard **Koppelingen**, **E-mail**, kies Outlook en druk op **Inloggen met Microsoft**. De link voor de beheerder staat direct onder de knop.

Op je eigen computer, zodra die [gekoppeld is aan je account](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, daarna **E-mail**, kies Outlook en druk op **Inloggen met Microsoft**. E-mail en agenda worden samen gekoppeld. Na Microsoft keer je terug naar **Koppelingen** in je dashboard.

Voor IT-teams met een eigen Microsoft Entra-app: open daar **Je eigen app gebruiken** of voer `assistant connect outlook` uit.

## Ontkoppelen

- Op een gehoste Machine: druk op **Ontkoppelen** naast het account op je installatiepagina. Met **Ontkoppelen ↗** bij Koppelingen ga je daarheen.
- Op je eigen computer: open **Koppelingen**, open het account, kies **Details** en daarna **Ontkoppelen**.

## Verwijderen bij Microsoft

Microsoft laat ons een login niet intrekken, dus verwijder de koppeling ook daar:

- Werk- of schoolaccount: myapps.microsoft.com
- Persoonlijk account: account.live.com/consent/Manage
