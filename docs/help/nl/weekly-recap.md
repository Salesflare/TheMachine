---
title: Weekoverzicht
area: weekly
summary: Eén keer per week een kort bericht over hoe je week is gegaan, wat op je wacht en wat er aankomt. Standaard ingeschakeld.
covers: weekly-recap
code: assistant.py, machine/app/recap_week.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: ef5cc184e6ef7bd7
---
## Wat staat erin

Eén kort bericht, in 20 seconden te lezen:

- Eén regel over hoe de week is gegaan: hoeveel to-do's je hebt afgerond, of dat het rustig, druk of je eerste week was. Na een week afwezigheid staat erin hoeveel to-do's kunnen wachten en hoeveel niet. Als een bron is gestopt, staat erin sinds wanneer er niets nieuws is binnengekomen.
- **Wacht op jou**: maximaal drie dingen. Eerst een bron waarop je opnieuw moet inloggen, dan wat je hebt beloofd en wat de deadline is, en daarna wat anderen je nog verschuldigd zijn en wat klaarstaat voor jouw akkoord. Als Doelen is ingeschakeld, staat er soms ook één heel belangrijk doel bij waar in de afgelopen 3 weken geen to-do's aan zijn toegevoegd.
- **Volgende week**: maximaal drie dingen. Eerst wat een to-do of datum heeft, daarna je meetings met anderen.

Een rustige week past in twee regels.

## De hele week

Tik op **Bekijk de hele week** of op de melding om Je week in het dashboard te openen. Naast wat er in het bericht staat, zie je:

- Wat er nog meer op je wacht en wat er volgende week nog aankomt.
- Projecten die drukker zijn geworden en nieuwe mensen die je nu bij naam kent.
- **Nog steeds nuttig?**: een drukke bron die geen to-do's opleverde (**Niet meer checken** of **Blijven checken**) en een to-do die je meer dan eens hebt gesnoozed (**Niet nodig**, **Doe het** of **Houden**). Er verandert niets totdat je een keuze maakt. Met **Ongedaan maken** wordt een bron weer gecontroleerd.
- Voor het team van The Machine: inzichten om te delen, als er iets op je wacht. Zie [Inzichten delen met het team](share-learnings.md).

Als je stopt met het controleren van een afzender in een mailsysteem, blijven de afleveringsrapporten daarvan buiten je Inbox en to-do's. Je Machine merkt [teruggestuurde adressen](people.md#bounced) nog steeds op, zodat vervolgberichten naar een werkend adres kunnen gaan.

## Wanneer en waar

Standaard één keer per week, op vrijdag na 16.00 uur in je tijdzone, maar niet op de dag waarop je The Machine instelt. Je ontvangt het via [Telegram](telegram.md) of als melding met de titel “Je week” in de [telefoonapp](phone-app.md) en de dashboardapp. Als tekst in meldingen uitstaat, laat de melding alleen weten dat je week klaarstaat.

Je Machine houdt vier weken bij welke soorten regels je opent, zodat de nuttigste bovenaan staan. Die tellingen blijven op je Machine en vermelden niet om welke regel het ging.

## Uitzetten

Standaard staat het aan. Zet het uit via Instellingen › Meldingen met de schakelaar **Weekoverzicht**. Als je het hebt uitgezet, blijft het uit. Op je eigen computer kun je ook `weekly_recap` instellen in config.json: `enabled` false met `chosen` true, en eventueel `weekday` (1 t/m 7, vrijdag is 5) en `at` ("16:00"). Zie de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
