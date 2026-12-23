---
title: Een koppeling heeft hulp nodig
area: troubleshooting
summary: Een bron meldt ‘Heeft je hulp nodig’ of haalt niets meer op. Dit kun je proberen.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: af9a2cc691f572ce
---
## Controleer de status

Open **Koppelingen**. Bij elke bron staat hoe het ermee gaat:

- **Verbindt automatisch opnieuw**: een korte onderbreking. De bron probeert het zelf opnieuw.
- **Wacht op eerste sync**: net gekoppeld. Geef het een paar minuten.
- **Leest weer om** 07:00: X en LinkedIn lezen alleen overdag. Je hoeft niets te doen.
- **Nog niet ingesteld**: je bent hier nog niet ingelogd. Druk op **Koppelen**. Binnen een minuut wordt de bron gestart.
- **Heeft je hulp nodig**: open **Details**. Daar staat wat er misging en wat je kunt doen.
- **Geblokkeerd door je organisatie**: de Microsoft-regels van je bedrijf houden The Machine tegen. Vraag het aan je beheerder. Lees [Als je organisatie de toegang blokkeert](microsoft.md#if-your-organization-blocks-it).
- **Telefoon niet verbonden**: je Android-telefoon maakt geen verbinding met je Machine. Open de The Machine-app op je telefoon, of de OpenClaw-app als je die hebt gebruikt om te koppelen.

Een bron die langer dan normaal niets ophaalt, meldt **Wacht op een nieuwe sync**. Dit verdwijnt vanzelf zodra een sync lukt.

Het getal bij **Koppelingen** telt alleen bronnen die je hulp nodig hebben.

## Veelvoorkomende oplossingen

- ‘Log opnieuw in bij Google’ (of Microsoft): met één keer **Opnieuw koppelen** herstel je alle bronnen van dat account, zoals Gmail en Agenda.
- ‘je moet opnieuw inloggen’: druk op **Opnieuw koppelen** en log in.
- ‘heeft een programma nodig dat niet op deze computer staat’: voer de opdracht op de bijbehorende kaart uit in een terminal op die computer. Daar staat wat je moet installeren, of de opdracht vindt een programma dat is verplaatst.
- Microsoft is nog bezig met toegang instellen: de poging wordt automatisch herhaald.
- ‘Koppel Microsoft To Do opnieuw’ (of een andere bron): druk op **Opnieuw koppelen** en log in.
- ‘heeft een verzoek afgewezen’, ‘Kon niet lezen’ of ‘Kon geen verbinding maken’: de poging wordt automatisch herhaald. Blijft deze melding staan, stuur dan een rapport via **Help** en **Een bug melden**.
- Slack of Zoom: druk op **Opnieuw koppelen**. Druk bij een oudere koppeling op **Inloggen met Slack** of **Inloggen met Zoom** en gebruik hetzelfde account.
- Android: open de OpenClaw-app op je telefoon en geef deze toegang tot meldingen.

Op je eigen computer controleert `assistant doctor` elke bron en vertelt hoe je problemen kunt oplossen.

Lukt het nog steeds niet? Lees [Hulp krijgen](get-support.md).
