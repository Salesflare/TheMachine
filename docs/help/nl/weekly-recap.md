---
title: Weekoverzicht
area: weekly
summary: Eens per week zie je hoe je Machine het heeft gedaan: to-do's, beloftes, mensen en projecten, en wat hem is opgevallen. Standaard ingeschakeld.
covers: weekly-recap
code: assistant.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: f8f5e9c29dbbae14
---
## Wat aandacht nodig heeft

- Beloftes aan jou die te laat zijn, en je eigen beloftes die te laat zijn of binnen twee weken hun deadline hebben. Als Doelen aanstaan, ook één heel belangrijk doel waar al 3 weken geen to-do's bij horen. Dat gebeurt hooguit eens per twee weken, en voor hetzelfde doel hooguit eens per zes weken.
- Volgende week: je meetings (met een link zodra de voorbereiding klaarstaat), to-do's met een deadline en beloftes die anderen voor die week hebben gedaan.
- Wat er is veranderd: hoeveel to-do's de moeite waard waren vergeleken met de week ervoor, hoe vaak **Doe het** meteen de juiste keuze was, wat hij heeft aangepast aan je schrijfstijl en zijn filters, en hoeveel concepten ongewijzigd zijn verstuurd.
- Voor het team van The Machine: inzichten om te delen, als er iets op je wacht. Bekijk [Inzichten delen met het team](share-learnings.md).
- Mensen en projecten: projecten die aan momentum winnen of verliezen, wie nieuw is en wie stil is geworden.
- Achter de schermen: hoeveel signalen hij deze week heeft gecontroleerd en hoeveel er nog wachten.
- Op [Telegram](telegram.md) krijg je keuzes te zien, elk in een eigen bericht: een drukke bron zonder resultaten (**Niet meer checken** of **Blijven checken**) en een to-do die meer dan eens is gesnoozed (**Niet nodig**, **Doe het** of **Houden**). Er verandert niets totdat je tikt.

## Wanneer en waar

Standaard eens per week, op vrijdag na 16:00 in je tijdzone. Je ontvangt het op [Telegram](telegram.md), of als melding met de titel "Jouw week" via de [telefoonapp](phone-app.md) en de dashboardapp. Je ontvangt het ook per e-mail als e-mail is ingeschakeld voor **Ochtendoverzicht** in Instellingen › Meldingen. Met [Voorzichtig](security-levels.md), of als **Tekst in meldingen** uitstaat, ontvang je het niet per e-mail.

## Uitzetten

Het staat standaard aan. Zet het uit via Instellingen › Meldingen met de schakelaar **Weekoverzicht**. Als je het hebt uitgezet, blijft het uit. Op je eigen computer kun je ook `weekly_recap` instellen in config.json: `enabled` op false met `chosen` op true, en eventueel `weekday` (1 tot 7, vrijdag is 5) en `at` ("16:00"). Bekijk de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
