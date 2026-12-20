---
title: De mobiele app
area: getting-started
summary: The Machine als app op iPhone en Android: meldingen voor je to-do’s, delen met The Machine vanuit elke app en meetingnotities opnemen op Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 14334420eeb12fd6
---
De mobiele app opent je eigen dashboard, ingelogd met hetzelfde account als op het web. Download de app in de [App Store](https://apps.apple.com/app/id6829875215) voor iPhone en iPad, of via [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) voor Android.

De to-do **Haal meer uit The Machine** bovenaan bij To-do’s stelt de app voor. In de browser op een telefoon opent **Downloaden** de store. Op een telefoon die desktopsites weergeeft, zie je links naar beide stores. Op een computer zie je een QR-code die je met je telefoon kunt scannen, plus links naar beide stores.

Op elke telefoon opent [themachine.computer/app](https://themachine.computer/app) de juiste store. Bij **Instellingen**, **Apps** staan beide stores bovenaan, of alleen de store voor je telefoon als je een telefoon gebruikt. Op een computer staat daar ook de desktopapp voor Windows, Mac en Linux: zie [De desktopapp](desktop-app.md).

## Koppelen

Op een gehoste Machine logt de app in met je account. Open bij een zelfgehoste Machine op een computer **Instellingen**, **Apps**. Onder de stores staat bij **Niet op het Network?** een code. Installeer de app en scan de code met de camera van je telefoon, of typ het adres dat eronder staat in de app. De app vraagt eerst om toestemming om te koppelen. Je moet nog steeds inloggen op je Machine.

Op Android brengt **Uitloggen** bij **Instellingen**, **Account** je terug naar het inlogscherm van de app.

Als je bij **Koppelingen** op **Inloggen met** een dienst tikt (Shortcut, Notion, Slack, Zoom en andere), opent het inlogscherm van die dienst op je telefoon. Daarna kom je terug in de app en staat de nieuwe koppeling vanzelf bij **Koppelingen**.

Als de app je Machine niet kan bereiken, laat hij dat weten en probeert hij het vanzelf opnieuw. Op een Mac opent de app de pagina ook vanzelf opnieuw als die na de sluimerstand leeg terugkomt. Een chatbericht dat je aan het typen was, staat er dan ook weer. Op een Mac of iPad met toetsenbord laad je de pagina opnieuw met Cmd+R.

## Links openen de app

Op een gehoste Machine opent een link naar je dashboard de app als je de link op je telefoon opent. Dat geldt bijvoorbeeld voor **Openen in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks. De betreffende to-do of chat wordt geopend.

De link **Openen in The Machine** in de tekst van een TickTick-kopie opent die to-do ook in de app.

Andere links naar je dashboard, links naar de Machine van iemand anders en links zonder de app openen zoals altijd in de browser. Links naar een zelfgehoste Machine blijven in de browser openen. Een app kan alleen adressen openen waarvoor hij is gemaakt.

## Meldingen

De app vraagt bij de eerste keer openen of hij meldingen mag sturen. Tik op een melding om te openen waar die over gaat: een to-do verschijnt gemarkeerd in je lijst, de ochtendmelding opent vandaag in de **Agenda**, de teamupdate opent To-do’s en een Fleet-vraag opent de bijbehorende to-do. De tekst van een to-do gaat nooit via Apple, Google of de dienst van The Machine. Zij sturen alleen een vaste tekst, zoals ‘Een to-do heeft je nodig’.

De app vraagt vervolgens de titel en volgende stap van de to-do op bij je eigen Machine, bijvoorbeeld ‘Sam antwoorden’ met ‘Stuur Sam: dinsdag om 10.00 uur komt goed’. De ochtendmelding bevat wat er op je wacht en het tijdstip van je eerste meeting, de teamupdate de eerste items en een Fleet-update wat er is gebeurd. Als de app je Machine niet kan bereiken, blijft de vaste tekst staan. Op Android staat erbij hoeveel to-do’s er op je wachten, zoals ‘2 to-do’s hebben je nodig’.

Een melding heeft de opties **Snoozen** (tot morgen) en **Als gedaan markeren**, en **Doe het** voor een to-do waar je nog niet aan bent begonnen. Ze werken nadat je je telefoon hebt ontgrendeld, zonder dat je de app hoeft te openen. Versturen en definitieve stappen openen altijd de app. Er is één melding per to-do: ‘Wordt klaargezet’ verandert in ‘Klaargezet’. De melding verdwijnt zodra de to-do is afgerond of gesnoozed, op deze telefoon of ergens anders.

Als een stap die je hebt bevestigd is uitgevoerd, staat in de melding **Gedaan** met wat er is gebeurd. Die blijft staan tot je bij To-do’s op **Begrepen** tikt. Op iPhone kan dat wachten tot je de app weer opent.

Als **Tekst in meldingen** is uitgeschakeld bij **Instellingen**, **Beveiliging**, blijft de vaste tekst staan. Dat geldt ook voor een vergrendelscherm dat de inhoud van meldingen verbergt. Als er niets getoond mag worden, staat er ‘Tik om te openen’. Kan je telefoon je Machine niet bereiken als er een melding binnenkomt, dan verschijnen de details zodra je weer online bent.

Ze volgen dezelfde regels als pushmeldingen op het web: wat je per soort hebt gekozen bij [Meldingen](notifications.md), je [werkuren](work-hours.md) en geen meldingen wanneer je een dashboard gebruikt.

Elke telefoon met de app staat bij **Instellingen**, **Meldingen** als **Telefoon met de app**. Met **Verwijderen** stop je de meldingen op die telefoon. Een zelfgehoste Machine heeft The Machine Network nodig voor meldingen. De app werkt ook zonder.

Tik op je telefoon bij **Dit apparaat** op **Test versturen**. Als je test meldt dat meldingen uitstaan en **Aanzetten** verschijnt, tik je daarop om deze telefoon opnieuw in te stellen.

## Siri

Op iPhone en iPad werkt Siri met The Machine zonder dat je iets hoeft in te stellen. Noem de naam van de app in je verzoek, bijvoorbeeld ‘Voeg een to-do toe in The Machine’. Je vindt dezelfde opdrachten ook in de Opdrachten-app.

- ‘Voeg een to-do toe’, in je eigen woorden.
- ‘Wat staat er open met iemand’: je open to-do’s en beloftes aan een persoon of bedrijf.
- ‘Wat heb ik beloofd’: je open beloftes, met de vroegste deadline bovenaan.
- ‘Snooze een to-do’ (tot morgen) of ‘Markeer een to-do als gedaan’.
- ‘Verstuur een concept’ via e-mail, chat of in een document: Siri laat zien en leest voor aan wie het wordt verstuurd, het onderwerp, het volledige concept en de bijlagen. Daarna vraagt Siri je om te bevestigen. Na 10 seconden wordt het verstuurd. Tot die tijd kun je **Ongedaan maken** in de chat van de to-do. Is het concept ondertussen gewijzigd, dan leest Siri de nieuwe versie voor en vraagt Siri je opnieuw om bevestiging. Bij Activiteit staat dat je het met Siri hebt goedgekeurd.

Siri werkt alleen als je telefoon ontgrendeld is. Je hebt een Machine met de nieuwste versie nodig.

## Meldingen op je telefoon (Android)

De Android-app kan ook de meldingen van je telefoon doorsturen naar je Machine, zodat berichten uit elke app bij je to-do’s terechtkomen. De app legt eerst uit hoe dit werkt en opent daarna de Android-instellingen om toegang tot meldingen toe te staan. Zie [Android-meldingen](android.md).

## Meetingnotities opnemen (Android)

Tik in de Android-app bovenaan op **+** en kies **Meeting opnemen**. Er verschijnt een herinnering om de andere mensen in de meeting te vertellen dat je opneemt. De opname begint pas als je op **Opname starten** tikt.

Je kunt dit ook openen buiten de app: houd het pictogram van The Machine ingedrukt en tik op **Meeting opnemen**, of voeg de tegel **Meeting opnemen** toe aan Snelle instellingen of de widget op je startscherm.

De opname loopt door als het scherm uitstaat of als je een andere app gebruikt. De melding toont de tijd en de opties **Pauzeren**, **Hervatten** en **Stoppen**. Bij een telefoongesprek wordt de opname gepauzeerd. Als het gesprek eindigt, gaat de opname verder. Je kunt maximaal 2 uur opnemen.

Je Machine maakt er meetingnotities en vervolgto-do’s van, net als bij een opname vanaf het [horloge](wear-os.md#record-meeting-notes). Als er op dat moment precies één meeting in je agenda staat, gebruikt je Machine de naam daarvan voor de notities. Elk fragment van 30 seconden wordt van je telefoon verwijderd zodra je Machine het heeft ontvangen.

Aan het begin van een fysieke meeting in je agenda vraagt je telefoon **<meeting> opnemen?** als er iemand anders bij staat en er geen videolink is. Tik erop om **Meeting opnemen** te openen met de naam van die meeting erbij. Tik daarna op **Opname starten**. De notities worden aan die meeting toegevoegd. Schakel **Voorstellen om fysieke meetings op te nemen** op hetzelfde scherm uit.

Zonder verbinding blijft de opname op je telefoon staan en wordt die verstuurd zodra je weer online bent. Bij **Meeting opnemen** staat de opname met de opties **Nu versturen** en **Weggooien**. Met **Weggooien** verwijder je de opname die nog op je telefoon staat en haal je die uit de lijst. Als verwijderen niet lukt, blijft de opname in de lijst staan zodat je het opnieuw kunt proberen.

Als je de app sluit tijdens een opname, wordt wat tot dan toe is opgenomen bewaard en verstuurd.

## Wear OS-horloge

De Android-app bevat ook een bijbehorende app voor Wear OS 4 en hoger. Je hoeft niet apart in te loggen. Je kunt [Live praten](talk-live.md#on-your-watch) vanaf je pols, een complicatie en tegel gebruiken, en je to-do’s bekijken in een lijst (**Praten**, **Als gedaan markeren** en **Snoozen**). Ook kun je meetingnotities opnemen. Zie [Wear OS-app voor je horloge](wear-os.md).

## Delen met The Machine

Tik in een app op Delen en kies The Machine. Er opent een **Nieuwe to-do** met de tekst, link of bestanden die je hebt gedeeld. Controleer de inhoud, voeg eventueel een datum toe en voeg de to-do toe. Er wordt pas iets toegevoegd als je dat doet.

Je kunt ook alleen een bestand delen, zoals een factuur of brief. Je Machine leest de tekst in een PDF en vult de to-do in: waar het om gaat, de volgende stap en de deadline. Het bestand gaat rechtstreeks naar je Machine en blijft daar.

Je kunt ook iets delen met het dashboard dat als app op Android is geïnstalleerd: kies het op dezelfde manier in het deelmenu.

Abonnementen en facturering zijn niet zichtbaar in de app. **Account openen** staat bij **Instellingen**, zodat je je account kunt verwijderen.
