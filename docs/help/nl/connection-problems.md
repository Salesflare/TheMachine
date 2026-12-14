---
title: Een koppeling heeft hulp nodig
area: troubleshooting
summary: Een bron heeft de status **Heeft je hulp nodig** of haalt niets meer op. Dit kun je proberen.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: c5792be7ad320c1c
---
## De status controleren

Open **Koppelingen**. Bij elke bron staat hoe het ermee gaat:

- **Verbindt automatisch opnieuw**: een korte onderbreking. De bron probeert het vanzelf opnieuw.
- **Wacht op eerste sync**: net gekoppeld. Wacht een paar minuten.
- **Leest weer om** 07:00: X en LinkedIn lezen alleen overdag. Je hoeft niets te doen.
- **Nog niet ingesteld**: hier is nog niemand ingelogd. Klik op **Koppelen**. Binnen een minuut gaat de bron aan de slag.
- **Heeft je hulp nodig**: open **Details**. Daar staat wat er mis is en wat je kunt doen.
- **Telefoon niet verbonden**: je Android-telefoon kan je Machine niet bereiken. Open de OpenClaw-app op je telefoon.

Een bron die langer dan normaal niets ophaalt, geeft de status **Wacht op een nieuwe sync**. Die verdwijnt vanzelf zodra een sync lukt.

Het getal bij **Koppelingen** telt alleen bronnen die je hulp nodig hebben.

## Veelvoorkomende oplossingen

- ‘Log opnieuw in bij Google’ (of Microsoft): met één keer **Opnieuw koppelen** herstel je alle bronnen van dat account, zoals Gmail en Calendar.
- ‘je moet opnieuw inloggen’: klik op **Opnieuw koppelen** en log in.
- ‘heeft een programma nodig dat niet op deze computer staat’: voer de opdracht op de kaart uit in een terminal op die computer. Daar staat wat je moet installeren, of de opdracht vindt een programma dat is verplaatst.
- Microsoft is nog bezig toegang in te stellen: het probeert het vanzelf opnieuw.
- ‘Koppel Microsoft To Do opnieuw’ (of een andere bron): klik op **Opnieuw koppelen** en log in.
- ‘heeft een verzoek afgewezen’, ‘Kon niet lezen’ of ‘Kon geen verbinding maken’: de bron probeert het vanzelf opnieuw. Blijft dit gebeuren, stuur dan een rapport via **Klopt er iets niet?**.
- Slack of Zoom: klik op **Opnieuw koppelen**. Gebruik bij een oudere koppeling **Inloggen met Slack** of **Inloggen met Zoom** en log in met hetzelfde account.
- Android: open de OpenClaw-app op je telefoon en geef de app toegang tot meldingen.

Op je eigen computer controleert `assistant doctor` elke bron en staat hoe je elk probleem oplost.

Lukt het nog steeds niet? Bekijk [Hulp vragen](get-support.md).
