---
title: Microsoft Outlook en agenda
area: connections
summary: E-mail en meetings in Outlook voor Microsoft 365 en Outlook.com. Er wordt pas een e-mail verstuurd nadat je die hebt goedgekeurd.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: e2801111e1a33fd1
---
## Wat hij leest

- **Outlook**: al je e-mail, de laatste 7 dagen wanneer je koppelt en daarna alle nieuwe e-mail.
- **Outlook-agenda**: je meetings, alleen-lezen.

Nieuwe e-mail komt meestal binnen een minuut binnen: Microsoft laat de hostingdienst weten dat er nieuwe e-mail in je inbox staat, zonder de e-mail zelf door te sturen. De hostingdienst laat je Machine vervolgens controleren. Als dit niet is ingesteld, controleert je Machine dit elke 5 minuten.

E-mail in Overige en nieuwsbrieven worden eerst kort bekeken: afzender, onderwerp en een paar woorden. Als iets belangrijk is, leest hij de e-mail helemaal en kan die een to-do worden.

Hij bewaart ook de tekst uit PDF-, Word-, Excel- en PowerPoint-bestanden die bij je e-mail zijn gevoegd, als kennis en nooit als to-do. Bekijk [Bestanden in je e-mail](gmail.md#files-in-your-email).

## Wat hij kan versturen en wijzigen

- Een e-mail vanuit een to-do, maar pas nadat je die hebt goedgekeurd. De e-mail wordt verstuurd vanaf het eigen adres van de mailbox, niet vanaf een alias.
- Een antwoord komt in het Outlook-gesprek terecht van de e-mail waarop je antwoordt.
- Bestanden worden meegestuurd, tot in totaal 18 MB. Als een bestand niet kan worden toegevoegd, wordt er niets verstuurd.
- Nadat Outlook het antwoord heeft bevestigd, worden de berichten in Postvak IN in de thread een paar dagen verplaatst naar de map Gesnoozed (3 dagen, tenzij de to-do iets anders aangeeft). Daarna komen ze terug, of zodra iemand antwoordt. Ze blijven nooit weg tot na de deadline.
- De to-do blijft in **Voor jou** staan en toont **Versturen…** terwijl Outlook de e-mail controleert. Je kunt het antwoord dan niet bewerken. Kan Outlook het niet bevestigen, dan blijft de thread staan en blijft de waarschuwing in **Voor jou** staan. Controleer Outlook voordat je het opnieuw verstuurt. Druk op **Als gedaan markeren** zodra het antwoord is verwerkt.

De agenda wordt nooit gewijzigd.

Een emoji-reactie uit Gmail kan bij de e-mail worden weergegeven. Via de Outlook-koppeling kun je geen e-mailreacties versturen.

## Foto's van collega's en contacten

Microsoft wordt ook gevraagd om basisprofielen in je organisatie te lezen (naam, e-mailadres en foto) en je Outlook-contacten. Je Machine gebruikt die alleen voor foto's, functietitels en bedrijven van mensen die al in je Graph staan, tot maximaal 200 foto's per dag. Bij iemand zonder foto wordt het na 30 dagen opnieuw geprobeerd.

De beheerder van je organisatie moet mogelijk toestemming geven voor foto's van collega's. Als dat niet gebeurt, wordt Outlook nog steeds gekoppeld, maar zonder deze foto's. Voor een account dat al eerder is gekoppeld, verschijnt hiervoor één to-do: druk op **Opnieuw koppelen** of op **Niet nodig** om de to-do definitief te sluiten. Een persoonlijk account (Outlook.com, Hotmail) heeft geen collega's. De to-do vraagt daar dus alleen om foto's van contacten.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Druk op **Microsoft koppelen** en log in.
3. Vraagt Microsoft om goedkeuring van een beheerder? Stuur je Microsoft 365-beheerder dan de link (**Link kopiëren**). Na goedkeuring kan iedereen in je organisatie koppelen. Ben je zelf de beheerder, druk dan op **Ik ben de beheerder: nu goedkeuren**.

Of ga in het dashboard naar **Koppelingen**, **E-mail**, kies Outlook en druk op **Inloggen met Microsoft**. De link voor de beheerder staat direct onder de knop.

Op je eigen computer, nadat die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, daarna **E-mail**, kies Outlook en druk op **Inloggen met Microsoft**. E-mail en agenda worden samen gekoppeld. Na Microsoft kom je terug bij **Koppelingen** in je dashboard.

Voor IT-teams met een eigen Microsoft Entra-app: open daar **Je eigen app gebruiken** of voer `assistant connect outlook` uit.

## Koppeling verwijderen

- Op een gehoste Machine: druk naast het account op je installatiepagina op **Ontkoppelen**. Via **Ontkoppelen ↗** bij Koppelingen ga je naar die pagina.
- Op je eigen computer: ga naar **Koppelingen**, open het account, kies **Details** en daarna **Ontkoppelen**.

## De app verwijderen bij Microsoft

Microsoft laat ons een login niet intrekken, dus verwijder de app ook daar:

- Werk- of schoolaccount: myapps.microsoft.com
- Persoonlijk account: account.live.com/consent/Manage
