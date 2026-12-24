---
title: Een koppeling heeft hulp nodig
area: troubleshooting
summary: Een bron meldt dat hij **Heeft je hulp nodig**, of haalt niets meer op. Dit kun je proberen.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: 19541a85c00787a2
---
## De status controleren

Open **Koppelingen**. Bij elke bron staat hoe het ermee gaat:

- **Verbindt automatisch opnieuw**: een korte onderbreking. De bron probeert het vanzelf opnieuw.
- **Wacht op eerste sync**: net gekoppeld. Wacht een paar minuten.
- **Leest weer om** 07:00: X en LinkedIn lezen alleen overdag. Je hoeft niets te doen.
- **Nog niet ingesteld**: er is hier nog niemand ingelogd. Druk op **Koppelen**. De synchronisatie start binnen een minuut.
- **Heeft je hulp nodig**: open **Details**. Daar staat wat er misging en wat je kunt doen.
- **Geblokkeerd door je organisatie**: door de Microsoft-regels van je bedrijf kan The Machine er niet bij. Vraag het aan je beheerder. Bekijk [Als je organisatie de toegang blokkeert](microsoft.md#if-your-organization-blocks-it).
- **Telefoon niet verbonden**: je Android-telefoon maakt geen verbinding met je Machine. Open de app van The Machine op je telefoon, of de OpenClaw-app als je die hebt gebruikt om te koppelen.

Een bron die langer dan normaal niets ophaalt, meldt **Wacht op een nieuwe sync**. Dit verdwijnt vanzelf zodra een synchronisatie lukt.

Het getal bij **Koppelingen** telt alleen bronnen die hulp nodig hebben.

## Veelvoorkomende oplossingen

- ‘Log opnieuw in bij Google’ (of Microsoft): met één keer **Opnieuw koppelen** herstel je alle bronnen van dat account, zoals Gmail en Calendar.
- ‘je moet opnieuw inloggen’: druk op **Opnieuw koppelen** en log in.
- ‘heeft een programma nodig dat niet op deze computer staat’: voer de opdracht op de kaart uit in een terminal op die computer. Daar staat wat je moet installeren, of de opdracht vindt een programma dat is verplaatst.
- Microsoft is de toegang nog aan het instellen. Hij probeert het vanzelf opnieuw.
- ‘Koppel Microsoft To Do opnieuw’ (of een andere bron): druk op **Opnieuw koppelen** en log in.
- ‘heeft een verzoek afgewezen’, ‘Kan niet lezen’ of ‘Kan geen verbinding maken’: hij probeert het vanzelf opnieuw. Blijft deze melding staan, meld het dan via **Help** en **Een bug melden**.
- Slack of Zoom: druk op **Opnieuw koppelen**. Druk bij een oudere koppeling op **Inloggen met Slack** of **Inloggen met Zoom** en gebruik hetzelfde account.
- Android: open de app van The Machine op je telefoon en geef hem toegang tot meldingen. Heb je gekoppeld via de OpenClaw-app, doe dat dan daar.

Op je eigen computer controleert `assistant doctor` elke bron en vertelt je hoe je elk probleem oplost.

Lukt het nog steeds niet? Bekijk [Hulp krijgen](get-support.md).
