---
title: De mobiele app
area: getting-started
summary: The Machine als app op iPhone en Android: meldingen voor je to-do's, delen met The Machine vanuit elke app en meetingnotities opnemen op Android.
covers: mobile-app
code: machine/notify.py, assistant.py, machine/file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: f7c8309c19f10b44
---
De mobiele app opent je eigen dashboard, met dezelfde login als op het web. Download de app in de [App Store](https://apps.apple.com/app/id6829875215) voor iPhone en iPad, of op [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) voor Android.

De to-do **Haal meer uit The Machine** bovenaan To-do's raadt de app aan. In de browser op een telefoon opent **Downloaden** de appstore. Staat je telefoon ingesteld op desktopwebsites, dan zie je links naar beide appstores. Op een computer zie je een QR-code die je met je telefoon kunt scannen en links naar beide appstores.

Op elke telefoon opent [themachine.computer/app](https://themachine.computer/app) de juiste appstore. Bovenaan **Instellingen**, **Apps** staan links naar beide appstores, of alleen naar die van je telefoon als je op een telefoon zit. Op een computer staat hier ook de desktopapp voor Windows, Mac en Linux: zie [De desktopapp](desktop-app.md).

## Koppelen

Op een gehoste Machine logt de app in met je account. Open op een zelfgehoste Machine op een computer **Instellingen**, **Apps**. Onder de appstores staat **Niet op het Network?** met een code. Installeer de app en scan de code met de camera van je telefoon, of typ het adres eronder in de app. De app vraagt eerst om bevestiging voordat hij koppelt. Je Machine vraagt nog steeds om je eigen login.

Op Android brengt **Uitloggen** onder **Instellingen**, **Account** je terug naar het inlogscherm van de app.

Als je onder **Koppelingen** bij een dienst op **Inloggen met** tikt (Shortcut, Notion, Slack, Zoom en de andere), opent het inlogscherm van je telefoon. Daarna keer je terug naar de app en staat de nieuwe koppeling vanzelf onder **Koppelingen**.

Als de app je Machine niet kan bereiken, laat hij dat weten en probeert hij het vanzelf opnieuw. Op een Mac opent de app de pagina ook vanzelf opnieuw als het venster na de sluimerstand leeg terugkomt. Een chatbericht dat je aan het typen was, komt dan ook terug. Op een Mac of iPad met toetsenbord laad je de pagina opnieuw met Cmd+R.

## Links openen de app

Op een gehoste Machine opent een link naar je dashboard in de app als je die op je telefoon opent. Dat geldt bijvoorbeeld voor **Open in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks. De link opent die to-do of de bijbehorende chat.

Ook de link **Open in The Machine** in de tekst van een kopie uit TickTick opent die to-do in de app.

Andere links naar je dashboard, links naar de Machine van iemand anders en links zonder de app openen zoals voorheen in de browser. Links naar een zelfgehoste Machine blijven in de browser openen: een app kan alleen adressen openen waarvoor hij is gemaakt.

## Meldingen

De app vraagt bij de eerste keer openen of je meldingen wilt toestaan. Tik op een melding om te openen waar die over gaat: een to-do verschijnt gemarkeerd in je lijst, de ochtendmelding opent vandaag in de **Agenda**, de teamupdate opent To-do's en een vraag van Fleet opent de bijbehorende to-do. De tekst van een to-do wordt niet gedeeld met Apple, Google of de dienst van The Machine. Zij versturen alleen een vaste regel, zoals "Een to-do heeft je nodig".

Vervolgens vraagt de app je eigen Machine om de titel en volgende stap van de to-do, zoals "Sam antwoorden" met "Stuur Sam: dinsdag om 10.00 uur komt goed". De ochtendmelding bevat wat er op je wacht en het tijdstip van je eerste meeting. De teamupdate bevat de eerste items en een Fleet-update vertelt wat er is gebeurd. Als de app je Machine niet kan bereiken, blijft de vaste regel staan. Op Android staat er hoeveel to-do's op je wachten, bijvoorbeeld "2 to-do's hebben je nodig".

In een melding kun je **Snoozen** (2 uur, of tot morgen bij een herinnering) of **Als gedaan markeren**. Voor een to-do die nog niet is gestart, staat er ook **Doe het**. Je kunt deze acties uitvoeren nadat je je telefoon hebt ontgrendeld, zonder de app te openen. Versturen en de laatste stappen openen altijd de app. Eén melding per to-do: “Wordt klaargezet” verandert in “Klaargezet”. De melding verdwijnt zodra je de to-do hier of ergens anders als gedaan markeert of snoozet.

Als een stap die je hebt bevestigd is uitgevoerd, toont de melding **Gedaan** en wat er is gebeurd. Dat blijft zo totdat je op To-do's op **Begrepen** tikt. Op iPhone kan dat wachten tot je de app de volgende keer opent.

Als **Tekst in meldingen** onder **Instellingen**, **Beveiliging** uitstaat, blijft de vaste regel staan. Dat geldt ook als je vergrendelscherm de inhoud van meldingen verbergt. Als er niets getoond kan worden, staat er "Tik om te openen". Als je telefoon je Machine niet kan bereiken wanneer een melding binnenkomt, worden de details getoond zodra je weer online bent.

Dezelfde regels gelden als voor pushmeldingen op het web: wat je per soort hebt gekozen onder [Meldingen](notifications.md), je [werkuren](work-hours.md) en geen meldingen terwijl je een dashboard gebruikt.

Elke telefoon met de app staat onder **Instellingen**, **Meldingen** als **Telefoon met de app**. Met **Verwijderen** stop je de meldingen op die telefoon. Voor meldingen op een zelfgehoste Machine is The Machine Network nodig. De app werkt ook zonder meldingen.

Tik op je telefoon onder **Dit apparaat** op **Test versturen**. Als de test zegt dat meldingen uitstaan en **Aanzetten** verschijnt, tik je daarop om deze telefoon opnieuw in te stellen.

## Siri

Op iPhone en iPad werkt Siri met The Machine zonder dat je iets hoeft in te stellen. Noem de naam van de app in je verzoek, bijvoorbeeld "Voeg een to-do toe in The Machine". Je vindt dezelfde opdrachten ook in de Opdrachten-app.

- "Voeg een to-do toe", in je eigen woorden.
- "Wat staat er open met iemand": je open to-do's en beloftes met een persoon of bedrijf.
- "Wat heb ik beloofd": je open beloftes, met de eerstvolgende deadline bovenaan.
- "Snooze een to-do" (tot morgen) of "Markeer een to-do als gedaan".
- "Verstuur een concept" via e-mail, chat of in een document: Siri toont en leest voor naar wie het gaat, het onderwerp, het hele concept en de bijlagen, en vraagt je daarna om bevestiging. Het wordt na 10 seconden verstuurd, dus je kunt in de chat van de to-do nog op **Ongedaan maken** tikken. Als het concept intussen is gewijzigd, leest Siri de nieuwe versie voor en vraagt het opnieuw om bevestiging. In Activiteit staat dat het met Siri is goedgekeurd.

Siri werkt alleen als je telefoon ontgrendeld is. Hiervoor heb je een Machine met de nieuwste versie nodig.

## Meldingen op je telefoon (Android)

De Android-app kan ook meldingen van je telefoon naar je Machine sturen, zodat berichten uit elke app bij je to-do's terechtkomen. De app legt dit eerst uit en opent daarna de Android-instellingen om toegang tot meldingen toe te staan. Zie [Android-meldingen](android.md).

## Praten vanuit elke app (Android)

Vanaf Android 10 kan The Machine de digitale assistent-app van je telefoon zijn. Met het assistentgebaar open je dan vanuit elke app [Praten](talk-live.md).

1. Open in de app **Instellingen**, **Algemeen**, **Dit apparaat** en tik naast **Praten vanuit elke app** op **Kiezen**. De Android-instellingen worden geopend.
2. Tik op ‘Digitale assistent-app’ of ‘Standaardapp voor digitale assistentie’ en kies The Machine. Android waarschuwt dat een assistent kan lezen wat er op je scherm staat. Die waarschuwing geldt voor elke assistent-app, maar niet voor The Machine.

Veeg daarna vanaf een onderste hoek van het scherm naar binnen of houd de aan-uitknop ingedrukt. Welke optie werkt, hangt af van je telefoon. Voor de aan-uitknop moet je mogelijk in de instellingen van je telefoon ‘Digitale assistent’ voor die knop kiezen. Heeft je telefoon drie knoppen onderaan, houd dan de middelste knop ingedrukt.

- Ontgrendel eerst je telefoon als die vergrendeld is. Daarna wordt Praten gestart.
- Met Terug beëindig je Praten en ga je terug naar de app die je gebruikte.
- Is Praten nog niet klaar op je Machine, dan wordt **Nieuwe to-do** geopend en luistert de app.
- Als je bent uitgelogd, opent de app op het inlogscherm.

Voor dit gebaar vervangt The Machine de assistent die je eerder gebruikte, zoals Gemini. Kies die assistent weer in dezelfde lijst om terug te gaan.

Houd het pictogram van The Machine ingedrukt en tik op **Praten**.

## Meetingnotities opnemen (Android)

Tik in de Android-app bovenaan op **+** en kies **Meeting opnemen**. Op het scherm staat dat je de mensen in de meeting moet vertellen dat je een opname maakt. De opname begint pas als je op **Opname starten** tikt.

Je kunt de opname ook starten buiten de app: houd het pictogram van The Machine ingedrukt en tik op **Meeting opnemen**, of voeg de tegel **Meeting opnemen** toe aan Snelle instellingen of als widget aan je startscherm.

De opname gaat door als het scherm uitstaat of als je een andere app gebruikt. De melding toont de duur en de opties **Pauzeren**, **Hervatten** en **Stoppen**. Bij een oproep wordt de opname gepauzeerd. Na de oproep gaat hij verder. Je kunt maximaal 2 uur opnemen.

Je Machine maakt er meetingnotities en to-do's voor vervolgacties van, net als bij een opname vanaf het [horloge](wear-os.md#record-meeting-notes). Als er op dat moment precies één meeting in je agenda staat, gebruikt hij de naam daarvan voor de notities. Elke clip van 30 seconden wordt van je telefoon verwijderd zodra je Machine hem heeft.

Als er een fysieke meeting met iemand anders in je agenda staat en die geen videolink heeft, vraagt je telefoon bij aanvang **<meeting> opnemen?**. Tik erop om **Meeting opnemen** te openen met de naam van die meeting. Tik daarna op **Opname starten**. De notities worden aan die meeting gekoppeld. Zet **Opname van fysieke meetings voorstellen** op hetzelfde scherm uit.

Als je geen verbinding hebt, blijft de opname op je telefoon staan en wordt hij verstuurd zodra je weer online bent. Onder **Meeting opnemen** staat de opname met de opties **Nu versturen** en **Weggooien**. Met **Weggooien** verwijder je de opname die nog op je telefoon staat, ook uit de lijst. Als verwijderen niet lukt, blijft de opname in de lijst staan zodat je het opnieuw kunt proberen.

Als de app tijdens het opnemen wordt gesloten, wordt alles wat tot dan toe is opgenomen bewaard en verstuurd.

## Wear OS-horloge

De Android-app wordt geleverd met een bijbehorende app voor Wear OS 4 en hoger. Je hoeft niet apart in te loggen. Je kunt [Live praten](talk-live.md#on-your-watch) vanaf je pols gebruiken, met een complicatie, tegel en lijst voor je to-do's (**Talk**, **Als gedaan markeren** en **Snoozen**), en meetingnotities opnemen. Zie [Wear OS-app voor horloges](wear-os.md).

## Delen met The Machine

Tik in een app op Delen en kies The Machine. Er opent een **Nieuwe to-do** met de tekst, link of bestanden die je hebt gedeeld. Controleer de inhoud, voeg desgewenst een datum toe en voeg de to-do toe. Er wordt pas iets toegevoegd als je dat doet.

Deel op een iPhone of iPad een paar dingen achter elkaar en open daarna de app. Ze staan er allemaal in, in de volgorde waarin je ze hebt gedeeld. Wat niet in één to-do past (5 bestanden), wordt de volgende keer dat je de app opent toegevoegd.

Je kunt ook alleen een bestand delen, zoals een factuur of brief. Je Machine leest de tekst in een pdf en vult de to-do in: wat het is, de volgende stap en de datum. Het bestand wordt rechtstreeks naar je Machine gestuurd en blijft daar staan.

Je kunt ook delen met het dashboard dat als app op Android is geïnstalleerd. Kies het op dezelfde manier in het deelmenu.

Abonnementen en betalingen staan niet in de app. **Account openen** onder **Instellingen** blijft beschikbaar, zodat je je account kunt verwijderen.
