---
title: Weekoverzicht
area: weekly
summary: Elke week een overzicht van hoe je Machine het deed: to-do's, beloftes, mensen en projecten, en wat hij heeft opgemerkt. Standaard ingeschakeld.
covers: weekly-recap
code: assistant.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: 557e58fdf70c3a2e
---
## Wat staat erin

- Vraagt je aandacht: beloftes aan jou die te laat zijn, en je eigen beloftes die te laat zijn of binnen twee weken moeten worden nagekomen. Als Doelen aanstaan, ook één heel belangrijk doel zonder to-do's in 3 weken, hoogstens eens per twee weken en voor hetzelfde doel hoogstens eens per zes weken.
- Volgende week: je meetings (met een link zodra de voorbereiding klaarstaat), to-do's met een deadline en beloftes die anderen voor die week hebben gedaan.
- Wat er is veranderd: hoeveel to-do's de moeite waard waren vergeleken met de week ervoor, hoe vaak **Doe het** meteen de juiste keuze was, wat hij heeft aangepast aan jouw schrijfstijl en zijn filters, en hoeveel concepten ongewijzigd zijn verstuurd.
- Voor het team van The Machine: inzichten om te delen, als er iets op je wacht. Zie [Inzichten delen met het team](share-learnings.md).
- Mensen en projecten: projecten die aan momentum winnen of verliezen, wie nieuw is en wie niets meer van zich laat horen.
- Achter de schermen: hoeveel signalen hij deze week heeft gecontroleerd en hoeveel er nog wachten.
- Op [Telegram](telegram.md) volgen keuzes, elk in een eigen bericht: een drukke bron zonder resultaten (**Niet meer checken** of **Blijven checken**) en een to-do die meer dan eens is gesnoozed (**Niet nodig**, **Doe het** of **Houden**). Er verandert niets totdat je tikt.

Als je stopt met het controleren van een afzender in een mailsysteem, blijven de afleveringsrapporten daarvan buiten je Inbox en to-do's. Je Machine merkt [teruggestuurde adressen](people.md#bounced) nog steeds op, zodat vervolgberichten naar een werkend adres kunnen gaan.

## Wanneer en waar

Standaard één keer per week, op vrijdag na 16:00 in je tijdzone. Je ontvangt het via [Telegram](telegram.md), of als melding met de titel "Jouw week" in de [telefoonapp](phone-app.md) en de dashboard-app.

## Uitzetten

Standaard staat het aan. Zet het uit via Instellingen › Meldingen met de schakelaar **Weekoverzicht**. Als je het hebt uitgezet, blijft het uit. Op je eigen computer kun je ook `weekly_recap` instellen in config.json: `enabled` false met `chosen` true, en eventueel `weekday` (1 t/m 7, vrijdag is 5) en `at` ("16:00"). Zie de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
