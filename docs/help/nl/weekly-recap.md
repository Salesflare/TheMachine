---
title: Weekoverzicht
area: weekly
summary: Een keer per week zie je hoe je Machine ervoor staat: to-do's, beloftes, mensen en projecten, en wat hij heeft opgemerkt. Standaard ingeschakeld.
covers: weekly-recap
code: assistant.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: fc1426c5d6d0ef50
---
## Wat erin staat

- Heeft aandacht nodig: beloftes aan jou die te laat zijn, en je eigen beloftes die te laat zijn of binnen twee weken deadline hebben. Als Doelen is ingeschakeld, ook een heel belangrijk doel zonder to-do's in 3 weken. Hooguit eens per twee weken, en hetzelfde doel hooguit eens per zes weken.
- Volgende week: je meetings (met een link zodra de voorbereiding klaar is), to-do's met een deadline en beloftes die anderen voor die week hebben gedaan.
- Wat er veranderde: hoeveel to-do's de moeite waard waren vergeleken met de week ervoor, hoe vaak **Doe het** meteen goed was, wat hij heeft aangepast aan je schrijfstijl en zijn filters, en hoeveel concepten precies zoals geschreven zijn verstuurd.
- Voor het team van The Machine: inzichten om te delen, als er iets voor je klaarstaat. Bekijk [Inzichten delen met het team](share-learnings.md).
- Mensen en projecten: projecten die aantrekken of juist afkoelen, wie nieuw is en wie stil is geworden.
- Achter de schermen: hoeveel signalen hij deze week heeft gecontroleerd en hoeveel er nog wachten.
- Op [Telegram](telegram.md) volgen keuzes, elk in een eigen bericht: een drukke bron zonder resultaten (**Niet meer checken** of **Blijven checken**) en een to-do die meer dan eens is gesnoozed (**Niet nodig**, **Doe het** of **Houden**). Er verandert niets totdat je erop tikt.

Als je stopt met het controleren van de afzender van een mailsysteem, blijven de afleveringsrapporten daarvan buiten je Inbox en je to-do's. Je Machine blijft [niet-afgeleverde adressen](people.md#bounced) opmerken, zodat je follow-ups een adres kunnen gebruiken dat werkt.

## Wanneer en waar

Een keer per week, standaard op vrijdag na 16.00 uur in je tijdzone. Je ontvangt het via [Telegram](telegram.md), of als melding met de titel "Je week" van de [telefoonapp](phone-app.md) en de dashboardapp. Je ontvangt het ook per e-mail als e-mail is ingeschakeld voor **Ochtendoverzicht** in **Instellingen** › **Meldingen**. Met [Zorgvuldig](security-levels.md), of als **Tekst in meldingen** is uitgeschakeld, ontvang je het niet per e-mail.

## Uitzetten

Het staat standaard aan. Zet het uit via de schakelaar **Weekoverzicht** in **Instellingen** › **Meldingen**. Als je het hebt uitgezet, blijft het uit. Op je eigen computer kun je ook `weekly_recap` instellen in config.json: `enabled` op false met `chosen` op true, en eventueel `weekday` (1 tot 7, vrijdag is 5) en `at` ("16:00"). Bekijk de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
