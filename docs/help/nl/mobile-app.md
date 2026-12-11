---
title: De mobiele app
area: getting-started
summary: The Machine als app op iPhone en Android: meldingen voor je to-do's, delen met The Machine vanuit elke app en meetingnotities opnemen op Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 69c90d27198cba58
---
De mobiele app opent je eigen dashboard, met dezelfde login als op het web. Download de app in de [App Store](https://apps.apple.com/app/id6829875215) voor iPhone en iPad of op [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) voor Android.

De to-do **Haal meer uit The Machine** bovenaan bij To-do's raadt de app aan. Open je **Downloaden** in de browser op je telefoon, dan ga je naar de appstore. Staat je telefoon ingesteld op desktopwebsites, dan zie je links naar beide appstores. Op een computer zie je een QR-code die je met je telefoon kunt scannen en links naar beide appstores.

Op elke telefoon opent [themachine.computer/app](https://themachine.computer/app) de juiste appstore. Bij **Instellingen** > **Apps** staan beide appstores bovenaan, of alleen die van je telefoon als je de pagina op je telefoon opent. Op een computer vind je er ook de desktopapp voor Windows, Mac en Linux. Zie [De desktopapp](desktop-app.md).

## Koppelen

Op een gehoste Machine logt de app in met je account. Open bij een zelfgehoste Machine op een computer **Instellingen** > **Apps**. Onder de appstores staat bij **Niet op het Network?** een code. Installeer de app en scan de code met de camera van je telefoon, of typ het adres eronder in de app. De app vraagt eerst of je wilt koppelen. Je moet nog steeds inloggen op je eigen Machine.

Op Android brengt **Uitloggen** bij **Instellingen** > **Account** je terug naar het inlogscherm van de app.

Als je bij **Koppelingen** op **Inloggen met** een dienst tikt (Shortcut, Notion, Slack, Zoom en andere), opent het inlogscherm van je telefoon. Als je daar klaar bent, ben je terug in de app en staat de nieuwe koppeling vanzelf bij **Koppelingen**.

Als de app je Machine niet kan bereiken, laat hij dat weten en probeert hij het vanzelf opnieuw. Op een Mac opent de app de pagina ook vanzelf opnieuw als het venster na de slaapstand leeg blijft. Een chatbericht dat je aan het typen was, verschijnt dan ook weer. Op een Mac of iPad met toetsenbord laad je de pagina opnieuw met Cmd+R.

## Links openen de app

Op een gehoste Machine opent een link naar je dashboard in de app als je die op je telefoon opent. Dat geldt bijvoorbeeld voor **Openen in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks. De link opent de betreffende to-do of de chat ervan.

Andere links naar je dashboard, links naar de Machine van iemand anders en links zonder app openen zoals altijd in de browser. Links naar een zelfgehoste Machine blijven in de browser openen: een app kan alleen adressen overnemen waarvoor hij is gebouwd.

## Meldingen

De app vraagt bij de eerste keer openen of je meldingen wilt toestaan. Tik op een melding om te zien waar die over gaat: een to-do wordt gemarkeerd in je lijst, de ochtendmelding opent vandaag in **Agenda**, de teambrief opent To-do's en een vraag van Fleet opent de bijbehorende to-do. De tekst van een to-do gaat niet via Apple, Google of de dienst van The Machine. Die diensten geven alleen een vaste melding door, zoals ‘Er is een to-do voor je’.

Je eigen Machine vraagt daarna de titel en volgende stap van de to-do op, bijvoorbeeld ‘Reageer op Sam’ met ‘Stuur Sam: dinsdag om 10.00 uur komt goed’. Bij de ochtendmelding staan de openstaande to-do's en het tijdstip van je eerste meeting. Bij de teambrief staan de eerste punten en bij een Fleet-update wat er is gebeurd. Als de app je Machine niet kan bereiken, blijft de vaste melding staan. Op Android staat er hoeveel to-do's op je wachten, bijvoorbeeld ‘2 to-do's wachten op je’.

Een melding heeft **Snoozen** (tot morgen) en **Als gedaan markeren**, en **Doe het** voor een to-do waar je nog niet aan begonnen bent. Die acties werken nadat je je telefoon hebt ontgrendeld, zonder dat je de app hoeft te openen. Versturen en de laatste stappen openen altijd de app. Er is één melding per to-do: ‘Wordt klaargezet’ verandert in ‘Klaargezet’ en verdwijnt zodra de to-do is afgerond of gesnoozed, in de app of ergens anders.

Als een stap die je hebt bevestigd is uitgevoerd, laat de melding **Gedaan** zien met wat er is gebeurd. Die blijft staan tot je bij To-do's op **Begrepen** tikt. Op iPhone kan dat wachten tot je de app weer opent.

Als **Tekst in meldingen** uitstaat bij **Instellingen** > **Beveiliging**, blijft alleen de vaste melding staan. Dat geldt ook als je vergrendelscherm de inhoud van meldingen verbergt. Als er niets te tonen is, staat er ‘Tik om te openen’. Als je telefoon je Machine niet kan bereiken wanneer een melding binnenkomt, worden de details getoond zodra je weer online bent.

Dezelfde regels gelden als voor pushmeldingen op het web: wat je per soort hebt ingesteld bij [Meldingen](notifications.md), je [werkuren](work-hours.md) en geen meldingen zolang je een dashboard gebruikt.

Elke telefoon met de app staat bij **Instellingen** > **Meldingen** als **Telefoon met de app**. Met **Verwijderen** zet je de meldingen voor die telefoon uit. Een zelfgehoste Machine heeft The Machine Network nodig voor meldingen. De app werkt ook zonder.

## Siri

Op iPhone en iPad werkt Siri met The Machine zonder dat je iets hoeft in te stellen. Noem de naam van de app in je opdracht, bijvoorbeeld ‘Voeg een to-do toe in The Machine’. Dezelfde opdrachten staan ook in de Opdrachten-app.

- ‘Voeg een to-do toe’, in je eigen woorden.
- ‘Wat staat er open met iemand’: je openstaande to-do's en beloftes met een persoon of bedrijf.
- ‘Wat heb ik beloofd’: je openstaande beloftes, met de vroegste deadline eerst.
- ‘Snooze een to-do’ (tot morgen) of ‘Markeer een to-do als gedaan’.
- ‘Verstuur een concept’ via e-mail, chat of in een document: Siri laat zien en leest voor naar wie het gaat, wat het onderwerp is, het hele concept en de bijlagen. Daarna vraagt Siri je om bevestiging. Het wordt na 10 seconden verstuurd, dus je kunt de actie nog **Ongedaan maken** in de chat van de to-do. Als het concept intussen is gewijzigd, leest Siri de nieuwe versie voor en vraagt het opnieuw om bevestiging. Bij Activiteit staat dat je het met Siri hebt goedgekeurd.

Siri werkt alleen als je telefoon ontgrendeld is. Je hebt een Machine met de nieuwste versie nodig.

## Meldingen van je telefoon (Android)

De Android-app kan ook de meldingen van je telefoon doorsturen naar je Machine, zodat berichten uit elke app bij je to-do's terechtkomen. De app legt eerst uit hoe dit werkt en opent daarna de Android-instellingen om toegang tot meldingen toe te staan. Zie [Android-meldingen](android.md).

## Meetingnotities opnemen (Android)

Tik in de Android-app bovenaan op **+** en kies **Meeting opnemen**. Op het scherm staat dat je de mensen in de meeting moet laten weten dat je opneemt. De opname begint pas als je op **Opname starten** tikt.

Je kunt de functie ook buiten de app openen: houd het pictogram van The Machine ingedrukt en tik op **Meeting opnemen**, of voeg de tegel **Meeting opnemen** toe aan Snelle instellingen of als widget aan je startscherm.

De opname loopt door als het scherm uitstaat of als je een andere app gebruikt. De melding toont de tijd en de opties **Pauzeren**, **Hervatten** en **Stoppen**. Bij een telefoongesprek wordt de opname gepauzeerd en gaat hij verder zodra het gesprek is afgelopen. Je kunt maximaal 2 uur opnemen.

Je Machine maakt er meetingnotities en to-do's voor opvolging van, net als bij een opname vanaf het [horloge](wear-os.md#record-meeting-notes). Als er op dat tijdstip precies één meeting in je agenda staat, gebruikt hij die naam voor de notities. Elk fragment van 30 seconden wordt van je telefoon verwijderd zodra je Machine het heeft.

Aan het begin van een fysieke meeting in je agenda, met iemand anders erbij en zonder videolink, vraagt je telefoon **Opname maken van <meeting>?**. Tik erop om **Meeting opnemen** te openen met de naam van die meeting. Tik daarna op **Opname starten**. De notities worden aan die meeting gekoppeld. Zet **Voorstellen om fysieke meetings op te nemen** uit op hetzelfde scherm.

Zonder internetverbinding blijft de opname op je telefoon staan en wordt die verstuurd zodra je weer online bent. Bij **Meeting opnemen** staat de opname met de opties **Nu versturen** en **Weggooien**. Met **Weggooien** verwijder je de wachtende opname van je telefoon en uit de lijst. Als verwijderen niet lukt, blijft de opname in de lijst staan zodat je het opnieuw kunt proberen.

Als de app tijdens het opnemen wordt gesloten, wordt wat er tot dat moment is opgenomen bewaard en verstuurd.

## Wear OS-horloge

Bij de Android-app zit een bijbehorende app voor Wear OS 4 en hoger, zonder aparte login. Je kunt [Live praten](talk-live.md#on-your-watch) vanaf je pols, een complicatie en tegel gebruiken, je to-do's bekijken en meetingnotities opnemen. Voor je to-do's zijn er de opties **Praten**, **Als gedaan markeren** en **Snoozen**. Zie [Wear OS-app voor je horloge](wear-os.md).

## Delen met The Machine

Tik in een app op Delen en kies The Machine. Er opent een **Nieuwe to-do** met de tekst, link of bestanden die je hebt gedeeld. Controleer de to-do, voeg eventueel een datum toe en voeg hem toe. Er wordt pas iets toegevoegd als je dat doet.

Je kunt ook alleen een bestand delen, zoals een factuur of brief. Je Machine leest de tekst van een pdf en vult de to-do in: wat het is, de volgende stap en de datum. Het bestand gaat rechtstreeks naar je Machine en blijft daar.

Ook de versie van het dashboard die als app op Android is geïnstalleerd, kan gedeelde inhoud ontvangen. Kies die op dezelfde manier in het deelmenu.

Abonnementen en facturering worden niet in de app getoond. **Account openen** staat bij **Instellingen** om je account te verwijderen.
