---
title: De mobiele app
area: getting-started
summary: The Machine als app op iPhone en Android: meldingen voor je to-do's, delen vanuit elke app naar The Machine en meetingnotities opnemen op Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: fc1cf68e0edde42b
---
De mobiele app opent je eigen dashboard, met dezelfde login als op het web. Download de app in de [App Store](https://apps.apple.com/app/id6829875215) voor iPhone en iPad, of via [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) voor Android.

De to-do **Haal meer uit The Machine** bovenaan To-do's raadt de app aan. In de browser op je telefoon opent **Downloaden** de store. Staat je telefoon ingesteld op desktopsites, dan zie je links naar beide stores. Op een computer zie je een QR-code die je met je telefoon kunt scannen, plus links naar beide stores.

Op elke telefoon opent [themachine.computer/app](https://themachine.computer/app) de juiste store. Bovenaan vind je beide stores bij **Instellingen**, **Apps**, of alleen de store voor je telefoon als je op een telefoon zit. Op een computer vind je daar ook de desktopapp voor Windows, Mac en Linux: zie [De desktopapp](desktop-app.md).

## Koppelen

Op een gehoste Machine logt de app in met je account. Open bij een zelfgehoste Machine op een computer **Instellingen**, **Apps**: onder de stores vind je **Niet op het Network?** met een code. Installeer de app en scan de code met de camera van je telefoon, of typ het adres dat eronder staat in de app. De app vraagt eerst of je wilt koppelen. De login van je Machine blijft ook nodig.

Als je bij **Koppelingen** via een dienst op **Inloggen met** tikt (Shortcut, Notion, Slack, Zoom en de andere), opent het inlogscherm van die dienst op je telefoon. Zodra je klaar bent, keer je terug naar de app. De nieuwe koppeling verschijnt vanzelf bij **Koppelingen**.

Als de app je Machine niet kan bereiken, laat hij dat weten en probeert hij het vanzelf opnieuw. Op een Mac opent de app de pagina ook vanzelf opnieuw als het venster na de sluimerstand leeg terugkomt. Een chatbericht dat je aan het typen was, verschijnt dan ook weer. Op een Mac of iPad met toetsenbord laad je de pagina opnieuw met Cmd+R.

## Links openen in de app

Op een gehoste Machine opent een link naar je dashboard in de app als je die op je telefoon opent, bijvoorbeeld **Openen in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks. De bijbehorende to-do of chat wordt geopend.

Andere links naar je dashboard, links naar de Machine van iemand anders en links zonder de app openen zoals voorheen in de browser. Links naar een zelfgehoste Machine blijven in de browser openen: een app kan alleen adressen overnemen waarvoor hij is gebouwd.

## Meldingen

De app vraagt bij de eerste keer openen of je meldingen wilt toestaan. Tik op een melding om te openen waar die over gaat: een to-do verschijnt gemarkeerd in je lijst, de ochtendmelding opent vandaag in **Agenda**, de teambrief opent To-do's en een vraag van Fleet opent de bijbehorende to-do. De tekst van een to-do wordt niet via Apple, Google of de service van The Machine verstuurd. Zij geven alleen een vaste melding door, zoals "Je hebt een to-do".

De app vraagt vervolgens bij je eigen Machine om de titel en volgende stap van de to-do, bijvoorbeeld "Sam antwoorden" met "Stuur Sam: dinsdag om 10:00 komt goed uit". Bij de ochtendmelding zie je wat er op je wacht en het tijdstip van je eerste meeting. De teambrief toont de eerste punten en een update van Fleet laat zien wat er is gebeurd. Als de app je Machine niet kan bereiken, blijft de vaste melding staan. Op Android zie je hoeveel to-do's er zijn, bijvoorbeeld "Je hebt 2 to-do's".

Een melding heeft **Snoozen** (tot morgen) en **Als gedaan markeren**, en **Doe het** voor een to-do waar je nog niet aan bent begonnen. Ze werken zodra je je telefoon ontgrendelt, zonder dat je de app hoeft te openen. Versturen en de laatste stappen openen altijd de app. Er is één melding per to-do: "Wordt klaargemaakt" verandert in "Klaargezet". De melding verdwijnt zodra de to-do is afgerond of gesnoozed, in de app of ergens anders.

Als een stap die je hebt bevestigd is uitgevoerd, laat de melding **Gedaan** zien, met wat er is gebeurd. Dat blijft zo totdat je op To-do's op **Begrepen** tikt. Op iPhone kan dat wachten tot je de app de volgende keer opent.

Als **Tekst in meldingen** is uitgeschakeld bij **Instellingen**, **Beveiliging**, blijft alleen de vaste melding staan. Hetzelfde geldt als je vergrendelscherm de inhoud van meldingen verbergt. Als er niets te tonen is, staat er "Tik om te openen". Kan je telefoon je Machine niet bereiken wanneer een melding binnenkomt, dan toont hij de details zodra hij weer online is.

Meldingen volgen dezelfde regels als pushmeldingen op het web: wat je per soort hebt gekozen bij [Meldingen](notifications.md), je [werkuren](work-hours.md) en geen meldingen zolang je een dashboard gebruikt.

Elke telefoon met de app staat bij **Instellingen**, **Meldingen** als **Telefoon met de app**. Met **Verwijderen** zet je de meldingen voor die telefoon uit. Voor meldingen op een zelfgehoste Machine is The Machine Network nodig. De app werkt ook zonder.

## Siri

Op iPhone en iPad werkt Siri met The Machine zonder dat je iets hoeft in te stellen. Noem de naam van de app in je verzoek, bijvoorbeeld "Voeg een to-do toe in The Machine". Je vindt dezelfde opdrachten ook in de Opdrachten-app.

- "Voeg een to-do toe", in je eigen woorden.
- "Wat heb ik openstaan met iemand": je openstaande to-do's en beloftes aan een persoon of bedrijf.
- "Wat heb ik beloofd": je openstaande beloftes, eerst de belofte met de vroegste deadline.
- "Snooze een to-do" (tot morgen) of "Markeer een to-do als gedaan".
- "Verstuur een concept" via e-mail, chat of in een document: Siri toont en leest voor aan wie het wordt verstuurd, het onderwerp, het hele concept en de bijlagen, en vraagt je daarna om bevestiging. Het wordt na 10 seconden verstuurd, dus je kunt nog **Ongedaan maken** in de chat van de to-do. Als het concept intussen is veranderd, leest Siri het nieuwe concept voor en vraagt het opnieuw om bevestiging. Bij Activiteit staat dat het met Siri is goedgekeurd.

Siri werkt alleen als je telefoon ontgrendeld is. Je hebt een Machine met de nieuwste versie nodig.

## Meldingen van je telefoon (Android)

De Android-app kan ook meldingen van je telefoon doorsturen naar je Machine, zodat berichten uit elke app bij je to-do's terechtkomen. De app legt dit eerst uit en opent daarna de Android-instellingen om toegang tot meldingen toe te staan. Zie [Android-meldingen](android.md).

## Meetingnotities opnemen (Android)

Houd het pictogram van The Machine ingedrukt en tik op **Meeting opnemen**, of voeg de tegel **Meeting opnemen** toe aan Snelle instellingen of de widget op je startscherm. Op het scherm staat dat je de mensen in de meeting moet laten weten dat je opneemt. De opname begint pas als je op **Opname starten** tikt.

De opname gaat door als het scherm uitstaat of als je een andere app gebruikt. De melding toont de tijd en de opties **Pauzeren**, **Hervatten** en **Stoppen**. Bij een telefoongesprek wordt de opname gepauzeerd en gaat die verder als het gesprek is afgelopen. Je kunt maximaal 2 uur audio opnemen.

Je Machine maakt er meetingnotities en to-do's voor vervolgacties van, net als bij een opname vanaf het [horloge](wear-os.md#record-meeting-notes). Als er op dat moment precies één meeting in de agenda staat, gebruikt hij die als titel voor de notities. Elk fragment van 30 seconden wordt van je telefoon verwijderd zodra je Machine het heeft ontvangen.

Zonder verbinding blijft de opname op je telefoon staan en wordt die verstuurd zodra je weer online bent. Bij **Meeting opnemen** zie je de opname met de opties **Nu versturen** en **Weggooien**. Als de app wordt gesloten tijdens het opnemen, wordt wat tot dan toe is opgenomen bewaard en verstuurd.

## Wear OS-horloge

De Android-app bevat ook een bijbehorende app voor Wear OS 4 en hoger. Je hoeft niet apart in te loggen. Je kunt vanaf je pols volledig [Live praten](talk-live.md#on-your-watch), een complicatie, tegel en lijst met je to-do's gebruiken (**Praten**, **Als gedaan markeren** en **Snoozen**) en meetingnotities opnemen. Zie [Wear OS-app voor je horloge](wear-os.md).

## Delen met The Machine

Tik in een app op Delen en kies The Machine. Er opent een **Nieuwe to-do** met de tekst, link of bestanden die je hebt gedeeld. Controleer de inhoud, voeg eventueel een datum toe en voeg de to-do toe. Er wordt niets toegevoegd voordat je dat doet.

Je kunt ook alleen een bestand delen, zoals een factuur of brief. Je Machine leest de tekst in een PDF en vult de to-do in: wat het is, de volgende stap en de datum. Het bestand gaat rechtstreeks naar je Machine en blijft daar.

Ook het dashboard dat als app op Android is geïnstalleerd, kan gedeelde inhoud ontvangen. Kies het op dezelfde manier in het deelvenster.

Abonnementen en facturering worden niet in de app getoond. **Account openen** staat er wel, zodat je je account kunt verwijderen.
