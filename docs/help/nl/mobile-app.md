---
title: De mobiele app
area: getting-started
summary: The Machine als app op iPhone en Android: meldingen voor je to-do's en delen met The Machine vanuit elke app.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch
translated: 889ad986b1f8da56
---
In de mobiele app zie je je eigen dashboard, ingelogd zoals op het web. Download de app in de [App Store](https://apps.apple.com/app/id6829875215) voor iPhone en iPad, of op [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) voor Android.

De to-do **Haal meer uit The Machine** bovenaan bij To-do's verwijst naar de app. Open je de website in de browser op je telefoon, dan opent **Downloaden** de juiste appwinkel. Staat je telefoon ingesteld op desktopwebsites, dan zie je links naar beide appwinkels. Op een computer zie je een QR-code die je met je telefoon kunt scannen, plus links naar beide appwinkels.

Op elke telefoon opent [themachine.computer/app](https://themachine.computer/app) de juiste appwinkel. Bovenaan vind je beide appwinkels in **Instellingen**, **Apps**, of alleen de appwinkel voor je telefoon als je die op een telefoon opent. Op een computer vind je er ook de desktopapp voor Windows, Mac en Linux: zie [De desktopapp](desktop-app.md).

## De app koppelen

Op een gehoste Machine logt de app in met je account. Open je een zelfgehoste Machine, ga dan op een computer naar **Instellingen**, **Apps**. Onder de appwinkels toont **Niet op het Network?** een code. Installeer de app en scan de code met de camera van je telefoon, of typ het adres eronder in de app. De app vraagt je eerst om toestemming om te koppelen. De gewone login voor je Machine blijft ook gelden.

Met **Inloggen met** een dienst onder **Koppelingen** (Shortcut, Notion, Slack, Zoom en andere) open je het inlogscherm op je telefoon. Als je klaar bent, kom je terug in de app en verschijnt de nieuwe koppeling vanzelf onder **Koppelingen**.

Als de app je Machine niet kan bereiken, laat hij dat weten en probeert het vanzelf opnieuw. Op een Mac laadt de app de pagina ook vanzelf opnieuw als het venster na de sluimerstand leeg blijft. Een chatbericht dat je aan het typen was, verschijnt dan ook weer. Op een Mac of iPad met toetsenbord laad je de pagina opnieuw met Cmd+R.

## Links openen in de app

Op een gehoste Machine opent een link naar je dashboard in de app als je die op je telefoon opent. Dat geldt bijvoorbeeld voor **Openen in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks. De link opent de betreffende to-do of de chat erbij.

Andere links naar je dashboard, links naar de Machine van iemand anders en links die je opent als de app niet actief is, openen zoals altijd in de browser. Links naar een zelfgehoste Machine blijven in de browser openen: een app kan alleen adressen claimen waarvoor hij is gebouwd.

## Meldingen

De eerste keer dat je de app opent, vraagt hij of je meldingen wilt toestaan. Tik op een melding om te zien waar die over gaat: een to-do wordt gemarkeerd in je lijst, de ochtendmelding opent vandaag in de **Agenda**, de teambrief opent To-do's en een vraag van Fleet opent de bijbehorende to-do. De tekst van een to-do wordt niet gedeeld met Apple, Google of de dienst van The Machine. Zij bezorgen alleen een vaste melding, zoals ‘Een to-do wacht op je’.

De app vraagt daarna bij je eigen Machine om de titel en volgende stap van de to-do, zoals ‘Sam antwoorden’ met ‘Stuur Sam: dinsdag om 10.00 uur komt goed uit’. De ochtendmelding toont wat er op je wacht en het tijdstip van je eerste meeting, de teambrief de eerste punten en een Fleet-update wat er is gebeurd. Als de app je Machine niet kan bereiken, blijft de vaste melding staan. Op Android staat erbij hoeveel to-do's op je wachten, zoals ‘2 to-do's wachten op je’.

Een melding heeft de opties **Snooze** (tot morgen) en **Als gedaan markeren**, en **Doe het** voor een to-do waar je nog niet aan bent begonnen. Je kunt die gebruiken nadat je je telefoon hebt ontgrendeld, zonder de app te openen. Versturen en de laatste stappen openen altijd de app. Je krijgt één melding per to-do: ‘Wordt voorbereid’ verandert in ‘Klaargezet’. De melding verdwijnt zodra de to-do is afgerond of gesnoozed, in de app of ergens anders.

Als een stap die je hebt bevestigd is uitgevoerd, toont de melding **Gedaan** en wat er is gebeurd. Die blijft staan tot je bij To-do's op **Begrepen** tikt. Op iPhone kan dat wachten tot je de app de volgende keer opent.

Als **Tekst in meldingen** uitstaat onder **Instellingen**, **Beveiliging**, blijft de vaste melding staan. Hetzelfde geldt als je vergrendelscherm de inhoud van meldingen verbergt. Als er niets te tonen is, staat er ‘Tik om te openen’. Als je telefoon je Machine niet kan bereiken wanneer een melding binnenkomt, toont hij de details zodra hij weer online is.

Meldingen volgen dezelfde regels als pushmeldingen op het web: wat je per soort hebt ingesteld onder [Meldingen](notifications.md), je [werkuren](work-hours.md) en geen meldingen terwijl je een dashboard gebruikt.

Elke telefoon met de app staat onder **Instellingen**, **Meldingen** als **Telefoon met de app**. Met **Verwijderen** stop je de meldingen op die telefoon. Een zelfgehoste Machine heeft The Machine Network nodig om meldingen te versturen. De app werkt ook zonder.

## Siri

Siri werkt op iPhone en iPad met The Machine, zonder dat je iets hoeft in te stellen. Noem de naam van de app in je verzoek, bijvoorbeeld ‘Voeg een to-do toe in The Machine’. Je vindt dezelfde opdrachten ook in de Opdrachten-app.

- ‘Voeg een to-do toe’, in je eigen woorden.
- ‘Wat staat er nog open met iemand’: je openstaande to-do's en beloftes met een persoon of bedrijf.
- ‘Wat heb ik beloofd’: je openstaande beloftes, met de eerstvolgende deadline bovenaan.
- ‘Snooze een to-do’ (tot morgen) of ‘Markeer een to-do als gedaan’.
- ‘Verstuur een concept’, per e-mail, in een chat of in een document: Siri toont en leest voor aan wie het wordt gestuurd, het onderwerp, het hele concept en de bijlagen. Daarna vraagt Siri je om bevestiging. Het concept wordt na 10 seconden verstuurd, dus je kunt het nog **Ongedaan maken** in de chat bij de to-do. Is het concept intussen gewijzigd, dan leest Siri de nieuwe versie voor en vraagt het opnieuw om bevestiging. Bij Activiteit staat dat je het met Siri hebt goedgekeurd.

Siri werkt alleen als je telefoon ontgrendeld is. Je hebt een Machine met de nieuwste versie nodig.

## Meldingen op je telefoon (Android)

De Android-app kan ook de meldingen van je telefoon naar je Machine sturen, zodat berichten uit elke app bij je to-do's terechtkomen. Eerst legt de app uit hoe dit werkt. Daarna opent hij de Android-instellingen om toegang tot meldingen toe te staan. Zie [Android-meldingen](android.md).

## Wear OS-horloge

De Android-app bevat ook een bijbehorende app voor Wear OS 4 en hoger. Je hoeft daarvoor niet apart in te loggen. Je kunt vanaf je pols volledig [Live praten](talk-live.md#on-your-watch), een complicatie en tegel gebruiken, je to-do's bekijken en **Praten**, **Als gedaan markeren** en **Snooze** kiezen. Je kunt er ook meetingnotities mee opnemen. Zie [Wear OS-app voor je horloge](wear-os.md).

## Delen met The Machine

Tik in een app op Delen en kies The Machine. Er wordt een **Nieuwe to-do** geopend met de tekst, link of bestanden die je hebt gedeeld. Controleer de inhoud, voeg eventueel een datum toe en voeg de to-do toe. Er wordt pas iets toegevoegd als je dat doet.

Je kunt ook alleen een bestand delen, zoals een factuur of brief. Je Machine leest de tekst uit een pdf en vult de to-do aan: wat het document is, wat de volgende stap is en de datum. Het bestand gaat rechtstreeks naar je Machine en blijft daar.

Je kunt ook iets delen met het dashboard dat op Android als app is geïnstalleerd. Kies het op dezelfde manier in het deelmenu.

Je abonnement en facturering worden niet in de app getoond. **Account openen** onder **Instellingen** blijft beschikbaar, zodat je je account kunt verwijderen.
