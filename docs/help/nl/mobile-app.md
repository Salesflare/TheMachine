---
title: De mobiele app
area: getting-started
summary: The Machine als app op iPhone en Android: meldingen voor je to-do's, delen met The Machine vanuit elke app en meetingnotities opnemen op Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 92210b217f0e295b
---
De mobiele app opent je eigen dashboard, ingelogd zoals op het web. Download de app in de [App Store](https://apps.apple.com/app/id6829875215) voor iPhone en iPad, of via [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) voor Android.

De to-do **Haal meer uit The Machine** bovenaan bij To-do's stelt de app voor. In de browser op je telefoon opent **Downloaden** de appwinkel. Op een telefoon die desktopwebsites toont, zie je beide links naar de appwinkels. Op een computer zie je een QR-code die je met je telefoon kunt scannen, en links naar beide appwinkels.

Op elke telefoon opent [themachine.computer/app](https://themachine.computer/app) de juiste appwinkel. Bovenaan bij **Instellingen**, **Apps** staan beide appwinkels, of alleen die van je telefoon als je een telefoon gebruikt. Op een computer staat daar ook de desktopapp voor Windows, Mac en Linux: zie [De desktopapp](desktop-app.md).

## Koppelen

Op een gehoste Machine logt de app in met je account. Open bij een zelfgehoste Machine op een computer **Instellingen**, **Apps**: onder de appwinkels staat de code bij **Niet op het Network?**. Installeer de app en scan de code met de camera van je telefoon, of typ het adres dat eronder staat in de app. De app vraagt eerst om bevestiging voordat hij koppelt. De login van je eigen Machine blijft ook vereist.

Op Android brengt **Uitloggen** bij **Instellingen**, **Account** je terug naar het inlogscherm van de app.

Als je bij **Koppelingen** met een dienst inlogt, zoals Shortcut, Notion, Slack of Zoom, opent het inlogscherm van je telefoon. Als je klaar bent, ga je terug naar de app en staat de nieuwe koppeling vanzelf bij **Koppelingen**.

Als de app je Machine niet kan bereiken, laat hij dat weten en probeert het vanzelf opnieuw. Op een Mac opent de app de pagina ook vanzelf opnieuw als het venster na de sluimerstand leeg terugkomt. Een chatbericht dat je aan het typen was, verschijnt dan ook weer. Op een Mac of iPad met toetsenbord laad je de pagina opnieuw met Cmd+R.

## Links openen de app

Bij een gehoste Machine opent een link naar je dashboard de app als je die op je telefoon opent, bijvoorbeeld **Openen in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks. De link opent die to-do of de bijbehorende chat.

Ook de link **Openen in The Machine** in de tekst van een kopie uit TickTick opent die to-do in de app.

Andere links naar je dashboard, links naar de Machine van iemand anders en links zonder de app openen zoals eerder in de browser. Links naar een zelfgehoste Machine blijven in de browser openen: een app kan alleen adressen overnemen waarvoor hij is gebouwd.

## Meldingen

De app vraagt bij de eerste keer openen of hij meldingen mag sturen. Tik op een melding om te openen waar die over gaat: een to-do verschijnt gemarkeerd in je lijst, de ochtendmelding opent vandaag in de **Agenda**, de teamupdate opent To-do's en een Fleet-vraag opent de bijbehorende to-do. De tekst van een to-do gaat niet via Apple, Google of de dienst van The Machine. Zij versturen alleen een vaste tekst, zoals 'Een to-do heeft je nodig'.

Daarna vraagt de app de titel en volgende stap van de to-do op bij je eigen Machine, bijvoorbeeld 'Sam antwoorden' met 'Stuur Sam: dinsdag om 10:00 komt goed'. De ochtendmelding bevat wat er op je wacht en het tijdstip van je eerste meeting, de teamupdate de eerste items en een Fleet-update wat er is gebeurd. Als de app je Machine niet kan bereiken, blijft de vaste tekst staan. Op Android staat erbij hoeveel to-do's er op je wachten, zoals '2 to-do's hebben je nodig'.

Bij een melding staan **Snooze** (tot morgen) en **Als gedaan markeren**, en **Doe het** voor een to-do waaraan je nog niet bent begonnen. Die werken nadat je je telefoon hebt ontgrendeld, zonder dat je de app hoeft te openen. Versturen en de laatste stappen openen altijd de app. Er is één melding per to-do: 'Wordt klaargezet' verandert in 'Klaargezet' en verdwijnt zodra de to-do is gedaan of gesnoozed, op je telefoon of ergens anders.

Als een bevestigde stap is uitgevoerd, zegt de melding **Gedaan** en wat er is gebeurd. Die blijft staan totdat je bij To-do's op **Begrepen** tikt. Op iPhone kan dat wachten tot je de app de volgende keer opent.

Als **Tekst in meldingen** uitstaat bij **Instellingen**, **Beveiliging**, blijft de vaste tekst staan. Dat geldt ook voor een vergrendelscherm dat de inhoud van meldingen verbergt. Als er niets getoond kan worden, staat er 'Tik om te openen'. Kan je telefoon je Machine niet bereiken wanneer een melding binnenkomt, dan worden de details getoond zodra je weer online bent.

Meldingen volgen dezelfde regels als pushmeldingen op het web: wat je per soort hebt gekozen bij [Meldingen](notifications.md), je [werkuren](work-hours.md) en geen meldingen terwijl je een dashboard gebruikt.

Elke telefoon met de app staat bij **Instellingen**, **Meldingen** als een **Telefoon met de app**. Met **Verwijderen** stop je de meldingen voor die telefoon. Een zelfgehoste Machine heeft The Machine Network nodig voor meldingen. De app werkt ook zonder.

Tik op je telefoon onder **Dit apparaat** op **Test versturen**. Staat er in de test dat meldingen uitstaan en verschijnt **Aanzetten**, tik daar dan op om deze telefoon opnieuw in te stellen.

## Siri

Op iPhone en iPad werkt Siri met The Machine zonder dat je iets hoeft in te stellen. Noem de naam van de app in je verzoek, bijvoorbeeld 'Voeg een to-do toe in The Machine'. Dezelfde opdrachten staan in de Opdrachten-app.

- 'Voeg een to-do toe', op jouw eigen manier.
- 'Wat staat er open met iemand': je open to-do's en beloftes met een persoon of bedrijf.
- 'Wat heb ik beloofd': je open beloftes, met de eerstvolgende deadline bovenaan.
- 'Snooze een to-do' (tot morgen) of 'Markeer een to-do als gedaan'.
- 'Verstuur een concept', via e-mail, chat of in een document: Siri toont en leest voor aan wie het wordt verstuurd, het onderwerp, het volledige concept en de bijlagen. Daarna vraagt Siri om bevestiging. Het concept wordt na 10 seconden verstuurd, zodat je in de chat van de to-do nog op **Ongedaan maken** kunt tikken. Als het concept intussen is veranderd, leest Siri het nieuwe concept voor en vraagt opnieuw om bevestiging. Bij Activiteit staat dat je het via Siri hebt goedgekeurd.

Siri werkt alleen als je telefoon ontgrendeld is. Je hebt een Machine met de nieuwste versie nodig.

## Meldingen van je telefoon (Android)

De Android-app kan ook meldingen van je telefoon doorsturen naar je Machine, zodat berichten uit elke app bij je to-do's terechtkomen. De app legt eerst uit hoe dit werkt en opent daarna de Android-instellingen om toegang tot meldingen toe te staan. Zie [Android-meldingen](android.md).

## Meetingnotities opnemen (Android)

Tik in de Android-app bovenaan op **+** en kies **Meeting opnemen**. Op het scherm staat dat je de mensen in de meeting moet vertellen dat je opneemt. De opname begint pas als je op **Opname starten** tikt.

Open **Meeting opnemen** buiten de app door het pictogram van The Machine ingedrukt te houden en erop te tikken. Je kunt de tegel **Meeting opnemen** ook toevoegen aan Snelle instellingen of aan de widget op je startscherm.

De opname loopt door als het scherm uitstaat of als je een andere app gebruikt. De melding toont de tijd en de knoppen **Pauzeren**, **Hervatten** en **Stoppen**. Bij een telefoongesprek wordt de opname gepauzeerd en gaat die verder wanneer het gesprek is afgelopen. Je kunt tot 2 uur audio opnemen.

Je Machine zet de opname om in meetingnotities en opvolgto-do's, net als bij een opname vanaf het [horloge](wear-os.md#record-meeting-notes). Als er op dat moment precies één meeting in de agenda staat, gebruikt hij die als titel voor de notities. Zodra je Machine de opname heeft, wordt elk fragment van 30 seconden van je telefoon verwijderd.

Aan het begin van een fysieke meeting in je agenda vraagt je telefoon **Meeting <meeting> opnemen?** als er iemand anders bij staat en er geen videolink is. Tik erop om **Meeting opnemen** te openen, met de naam van die meeting erbij, en tik vervolgens op **Opname starten**. De notities worden aan die meeting toegevoegd. Zet **Voorstellen om fysieke meetings op te nemen** op hetzelfde scherm uit om dit uit te schakelen.

Zonder verbinding blijft de opname op je telefoon staan en wordt die verstuurd zodra je weer online bent. Bij **Meeting opnemen** staat de opname met **Nu versturen** en **Weggooien**. Met **Weggooien** verwijder je de opname die op je telefoon wacht, en haal je die uit de lijst. Als verwijderen niet lukt, blijft de opname in de lijst staan zodat je het opnieuw kunt proberen.

Als je de app sluit tijdens een opname, wordt alles wat tot dan toe is opgenomen bewaard en verstuurd.

## Wear OS-horloge

De Android-app bevat ook een bijbehorende app voor Wear OS 4 en hoger, zonder aparte login: volledige [Live praten](talk-live.md#on-your-watch) vanaf je pols, een complicatie, een tegel en een lijst met je to-do's (**Praten**, **Als gedaan markeren** en **Snooze**), plus de mogelijkheid om meetingnotities op te nemen. Zie [Wear OS-app voor je horloge](wear-os.md).

## Delen met The Machine

Tik in een app op Delen en kies The Machine. Er opent een **Nieuwe to-do** met de tekst, link of bestanden die je hebt gedeeld. Controleer de inhoud, voeg eventueel een datum toe en voeg de to-do toe. Er wordt pas iets toegevoegd als je dat doet.

Deel op een iPhone of iPad een paar dingen achter elkaar en open daarna de app. Ze staan er allemaal, in de volgorde waarin je ze hebt gedeeld. Wat niet in één to-do past (5 bestanden), wordt geopend wanneer je de app de volgende keer opent.

Je kunt ook alleen een bestand delen, zoals een factuur of brief. Je Machine leest de tekst in een pdf en vult de to-do in: wat het is, de volgende stap en de datum. Het bestand gaat rechtstreeks naar je Machine en blijft daar staan.

Je kunt ook iets delen met het dashboard dat op Android als app is geïnstalleerd. Kies het in het deelmenu, net als andere apps.

Abonnementen en facturering worden niet in de app getoond. **Account openen** staat bij **Instellingen**, zodat je je account kunt verwijderen.
