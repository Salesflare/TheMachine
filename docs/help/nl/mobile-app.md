---
title: De mobiele app
area: getting-started
summary: The Machine als app op iPhone en Android: meldingen voor je to-do's, delen met The Machine vanuit elke app en meetingnotities opnemen op Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: cf4e84522c95ec91
---
De mobiele app opent je eigen dashboard, met dezelfde login als op het web. Download de app in de [App Store](https://apps.apple.com/app/id6829875215) voor iPhone en iPad, of via [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) voor Android.

De to-do **Haal meer uit The Machine** bovenaan To-do's stelt de app voor. In de browser op een telefoon opent **Downloaden** de appwinkel. Op een telefoon die desktopsites toont, zie je links naar beide appwinkels. Op een computer zie je een QR-code die je met je telefoon kunt scannen, en links naar beide appwinkels.

Op elke telefoon opent [themachine.computer/app](https://themachine.computer/app) de juiste appwinkel. Bovenaan **Instellingen**, **Apps** staan links naar beide appwinkels, of op een telefoon alleen naar de appwinkel van je telefoon. Op een computer staat er ook de desktopapp voor Windows, Mac en Linux: zie [De desktopapp](desktop-app.md).

## Koppelen

Op een gehoste Machine logt de app in met je account. Op een zelfgehoste Machine open je op een computer **Instellingen**, **Apps**. Onder de links naar de appwinkels staat **Niet op het Network?** met een code. Installeer de app en scan de code met de camera van je telefoon, of typ het adres eronder in de app. De app vraagt om bevestiging voordat hij koppelt. Je moet nog steeds inloggen op je Machine.

Met **Inloggen met** een dienst onder **Koppelingen** (Shortcut, Notion, Slack, Zoom en andere) open je het inlogscherm van die dienst op je telefoon. Daarna keer je terug naar de app en staat de nieuwe koppeling vanzelf onder **Koppelingen**.

Als de app je Machine niet kan bereiken, laat hij dat weten en probeert hij het opnieuw. Op een Mac opent de app de pagina ook vanzelf opnieuw als het venster na de slaapstand leeg terugkomt. Een chatbericht dat je aan het typen was, verschijnt dan ook weer. Op een Mac of iPad met toetsenbord laad je de pagina opnieuw met Cmd+R.

## Links openen de app

Op een gehoste Machine opent een link naar je dashboard de app als die op je telefoon staat, bijvoorbeeld **Openen in The Machine** of **Chat** bij een to-do in Todoist, Microsoft To Do of Google Tasks. De to-do of bijbehorende chat wordt geopend.

Andere links naar je dashboard, links naar de Machine van iemand anders en links zonder app openen zoals voorheen in de browser. Links naar een zelfgehoste Machine blijven in de browser openen: een app kan alleen adressen claimen waarvoor hij is gemaakt.

## Meldingen

De app vraagt bij de eerste keer openen of hij meldingen mag sturen. Tik op een melding om te openen waar die over gaat: een to-do wordt uitgelicht in je lijst, de ochtendmelding opent vandaag in de **Agenda**, de teamupdate opent To-do's en een Fleet-vraag opent de bijbehorende to-do. De tekst van een to-do gaat niet via Apple, Google of de dienst van The Machine. Zij versturen alleen een vaste regel, zoals ‘Een to-do vraagt om je aandacht’.

Daarna vraagt de app de titel en volgende stap van de to-do op bij je eigen Machine, bijvoorbeeld ‘Antwoord Sam’ met ‘Stuur Sam: dinsdag om 10.00 uur komt uit’. De ochtendmelding toont wat er op je wacht en het tijdstip van je eerste meeting, de teamupdate de eerste punten en een Fleet-update wat er is gebeurd. Als de app je Machine niet kan bereiken, blijft de vaste regel staan. Op Android staat erbij hoeveel to-do's op je wachten, bijvoorbeeld ‘2 to-do's vragen om je aandacht’.

Een melding heeft de opties **Snoozen** (tot morgen) en **Als gedaan markeren**, en **Doe het** voor een to-do waaraan je nog niet bent begonnen. Ze werken nadat je je telefoon hebt ontgrendeld, zonder dat je de app hoeft te openen. Versturen en definitieve stappen openen altijd de app. Er is één melding per to-do: ‘Wordt klaargezet’ verandert in ‘Klaargezet’ en de melding verdwijnt zodra de to-do is afgerond of gesnoozed, hier of ergens anders.

Als een bevestigde stap is uitgevoerd, toont de melding **Gedaan** en wat er is gebeurd. Die blijft staan totdat je bij To-do's op **Begrepen** tikt. Op iPhone kan dat wachten tot je de app de volgende keer opent.

Als **Tekst in meldingen** is uitgeschakeld onder **Instellingen**, **Beveiliging**, blijft de vaste regel staan. Hetzelfde geldt voor een vergrendelscherm dat de inhoud van meldingen verbergt. Als er niets te tonen is, staat er ‘Tik om te openen’. Als je telefoon je Machine niet kan bereiken wanneer een melding binnenkomt, worden de details getoond zodra de verbinding is hersteld.

Meldingen volgen dezelfde regels als pushmeldingen op het web: je keuzes per soort in [Meldingen](notifications.md), je [werkuren](work-hours.md) en geen meldingen terwijl je een dashboard gebruikt.

Elke telefoon met de app staat onder **Instellingen**, **Meldingen** als **Telefoon met de app**. Met **Verwijderen** stop je de meldingen voor die telefoon. Voor meldingen op een zelfgehoste Machine is The Machine Network nodig. De app werkt ook zonder meldingen.

## Siri

Op iPhone en iPad werkt Siri met The Machine zonder dat je iets hoeft in te stellen. Noem de naam van de app in je verzoek, bijvoorbeeld ‘Voeg een to-do toe in The Machine’. Dezelfde opdrachten staan in de Opdrachten-app.

- ‘Voeg een to-do toe’, in je eigen woorden.
- ‘Wat staat er open met iemand’: je openstaande to-do's en beloftes aan een persoon of bedrijf.
- ‘Wat heb ik beloofd’: je openstaande beloftes, met de eerstvolgende deadline bovenaan.
- ‘Snooze een to-do’ (tot morgen) of ‘Markeer een to-do als gedaan’.
- ‘Verstuur een concept’, via e-mail, chat of in een document: Siri toont en leest voor aan wie het wordt verstuurd, het onderwerp, het hele concept en de bijlagen, en vraagt je daarna om bevestiging. Het wordt na 10 seconden verstuurd, dus je kunt het nog **Ongedaan maken** in de chat van de to-do. Als het concept intussen is gewijzigd, leest Siri de nieuwe versie voor en vraagt opnieuw om bevestiging. Bij Activiteit staat dat het met Siri is goedgekeurd.

Siri werkt alleen als je telefoon ontgrendeld is. Hiervoor heb je een Machine met de nieuwste versie nodig.

## Meldingen van je telefoon (Android)

De Android-app kan ook de meldingen van je telefoon doorsturen naar je Machine, zodat berichten uit elke app bij je to-do's terechtkomen. De app legt eerst uit hoe dit werkt en opent daarna de Android-instellingen om toegang tot meldingen toe te staan. Zie [Android-meldingen](android.md).

## Meetingnotities opnemen (Android)

Houd het pictogram van The Machine ingedrukt en tik op **Meeting opnemen**, of voeg de tegel **Meeting opnemen** toe aan de snelle instellingen of de widget op je startscherm. Op het scherm staat een herinnering om de mensen in de meeting te vertellen dat je opneemt. De opname begint pas als je op **Opname starten** tikt.

De opname gaat door als het scherm uitstaat of als je een andere app gebruikt. De melding toont de tijd en de opties **Pauzeren**, **Hervatten** en **Stoppen**. Bij een telefoongesprek wordt de opname gepauzeerd. Na het gesprek gaat hij verder. Je kunt maximaal 2 uur opnemen.

Je Machine maakt er meetingnotities en follow-upto-do's van, net als bij een opname vanaf het [horloge](wear-os.md#record-meeting-notes). Als er precies één meeting op dat tijdstip in je agenda staat, krijgen de notities de naam van die meeting. Elk fragment van 30 seconden wordt van je telefoon verwijderd zodra je Machine het heeft ontvangen.

Aan het begin van een fysieke meeting in je agenda, met iemand anders erbij en zonder videolink, vraagt je telefoon **<meeting> opnemen?**. Tik erop om **Meeting opnemen** te openen met de naam van die meeting. Tik daarna op **Opname starten**. De notities worden aan die meeting toegevoegd. Schakel **Fysieke meetings opnemen voorstellen** uit op hetzelfde scherm.

Zonder verbinding blijft de opname op je telefoon staan en wordt die verstuurd zodra je weer online bent. Onder **Meeting opnemen** staat de opname met **Nu versturen** en **Weggooien**. Als de app tijdens het opnemen wordt gesloten, blijft de opname tot dat moment bewaard en wordt die verstuurd.

## Wear OS-horloge

De Android-app bevat ook een bijbehorende app voor Wear OS 4 en hoger, zonder aparte login. Vanaf je pols kun je [Live praten](talk-live.md#on-your-watch), een complicatie en tegel gebruiken, je to-do's bekijken (**Praten**, **Als gedaan markeren** en **Snoozen**) en meetingnotities opnemen. Zie [Wear OS-app voor je horloge](wear-os.md).

## Delen met The Machine

Tik in een app op Delen en kies The Machine. Er opent een **Nieuwe to-do** met de tekst, link of bestanden die je hebt gedeeld. Controleer de inhoud, voeg eventueel een datum toe en voeg de to-do toe. Er wordt niets toegevoegd voordat je dat doet.

Je kunt ook alleen een bestand delen, bijvoorbeeld een factuur of brief. Je Machine leest de tekst in een PDF en vult de to-do aan met wat het is, de volgende stap en de datum. Het bestand gaat rechtstreeks naar je Machine en blijft daar.

Je kunt ook delen met het dashboard dat als app op Android is geïnstalleerd. Kies het op dezelfde manier in het deelmenu.

Abonnementen en facturering worden niet in de app getoond. **Account openen** staat onder **Instellingen**, zodat je je account kunt verwijderen.
