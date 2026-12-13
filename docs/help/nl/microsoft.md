---
title: Microsoft Outlook en agenda
area: connections
summary: Outlook-mail en meetings voor Microsoft 365 en Outlook.com. Er wordt pas een e-mail verstuurd nadat je die hebt goedgekeurd.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 1681f8a64162c0f7
---
## Wat wordt gelezen

- **Outlook**: al je e-mail. Bij het koppelen de laatste 7 dagen, daarna alle nieuwe e-mail.
- **Outlook-agenda**: je meetings, alleen-lezen.

Nieuwe e-mail komt meestal binnen een minuut binnen. Microsoft laat de hostingdienst weten dat er nieuwe e-mail in je inbox staat, zonder de e-mail zelf mee te sturen. De hostingdienst laat je Machine vervolgens controleren. Als dit niet is ingesteld, controleert je Machine elke 5 minuten.

E-mail in Overig en nieuwsbrieven worden eerst kort bekeken: de afzender, het onderwerp en een paar woorden. Als iets relevant is, wordt de e-mail helemaal gelezen en kan die een to-do worden.

De tekst uit PDF-, Word-, Excel- en PowerPoint-bestanden die aan je e-mail zijn toegevoegd, wordt ook bewaard als kennis, nooit als to-do. Lees [Bestanden in je e-mail](gmail.md#files-in-your-email).

## Wat er kan worden verstuurd en gewijzigd

- Een e-mail vanuit een to-do, maar alleen nadat je die hebt goedgekeurd. De e-mail wordt verstuurd vanaf het eigen adres van de mailbox, niet vanaf een alias.
- Een antwoord komt in het Outlook-gesprek terecht van de e-mail waarop je reageert.
- Zodra Outlook het antwoord heeft bevestigd, worden de Inbox-berichten in de thread een paar dagen naar een map voor gesnoozede berichten verplaatst (3 dagen, tenzij de to-do anders aangeeft). Daarna komen ze terug, of zodra iemand antwoordt. Ze blijven nooit weg na de deadline.
- De to-do blijft staan onder **Voor jou** en toont **Versturen…** terwijl Outlook de e-mail controleert. Je kunt het antwoord dan niet bewerken. Als Outlook het antwoord niet kan bevestigen, blijft de thread staan en blijft de waarschuwing onder **Voor jou** staan. Controleer Outlook voordat je de e-mail opnieuw verstuurt. Druk op **Als gedaan markeren** zodra het antwoord is afgehandeld.

De agenda wordt nooit gewijzigd.

Een Gmail-emoji-reactie kan bij de e-mail worden weergegeven. Via de Outlook-koppeling kunnen geen e-mailreacties worden verstuurd.

## Foto's van collega's en contacten

Microsoft wordt ook gevraagd om basisprofielen van mensen in je organisatie te lezen (naam, e-mailadres en foto), evenals je Outlook-contacten. Je Machine gebruikt die gegevens alleen voor foto's, functietitels en bedrijven van mensen die al in je Graph staan, tot maximaal 200 foto's per dag. Van iemand zonder foto wordt na 30 dagen opnieuw gecontroleerd of er een foto is.

De beheerder van je organisatie moet mogelijk toestemming geven voor foto's van collega's. Zonder die toestemming wordt Outlook nog steeds gekoppeld, maar zonder deze foto's. Voor een account dat al eerder was gekoppeld, verschijnt één to-do: druk op **Opnieuw koppelen**, of op **Niet nodig** om de to-do definitief te sluiten. Een persoonlijk account (Outlook.com, Hotmail) heeft geen collega's. De to-do vraagt daar dus alleen om foto's van contacten.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Druk op **Microsoft koppelen** en log in.
3. Vraagt Microsoft om goedkeuring van een beheerder? Stuur je Microsoft 365-beheerder dan de link (**Link kopiëren**). Zodra die toestemming geeft, kan iedereen in je organisatie de koppeling maken. Ben je zelf de beheerder, druk dan op **Ik ben de beheerder: nu goedkeuren**.

Of open het dashboard: **Koppelingen**, **E-mail**, kies Outlook en druk op **Inloggen met Microsoft**. De link voor de beheerder staat direct onder de knop.

Op je eigen computer, nadat die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, daarna **E-mail**, kies Outlook en druk op **Inloggen met Microsoft**. E-mail en agenda worden samen gekoppeld. Na Microsoft kom je terug bij **Koppelingen** in je dashboard.

Voor IT-teams met een eigen Microsoft Entra-app: open daar **Je eigen app gebruiken** of voer `assistant connect outlook` uit.

## Ontkoppelen

- Op een gehoste Machine: druk op **Ontkoppelen** naast het account op je installatiepagina. Via **Ontkoppelen ↗** bij Koppelingen ga je daarheen.
- Op je eigen computer: open **Koppelingen**, selecteer het account en kies **Details** en daarna **Ontkoppelen**.

## Verwijderen bij Microsoft

Microsoft laat ons een login niet intrekken. Verwijder de toegang daarom ook daar:

- Werk- of schoolaccount: myapps.microsoft.com
- Persoonlijk account: account.live.com/consent/Manage
