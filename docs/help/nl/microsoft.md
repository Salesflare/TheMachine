---
title: Microsoft Outlook en agenda
area: connections
summary: Outlook-mail en afspraken voor Microsoft 365 en Outlook.com. Er wordt pas een e-mail verstuurd nadat je die hebt goedgekeurd.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, machine/people/ms_photos.py, onboarding.py, machine/fleet/mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 7967d8017f8861f9
---
## Wat er wordt gelezen

- **Outlook**: al je e-mail, de laatste 7 dagen wanneer je koppelt en daarna alle nieuwe e-mail.
- **Outlook-agenda**: je afspraken, alleen-lezen.

Nieuwe e-mail komt meestal binnen een minuut binnen: Microsoft laat de hostingdienst weten dat er nieuwe e-mail in je inbox staat, zonder de e-mail zelf mee te sturen. De hostingdienst laat je Machine vervolgens controleren. Als dit niet is ingesteld, controleert je Machine elke 5 minuten.

E-mail in Overige en nieuwsbrieven wordt eerst vluchtig bekeken: de afzender, het onderwerp en een paar woorden. Als iets belangrijk is, wordt het helemaal gelezen en kan het een to-do worden.

De tekst in PDF-, Word-, Excel- en PowerPoint-bestanden die aan je e-mail zijn toegevoegd, wordt ook bewaard als kennis, nooit als to-do. Zie [Bestanden in je e-mail](gmail.md#files-in-your-email).

## Wat er kan worden verstuurd en gewijzigd

- Een e-mail vanuit een to-do, maar pas nadat je die hebt goedgekeurd. De e-mail wordt verstuurd vanaf het adres van de mailbox zelf, niet vanaf een alias.
- Een antwoord komt in het Outlook-gesprek terecht van de e-mail waarop je reageert.
- Bestanden worden meegestuurd, tot in totaal 18 MB. Kan een bestand niet worden toegevoegd, dan wordt er niets verstuurd.
- Nadat Outlook het antwoord heeft bevestigd, worden de berichten in de inbox van het gesprek een paar dagen naar een map met gesnoozede berichten verplaatst (3 dagen, tenzij de to-do iets anders aangeeft). Daarna komen ze terug, of eerder als iemand antwoordt. Ze blijven nooit weg na de deadline.
- De to-do blijft in **Voor jou** staan en toont **Versturen…** terwijl Outlook de e-mail controleert. Je kunt het antwoord dan niet bewerken. Kan Outlook het niet bevestigen, dan blijft het gesprek staan en blijft de waarschuwing in **Voor jou** staan. Controleer Outlook voordat je het opnieuw verstuurt. Zodra het antwoord is verwerkt, druk je op **Als gedaan markeren**.

De agenda wordt nooit gewijzigd.

Een emoji-reactie uit Gmail kan bij de e-mail worden weergegeven. Via de Outlook-koppeling kun je geen e-mailreacties versturen.

## Foto's van collega's en contacten

Microsoft wordt ook gevraagd om basisprofielen van mensen in je organisatie (naam, e-mailadres en foto) en je Outlook-contacten te lezen. Je Machine gebruikt deze gegevens alleen voor foto's, functietitels en bedrijven van mensen die al in je Graph staan, tot maximaal 200 foto's per dag. Van iemand zonder foto wordt na 30 dagen opnieuw gecontroleerd of er een foto is.

De beheerder van je organisatie moet mogelijk toestemming geven voor foto's van collega's. Als dat niet gebeurt, wordt Outlook nog steeds gekoppeld, maar zonder deze foto's. Bij een account dat al eerder was gekoppeld, verschijnt hiervoor één to-do: druk op **Opnieuw koppelen** of op **Niet nodig** om de to-do definitief te sluiten. Een persoonlijk account (Outlook.com, Hotmail) heeft geen collega's, dus de to-do vraagt alleen om foto's van contacten.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Druk op **Microsoft koppelen** en log in.
3. Als Microsoft toestemming van een beheerder vraagt, stuur je Microsoft 365-beheerder dan de link (**Link kopiëren**). Zodra die toestemming geeft, kan iedereen in je organisatie koppelen. Ben je zelf de beheerder, druk dan op **Ik ben de beheerder: nu goedkeuren**.

Of ga in het dashboard naar **Koppelingen**, **E-mail**, kies Outlook en druk op **Inloggen met Microsoft**. De link voor de beheerder staat direct onder de knop.

Op je eigen computer, zodra die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, ga naar **E-mail**, kies Outlook en druk op **Inloggen met Microsoft**. Mail en agenda worden samen gekoppeld. Na Microsoft ga je terug naar **Koppelingen** in je dashboard.

Voor IT-teams met een eigen Microsoft Entra-app: open daar **Je eigen app gebruiken** of voer `assistant connect outlook` uit.

## Als je organisatie dit blokkeert

De melding **Geblokkeerd door je organisatie** bij Koppelingen betekent dat de Microsoft-regels van je bedrijf The Machine blokkeren. Opnieuw koppelen helpt niet. Vraag je beheerder om The Machine toe te staan. Je Machine probeert het elke 15 minuten opnieuw en haalt gemiste e-mail vanzelf op.

Voor de beheerder, in Microsoft Entra:

1. Open de aanmeldingslogboeken van de persoon en kijk bij de niet-interactieve aanmeldingen naar de app **The Machine**.
2. Bij de mislukte aanmelding staat welke Conditional Access-beleidsregel dit heeft geblokkeerd. Sta de app of de persoon daar toe.
3. Staat er geen beleidsregel bij? Controleer dan bij Enterprise-apps of The Machine is ingeschakeld en of de persoon deze mag gebruiken.

The Machine leest je e-mail vanaf zijn eigen computer of server, niet vanaf je werkcomputer. Een beleidsregel die een bedrijfsapparaat of je kantoornetwerk vereist, blokkeert dit.

## Verwijderen

- Op een gehoste Machine: druk op **Ontkoppelen** naast het account op je installatiepagina. **Ontkoppelen ↗** bij Koppelingen brengt je daarheen.
- Op je eigen computer: ga naar **Koppelingen**, open het account, kies **Details** en druk op **Ontkoppelen**.

## Verwijderen uit Microsoft

Microsoft laat ons een aanmelding niet intrekken, dus verwijder de koppeling daar ook:

- Werk- of schoolaccount: myapps.microsoft.com
- Persoonlijk account: account.live.com/consent/Manage
