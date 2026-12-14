---
title: De mobiele app
area: getting-started
summary: The Machine als app op iPhone en Android: meldingen voor je to-do's, delen naar The Machine vanuit elke app en meetingnotities opnemen op Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 1586c461a2262791
---
De mobiele app opent je eigen dashboard, met dezelfde login als op het web. Download de app in de [App Store](https://apps.apple.com/app/id6829875215) voor iPhone en iPad, of via [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) voor Android.

De to-do **Haal meer uit The Machine** bovenaan bij To-do's raadt de app aan. In de browser op een telefoon opent **Downloaden** de appwinkel. Op een telefoon die desktopsites weergeeft, zie je links naar beide appwinkels. Op een computer zie je een QR-code die je met je telefoon kunt scannen, en links naar beide appwinkels.

Op elke telefoon opent [themachine.computer/app](https://themachine.computer/app) de juiste appwinkel. Bij **Instellingen**, **Apps** staan bovenaan links naar beide appwinkels, of op een telefoon alleen de link naar de appwinkel van je telefoon. Op een computer staat hier ook de desktopapp voor Windows, Mac en Linux: zie [De desktopapp](desktop-app.md).

## Koppelen

Op een gehoste Machine log je in de app in met je account. Open bij een zelfgehoste Machine op een computer **Instellingen**, **Apps**. Onder de links naar de appwinkels vind je bij **Niet op het Network?** een code. Installeer de app en scan de code met de camera van je telefoon, of typ het adres eronder in de app. De app vraagt eerst of je wilt koppelen. Je moet ook nog inloggen op je Machine.

Op Android brengt **Uitloggen** bij **Instellingen**, **Account** je terug naar het inlogscherm van de app.

Als je bij **Koppelingen** op **Inloggen met** een service tikt, zoals Shortcut, Notion, Slack of Zoom, opent het inlogscherm op je telefoon. Daarna kom je terug in de app en staat de nieuwe koppeling vanzelf bij **Koppelingen**.

Als de app je Machine niet kan bereiken, krijg je dat te zien en probeert de app het vanzelf opnieuw. Op een Mac opent de app de pagina ook vanzelf opnieuw als het venster na de slaapstand leeg terugkomt. Een chatbericht dat je aan het typen was, komt dan ook terug. Op een Mac of iPad met toetsenbord laadt Cmd+R de pagina opnieuw.

## Links openen de app

Op een gehoste Machine opent een link naar je dashboard de app als die op je telefoon staat. Dat geldt bijvoorbeeld voor **Openen in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks. De link opent de betreffende to-do of chat.

Andere links naar je dashboard, links naar de Machine van iemand anders en links zonder de app openen zoals voorheen in de browser. Links naar een zelfgehoste Machine blijven in de browser openen: een app kan alleen adressen gebruiken waarvoor hij is gebouwd.

## Meldingen

De eerste keer dat de app opent, vraagt hij of meldingen zijn toegestaan. Tik op een melding om te openen waar die over gaat: een to-do verschijnt gemarkeerd in je lijst, de ochtendmelding opent vandaag in **Agenda**, de teambrief opent To-do's en een vraag van Fleet opent de bijbehorende to-do. De tekst van een to-do gaat niet via Apple, Google of de service van The Machine. Die versturen alleen een vaste regel, zoals ‘Je hebt een to-do’.

Daarna vraagt de app de titel en volgende stap van de to-do op bij je eigen Machine, bijvoorbeeld ‘Reageer op Sam’ met ‘Stuur Sam: dinsdag om 10.00 uur komt goed’. De ochtendmelding toont wat er op je wacht en het tijdstip van je eerste meeting. De teambrief toont de eerste punten en een Fleet-update laat zien wat er is gebeurd. Als de app je Machine niet kan bereiken, blijft de vaste regel staan. Op Android staat erbij hoeveel to-do's op je wachten, bijvoorbeeld ‘Je hebt 2 to-do's’.

Een melding heeft **Snoozen** (tot morgen) en **Als gedaan markeren**, en **Doe het** voor een to-do waar je nog niet aan bent begonnen. Deze acties werken nadat je je telefoon hebt ontgrendeld, zonder dat je de app hoeft te openen. Versturen en de laatste stappen openen altijd de app. Er is één melding per to-do: ‘Wordt klaargezet’ verandert in ‘Klaargezet’. De melding verdwijnt zodra de to-do is afgerond of gesnoozed, in de app of ergens anders.

Als een stap die je hebt bevestigd is uitgevoerd, toont de melding **Gedaan** en wat er is gebeurd. De melding blijft staan tot je bij To-do's op **Begrepen** tikt. Op iPhone kan dat wachten tot je de app de volgende keer opent.

Als **Tekst in meldingen** uitstaat bij **Instellingen**, **Beveiliging**, blijft de vaste regel staan. Dat geldt ook als je vergrendelscherm de inhoud van meldingen verbergt. Als er niets te tonen is, staat er ‘Tik om te openen’. Als je telefoon je Machine niet kan bereiken wanneer er een melding binnenkomt, worden de details getoond zodra je weer online bent.

Meldingen volgen dezelfde regels als pushmeldingen op het web: wat je per soort hebt gekozen bij [Meldingen](notifications.md), je [werkuren](work-hours.md) en geen meldingen terwijl je een dashboard gebruikt.

Elke telefoon met de app staat bij **Instellingen**, **Meldingen** als **Telefoon met de app**. Met **Verwijderen** schakel je de meldingen voor die telefoon uit. Voor meldingen op een zelfgehoste Machine is The Machine Network nodig. De app werkt ook zonder.

Tik op je telefoon bij **Dit apparaat** op **Test versturen**. Als in de test staat dat meldingen uitstaan en **Aanzetten** verschijnt, tik je daarop om deze telefoon opnieuw in te stellen.

## Siri

Op iPhone en iPad werkt Siri met The Machine zonder dat je iets hoeft in te stellen. Noem de naam van de app in je verzoek, bijvoorbeeld ‘Voeg een to-do toe in The Machine’. Je vindt dezelfde opdrachten ook in de Opdrachten-app.

- ‘Voeg een to-do toe’, in je eigen woorden.
- ‘Wat staat er open met iemand’: je openstaande to-do's en beloftes aan een persoon of bedrijf.
- ‘Wat heb ik beloofd’: je openstaande beloftes, met de eerstvolgende deadline bovenaan.
- ‘Snooze een to-do’ (tot morgen) of ‘Markeer een to-do als gedaan’.
- ‘Verstuur een concept’, via e-mail, chat of in een document: Siri toont en leest voor naar wie het gaat, het onderwerp, het volledige concept en de bijlagen. Daarna vraagt Siri om bevestiging. Na 10 seconden wordt het verstuurd, maar je kunt het nog **Ongedaan maken** in de chat van de to-do. Als het concept intussen is gewijzigd, leest Siri de nieuwe versie voor en vraagt opnieuw om bevestiging. In de activiteit staat dat Siri het heeft goedgekeurd.

Siri werkt alleen als je telefoon ontgrendeld is. Je hebt een Machine met de nieuwste versie nodig.

## Meldingen van je telefoon (Android)

De Android-app kan ook de meldingen van je telefoon doorsturen naar je Machine, zodat berichten uit elke app bij je to-do's terechtkomen. De app legt dit eerst uit en opent daarna de Android-instellingen om toegang tot meldingen toe te staan. Zie [Android-meldingen](android.md).

## Meetingnotities opnemen (Android)

Tik in de Android-app bovenaan op **+** en kies **Meeting opnemen**. Op het scherm staat dat je de mensen in de meeting moet vertellen dat je opneemt. De opname start pas als je op **Opname starten** tikt.

Je kunt de opname ook starten buiten de app: houd het pictogram van The Machine ingedrukt en tik op **Meeting opnemen**, of voeg de tegel **Meeting opnemen** toe aan Snelle instellingen of als widget aan je startscherm.

De opname loopt door als het scherm uitstaat of als je een andere app gebruikt. De melding toont de tijd, **Pauzeren** of **Hervatten**, en **Stoppen**. Bij een telefoongesprek wordt de opname gepauzeerd. Na afloop gaat de opname verder. Je kunt maximaal 2 uur opnemen.

Je Machine maakt er meetingnotities en follow-up-to-do's van, net als bij een opname vanaf het [horloge](wear-os.md#record-meeting-notes). Als er precies één agenda-afspraak op dat tijdstip is, gebruikt hij de naam van die afspraak voor de notities. Zodra je Machine een fragment van 30 seconden heeft ontvangen, wordt het van je telefoon verwijderd.

Bij het begin van een fysieke meeting in je agenda, met iemand anders erbij en zonder videolink, vraagt je telefoon **Opnemen: <meeting>?**. Tik erop om **Meeting opnemen** te openen met de naam van die meeting. Tik daarna op **Opname starten**. De notities worden aan die meeting toegevoegd. Schakel **Voorstellen om fysieke meetings op te nemen** uit op hetzelfde scherm.

Zonder internetverbinding blijft de opname op je telefoon staan en wordt die verstuurd zodra je weer online bent. Bij **Meeting opnemen** staat de opname met **Nu versturen** en **Weggooien**. Met **Weggooien** verwijder je de opname van je telefoon en uit de lijst. Als verwijderen niet lukt, blijft de opname in de lijst staan zodat je het opnieuw kunt proberen.

Als de app tijdens de opname wordt gesloten, wordt wat tot dat moment is opgenomen bewaard en verstuurd.

## Wear OS-horloge

De Android-app bevat ook een bijbehorende app voor Wear OS 4 en hoger, zonder aparte login. Je kunt [Live praten](talk-live.md#on-your-watch) helemaal vanaf je pols gebruiken, met een complicatie, tegel en lijst voor je to-do's (**Praten**, **Als gedaan markeren** en **Snoozen**), en meetingnotities opnemen. Zie [Wear OS-app voor je horloge](wear-os.md).

## Delen naar The Machine

Tik in een app op Delen en kies The Machine. Er opent een **Nieuwe to-do** met de tekst, link of bestanden die je hebt gedeeld. Controleer de inhoud, voeg eventueel een datum toe en voeg de to-do toe. Er wordt pas iets toegevoegd als je dat doet.

Je kunt ook alleen een bestand delen, zoals een factuur of brief. Je Machine leest de tekst uit een pdf en vult de to-do in: wat het is, de volgende stap en de datum. Het bestand gaat rechtstreeks naar je Machine en blijft daar.

Je kunt ook delen naar het dashboard dat als app op Android is geïnstalleerd: kies het op dezelfde manier in het deelmenu.

Abonnementen en facturering zijn niet zichtbaar in de app. **Account openen** staat nog wel bij **Instellingen**, zodat je je account kunt verwijderen.
