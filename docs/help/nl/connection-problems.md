---
title: Een koppeling heeft hulp nodig
area: troubleshooting
summary: Een bron geeft aan dat hij hulp nodig heeft of haalt niets meer op. Dit kun je proberen.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: beb27938b59d4bf1
---
## De status bekijken

Open **Koppelingen**. Bij elke bron staat hoe het ermee gaat:

- **Verbindt automatisch opnieuw**: een korte onderbreking. De bron probeert het vanzelf opnieuw.
- **Wacht op eerste sync**: de bron is net gekoppeld. Wacht een paar minuten.
- **Leest weer om** 07:00: X en LinkedIn lezen alleen overdag. Je hoeft niets te doen.
- **Nog niet ingesteld**: je bent hier nog niet ingelogd. Klik op **Koppelen**. De bron start binnen een minuut.
- **Heeft je hulp nodig**: open **Details**. Daar staat wat er misging en wat je kunt doen.
- **Telefoon niet verbonden**: je Android-telefoon maakt geen verbinding met je Machine. Open de OpenClaw-app op je telefoon.

Een bron die langer dan normaal niets ophaalt, geeft **Wacht op een nieuwe sync** aan. Dat verdwijnt vanzelf zodra een sync lukt.

Het aantal bij **Koppelingen** telt alleen bronnen die je hulp nodig hebben.

## Veelvoorkomende oplossingen

- ‘Log opnieuw in bij Google’ (of Microsoft): met één keer **Opnieuw koppelen** herstel je alle bronnen van dat account, zoals Gmail en Calendar.
- ‘Je moet opnieuw inloggen’: klik op **Opnieuw koppelen** en log in.
- ‘Er is een programma nodig dat niet op deze computer staat’: voer de opdracht op de kaart uit in een terminal op die computer. Je ziet welk programma je moet installeren, of de koppeling vindt een programma dat is verplaatst.
- Microsoft is de toegang nog aan het instellen: de koppeling probeert het vanzelf opnieuw.
- ‘Koppel Microsoft To Do opnieuw’ (of een andere bron): klik op **Opnieuw koppelen** en log in.
- ‘Een verzoek is afgewezen’, ‘Lezen is niet gelukt’ of ‘Verbinding maken is niet gelukt’: de koppeling probeert het vanzelf opnieuw. Blijft dit gebeuren, stuur dan een melding via **Klopt er iets niet?**.
- Slack: klik op **Opnieuw koppelen**. Gekoppeld met een Maton-sleutel? Controleer de sleutel en de Slack-koppeling in Maton.
- Android: open de OpenClaw-app op je telefoon en geef de app toegang tot meldingen.

Op je eigen computer controleert `assistant doctor` elke bron en vertelt het hoe je elk probleem oplost.

Loop je nog vast? Bekijk [Hulp vragen](get-support.md).
