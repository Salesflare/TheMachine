---
title: Microsoft Outlook en agenda
area: connections
summary: Outlook-mail en meetings voor Microsoft 365 en Outlook.com. Er wordt pas een e-mail verstuurd nadat je die hebt goedgekeurd.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 8db2a21219893604
---
## Wat er wordt gelezen

- **Outlook**: al je mail. Bij het koppelen wordt de mail van de afgelopen 7 dagen gelezen, daarna alle nieuwe mail.
- **Outlook-agenda**: je meetings, alleen-lezen.

Nieuwe mail komt meestal binnen een minuut binnen: Microsoft laat de hostingdienst weten dat er nieuwe mail in je inbox staat, zonder de mailinhoud mee te sturen. De hostingdienst laat je Machine vervolgens controleren. Als dat niet is ingesteld, controleert je Machine elke 5 minuten.

Mail in Overige en nieuwsbrieven worden eerst vluchtig bekeken: de afzender, het onderwerp en een paar woorden. Als iets belangrijk is, wordt de mail helemaal gelezen en kan die een to-do worden.

## Wat er kan worden verstuurd en gewijzigd

- Een e-mail vanuit een to-do, maar pas nadat je die hebt goedgekeurd. De e-mail wordt verstuurd vanaf het adres van de mailbox zelf, niet vanaf een alias.
- Een antwoord komt in de Outlook-conversatie terecht van de e-mail waarop je reageert.
- Nadat een antwoord is verstuurd, worden de berichten in de thread een paar dagen verplaatst naar een map Gesnoozed in Outlook (3 dagen, tenzij de to-do iets anders vermeldt). Daarna komen ze terug in Postvak IN, of eerder als iemand antwoordt. Ze blijven nooit langer weg dan tot de deadline van de to-do. In de controle zie je dit voordat je de e-mail verstuurt.

De agenda wordt nooit gewijzigd.

Een emoji-reactie uit Gmail kan bij de e-mail worden weergegeven. Via de Outlook-koppeling kunnen geen e-mailreacties worden verstuurd.

## Foto's van collega's en contactpersonen

Microsoft wordt ook gevraagd om basisprofielen binnen je organisatie (naam, e-mailadres en foto) en je Outlook-contactpersonen te lezen. Je Machine gebruikt die alleen voor foto's, functietitels en bedrijven van mensen die al in je Graph staan, tot 200 foto's per dag. Van iemand zonder foto wordt na 30 dagen opnieuw gecontroleerd of er een foto is.

De beheerder van je organisatie moet mogelijk toestemming geven voor foto's van collega's. Zonder die toestemming wordt Outlook nog steeds gekoppeld, maar zonder deze foto's. Voor een account dat al vóór deze wijziging was gekoppeld, staat één to-do klaar: druk op **Opnieuw koppelen** of op **Niet nodig** om de to-do definitief te sluiten. Een persoonlijk account (Outlook.com, Hotmail) heeft geen collega's. De to-do vraagt daarom alleen om foto's van contactpersonen.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Druk op **Microsoft koppelen** en log in.
3. Als Microsoft toestemming van een beheerder vraagt, stuur je Microsoft 365-beheerder de link (**Link kopiëren**). Zodra die toestemming geeft, kan iedereen in je organisatie koppelen. Ben je zelf de beheerder, druk dan op **Ik ben de beheerder: nu goedkeuren**.

Of open in het dashboard **Koppelingen**, kies **E-mail**, selecteer Outlook en druk op **Inloggen met Microsoft**. De link voor de beheerder staat direct onder de knop.

Op je eigen computer, zodra die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, kies **E-mail**, selecteer Outlook en druk op **Inloggen met Microsoft**. Mail en agenda worden tegelijk gekoppeld. Na Microsoft keer je terug naar **Koppelingen** in je dashboard.

Voor IT-teams met een eigen Microsoft Entra-app: open daar **Je eigen app gebruiken** of voer `assistant connect outlook` uit.

## Verwijderen

- Op een gehoste Machine: druk op **Ontkoppelen** naast het account op je installatiepagina. Met **Ontkoppelen ↗** bij Koppelingen ga je naar die pagina.
- Op je eigen computer: open **Koppelingen**, selecteer het account, kies **Details** en druk op **Ontkoppelen**.

## Verwijderen bij Microsoft

Microsoft laat ons een login niet intrekken, dus verwijder de koppeling daar ook:

- Werk- of schoolaccount: myapps.microsoft.com
- Persoonlijk account: account.live.com/consent/Manage
