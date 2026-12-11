---
title: De mobiele app
area: getting-started
summary: The Machine als app op iPhone en Android: meldingen voor je to-do's, delen met The Machine vanuit elke app en meetingnotities opnemen op Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: d864501ca369bd22
---
De mobiele app opent je eigen dashboard, met dezelfde login als op het web. Download de app in de [App Store](https://apps.apple.com/app/id6829875215) voor iPhone en iPad of via [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) voor Android.

De to-do **Haal meer uit The Machine** bovenaan bij To-do's raadt de app aan. In de browser op een telefoon opent **Downloaden** de appstore. Op een telefoon die desktopwebsites toont, zie je links naar beide appstores. Op een computer zie je een QR-code die je met je telefoon kunt scannen en links naar beide appstores.

Op elke telefoon opent [themachine.computer/app](https://themachine.computer/app) de juiste appstore. Bovenaan bij **Instellingen**, **Apps** staan beide appstores, of op een telefoon alleen de appstore van je telefoon. Op een computer staat hier ook de desktopapp voor Windows, Mac en Linux: zie [De desktopapp](desktop-app.md).

## Koppelen

Op een gehoste Machine logt de app in met je account. Op een zelfgehoste Machine open je op een computer **Instellingen**, **Apps**. Onder de appstores staat bij **Niet op het Network?** een code. Installeer de app en scan de code met de camera van je telefoon, of typ het adres eronder in de app. De app vraagt om toestemming voordat hij koppelt. Je moet nog steeds inloggen op je eigen Machine.

Op Android brengt **Uitloggen** bij **Instellingen**, **Account** je terug naar het inlogscherm van de app.

Als je bij een dienst op **Inloggen met** tikt onder **Koppelingen** (Shortcut, Notion, Slack, Zoom en andere diensten), opent het inlogvenster van je telefoon. Daarna keer je terug naar de app en staat de nieuwe koppeling vanzelf bij **Koppelingen**.

Als de app je Machine niet kan bereiken, krijg je dat te zien en probeert hij het vanzelf opnieuw. Op een Mac opent de app de pagina ook vanzelf opnieuw als het venster na de sluimerstand leeg terugkomt. Een chatbericht dat je aan het typen was, staat er dan ook weer. Op een Mac of iPad met toetsenbord laad je de pagina opnieuw met Cmd+R.

## Links openen de app

Op een gehoste Machine opent een link naar je dashboard de app als die op je telefoon staat, bijvoorbeeld **Openen in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks. De betreffende to-do of chat wordt dan geopend.

Andere links naar je dashboard, links naar de Machine van iemand anders en links zonder de app openen zoals altijd in de browser. Links naar een zelfgehoste Machine blijven in de browser openen: een app kan alleen adressen claimen waarvoor hij is gebouwd.

## Meldingen

De app vraagt bij de eerste keer openen of je meldingen wilt toestaan. Tik op een melding om te openen waar die over gaat: een to-do verschijnt gemarkeerd in je lijst, de ochtendmelding opent vandaag in de **Agenda**, de teambrief opent To-do's en een vraag van Fleet opent de bijbehorende to-do. Er wordt geen tekst uit een to-do verstuurd via Apple, Google of de dienst van The Machine. Zij geven alleen een vaste melding door, zoals 'Er is een to-do voor je'.

De app vraagt daarna de titel en volgende stap van de to-do op bij je eigen Machine, bijvoorbeeld 'Sam antwoorden' met 'Stuur Sam: dinsdag om 10.00 uur komt goed'. De ochtendmelding toont wat er op je wacht en het tijdstip van je eerste meeting. De teambrief toont de eerste punten en een Fleet-update vertelt wat er is gebeurd. Als de app je Machine niet kan bereiken, blijft de vaste melding staan. Op Android staat erbij hoeveel to-do's op je wachten, zoals 'Er zijn 2 to-do's voor je'.

Een melding heeft **Snoozen** (tot morgen) en **Als gedaan markeren**, en **Doe het** voor een to-do waar je nog niet aan begonnen bent. Ze werken nadat je je telefoon hebt ontgrendeld, zonder dat je de app hoeft te openen. Versturen en de laatste stappen openen altijd de app. Er is één melding per to-do: 'Wordt klaargezet' verandert in 'Klaargezet'. De melding verdwijnt zodra de to-do is gedaan of gesnoozed, hier of ergens anders.

Als een stap die je hebt bevestigd is uitgevoerd, staat in de melding **Gedaan** met wat er is gebeurd. Die blijft staan tot je bij To-do's op **Begrepen** tikt. Op iPhone kan dat wachten tot je de app de volgende keer opent.

Als **Tekst in meldingen** uitstaat bij **Instellingen**, **Beveiliging**, blijft de vaste melding staan. Dat geldt ook voor een vergrendelscherm dat de inhoud van meldingen verbergt. Als er niets getoond mag worden, staat er 'Tik om te openen'. Kan je telefoon je Machine niet bereiken wanneer een melding binnenkomt, dan worden de details getoond zodra je weer online bent.

Dezelfde regels gelden als voor pushmeldingen op het web: wat je per soort hebt gekozen bij [Meldingen](notifications.md), je [werkuren](work-hours.md) en geen meldingen wanneer je een dashboard gebruikt.

Elke telefoon met de app staat bij **Instellingen**, **Meldingen** als **Telefoon met de app**. Met **Verwijderen** stop je de meldingen op die telefoon. Voor meldingen op een zelfgehoste Machine is The Machine Network nodig. De app werkt ook zonder meldingen.

## Siri

Op iPhone en iPad werkt Siri met The Machine zonder dat je iets hoeft in te stellen. Noem de naam van de app in je verzoek, bijvoorbeeld 'Voeg een to-do toe in The Machine'. Je vindt dezelfde opdrachten ook in de Opdrachten-app.

- 'Voeg een to-do toe', in je eigen woorden.
- 'Wat staat er nog open met iemand': je open to-do's en beloftes met een persoon of bedrijf.
- 'Wat heb ik beloofd': je open beloftes, met de eerstvolgende deadline bovenaan.
- 'Snooze een to-do' (tot morgen) of 'Markeer een to-do als gedaan'.
- 'Verstuur een concept', via e-mail, chat of in een document: Siri toont en leest voor aan wie het wordt verstuurd, het onderwerp, het hele concept en de bijlagen, en vraagt je daarna om bevestiging. Het wordt na 10 seconden verstuurd, zodat je het nog **Ongedaan maken** kunt in de chat van de to-do. Als het concept intussen is gewijzigd, leest Siri de nieuwe versie voor en vraagt opnieuw om bevestiging. Bij Activiteit staat dat je het met Siri hebt goedgekeurd.

Siri werkt alleen als je telefoon ontgrendeld is. Je hebt een Machine met de nieuwste versie nodig.

## Meldingen van je telefoon (Android)

De Android-app kan ook de meldingen van je telefoon doorsturen naar je Machine, zodat berichten uit elke app bij je to-do's terechtkomen. De app legt dit eerst uit en opent daarna de Android-instellingen om toegang tot meldingen toe te staan. Zie [Android-meldingen](android.md).

## Meetingnotities opnemen (Android)

Houd het pictogram van The Machine ingedrukt en tik op **Meeting opnemen**, of voeg de tegel **Meeting opnemen** toe aan Snelle instellingen of de widget aan je startscherm. Op het scherm staat dat je de mensen in de meeting moet vertellen dat je opneemt. De opname begint pas als je op **Opname starten** tikt.

De opname loopt door als het scherm uitstaat of als je een andere app gebruikt. De melding toont de tijd en de opties **Pauzeren**, **Hervatten** en **Stoppen**. Bij een telefoongesprek wordt de opname gepauzeerd. Na het gesprek gaat hij verder. Je kunt maximaal 2 uur audio opnemen.

Je Machine maakt er meetingnotities en to-do's voor de opvolging van, net als bij een opname vanaf het [horloge](wear-os.md#record-meeting-notes). Als er op dat tijdstip precies één meeting in je agenda staat, gebruikt hij die als titel voor de notities. Elk fragment van 30 seconden wordt van je telefoon verwijderd zodra je Machine het heeft ontvangen.

Bij het begin van een fysieke meeting in je agenda, met iemand anders erbij en zonder videolink, vraagt je telefoon **<meeting> opnemen?**. Tik erop om **Meeting opnemen** te openen met de naam van die meeting. Tik daarna op **Opname starten**. De notities worden aan die meeting gekoppeld. Schakel **Voorstellen om fysieke meetings op te nemen** uit op hetzelfde scherm.

Zonder verbinding blijft de opname op je telefoon staan en wordt hij verstuurd zodra je weer online bent. Bij **Meeting opnemen** staat hij in de lijst met **Nu versturen** en **Weggooien**. Met **Weggooien** verwijder je de opname die nog op je telefoon staat uit de lijst. Als verwijderen niet lukt, blijft hij in de lijst staan zodat je het opnieuw kunt proberen.

Als je de app sluit tijdens het opnemen, wordt wat er tot dan toe is opgenomen bewaard en verstuurd.

## Wear OS-horloge

De Android-app bevat ook een bijbehorende app voor Wear OS 4 en hoger. Je hoeft niet apart in te loggen. Je kunt vanaf je pols volledig gebruikmaken van [Live praten](talk-live.md#on-your-watch), een complicatie, een tegel en een lijst met je to-do's (**Praten**, **Als gedaan markeren** en **Snoozen**), en meetingnotities opnemen. Zie [Wear OS-app voor je horloge](wear-os.md).

## Delen met The Machine

Tik in een app op Delen en kies The Machine. Er wordt een **Nieuwe to-do** geopend met de tekst, link of bestanden die je hebt gedeeld. Controleer de inhoud, voeg eventueel een datum toe en voeg de to-do toe. Er wordt niets toegevoegd voordat je dat doet.

Je kunt ook alleen een bestand delen, bijvoorbeeld een factuur of brief. Je Machine leest de tekst in een PDF en vult de to-do in: wat het is, de volgende stap en de datum. Het bestand gaat rechtstreeks naar je Machine en blijft daar.

Je kunt ook delen met het dashboard dat als app op Android is geïnstalleerd: kies het op dezelfde manier in het deelmenu.

Abonnementen en facturering worden niet in de app getoond. **Account openen** staat bij **Instellingen**, zodat je je account kunt verwijderen.
