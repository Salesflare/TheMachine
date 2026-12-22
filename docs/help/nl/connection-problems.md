---
title: Een koppeling heeft hulp nodig
area: troubleshooting
summary: Een bron meldt **Heeft je hulp nodig** of haalt niets meer op. Dit kun je proberen.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: cab0fbfc3fefde71
---
## Status controleren

Open **Koppelingen**. Bij elke bron zie je hoe het ermee staat:

- **Verbindt automatisch opnieuw**: een korte hapering. De bron probeert het vanzelf opnieuw.
- **Wacht op eerste sync**: net gekoppeld. Geef het een paar minuten.
- **Leest opnieuw om** 07:00: X en LinkedIn lezen alleen overdag. Je hoeft niets te doen.
- **Nog niet ingesteld**: hier is nog niemand ingelogd. Druk op **Koppelen**. Binnen een minuut begint de sync.
- **Heeft je hulp nodig**: open **Details**. Daar staat wat er misging en wat je kunt doen.
- **Geblokkeerd door je organisatie**: de Microsoft-regels van je bedrijf houden The Machine buiten. Vraag het aan je beheerder. Zie [Als je organisatie de toegang blokkeert](microsoft.md#if-your-organization-blocks-it).
- **Telefoon niet verbonden**: je Android-telefoon maakt geen verbinding met je Machine. Open de OpenClaw-app op je telefoon.

Een bron die langer dan normaal niets ophaalt, meldt **Wacht op een nieuwe sync**. Dit verdwijnt vanzelf zodra een sync lukt.

Het aantal bij **Koppelingen** telt alleen bronnen waarvoor je hulp nodig hebt.

## Veelvoorkomende oplossingen

- ‘Log opnieuw in bij Google’ (of Microsoft): met één keer **Opnieuw koppelen** herstel je alle bronnen van dat account, zoals Gmail en Agenda.
- ‘je moet opnieuw inloggen’: druk op **Opnieuw koppelen** en log in.
- ‘heeft een programma nodig dat niet op deze computer staat’: voer de opdracht op de kaart uit in een terminal op die computer. Daar staat wat je moet installeren, of er wordt gezocht naar een programma dat is verplaatst.
- Microsoft is nog bezig met toegang instellen: het probeert het vanzelf opnieuw.
- ‘Koppel Microsoft To Do opnieuw’ (of een andere bron): druk op **Opnieuw koppelen** en log in.
- ‘een verzoek afgewezen’, ‘Kon niet lezen’ of ‘Kon geen verbinding maken’: het probeert het vanzelf opnieuw. Blijft deze melding verschijnen? Verstuur dan een rapport via **Help** en **Een bug melden**.
- Slack of Zoom: druk op **Opnieuw koppelen**. Druk bij een oudere koppeling op **Inloggen met Slack** of **Inloggen met Zoom** en gebruik hetzelfde account.
- Android: open de OpenClaw-app op je telefoon en geef de app toegang tot meldingen.

Op je eigen computer controleert `assistant doctor` elke bron en vertelt het hoe je elk probleem oplost.

Lukt het nog steeds niet? Bekijk [Hulp krijgen](get-support.md).
