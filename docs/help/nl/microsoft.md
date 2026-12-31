---
title: Microsoft Outlook en agenda
area: connections
summary: Outlook-e-mail en meetings voor Microsoft 365 en Outlook.com. Er wordt pas een e-mail verstuurd nadat je die hebt goedgekeurd.
covers: connector:outlook, connector:outlook_calendar
code: machine/sources/ms_graph.py, machine/people/ms_photos.py, onboarding.py, machine/fleet/mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: b300978d022b8565
---
## Wat er wordt gelezen

- **Outlook**: al je e-mail, de laatste 7 dagen wanneer je koppelt en daarna alle nieuwe e-mail.
- **Outlook-agenda**: je meetings, alleen-lezen.

Nieuwe e-mail komt meestal binnen een minuut binnen: Microsoft laat de hostingservice weten dat er nieuwe e-mail in je inbox staat, zonder de e-mail zelf mee te sturen. De hostingservice laat je Machine vervolgens controleren. Als dit niet is ingesteld, controleert je Machine elke 5 minuten.

E-mail in Overige en nieuwsbrieven wordt eerst snel bekeken: de afzender, het onderwerp en een paar woorden. Als iets belangrijk is, wordt het volledig gelezen en kan het een to-do worden.

De tekst in PDF-, Word-, Excel- en PowerPoint-bestanden die aan je e-mail zijn toegevoegd, wordt ook bewaard als kennis, nooit als to-do. Bekijk [Bestanden in je e-mail](gmail.md#files-in-your-email).

## Wat het kan versturen en wijzigen

- Een e-mail vanuit een to-do, maar alleen nadat je die hebt goedgekeurd. De e-mail wordt verstuurd vanaf het eigen adres van de mailbox, niet vanaf een alias.
- Een antwoord komt in het Outlook-gesprek van de e-mail waarop het antwoordt.
- Bestanden worden meegestuurd, tot een totaal van 18 MB. Als een bestand niet kan worden toegevoegd, wordt er niets verstuurd.
- Nadat Outlook het antwoord heeft bevestigd, worden de berichten van die thread in Inbox een paar dagen verplaatst naar de map Gesnoozed (3 dagen, tenzij de to-do iets anders aangeeft). Daarna komen ze terug, of eerder als iemand antwoordt. Ze blijven nooit weg tot na de deadline.
- De to-do blijft in **Voor jou** staan en toont **Versturen…** terwijl Outlook de e-mail controleert. Je kunt het antwoord dan niet bewerken. Als Outlook het niet kan bevestigen, blijft de thread staan en blijft de waarschuwing in **Voor jou** staan. Controleer Outlook voordat je het opnieuw verstuurt. Zodra het antwoord is afgehandeld, druk je op **Als gedaan markeren**.

De agenda wordt nooit gewijzigd.

Een emoji-reactie uit Gmail kan bij de e-mail worden weergegeven. Via de Outlook-koppeling kun je geen e-mailreacties versturen.

## Foto's van collega's en contacten

Microsoft wordt ook gevraagd om basisprofielen van mensen in je organisatie te lezen (naam, e-mailadres en foto) en je Outlook-contacten. Je Machine gebruikt die alleen voor foto's, functietitels en bedrijven van mensen die al in je Graph staan, met een maximum van 200 foto's per dag. Van iemand zonder foto wordt na 30 dagen opnieuw gecontroleerd of er een foto is.

De beheerder van je organisatie moet de foto's van collega's mogelijk goedkeuren. Als dat niet gebeurt, wordt Outlook nog steeds gekoppeld, maar zonder deze foto's. Een account dat al eerder was gekoppeld, krijgt hiervoor één to-do: druk op **Opnieuw koppelen** of op **Niet nodig** om de to-do definitief te sluiten. Een persoonlijk account (Outlook.com, Hotmail) heeft geen collega's, dus de to-do vraagt alleen om foto's van contacten.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Druk op **Microsoft koppelen** en log in.
3. Vraagt Microsoft om goedkeuring van een beheerder? Stuur je Microsoft 365-beheerder dan de link (**Link kopiëren**). Zodra die is goedgekeurd, kan iedereen in je organisatie koppelen. Ben je zelf de beheerder? Druk dan op **Ik ben de beheerder: nu goedkeuren**.

Of open in het dashboard **Koppelingen**, **E-mail**, kies Outlook en druk op **Inloggen met Microsoft**. De link voor de beheerder staat direct onder de knop.

Op je eigen computer, zodra die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, daarna **E-mail**, kies Outlook en druk op **Inloggen met Microsoft**. E-mail en agenda worden samen gekoppeld. Na Microsoft keer je terug naar **Koppelingen** in je dashboard.

Voor IT-teams met een eigen Microsoft Entra-app: open daar **Je eigen app gebruiken** of voer `assistant connect outlook` uit.

## Als je organisatie de koppeling blokkeert

De melding **Geblokkeerd door je organisatie** bij Koppelingen betekent dat de Microsoft-regels van je bedrijf The Machine blokkeren. Opnieuw koppelen helpt niet. Vraag je beheerder om The Machine toe te staan. Je Machine probeert het elke 15 minuten opnieuw en haalt de achterstand vanzelf in.

Voor de beheerder, in Microsoft Entra:

1. Open de aanmeldingslogboeken van de persoon en kijk onder niet-interactieve aanmeldingen naar de app **The Machine**.
2. In de mislukte aanmelding staat welke beleidsregel voor voorwaardelijke toegang de aanmelding heeft geblokkeerd. Sta de app of de persoon daar toe.
3. Staat er geen beleidsregel bij? Controleer dan onder Enterprise applications of The Machine is ingeschakeld en de persoon de app mag gebruiken.

The Machine leest je e-mail vanaf zijn eigen computer of server, niet vanaf je werkcomputer. Een beleidsregel die een bedrijfsapparaat of je kantoornetwerk vereist, blokkeert de koppeling.

## De koppeling verwijderen

- Op een gehoste Machine: open het account in **Koppelingen**, ga naar **Details** en kies **Ontkoppelen**. Daarmee verwijder je de Outlook-e-mail en -agenda voor dat account.
- Op je eigen computer: open **Koppelingen**, open het account en kies **Details**. Druk daarna op **Ontkoppelen**.

## De app verwijderen bij Microsoft

Microsoft laat ons een login niet intrekken. Verwijder de app daarom ook daar:

- Werk- of schoolaccount: myapps.microsoft.com
- Persoonlijk account: account.live.com/consent/Manage
