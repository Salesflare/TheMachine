---
title: De mobiele app
area: getting-started
summary: The Machine als app op iPhone en Android: meldingen voor je to-do's, delen met The Machine vanuit elke app en meetingnotities die je op Android opneemt.
covers: mobile-app
code: machine/notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 2f2b8815afdd6b94
---
De mobiele app opent je eigen dashboard, met dezelfde login als op het web. Download de app in de [App Store](https://apps.apple.com/app/id6829875215) voor iPhone en iPad, of via [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) voor Android.

De to-do **Haal meer uit The Machine** bovenaan To-do's stelt de app voor. In de browser op je telefoon opent **Downloaden** de store. Op een telefoon die desktopsites weergeeft, zie je links naar beide stores. Op een computer zie je een QR-code die je met je telefoon kunt scannen, plus links naar beide stores.

Op elke telefoon opent [themachine.computer/app](https://themachine.computer/app) de juiste store. In **Instellingen** > **Apps** staan beide stores bovenaan, of alleen de store voor je telefoon als je die gebruikt. Op een computer vind je er ook de desktopapp voor Windows, Mac en Linux: zie [De desktopapp](desktop-app.md).

## Koppelen

Op een gehoste Machine logt de app in met je account. Gebruik je een zelfgehoste Machine, open dan op een computer **Instellingen** > **Apps**. Onder de stores vind je bij **Niet op het Network?** een code. Installeer de app en scan de code met de camera van je telefoon, of typ het adres eronder in de app. De app vraagt om bevestiging voordat hij koppelt. De login van je eigen Machine blijft ook van toepassing.

Op Android brengt **Uitloggen** in **Instellingen** > **Account** je terug naar het loginscherm van de app.

Als je bij **Koppelingen** op **Inloggen met** een dienst tikt, zoals Shortcut, Notion, Slack of Zoom, opent het loginscherm van je telefoon. Als je klaar bent, ga je terug naar de app. De nieuwe koppeling verschijnt vanzelf bij **Koppelingen**.

Als de app je Machine niet kan bereiken, laat hij dat weten en probeert hij het vanzelf opnieuw. Op een Mac opent de app de pagina ook vanzelf opnieuw als het venster na de sluimerstand leeg terugkomt. Een chatbericht dat je aan het typen was, verschijnt dan ook weer. Op een Mac of iPad met toetsenbord laad je de pagina opnieuw met Cmd+R.

## Links openen de app

Op een gehoste Machine opent een link naar je dashboard de app als die op je telefoon staat. Dat geldt bijvoorbeeld voor **Openen in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks. De link opent de betreffende to-do of de chat ervan.

De link **Openen in The Machine** in de tekst van een TickTick-kopie opent die to-do ook in de app.

Andere links naar je dashboard, links naar de Machine van iemand anders en links zonder de app openen zoals voorheen in de browser. Links naar een zelfgehoste Machine blijven in de browser openen. Een app kan alleen adressen openen waarvoor hij is gebouwd.

## Meldingen

De app vraagt toestemming voor meldingen wanneer je hem voor het eerst opent. Tik op een melding om te zien waar die over gaat: een to-do verschijnt gemarkeerd in je lijst, de ochtendmelding opent vandaag in de **Agenda**, de teamupdate opent To-do's en een Fleet-vraag opent de bijbehorende to-do. De tekst van een to-do wordt niet via Apple, Google of de service van The Machine verstuurd. Zij versturen alleen een vaste tekst, zoals ‘Een to-do heeft je nodig’.

Vervolgens vraagt de app de titel en volgende stap van de to-do op bij je eigen Machine, bijvoorbeeld ‘Antwoord Sam’ met ‘Stuur Sam: dinsdag om 10.00 uur komt goed’. De ochtendmelding vermeldt wat er op je wacht en het tijdstip van je eerste meeting. De teamupdate vermeldt de eerste items en een Fleet-update vertelt wat er is gebeurd. Als de app je Machine niet kan bereiken, blijft de vaste tekst staan. Op Android staat er hoeveel to-do's op je wachten, bijvoorbeeld ‘2 to-do's hebben je nodig’.

Een melding heeft **Snoozen** (tot morgen) en **Als gedaan markeren**, en **Doe het** voor een to-do waaraan je nog niet bent begonnen. Deze acties werken nadat je je telefoon hebt ontgrendeld, zonder dat je de app hoeft te openen. Versturen en de laatste stappen openen altijd de app. Er is één melding per to-do: ‘Wordt klaargezet’ verandert in ‘Klaargezet’. De melding verdwijnt zodra de to-do is afgerond of gesnoozed, hier of ergens anders.

Als een bevestigde stap is uitgevoerd, staat in de melding **Gedaan** en wat er is gebeurd. Die blijft staan tot je bij To-do's op **Begrepen** tikt. Op iPhone kan dat wachten tot je de app weer opent.

Als **Tekst in meldingen** is uitgeschakeld bij **Instellingen** > **Beveiliging**, blijft alleen de vaste tekst staan. Dat geldt ook voor een vergrendelscherm dat de inhoud van meldingen verbergt. Als er niets getoond kan worden, staat er ‘Tik om te openen’. Als je telefoon je Machine niet kan bereiken wanneer een melding binnenkomt, worden de details getoond zodra je weer online bent.

Dezelfde regels gelden als voor pushmeldingen op het web: je keuzes per soort melding bij [Meldingen](notifications.md), je [werkuren](work-hours.md) en geen meldingen terwijl je een dashboard gebruikt.

Elke telefoon met de app staat bij **Instellingen** > **Meldingen** als **Telefoon met de app**. Met **Verwijderen** stop je de meldingen op die telefoon. Voor meldingen op een zelfgehoste Machine is The Machine Network nodig. De app werkt ook zonder meldingen.

Tik op je telefoon onder **Dit apparaat** op **Test versturen**. Als de test zegt dat meldingen uitstaan en **Aanzetten** verschijnt, tik je daarop om deze telefoon opnieuw in te stellen.

## Siri

Op iPhone en iPad werkt Siri met The Machine zonder dat je iets hoeft in te stellen. Noem de app in je verzoek, bijvoorbeeld ‘Voeg een to-do toe in The Machine’. Je vindt dezelfde opdrachten in de Opdrachten-app.

- ‘Voeg een to-do toe’, in je eigen woorden.
- ‘Wat staat er open met iemand’: je openstaande to-do's en beloftes met een persoon of bedrijf.
- ‘Wat heb ik beloofd’: je openstaande beloftes, met de eerstvolgende deadline bovenaan.
- ‘Snooze een to-do’ (tot morgen) of ‘Markeer een to-do als gedaan’.
- ‘Verstuur een concept’, via e-mail, chat of in een document: Siri toont en leest voor naar wie het gaat, het onderwerp, het volledige concept en de bijlagen. Daarna vraagt Siri om bevestiging. Het wordt na 10 seconden verstuurd, dus je kunt nog **Ongedaan maken** in de chat van de to-do. Als het concept intussen is gewijzigd, leest Siri de nieuwe versie voor en vraagt opnieuw om bevestiging. Bij Activiteit staat dat het met Siri is goedgekeurd.

Siri werkt alleen als je telefoon ontgrendeld is. Je hebt een Machine met de nieuwste versie nodig.

## Meldingen op je telefoon (Android)

De Android-app kan ook de meldingen van je telefoon doorsturen naar je Machine, zodat berichten uit elke app bij je to-do's terechtkomen. Eerst legt de app uit wat dit doet. Daarna opent hij de Android-instellingen om toegang tot meldingen toe te staan. Zie [Android-meldingen](android.md).

## Meeting opnemen (Android)

Tik in de Android-app bovenaan op **+** en kies **Meeting opnemen**. Op het scherm staat dat je de mensen in de meeting moet vertellen dat je opneemt. De opname begint pas als je op **Opname starten** tikt.

Je kunt de functie ook buiten de app openen: houd het pictogram van The Machine ingedrukt en tik op **Meeting opnemen**, of voeg de tegel **Meeting opnemen** toe aan Snelle instellingen of de widget aan je startscherm.

De opname gaat door als het scherm uitstaat of als je een andere app gebruikt. De melding toont de tijd en de opties **Pauzeren**, **Hervatten** en **Stoppen**. Bij een telefoongesprek wordt de opname gepauzeerd en gaat hij verder zodra het gesprek is afgelopen. Je kunt maximaal 2 uur audio opnemen.

Je Machine maakt er meetingnotities en vervolgto-do's van, net als bij een opname vanaf het [horloge](wear-os.md#record-meeting-notes). Als er op dat tijdstip precies één meeting in je agenda is, gebruikt hij de naam daarvan voor de notities. Elk fragment van 30 seconden wordt van je telefoon verwijderd zodra je Machine het heeft ontvangen.

Bij het begin van een fysieke meeting in je agenda, met iemand anders erbij en zonder videolink, vraagt je telefoon **<meeting> opnemen?**. Tik erop om **Meeting opnemen** te openen met de naam van die meeting. Tik daarna op **Opname starten**. De notities worden aan die meeting gekoppeld. Schakel **Voorstellen om fysieke meetings op te nemen** uit op hetzelfde scherm.

Zonder verbinding blijft de opname op je telefoon staan en wordt die verstuurd zodra je weer online bent. Bij **Meeting opnemen** staat de opname met de opties **Nu versturen** en **Weggooien**. Met **Weggooien** verwijder je de opname van je telefoon en uit de lijst. Als verwijderen niet lukt, blijft de opname in de lijst staan zodat je het opnieuw kunt proberen.

Als je de app tijdens een opname sluit, wordt wat er tot dan toe is opgenomen bewaard en verstuurd.

## Wear OS-horloge

De Android-app bevat ook een companion-app voor Wear OS 4 en hoger. Je hoeft daarvoor niet apart in te loggen. Vanaf je pols kun je [Live praten](talk-live.md#on-your-watch), een complicatie en tegel gebruiken, je to-do's bekijken en acties uitvoeren (**Praten**, **Als gedaan markeren** en **Snoozen**), en meetingnotities opnemen. Zie [Wear OS-app voor horloges](wear-os.md).

## Delen met The Machine

Tik in een app op Delen en kies The Machine. Er verschijnt een **Nieuwe to-do** met de tekst, link of bestanden die je hebt gedeeld. Controleer de to-do, voeg eventueel een datum toe en voeg hem toe. Er wordt pas iets toegevoegd als je dat doet.

Deel op een iPhone of iPad meerdere dingen achter elkaar en open daarna de app. Alles staat erin, in de volgorde waarin je het hebt gedeeld. Wat niet in één to-do past (5 bestanden), verschijnt wanneer je de app de volgende keer opent.

Je kunt ook alleen een bestand delen, zoals een factuur of brief. Je Machine leest de tekst in een pdf en vult de to-do in: wat het is, de volgende stap en de datum. Het bestand wordt rechtstreeks naar je Machine gestuurd en blijft daar staan.

Ook het dashboard dat op Android als app is geïnstalleerd, kan gedeelde items ontvangen. Kies het op dezelfde manier in het deelvenster.

Abonnementen en facturering staan niet in de app. **Account openen** in **Instellingen** blijft beschikbaar om je account te verwijderen.
