---
title: Microsoft Outlook en agenda
area: connections
summary: Outlook-mail en meetings voor Microsoft 365 en Outlook.com. Er wordt pas een e-mail verstuurd nadat je die hebt goedgekeurd.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 4c7e37514a2e0251
---
## Wat The Machine leest

- **Outlook**: al je e-mail, de laatste 7 dagen wanneer je koppelt en daarna alle nieuwe e-mail.
- **Outlook-agenda**: je meetings, alleen-lezen.

Nieuwe e-mail komt meestal binnen een minuut binnen: Microsoft laat de hostingdienst weten dat er nieuwe e-mail in je inbox staat, zonder de e-mail zelf mee te sturen. De hostingdienst laat je Machine vervolgens controleren. Als dit niet is ingesteld, controleert je Machine elke 5 minuten.

E-mail in Overige en nieuwsbrieven worden eerst kort bekeken: de afzender, het onderwerp en een paar woorden. Als iets belangrijk is, wordt de e-mail helemaal gelezen en kan die een to-do worden.

De tekst uit PDF-, Word-, Excel- en PowerPoint-bestanden die aan je e-mail zijn toegevoegd, wordt ook bewaard als kennis, nooit als to-do. Lees [Bestanden in je e-mail](gmail.md#files-in-your-email).

## Wat je Machine kan versturen en wijzigen

- Een e-mail vanuit een to-do, maar pas nadat je die hebt goedgekeurd. De e-mail wordt verstuurd vanaf het adres van de mailbox zelf, niet vanaf een alias.
- Een antwoord komt in het Outlook-gesprek terecht van de e-mail waarop je reageert.
- Bestanden worden meegestuurd, tot een totaal van 18 MB. Als een bestand niet kan worden toegevoegd, wordt er niets verstuurd.
- Nadat Outlook het antwoord heeft bevestigd, worden de berichten in de inbox van het gesprek een paar dagen verplaatst naar een map met gesnoozede berichten (3 dagen, tenzij de to-do iets anders aangeeft). Daarna komen ze terug, of eerder wanneer iemand antwoordt. Ze blijven nooit weg tot na de deadline.
- De to-do blijft in **Voor jou** staan en toont **Versturen…** terwijl Outlook de e-mail controleert. Je kunt het antwoord dan niet bewerken. Als Outlook het antwoord niet kan bevestigen, blijft het gesprek staan en blijft de waarschuwing in **Voor jou** staan. Controleer Outlook voordat je het opnieuw verstuurt. Wanneer het antwoord is afgehandeld, druk je op **Als gedaan markeren**.

De agenda wordt nooit gewijzigd.

Een emoji-reactie in Gmail kan bij de e-mail worden weergegeven. Met de Outlook-koppeling kun je geen e-mailreacties versturen.

## Foto's van collega's en contactpersonen

Microsoft wordt ook gevraagd om basisprofielen in je organisatie (naam, e-mailadres en foto) en je Outlook-contactpersonen te lezen. Je Machine gebruikt deze gegevens alleen voor foto's, functietitels en bedrijven van mensen die al in je Graph staan, tot 200 foto's per dag. Van iemand zonder foto wordt na 30 dagen opnieuw gecontroleerd of er een foto is.

De beheerder van je organisatie moet de foto's van collega's mogelijk goedkeuren. Gebeurt dat niet, dan wordt Outlook nog steeds gekoppeld, maar zonder deze foto's. Een account dat al eerder is gekoppeld, krijgt hiervoor één to-do: druk op **Opnieuw koppelen** of op **Niet nodig** om de to-do definitief te sluiten. Een persoonlijk account (Outlook.com, Hotmail) heeft geen collega's. De to-do vraagt daarom alleen om foto's van contactpersonen.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Druk op **Microsoft koppelen** en log in.
3. Vraagt Microsoft om goedkeuring van een beheerder? Stuur dan de link naar je Microsoft 365-beheerder (**Link kopiëren**). Zodra die de koppeling goedkeurt, kan iedereen in je organisatie koppelen. Ben je zelf de beheerder, druk dan op **Ik ben de beheerder: nu goedkeuren**.

Of ga in het dashboard naar **Koppelingen**, **E-mail**, kies Outlook en druk op **Inloggen met Microsoft**. De link voor de beheerder staat direct onder de knop.

Op je eigen computer, nadat die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, ga naar **E-mail**, kies Outlook en druk op **Inloggen met Microsoft**. Mail en agenda worden samen gekoppeld. Na Microsoft kom je terug bij **Koppelingen** in je dashboard.

IT-teams met een eigen Microsoft Entra-app kunnen daar **Je eigen app gebruiken** openen of `assistant connect outlook` uitvoeren.

## Als je organisatie de koppeling blokkeert

De melding **Geblokkeerd door je organisatie** bij Koppelingen betekent dat de Microsoft-regels van je bedrijf The Machine blokkeren. Opnieuw koppelen helpt niet. Vraag je beheerder om de koppeling toe te staan. Je Machine probeert het elke 15 minuten opnieuw en haalt de achterstand vanzelf in.

Voor de beheerder, in Microsoft Entra:

1. Open de aanmeldingslogboeken van de persoon en zoek bij de niet-interactieve aanmeldingen naar de app **The Machine**.
2. Bij de mislukte aanmelding staat welke Conditional Access-policy de aanmelding heeft geblokkeerd. Sta de app of de persoon daar toe.
3. Staat er geen policy bij? Controleer dan bij Enterprise applications of The Machine is ingeschakeld en de persoon de app mag gebruiken.

The Machine leest je e-mail vanaf zijn eigen computer of server, niet vanaf je werkcomputer. Een policy die een bedrijfsapparaat of je kantoor-netwerk vereist, blokkeert de koppeling.

## De koppeling verwijderen

- Op een gehoste Machine: druk op **Ontkoppelen** naast het account op je installatiepagina. Met **Ontkoppelen ↗** bij Koppelingen ga je naar die pagina.
- Op je eigen computer: ga naar **Koppelingen**, open het account en kies **Details** en daarna **Ontkoppelen**.

## De app verwijderen bij Microsoft

Microsoft laat ons een login niet intrekken, dus verwijder de app ook daar:

- Werk- of schoolaccount: myapps.microsoft.com
- Persoonlijk account: account.live.com/consent/Manage
