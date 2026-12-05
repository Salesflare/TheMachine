---
title: De mobiele app
area: getting-started
summary: The Machine als app op iPhone en Android: meldingen voor je to-do's en delen vanuit elke app naar The Machine.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice
translated: e02b9483d5dca2b5
---
De mobiele app opent je eigen dashboard, ingelogd met hetzelfde account als op het web. Download de app in de [App Store](https://apps.apple.com/app/id6829875215) voor iPhone en iPad, of op [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) voor Android.

De to-do **Haal meer uit The Machine** bovenaan bij To-do's raadt de app aan. In de browser op een telefoon opent **Downloaden** de store. Op een telefoon die desktopwebsites toont, zie je links naar beide stores. Op een computer zie je een QR-code die je met je telefoon kunt scannen, en links naar beide stores.

Op elke telefoon opent [themachine.computer/app](https://themachine.computer/app) de juiste store. Bij **Instellingen** > **Apps** staan bovenaan links naar beide stores, of op een telefoon alleen naar de store voor jouw telefoon. Op een computer staat daar ook de desktopapp voor Windows, Mac en Linux: zie [De desktopapp](desktop-app.md).

## Koppelen

Op een gehoste Machine log je in de app in met je account. Bij een zelfgehoste Machine open je op een computer **Instellingen** > **Apps**. Onder de stores staat **Niet op het Network?** met een code. Installeer de app en scan de code met de camera van je telefoon, of typ het adres eronder in de app. De app vraagt om bevestiging voordat hij koppelt. Je logt nog steeds in op je Machine met je eigen inloggegevens.

Als je **Inloggen met** een dienst kiest bij **Koppelingen** (Shortcut, Notion, Slack, Zoom en andere), opent het inlogscherm van die dienst op je telefoon. Daarna kom je terug in de app en staat de nieuwe koppeling vanzelf bij **Koppelingen**.

Als de app je Machine niet kan bereiken, meldt hij dat en probeert hij het vanzelf opnieuw. Op een Mac opent de app de pagina ook opnieuw als het venster na de sluimerstand leeg terugkomt. Een chatbericht dat je aan het typen was, staat er dan ook weer. Op een Mac of iPad met toetsenbord laad je de pagina opnieuw met Cmd+R.

## Links openen de app

Op een gehoste Machine opent een link naar je dashboard in de app als je die op je telefoon opent. Dat geldt bijvoorbeeld voor **Openen in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks. De link opent de betreffende to-do of de chat erbij.

Andere links naar je dashboard, links naar de Machine van iemand anders en links waarvoor de app niet is geopend, openen zoals altijd in de browser. Links naar een zelfgehoste Machine blijven in de browser openen: een app kan alleen adressen overnemen waarvoor hij is gemaakt.

## Meldingen

De app vraagt toestemming voor meldingen wanneer je hem voor het eerst opent. Tik op een melding om te openen waar die over gaat: een to-do verschijnt uitgelicht in je lijst, de ochtendmelding opent vandaag in de **Agenda**, de teambrief opent To-do's en een Fleet-vraag opent de bijbehorende to-do. De tekst van een to-do wordt niet via Apple, Google of de dienst van The Machine verstuurd. Zij versturen alleen een vaste tekst, zoals "Een to-do heeft je nodig".

Daarna vraagt de app de titel en volgende stap van de to-do op bij je eigen Machine, bijvoorbeeld "Antwoord Sam" met "Stuur Sam: dinsdag om 10.00 uur komt goed". De ochtendmelding toont wat er op je wacht en het tijdstip van je eerste meeting, de teambrief de eerste items en een Fleet-update wat er is gebeurd. Als de app je Machine niet kan bereiken, blijft de vaste tekst staan. Op Android staat erbij hoeveel to-do's op je wachten, bijvoorbeeld "2 to-do's hebben je nodig".

Een melding heeft **Snoozen** (tot morgen) en **Als gedaan markeren**, en **Doe het** voor een to-do waar je nog niet aan bent begonnen. Die acties werken nadat je je telefoon hebt ontgrendeld, zonder dat je de app hoeft te openen. Versturen en de laatste stappen openen altijd de app. Er is één melding per to-do: "Wordt klaargezet" verandert in "Klaargezet" en de melding verdwijnt zodra de to-do is afgerond of gesnoozed, hier of ergens anders.

Als een stap die je hebt bevestigd is uitgevoerd, toont de melding **Gedaan** en wat er is gebeurd. Dat blijft staan totdat je bij To-do's op **Begrepen** tikt. Op iPhone kan dat wachten tot je de app de volgende keer opent.

Als **Tekst in meldingen** bij **Instellingen** > **Beveiliging** uitstaat, blijft de vaste tekst staan. Dat geldt ook als je vergrendelscherm de inhoud van meldingen verbergt. Als er niets te tonen is, staat er "Tik om te openen". Als je telefoon je Machine niet kan bereiken wanneer er een melding binnenkomt, toont hij de details zodra hij weer online is.

Voor meldingen gelden dezelfde regels als voor pushmeldingen op het web: wat je per soort hebt gekozen bij [Meldingen](notifications.md), je [werkuren](work-hours.md) en geen meldingen wanneer je een dashboard gebruikt.

Elke telefoon met de app staat bij **Instellingen** > **Meldingen** als **Telefoon met de app**. Met **Verwijderen** zet je de meldingen voor die telefoon uit. Een zelfgehoste Machine heeft The Machine Network nodig voor meldingen. De app werkt ook zonder.

## Siri

Op iPhone en iPad werkt Siri met The Machine zonder dat je iets hoeft in te stellen. Noem de app in je verzoek, bijvoorbeeld "Voeg een to-do toe in The Machine". Dezelfde opdrachten staan in de Opdrachten-app.

- "Voeg een to-do toe", in je eigen woorden.
- "Wat staat er open met iemand": je open to-do's en beloftes met een persoon of bedrijf.
- "Wat heb ik beloofd": je open beloftes, met de eerstvolgende deadline bovenaan.
- "Snooze een to-do" (tot morgen) of "Markeer een to-do als gedaan".
- "Verstuur een concept" via e-mail, chat of in een document: Siri toont en leest voor aan wie het wordt verstuurd, het onderwerp, het hele concept en de bijlagen, en vraagt je daarna om bevestiging. Na 10 seconden wordt het verstuurd, dus je kunt in de chat van de to-do nog op **Ongedaan maken** tikken. Als het concept intussen is gewijzigd, leest Siri de nieuwe versie voor en vraagt hij opnieuw om bevestiging. Bij Activiteit staat dat het met Siri is goedgekeurd.

Siri werkt alleen als je telefoon ontgrendeld is. Je Machine moet de nieuwste versie hebben.

## Meldingen van je telefoon (Android)

De Android-app kan ook meldingen van je telefoon naar je Machine doorsturen, zodat berichten uit elke app bij je to-do's terechtkomen. De app legt eerst uit hoe dat werkt en opent daarna de Android-instellingen om toegang tot meldingen toe te staan. Zie [Android-meldingen](android.md).

## Delen naar The Machine

Tik in een app op Delen en kies The Machine. Er opent een **Nieuwe to-do** met de tekst, link of bestanden die je hebt gedeeld. Controleer de to-do, voeg eventueel een datum toe en voeg hem toe. Er wordt niets toegevoegd voordat je dat doet.

Je kunt ook alleen een bestand delen, zoals een factuur of brief. Je Machine leest de tekst in een PDF en vult de to-do in: wat het is, de volgende stap en de datum. Het bestand gaat rechtstreeks naar je Machine en blijft daar.

Je kunt ook iets delen naar het dashboard dat als app op Android is geïnstalleerd. Kies het op dezelfde manier in het deelmenu.

Abonnementen en facturering worden niet in de app getoond. **Account openen** blijft beschikbaar bij **Instellingen**, zodat je je account kunt verwijderen.
