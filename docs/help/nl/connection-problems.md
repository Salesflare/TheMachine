---
title: Een koppeling heeft hulp nodig
area: troubleshooting
summary: Een bron meldt ‘Heeft je hulp nodig’ of haalt niets meer op. Dit kun je proberen.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: 5ebf56b2b34eb999
---
## Controleer de status

Open **Koppelingen**. Bij elke bron zie je hoe het ermee gaat:

- **Verbindt automatisch opnieuw**: een korte hapering. De bron probeert het vanzelf opnieuw.
- **Wacht op eerste sync**: net gekoppeld. Wacht een paar minuten.
- **Leest weer om** 07:00: X en LinkedIn lezen alleen overdag. Je hoeft niets te doen.
- **Nog niet ingesteld**: hier is nog niemand ingelogd. Klik op **Koppelen**. Binnen een minuut begint de bron gegevens op te halen.
- **Heeft je hulp nodig**: open **Details**. Daar staat wat er misging en wat je kunt doen.
- **Geblokkeerd door je organisatie**: door de Microsoft-regels van je bedrijf heeft The Machine geen toegang. Vraag het aan je beheerder. Zie [Als je organisatie de toegang blokkeert](microsoft.md#if-your-organization-blocks-it).
- **Telefoon niet verbonden**: je Android-telefoon maakt geen verbinding met je Machine. Open de The Machine-app op je telefoon, of de OpenClaw-app als je de telefoon daarmee hebt gekoppeld.

Een bron die langer dan gebruikelijk niets ophaalt, meldt **Wacht op een nieuwe sync**. De melding verdwijnt vanzelf zodra een sync lukt.

Het getal bij **Koppelingen** telt alleen bronnen die je hulp nodig hebben.

## Veelvoorkomende oplossingen

- ‘Log opnieuw in bij Google’ (of Microsoft): met één keer **Opnieuw koppelen** herstel je alle bronnen van dat account, zoals Gmail en Agenda. Je ziet deze melding als je login is verlopen of als je The Machine geen toegang meer hebt gegeven via je Google- of Microsoft-account.
- ‘Je moet opnieuw inloggen’: klik op **Opnieuw koppelen** en log in.
- ‘Een programma dat niet op deze computer staat is vereist’: voer de opdracht op de kaart uit in een terminal op die computer. Daar staat wat je moet installeren, of de app vindt een programma dat is verplaatst.
- Microsoft is nog bezig met toegang instellen: de app probeert het vanzelf opnieuw.
- ‘Koppel Microsoft To Do opnieuw’ (of een andere bron): klik op **Opnieuw koppelen** en log in.
- ‘Een verzoek afgewezen’, ‘Kan niet lezen’ of ‘Kan geen verbinding maken’: de app probeert het vanzelf opnieuw. Blijft de melding terugkomen? Stuur dan een melding via **Help** en **Een bug melden**.
- Slack of Zoom: klik op **Opnieuw koppelen**. Klik bij een oudere koppeling op **Inloggen met Slack** of **Inloggen met Zoom** en gebruik hetzelfde account.
- Android: open de The Machine-app op je telefoon en geef toegang tot meldingen. Heb je de telefoon via de OpenClaw-app gekoppeld, doe dat dan daar.

Op je eigen computer controleert `assistant doctor` elke bron en vertelt het hoe je elk probleem kunt oplossen.

Lukt het nog steeds niet? Zie [Contact opnemen met support](get-support.md).
