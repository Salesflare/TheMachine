---
title: De mobiele app
area: getting-started
summary: The Machine als app op iPhone en Android: meldingen voor je to-do's, delen naar The Machine vanuit elke app en meetingnotities opnemen op Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 0801c5514c029e53
---
De mobiele app opent je eigen dashboard, met dezelfde login als op het web. Download de app in de [App Store](https://apps.apple.com/app/id6829875215) voor iPhone en iPad, of op [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) voor Android.

De to-do **Haal meer uit The Machine** bovenaan To-do's stelt de app voor. Open je de site in de browser op een telefoon, dan opent **Downloaden** de store. Op een telefoon die desktopsites weergeeft, zie je links naar beide stores. Op een computer zie je een QR-code die je met je telefoon kunt scannen, en links naar beide stores.

Op elke telefoon opent [themachine.computer/app](https://themachine.computer/app) de juiste store. Bij **Instellingen**, **Apps** staan beide stores bovenaan, of alleen de store voor je telefoon als je op een telefoon zit. Op een computer staat ook de desktopapp voor Windows, Mac en Linux: zie [De desktopapp](desktop-app.md).

## Koppelen

Op een gehoste Machine logt de app in met je account. Open bij een zelfgehoste Machine op een computer **Instellingen**, **Apps**: onder de stores staat **Niet op het Network?** met een code. Installeer de app en scan de code met de camera van je telefoon, of typ het adres eronder in de app. De app vraagt om bevestiging voordat hij koppelt. De login van je Machine blijft ook vereist.

Met **Inloggen met** een dienst onder **Koppelingen** (Shortcut, Notion, Slack, Zoom en andere) open je het inlogscherm op je telefoon. Als je daar klaar bent, keer je terug naar de app en staat de nieuwe koppeling vanzelf bij **Koppelingen**.

Als de app je Machine niet kan bereiken, laat hij dat weten en probeert hij het vanzelf opnieuw. Op een Mac opent de app de pagina ook vanzelf opnieuw als het venster na de sluimerstand leeg blijft. Een chatbericht dat je aan het typen was, verschijnt dan ook weer. Op een Mac of iPad met toetsenbord laad je de pagina opnieuw met Cmd+R.

## Links openen de app

Op een gehoste Machine opent een link naar je dashboard in de app als die op je telefoon staat, bijvoorbeeld **Openen in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks. De app opent dan die to-do of de chat erbij.

Andere links naar je dashboard, links naar de Machine van iemand anders en links zonder app openen zoals altijd in de browser. Links naar een zelfgehoste Machine blijven in de browser openen: een app kan alleen adressen claimen waarvoor hij is gebouwd.

## Meldingen

De app vraagt bij de eerste keer openen of je meldingen wilt toestaan. Tik op een melding om te openen waar die over gaat: een to-do verschijnt uitgelicht in je lijst, de ochtendmelding opent vandaag in **Kalender**, de teambrief opent To-do's en een vraag van Fleet opent de bijbehorende to-do. De tekst van een to-do gaat niet via Apple, Google of de dienst van The Machine. Zij geven alleen een vaste tekst door, zoals ‘Er is een to-do die je aandacht nodig heeft’.

De app vraagt je eigen Machine vervolgens om de titel en volgende stap van de to-do, bijvoorbeeld ‘Sam antwoorden’ met ‘Stuur Sam: dinsdag om 10.00 uur komt goed’. De ochtendmelding toont wat er op je wacht en het tijdstip van je eerste meeting, de teambrief de eerste items en een Fleet-update wat er is gebeurd. Als de app je Machine niet kan bereiken, blijft de vaste tekst staan. Op Android staat erbij hoeveel to-do's wachten, bijvoorbeeld ‘2 to-do's hebben je nodig’.

Bij een melding staan **Snoozen** (tot morgen) en **Als gedaan markeren**, en bij een to-do waar je nog niet aan begonnen bent ook **Doe het**. Ze werken nadat je je telefoon hebt ontgrendeld, zonder dat je de app hoeft te openen. Versturen en de laatste stappen openen altijd de app. Er is één melding per to-do: ‘Wordt voorbereid’ verandert in ‘Klaargezet’ en de melding verdwijnt zodra de to-do is afgerond of gesnoozed, hier of ergens anders.

Als een stap die je hebt bevestigd is uitgevoerd, staat er **Gedaan** in de melding met wat er is gebeurd. Die blijft staan tot je bij To-do's op **Begrepen** tikt. Op iPhone kan dat wachten tot je de app de volgende keer opent.

Als **Tekst in meldingen** bij **Instellingen**, **Beveiliging** uitstaat, blijft alleen de vaste tekst staan. Hetzelfde geldt voor een vergrendelscherm dat de inhoud van meldingen verbergt. Als er niets is dat de melding kan tonen, staat er ‘Tik om te openen’. Als je telefoon je Machine niet kan bereiken wanneer er een melding binnenkomt, worden de details getoond zodra je weer online bent.

Ze volgen dezelfde regels als pushmeldingen op het web: wat je per soort hebt gekozen bij [Meldingen](notifications.md), je [werkuren](work-hours.md) en geen meldingen wanneer je een dashboard gebruikt.

Elke telefoon met de app staat bij **Instellingen**, **Meldingen** als **Telefoon met de app**. Met **Verwijderen** zet je de meldingen voor die telefoon uit. Een zelfgehoste Machine heeft The Machine Network nodig voor meldingen. De app werkt ook zonder.

## Siri

Op iPhone en iPad werkt Siri met The Machine zonder dat je iets hoeft in te stellen. Noem de naam van de app in je verzoek, zoals ‘Voeg een to-do toe in The Machine’. Dezelfde opdrachten vind je in de Opdrachten-app.

- ‘Voeg een to-do toe’, in je eigen woorden.
- ‘Wat staat er open met iemand’: je openstaande to-do's en beloftes aan een persoon of bedrijf.
- ‘Wat heb ik beloofd’: je openstaande beloftes, met de eerstvolgende deadline bovenaan.
- ‘Snooze een to-do’ (tot morgen) of ‘Markeer een to-do als gedaan’.
- ‘Verstuur een concept’, per e-mail, in een chat of in een document: Siri laat zien en leest voor aan wie het wordt verstuurd, het onderwerp, het hele concept en de bijlagen. Daarna vraagt Siri je om bevestiging. Het wordt na 10 seconden verstuurd, dus je kunt het nog **Ongedaan maken** in de chat bij de to-do. Als het concept ondertussen is gewijzigd, leest Siri de nieuwe versie voor en vraagt hij het opnieuw. Bij Activiteit staat dat het met Siri is goedgekeurd.

Siri werkt alleen als je telefoon ontgrendeld is. Je hebt een Machine met de nieuwste versie nodig.

## Meldingen op je telefoon (Android)

De Android-app kan ook de meldingen van je telefoon doorsturen naar je Machine, zodat berichten uit elke app bij je to-do's terechtkomen. Eerst legt de app dit uit. Daarna opent hij de Android-instellingen om toegang tot meldingen toe te staan. Zie [Android-meldingen](android.md).

## Meetingnotities opnemen (Android)

Houd het pictogram van The Machine ingedrukt en tik op **Meeting opnemen**. Op het scherm staat dat je de mensen in de meeting moet vertellen dat je opneemt. De opname begint pas als je op **Opname starten** tikt.

De opname loopt door als het scherm uitstaat of als je een andere app gebruikt. De melding toont de tijd en **Pauzeren**, **Hervatten** en **Stoppen**. Bij een telefoongesprek wordt de opname gepauzeerd en gaat die verder zodra het gesprek is afgelopen. Je kunt maximaal 2 uur audio opnemen.

Je Machine maakt er meetingnotities en opvolgto-do's van, net als bij een opname vanaf de [watch](wear-os.md#record-meeting-notes). Als er precies één meeting in de kalender op dat tijdstip is, gebruikt hij de naam van die meeting voor de notities. Elk fragment van 30 seconden wordt van de telefoon verwijderd zodra je Machine het heeft ontvangen.

Zonder verbinding blijft de opname op je telefoon staan en wordt die verstuurd zodra je weer online bent. Bij **Meeting opnemen** staat de opname met **Nu versturen** en **Weggooien** in de lijst. Als de app tijdens het opnemen wordt gesloten, wordt wat er al is opgenomen bewaard en verstuurd.

## Wear OS-watch

Bij de Android-app zit een bijbehorende app voor Wear OS 4 en hoger, zonder aparte login: [Live praten](talk-live.md#on-your-watch) vanaf je pols, een complicatie, tegel en lijst voor je to-do's (**Praten**, **Als gedaan markeren** en **Snoozen**), en meetingnotities opnemen. Zie [Wear OS-app voor je horloge](wear-os.md).

## Delen naar The Machine

Tik in een app op Delen en kies The Machine. Er wordt een **Nieuwe to-do** geopend met de tekst, link of bestanden die je hebt gedeeld. Controleer de inhoud, voeg eventueel een datum toe en voeg de to-do toe. Er wordt niets toegevoegd voordat je dat doet.

Een bestand alleen is genoeg, bijvoorbeeld een factuur of brief. Je Machine leest de tekst in een pdf en vult de to-do in: wat het is, de volgende stap en de datum. Het bestand gaat rechtstreeks naar je Machine en blijft daar.

Je kunt ook delen naar het dashboard dat als app op Android is geïnstalleerd: kies het op dezelfde manier in het deelmenu.

Abonnementen en facturering worden niet in de app getoond. **Account openen** bij **Instellingen** blijft beschikbaar om je account te verwijderen.
