---
title: Microsoft Outlook en agenda
area: connections
summary: Outlook-mail en meetings voor Microsoft 365 en Outlook.com. Er wordt pas een e-mail verstuurd nadat je die hebt goedgekeurd.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 0d97bc7babdbf595
---
## Wat hij leest

- **Outlook**: al je e-mail, de laatste 7 dagen wanneer je koppelt en daarna alle nieuwe e-mail.
- **Outlook-agenda**: je meetings, alleen-lezen.

Nieuwe e-mail komt meestal binnen een minuut binnen: Microsoft laat de hostingdienst weten dat er nieuwe e-mail in je inbox staat, zonder de e-mail zelf mee te sturen. De hostingdienst laat je Machine vervolgens controleren. Als dit niet is ingesteld, controleert je Machine elke 5 minuten.

E-mail in Overige en nieuwsbrieven worden eerst kort bekeken: de afzender, het onderwerp en een paar woorden. Als iets belangrijk is, wordt de e-mail helemaal gelezen en kan die een to-do worden.

## Wat hij kan versturen en wijzigen

- Een e-mail vanuit een to-do, pas nadat je die hebt goedgekeurd. De e-mail wordt verstuurd vanaf het eigen adres van de mailbox, niet vanaf een alias.
- Een antwoord komt in het Outlook-gesprek terecht van de e-mail waarop het antwoordt.
- Nadat Outlook het antwoord heeft bevestigd, worden de berichten in de Inbox van de thread een paar dagen verplaatst naar een map Gesnoozed (3 dagen, tenzij de to-do iets anders aangeeft). Daarna komen ze terug, of eerder als iemand antwoordt. Ze blijven nooit weg tot na de deadline.
- De to-do blijft in **Voor jou** staan en toont **Versturen…** terwijl Outlook controleert. Je kunt het antwoord dan niet bewerken. Als Outlook het antwoord niet kan bevestigen, blijft de thread staan en blijft de waarschuwing in **Voor jou** staan. Controleer Outlook voordat je het opnieuw verstuurt. Als het antwoord is afgehandeld, druk je op **Als gedaan markeren**.

De agenda wordt nooit gewijzigd.

Een emoji-reactie uit Gmail kan bij de e-mail verschijnen. Via de Outlook-koppeling kun je geen e-mailreacties versturen.

## Foto's van collega's en contacten

Microsoft wordt ook gevraagd om basisprofielen van mensen in je organisatie (naam, e-mailadres en foto) en je Outlook-contacten te lezen. Je Machine gebruikt die gegevens alleen voor foto's, functietitels en bedrijfsnamen van mensen die al in je Graph staan, tot maximaal 200 foto's per dag. Van iemand zonder foto wordt na 30 dagen opnieuw gecontroleerd of er een foto is.

De beheerder van je organisatie moet mogelijk toestemming geven voor foto's van collega's. Zo niet, dan wordt Outlook nog steeds gekoppeld, maar zonder deze foto's. Een account dat al eerder is gekoppeld, krijgt hiervoor één to-do: druk op **Opnieuw koppelen**, of op **Niet nodig** om de to-do definitief te sluiten. Een persoonlijk account (Outlook.com, Hotmail) heeft geen collega's. De to-do vraagt daar dus alleen om foto's van contacten.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Druk op **Microsoft koppelen** en log in.
3. Als Microsoft toestemming van een beheerder vraagt, stuur je de link naar je Microsoft 365-beheerder (**Link kopiëren**). Zodra die toestemming geeft, kan iedereen in je organisatie koppelen. Ben je zelf de beheerder, druk dan op **Ik ben de beheerder: nu goedkeuren**.

Of ga in het dashboard naar **Koppelingen**, **E-mail**, kies Outlook en druk op **Inloggen met Microsoft**. De beheerderslink staat direct onder de knop.

Op je eigen computer, nadat die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, ga naar **E-mail**, kies Outlook en druk op **Inloggen met Microsoft**. Mail en agenda worden tegelijk gekoppeld. Na Microsoft ga je terug naar **Koppelingen** in je dashboard.

Voor IT-teams met een eigen Microsoft Entra-app: open daar **Je eigen app gebruiken**, of voer `assistant connect outlook` uit.

## Loskoppelen

- Op een gehoste Machine: druk op **Ontkoppelen** naast het account op je installatiepagina. Met **Ontkoppelen ↗** bij Koppelingen ga je daarheen.
- Op je eigen computer: ga naar **Koppelingen**, open het account, kies **Details** en druk op **Ontkoppelen**.

## Verwijderen bij Microsoft

Microsoft laat ons een login niet intrekken. Verwijder de koppeling daarom ook daar:

- Werk- of schoolaccount: myapps.microsoft.com
- Persoonlijk account: account.live.com/consent/Manage
