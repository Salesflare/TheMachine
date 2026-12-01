---
title: De mobiele app
area: getting-started
summary: The Machine als app op iPhone en Android: meldingen voor je to-do's en delen vanuit elke app met The Machine.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice
translated: aaa455a08eb6dd9d
---
De mobiele app opent je eigen dashboard, ingelogd zoals op het web. Download de app in de [App Store](https://apps.apple.com/app/id6829875215) voor iPhone en iPad, of op [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) voor Android.

De to-do **Haal meer uit The Machine** bovenaan bij To-do's verwijst naar de app. In de browser op een telefoon opent **Downloaden** de appstore. Op een telefoon die desktopsites toont, zie je links naar beide appstores. Op een computer zie je een QR-code die je met je telefoon kunt scannen en links naar beide appstores.

Op elke telefoon opent [themachine.computer/app](https://themachine.computer/app) de juiste appstore. Bij **Instellingen**, **Apps** staan beide appstores bovenaan, of alleen de appstore van je telefoon als je op een telefoon zit. Op een computer staat hier ook de desktopapp voor Windows, Mac en Linux: zie [De desktopapp](desktop-app.md).

## Koppelen

Op een gehoste Machine logt de app in met je account. Open op een computer **Instellingen**, **Apps** als je Machine zelfgehost is. Onder de appstores vind je **Niet op het Network?**, met een code. Installeer de app en scan de code met de camera van je telefoon, of typ het adres eronder in de app. De app vraagt eerst om toestemming om te koppelen. Je Machine blijft om je eigen login vragen.

Met **Inloggen met** een dienst bij **Koppelingen** (Shortcut, Notion, Slack, Zoom en andere) open je het inlogscherm van die dienst op je telefoon. Als je daar klaar bent, ga je terug naar de app. De nieuwe koppeling staat dan vanzelf bij **Koppelingen**.

Als de app je Machine niet kan bereiken, laat hij dat weten en probeert hij het vanzelf opnieuw. Op een Mac opent de app de pagina ook vanzelf opnieuw als het venster na de sluimerstand leeg terugkomt. Een chatbericht dat je aan het typen was, staat er dan ook weer. Op een Mac of iPad met toetsenbord laad je de pagina opnieuw met Cmd+R.

## Meldingen

De app vraagt bij de eerste keer openen of meldingen zijn toegestaan. Tik op een melding om te zien waar die over gaat: een to-do wordt gemarkeerd in je lijst, de ochtendmelding opent vandaag in **Agenda**, de teambrief opent To-do's en een vraag van Fleet opent de bijbehorende to-do. De tekst van een to-do gaat nooit via Apple, Google of de dienst van The Machine. Zij geven alleen een vaste melding door, zoals ‘Een to-do wacht op je’.

Daarna vraagt de app de titel en volgende stap van de to-do op bij je eigen Machine, bijvoorbeeld ‘Sam antwoorden’ met ‘Stuur Sam: dinsdag om 10.00 uur komt goed’. De ochtendmelding bevat wat er op je wacht en het tijdstip van je eerste meeting, de teambrief de eerste items en een Fleet-update wat er is gebeurd. Als de app je Machine niet kan bereiken, blijft de vaste melding staan. Op Android staat erbij hoeveel to-do's op je wachten, bijvoorbeeld ‘2 to-do's wachten op je’.

Een melding heeft de acties **Snoozen** (tot morgen) en **Als gedaan markeren**, plus **Doe het** voor een to-do waar je nog niet aan bent begonnen. Je kunt ze gebruiken nadat je je telefoon hebt ontgrendeld, zonder de app te openen. Versturen en de laatste stappen openen altijd de app. Er is één melding per to-do: ‘Wordt voorbereid’ verandert in ‘Klaargezet’. De melding verdwijnt zodra de to-do is afgerond of gesnoozed, in de app of ergens anders.

Als een stap die je hebt bevestigd is uitgevoerd, vermeldt de melding **Gedaan** en wat er is gebeurd. Die blijft staan totdat je bij To-do's op **Begrepen** tikt. Op iPhone kan dat wachten tot je de app de volgende keer opent.

Als **Tekst in meldingen** uitstaat bij **Instellingen**, **Beveiliging**, blijft de vaste melding staan. Hetzelfde geldt als je vergrendelscherm de inhoud van meldingen verbergt. Als er niets getoond mag worden, staat er ‘Tik om te openen’. Als je telefoon je Machine niet kan bereiken wanneer er een melding binnenkomt, zie je de details zodra je telefoon weer online is.

Ze volgen dezelfde regels als pushmeldingen op het web: wat je per type hebt gekozen bij [Meldingen](notifications.md), je [werkuren](work-hours.md) en geen meldingen zolang je een dashboard gebruikt.

Elke telefoon met de app staat bij **Instellingen**, **Meldingen** als **Telefoon met de app**. Met **Verwijderen** stop je de meldingen op die telefoon. Een zelfgehoste Machine heeft The Machine Network nodig voor meldingen. De app werkt ook zonder.

## Siri

Op iPhone en iPad werkt Siri met The Machine zonder dat je iets hoeft in te stellen. Noem de naam van de app in je verzoek, bijvoorbeeld ‘Voeg een to-do toe in The Machine’. Dezelfde opdrachten staan in de Opdrachten-app.

- ‘Voeg een to-do toe’, in je eigen woorden.
- ‘Wat staat er open bij iemand’: je openstaande to-do's en beloftes aan een persoon of bedrijf.
- ‘Wat heb ik beloofd’: je openstaande beloftes, met de eerstvolgende deadline bovenaan.
- ‘Snooze een to-do’ (tot morgen) of ‘Markeer een to-do als gedaan’.
- ‘Verstuur een concept’ via e-mail, chat of in een document: Siri laat zien en leest voor naar wie het gaat, het onderwerp, het volledige concept en de bijlagen. Daarna vraagt Siri je om bevestiging. Het wordt na 10 seconden verstuurd, dus je kunt in de chat van de to-do nog op **Ongedaan maken** tikken. Als het concept ondertussen is gewijzigd, leest Siri de nieuwe versie voor en vraagt Siri opnieuw om bevestiging. Bij Activiteit staat dat je het via Siri hebt goedgekeurd.

Siri werkt alleen als je telefoon ontgrendeld is. Je hebt een Machine met de nieuwste versie nodig.

## Meldingen van je telefoon (Android)

De Android-app kan ook meldingen van je telefoon doorsturen naar je Machine, zodat berichten uit elke app bij je to-do's terechtkomen. De app legt dit eerst uit en opent daarna de Android-instellingen om toegang tot meldingen toe te staan. Zie [Android-meldingen](android.md).

## Delen met The Machine

Tik in een app op **Delen** en kies The Machine. Er wordt een **Nieuwe to-do** geopend met de tekst, link of bestanden die je hebt gedeeld. Controleer de inhoud, voeg eventueel een datum toe en voeg de to-do toe. Er wordt pas iets toegevoegd als je dat doet.

Alleen een bestand is ook genoeg, bijvoorbeeld een factuur of brief. Je Machine leest de tekst in een PDF en vult de to-do in: wat het is, de volgende stap en de datum. Het bestand gaat rechtstreeks naar je Machine en blijft daar.

Je kunt ook delen naar het dashboard dat als app op Android is geïnstalleerd. Kies het op dezelfde manier in het deelmenu.

Abonnementen en betalingen zijn niet zichtbaar in de app. **Account openen** bij **Instellingen** blijft beschikbaar om je account te verwijderen.
