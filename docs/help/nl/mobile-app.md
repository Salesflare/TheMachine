---
title: De mobiele app
area: getting-started
summary: The Machine als app op iPhone en Android: meldingen voor je to-do's en delen met The Machine vanuit elke app.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice
translated: 3c7e0bfcc2f0c290
---
De mobiele app opent je eigen dashboard, ingelogd zoals op het web. Download de app in de [App Store](https://apps.apple.com/app/id6829875215) voor iPhone en iPad, of op [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) voor Android.

De to-do **Haal meer uit The Machine** bovenaan bij To-do's stelt de app voor. In de browser op een telefoon opent **Downloaden** de appwinkel. Op een telefoon die desktopsites weergeeft, zie je links naar beide appwinkels. Op een computer zie je een QR-code die je met je telefoon kunt scannen, en links naar beide appwinkels.

Op elke telefoon opent [themachine.computer/app](https://themachine.computer/app) de juiste appwinkel. Bovenaan bij **Instellingen**, **Apps** vind je links naar beide appwinkels, of alleen naar de appwinkel van je telefoon als je op een telefoon zit. Op een computer vind je er ook de desktopapp voor Windows, Mac en Linux: zie [De desktopapp](desktop-app.md).

## Koppelen

Op een gehoste Machine logt de app in met je account. Bij een zelfgehoste Machine open je op een computer **Instellingen**, **Apps**. Onder de appwinkels vind je **Niet op het Network?** met een code. Installeer de app en scan de code met de camera van je telefoon, of typ het adres eronder in de app. De app vraagt eerst of je wilt koppelen. De gewone login van je Machine blijft ook nodig.

Met **Inloggen met** een dienst onder **Koppelingen** (Shortcut, Notion, Slack, Zoom en andere) open je het inlogscherm van je telefoon. Zodra je klaar bent, keer je terug naar de app. De nieuwe koppeling verschijnt vanzelf onder **Koppelingen**.

Als de app je Machine niet kan bereiken, krijg je dat te zien en probeert hij het vanzelf opnieuw. Op een Mac opent de app de pagina ook vanzelf opnieuw als het venster na de slaapstand leeg terugkomt. Een chatbericht dat je aan het typen was, staat er dan ook weer. Op een Mac of iPad met toetsenbord laad je de pagina opnieuw met Cmd+R.

## Meldingen

De app vraagt bij de eerste keer openen of meldingen zijn toegestaan. Tik op een melding om te zien waar die over gaat: een to-do wordt gemarkeerd in je lijst, de ochtendmelding opent vandaag in de **Agenda**, de teambrief opent To-do's en een Fleet-vraag opent de bijbehorende to-do. De tekst van een to-do gaat niet via Apple, Google of de dienst van The Machine. Die versturen alleen een vaste regel, zoals "Een to-do heeft je nodig".

Vervolgens vraagt de app de titel en volgende stap van de to-do op bij je eigen Machine, zoals "Sam antwoorden" met "Stuur Sam: dinsdag om 10.00 uur komt goed". De ochtendmelding haalt op wat er op je wacht en het tijdstip van je eerste meeting. De teambrief haalt de eerste items op en een Fleet-update wat er is gebeurd. Als de app je Machine niet kan bereiken, blijft de vaste regel staan. Op Android zie je hoeveel to-do's er wachten, bijvoorbeeld "Je hebt 2 to-do's".

Een melding heeft de opties **Snoozen** (tot morgen) en **Als gedaan markeren**, en **Doe het** voor een to-do waar je nog niet aan begonnen bent. Ze werken zodra je je telefoon ontgrendelt, zonder dat je de app hoeft te openen. Versturen en de laatste stappen openen altijd de app. Er is één melding per to-do: "Wordt klaargezet" verandert in "Klaargezet" en de melding verdwijnt zodra de to-do is afgerond of gesnoozed, hier of ergens anders.

Als een bevestigde stap is uitgevoerd, toont de melding **Gedaan** en wat er is gebeurd. Dat blijft zo totdat je bij To-do's op **Begrepen** tikt. Op iPhone kan dat wachten tot je de app de volgende keer opent.

Als **Tekst in meldingen** is uitgeschakeld onder **Instellingen**, **Beveiliging**, blijft de vaste regel staan. Dat geldt ook voor een vergrendelscherm dat de inhoud van meldingen verbergt. Als er niets kan worden weergegeven, staat er "Tik om te openen". Als je telefoon je Machine niet kan bereiken wanneer een melding binnenkomt, worden de details getoond zodra je weer online bent.

Ze volgen dezelfde regels als pushmeldingen op het web: wat je per soort hebt ingesteld bij [Meldingen](notifications.md), je [werkuren](work-hours.md) en geen meldingen wanneer je een dashboard gebruikt.

Elke telefoon met de app staat onder **Instellingen**, **Meldingen** als **Telefoon met de app**. Met **Verwijderen** stop je de meldingen op die telefoon. Een zelfgehoste Machine heeft The Machine Network nodig voor meldingen. De app werkt ook zonder.

## Siri

Op iPhone en iPad werkt Siri met The Machine zonder dat je iets hoeft in te stellen. Noem de app in je verzoek, bijvoorbeeld "Voeg een to-do toe in The Machine". Dezelfde opdrachten vind je in de Opdrachten-app.

- "Voeg een to-do toe", in je eigen woorden.
- "Wat staat er open bij iemand": je openstaande to-do's en beloftes met een persoon of bedrijf.
- "Wat heb ik beloofd": je openstaande beloftes, met de vroegste deadline bovenaan.
- "Snooze een to-do" (tot morgen) of "Markeer een to-do als gedaan".
- "Verstuur een concept" via e-mail, chat of in een document: Siri toont en leest voor aan wie het wordt verstuurd, het onderwerp, het hele concept en de bijlagen. Daarna vraagt Siri om bevestiging. Na 10 seconden wordt het verstuurd, dus je kunt het nog **Ongedaan maken** in de chat van de to-do. Als het concept intussen is gewijzigd, leest Siri de nieuwe versie voor en vraagt opnieuw om bevestiging. Bij Activiteit staat dat het met Siri is goedgekeurd.

Siri werkt alleen als je telefoon ontgrendeld is. Je hebt een Machine met de nieuwste versie nodig.

## Delen met The Machine

Tik in een app op Delen en kies The Machine. Er opent een **Nieuwe to-do** met de tekst, link of bestanden die je hebt gedeeld. Controleer de inhoud, voeg eventueel een datum toe en voeg de to-do toe. Er wordt pas iets toegevoegd als je dat doet.

Alleen een bestand is ook genoeg, bijvoorbeeld een factuur of brief. Je Machine leest de tekst in een pdf en vult de to-do in: wat het is, de volgende stap en de datum. Het bestand gaat rechtstreeks naar je Machine en blijft daar.

Je kunt ook dingen delen met het dashboard dat op Android als app is geïnstalleerd: kies het op dezelfde manier in het deelmenu.

Abonnementen en facturering worden niet in de app weergegeven. Onder **Instellingen** blijft **Account openen** beschikbaar, zodat je je account kunt verwijderen.
