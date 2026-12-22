---
title: Microsoft Outlook en agenda
area: connections
summary: E-mail en meetings in Outlook, voor Microsoft 365 en Outlook.com. Er wordt pas een e-mail verstuurd nadat je die hebt goedgekeurd.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, machine/people/ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 86c8f4ffa737780e
---
## Wat hij leest

- **Outlook**: al je e-mail, de laatste 7 dagen op het moment dat je koppelt en daarna alle nieuwe e-mail.
- **Outlook-agenda**: je meetings, alleen-lezen.

Nieuwe e-mail komt meestal binnen een minuut binnen: Microsoft laat de hostingdienst weten dat er nieuwe e-mail in je inbox staat, zonder die e-mail mee te sturen. De hostingdienst laat je Machine vervolgens controleren. Als dit niet is ingesteld, controleert je Machine elke 5 minuten.

E-mail in Overig en nieuwsbrieven worden eerst vluchtig bekeken: de afzender, het onderwerp en een paar woorden. Als iets belangrijk is, wordt het volledig gelezen en kan het een to-do worden.

Hij bewaart ook de tekst uit PDF-, Word-, Excel- en PowerPoint-bestanden die bij je e-mail zijn gevoegd, als kennis en nooit als to-do. Lees meer over [Bestanden in je e-mail](gmail.md#files-in-your-email).

## Wat hij kan versturen en wijzigen

- Een e-mail vanuit een to-do, maar pas nadat je die hebt goedgekeurd. De e-mail wordt verstuurd vanaf het eigen adres van de mailbox, niet vanaf een alias.
- Een antwoord komt in het Outlook-gesprek terecht van de e-mail waarop je reageert.
- Bestanden worden meegestuurd, samen tot maximaal 18 MB. Als een bestand niet kan worden toegevoegd, wordt er niets verstuurd.
- Nadat Outlook het antwoord heeft bevestigd, worden de berichten in Postvak IN van het gesprek een paar dagen verplaatst naar een map met gesnoozede berichten (3 dagen, tenzij de to-do iets anders aangeeft). Daarna komen ze terug, of zodra iemand antwoordt. Ze blijven nooit weg tot na de deadline.
- De to-do blijft onder **Voor jou** staan en toont **Versturen…** terwijl Outlook de e-mail controleert. Je kunt het antwoord dan niet bewerken. Als Outlook het antwoord niet kan bevestigen, blijft het gesprek staan en blijft de waarschuwing onder **Voor jou** staan. Controleer Outlook voordat je het opnieuw verstuurt. Zodra het antwoord is afgehandeld, druk je op **Als gedaan markeren**.

De agenda wordt nooit gewijzigd.

Een emoji-reactie uit Gmail kan bij de e-mail worden weergegeven. Met de Outlook-koppeling kun je geen e-mailreacties versturen.

## Foto's van collega's en contacten

Microsoft wordt ook gevraagd om basisprofielen van mensen in je organisatie te lezen (naam, e-mail en foto), evenals je Outlook-contactpersonen. Je Machine gebruikt deze gegevens alleen voor foto's, functietitels en bedrijven van mensen die al in je Graph staan, tot 200 foto's per dag. Van iemand zonder foto wordt na 30 dagen opnieuw gecontroleerd of er een foto is.

De beheerder van je organisatie moet mogelijk toestemming geven voor foto's van collega's. Als dat niet gebeurt, wordt Outlook nog steeds gekoppeld, maar zonder deze foto's. Voor een account dat al eerder is gekoppeld, verschijnt één to-do: druk op **Opnieuw koppelen** of op **Niet nodig** om de to-do definitief te sluiten. Een persoonlijk account (Outlook.com, Hotmail) heeft geen collega's. De to-do vraagt daar dus alleen om foto's van contactpersonen.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Druk op **Microsoft koppelen** en log in.
3. Als Microsoft om goedkeuring van een beheerder vraagt, stuur je Microsoft 365-beheerder de link (**Link kopiëren**). Zodra die toestemming geeft, kan iedereen in je organisatie koppelen. Ben je zelf de beheerder, druk dan op **Ik ben de beheerder: nu goedkeuren**.

Of via het dashboard: open **Koppelingen**, **E-mail**, kies Outlook en druk op **Inloggen met Microsoft**. De link voor de beheerder staat direct onder de knop.

Op je eigen computer, nadat die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, daarna **E-mail**, kies Outlook en druk op **Inloggen met Microsoft**. E-mail en agenda worden samen gekoppeld. Na Microsoft keer je terug naar **Koppelingen** op je dashboard.

Voor IT-teams met een eigen Microsoft Entra-app: open daar **Je eigen app gebruiken** of voer `assistant connect outlook` uit.

## Als je organisatie de koppeling blokkeert

De melding **Geblokkeerd door je organisatie** bij Koppelingen betekent dat de Microsoft-regels van je bedrijf The Machine blokkeren. Opnieuw koppelen helpt niet. Vraag je beheerder om de koppeling toe te staan. Je Machine probeert het elke 15 minuten opnieuw en haalt gemiste e-mail automatisch op.

Voor de beheerder, in Microsoft Entra:

1. Open de aanmeldingslogboeken van de persoon en kijk bij niet-interactieve aanmeldingen naar de app **The Machine**.
2. In de mislukte aanmelding staat welke Conditional Access-beleidsregel de toegang heeft geblokkeerd. Sta de app of de persoon daar toe.
3. Staat er geen beleidsregel? Controleer dan bij Bedrijfstoepassingen of The Machine is ingeschakeld en of de persoon de app mag gebruiken.

The Machine leest je e-mail vanaf zijn eigen computer of server, niet vanaf je werkcomputer. Een beleidsregel die een bedrijfsapparaat of je kantoornetwerk vereist, blokkeert de koppeling.

## De koppeling verwijderen

- Op een gehoste Machine: druk op **Ontkoppelen** naast het account op je installatiepagina. Met **Ontkoppelen ↗** bij Koppelingen ga je daarheen.
- Op je eigen computer: open **Koppelingen**, selecteer het account, open **Details** en druk op **Ontkoppelen**.

## De app verwijderen bij Microsoft

Microsoft biedt ons geen mogelijkheid om een login in te trekken, dus verwijder de app ook daar:

- Werk- of schoolaccount: myapps.microsoft.com
- Persoonlijk account: account.live.com/consent/Manage
