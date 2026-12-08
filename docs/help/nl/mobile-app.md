---
title: De mobiele app
area: getting-started
summary: The Machine als app op iPhone en Android: meldingen voor je to-do's en delen vanuit elke app naar The Machine.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch
translated: c372d7b1e218a420
---
De mobiele app opent je eigen dashboard, ingelogd zoals op het web. Download de app in de [App Store](https://apps.apple.com/app/id6829875215) voor iPhone en iPad, of via [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) voor Android.

De to-do **Haal meer uit The Machine** bovenaan To-do's verwijst ernaar. In de browser op een telefoon opent **Downloaden** de store. Op een telefoon die desktopsites weergeeft, zie je links naar beide stores. Op een computer staat er een QR-code die je met je telefoon scant, plus links naar beide stores.

Op elke telefoon opent [themachine.computer/app](https://themachine.computer/app) de juiste store. Bovenaan **Instellingen**, **Apps** staan links naar beide stores, of alleen naar de store van je telefoon als je een telefoon gebruikt. Op een computer vind je er ook de desktopapp voor Windows, Mac en Linux: zie [De desktopapp](desktop-app.md).

## Koppelen

Op een gehoste Machine logt de app in met je account. Bij een zelfgehoste Machine open je op een computer **Instellingen**, **Apps**: onder de stores staat bij **Niet op het Network?** een code. Installeer de app en scan de code met de camera van je telefoon, of typ het adres dat eronder staat in de app. De app vraagt eerst of je wilt koppelen. De eigen login van je Machine blijft ook gelden.

Als je bij een dienst onder **Koppelingen** op **Inloggen met** tikt (Shortcut, Notion, Slack, Zoom en andere), opent het inlogscherm van je telefoon. Als je daar klaar bent, keer je terug naar de app en verschijnt de nieuwe koppeling vanzelf bij **Koppelingen**.

Als de app je Machine niet kan bereiken, laat hij dat weten en probeert hij het vanzelf opnieuw. Op een Mac opent de app de pagina ook vanzelf opnieuw als het venster na de sluimerstand leeg terugkomt. Een chatbericht dat je aan het typen was, verschijnt dan ook weer. Op een Mac of iPad met toetsenbord laad je de pagina opnieuw met Cmd+R.

## Links openen de app

Op een gehoste Machine opent een link naar je dashboard de app als die op je telefoon staat, bijvoorbeeld **Openen in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks. De betreffende to-do of chat wordt dan geopend.

Andere links naar je dashboard, links naar de Machine van iemand anders en links zonder app openen zoals altijd in de browser. Links naar een zelfgehoste Machine blijven in de browser openen: een app kan alleen adressen claimen waarvoor hij is gebouwd.

## Meldingen

De app vraagt bij de eerste keer openen of je meldingen wilt toestaan. Tik op een melding om te openen waar die over gaat: een to-do verschijnt gemarkeerd in je lijst, de ochtendmelding opent vandaag in de **Agenda**, de teambrief opent To-do's en een Fleet-vraag opent de bijbehorende to-do. De tekst van een to-do gaat nooit via Apple, Google of de dienst van The Machine. Zij sturen alleen een vaste regel door, zoals 'Een to-do vraagt om je aandacht'.

Daarna vraagt de app bij je eigen Machine de titel en volgende stap van de to-do op, zoals 'Sam antwoorden' met 'Stuur Sam: dinsdag om 10:00 komt goed uit'. De ochtendmelding haalt op wat er op je wacht en het tijdstip van je eerste meeting, de teambrief haalt de eerste items op en een Fleet-update haalt op wat er is gebeurd. Als de app je Machine niet kan bereiken, blijft de vaste regel staan. Op Android staat er hoeveel to-do's op je wachten, zoals '2 to-do's vragen om je aandacht'.

Een melding heeft **Snoozen** (tot morgen) en **Als gedaan markeren**, en bij een to-do waar je nog niet aan bent begonnen ook **Doe het**. Ze werken nadat je je telefoon hebt ontgrendeld, zonder dat je de app hoeft te openen. Versturen en laatste stappen openen altijd de app. Er is één melding per to-do: 'Voorbereiden' verandert in 'Klaargezet' en de melding verdwijnt zodra de to-do is afgerond of gesnoozed, hier of ergens anders.

Als een bevestigde stap is uitgevoerd, staat in de melding **Gedaan** en wat er is gebeurd. Die blijft staan tot je bij To-do's op **Begrepen** tikt. Op iPhone kan dat wachten tot je de app de volgende keer opent.

Als **Tekst in meldingen** is uitgeschakeld bij **Instellingen**, **Beveiliging**, blijft de vaste regel staan. Hetzelfde geldt voor een vergrendelscherm dat meldingsinhoud verbergt. Als er niets te tonen is, staat er 'Tik om te openen'. Als je telefoon je Machine niet kan bereiken wanneer een melding binnenkomt, toont hij de details zodra je weer online bent.

Meldingen volgen dezelfde regels als pushmeldingen op het web: wat je per soort hebt ingesteld bij [Meldingen](notifications.md), je [werkuren](work-hours.md) en geen meldingen terwijl je een dashboard gebruikt.

Elke telefoon met de app staat bij **Instellingen**, **Meldingen** als **Telefoon met de app**. Met **Verwijderen** stop je de meldingen op die telefoon. Voor meldingen op een zelfgehoste Machine is The Machine Network nodig. De app werkt ook zonder meldingen.

## Siri

Op iPhone en iPad werkt Siri met The Machine zonder dat je iets hoeft in te stellen. Noem de naam van de app in je verzoek, zoals 'Voeg een to-do toe in The Machine'. Dezelfde opdrachten vind je in de Opdrachten-app.

- 'Voeg een to-do toe', in je eigen woorden.
- 'Wat staat er open met iemand': je openstaande to-do's en beloftes met een persoon of bedrijf.
- 'Wat heb ik beloofd': je openstaande beloftes, met de eerstvolgende deadline bovenaan.
- 'Snooze een to-do' (tot morgen) of 'Markeer een to-do als gedaan'.
- 'Verstuur een concept', per e-mail, chat of in een document: Siri toont en leest voor naar wie het gaat, het onderwerp, het volledige concept en de bijlagen. Daarna vraagt Siri je om bevestiging. Na 10 seconden wordt het verstuurd, maar je kunt het nog **Ongedaan maken** in de chat van de to-do. Als het concept intussen is gewijzigd, leest Siri het nieuwe concept voor en vraagt het opnieuw om bevestiging. Bij Activiteit staat dat het met Siri is goedgekeurd.

Siri werkt alleen als je telefoon ontgrendeld is. Je hebt een Machine met de nieuwste versie nodig.

## Meldingen van je telefoon (Android)

De Android-app kan ook de meldingen van je telefoon doorsturen naar je Machine, zodat berichten uit elke app bij je to-do's terechtkomen. De app legt dit eerst uit en opent daarna de Android-instellingen om toegang tot meldingen toe te staan. Zie [Android-meldingen](android.md).

## Wear OS-horloge

Bij de Android-app hoort een companion-app voor Wear OS 4 en hoger. Je hoeft daarvoor niet apart in te loggen. Je kunt vanaf je pols volledig [Live praten](talk-live.md#on-your-watch), een complicatie en tegel voor je belangrijkste to-do's gebruiken (**Praten**, **Als gedaan markeren** en **Snoozen**) en meetingnotities opnemen. Zie [Wear OS-app voor je horloge](wear-os.md).

## Delen naar The Machine

Tik in een app op Delen en kies The Machine. Er wordt een **Nieuwe to-do** geopend met de tekst, link of bestanden die je hebt gedeeld. Controleer de inhoud, voeg eventueel een datum toe en voeg de to-do toe. Er wordt niets toegevoegd voordat je dat doet.

Alleen een bestand is genoeg, zoals een factuur of brief. Je Machine leest de tekst in een pdf en vult de to-do in: wat het is, de volgende stap en de datum. Het bestand gaat rechtstreeks naar je Machine en blijft daar.

Je kunt ook delen naar het dashboard dat als app op Android is geïnstalleerd: kies het op dezelfde manier in het deelmenu.

Abonnementen en betalingen worden niet getoond in de app. **Account openen** blijft beschikbaar bij **Instellingen**, zodat je je account kunt verwijderen.
