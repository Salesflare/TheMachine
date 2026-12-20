---
title: Wear OS-horloge-app
area: getting-started
summary: Voeg met je stem to-do's toe, krijg direct antwoord, praat met The Machine, neem meetingnotities op en luister de hele dag (een experiment) vanaf een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 122c7cb2dd8ed9dc
---
De Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login van je gekoppelde Android-telefoon. Je hoeft het horloge niet apart te koppelen of erop in te loggen.

Op het horloge worden nooit het adres, de cookies of de inloggegevens van je Machine opgeslagen. Elk verzoek gaat via Google's Wearable Data Layer van het horloge naar de telefoon-app. De telefoon maakt verbinding met je Machine.

## Instellen

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do's komen vanzelf van je telefoon binnen, zonder dat je de telefoon-app hoeft te openen. Tot de eerste to-do's binnenkomen, zie je op het horloge **Bijwerken…**.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's** en de complicatie **To-do's** aan je wijzerplaat toe.

## Met je stem een to-do toevoegen

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft een eigen tegel. Druk erop en zeg wat er moet gebeuren. Het horloge begint meteen te luisteren. Zodra je stopt met praten, voegt je Machine het toe als to-do, net zoals **Nieuwe to-do** dat in de app doet. **Toegevoegd** toont de titel. Een paar minuten lang kun je de to-do met **Ongedaan maken** verwijderen alsof je hem nooit hebt toegevoegd. Wil je liever typen, druk dan op **Toetsenbord**. De eerste keer vraagt het horloge om toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart het horloge de to-do. Die wordt naar je Machine gestuurd zodra je telefoon weer in de buurt is.

## Direct antwoord

Stel The Machine in als de digitale assistent-app van je horloge. Houd de knop ingedrukt en stel je vraag. Een paar veelgestelde vragen krijgen binnen ongeveer een seconde antwoord op basis van de to-do's en meetings die al op je horloge staan, zonder AI-verzoek:

- ‘Wat staat er op mijn lijst?’: het aantal to-do's in **Voor jou** en de eerste drie.
- ‘Wat komt hierna?’: de bovenste to-do in **Voor jou**.
- ‘Is er iets dringend?’: to-do's met deadline vandaag of waarvan de deadline verstreken is.
- ‘Wat is mijn volgende meeting?’: de eerstvolgende meeting binnen 24 uur en het tijdstip.
- ‘Voeg … toe aan mijn lijst’ of ‘Herinner me eraan om …’: voegt een to-do toe, net zoals **To-do toevoegen**.

Het horloge herkent deze vragen in de eigen taal. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te gaan. Alles wat je anders vraagt, start meteen **Praten**. Stel je vraag daar dus opnieuw. Als je dezelfde vragen stelt via **To-do toevoegen**, krijg je antwoord in plaats van dat er een to-do wordt aangemaakt.

## Live praten vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**. Je kunt ook de digitale assistent starten door de knop ingedrukt te houden en iets anders te vragen. Zo start de volledige chat in de zijbalk. Die neemt **Voor jou** stap voor stap met je door, leest concepten voor en past ze aan, snoozet ze, markeert ze als gedaan, voegt to-do's toe, zoekt mensen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt ‘doe het’ en ‘meld een bug’. Lees meer over [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Praten tot je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Praten in de zijbalk duurt maximaal 30 minuten en toont de laatste minuut een aftelling).

Je gebruikt de microfoon en luidspreker van het horloge, of verbonden Bluetooth-oordopjes als die beschikbaar zijn. De audio wordt via je gekoppelde Android-telefoon gestreamd. Praat om te onderbreken. De microfoon van het horloge is alleen ingeschakeld wanneer **Live** actief is en het geluid niet gedempt is. Audio wordt nooit opgeslagen. Dankzij een doorlopende activiteit blijft Praten werken als het scherm uit is. Zeg gedag om te stoppen.

Als de verbinding met je telefoon even wegvalt, toont het horloge **Opnieuw verbinden…** en hervat het hetzelfde gesprek. Als Praten al openstaat op je computer, biedt het horloge **Beëindigen en hier starten** aan.

Versturen met je stem volgt dezelfde regels als op je Machine: het volledige concept wordt hardop voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk ‘ja’ verstuurt het, **Ongedaan maken** telt af op het horlogescherm en via je stem, en te lange concepten wachten tot je het scherm van je telefoon of computer gebruikt.

Concepten worden niet op het horloge getoond en niet als gelezen gemarkeerd. Je kunt ze zelf lezen op je telefoon of computer.

## To-do's om je pols

Voeg de complicatie **To-do's** toe aan je wijzerplaat om te zien hoeveel to-do's er in **Voor jou** staan. Het aantal is hetzelfde als in de app bij **Voor jou**. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de titels van de bovenste 3 to-do's. In de horloge-app staan alle to-do's uit **Voor jou**, in dezelfde volgorde als in de app. Verzoeken vanuit je Fleet en to-do's na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, samenvatting van één regel en deadline te lezen (‘Deadline morgen’, ‘Deadline do’). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Er is geen knop om rechtstreeks vanaf het horloge iets te versturen. Versturen kan alleen via het voorlezen en bevestigen in Praten, of op je telefoon of computer.

Om batterij te sparen, controleert het horloge niet op vaste tijden of er updates zijn. De telefoon stuurt nieuwe to-do's door zodra je Machine een update verstuurt, na een actie en elke 15 minuten zolang er een horloge gekoppeld is, zelfs als de telefoon-app gesloten is. Als je de horloge-app, de tegel of de complicatie opent terwijl de to-do's ouder zijn, vraagt het horloge je telefoon om nieuwe op te halen.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op het horloge of op de tegel **Praten**. Op het scherm staat een herinnering om de mensen in de meeting te vertellen dat de opname aanstaat. De opname begint pas als je op **Opname starten** drukt.

Tijdens de opname toont het horloge een timer die live wordt bijgewerkt, de knoppen **Pauzeren** en **Stoppen**, en een indicator op de wijzerplaat. Je kunt maximaal 2 uur opnemen. Met **Pauzeren** wordt de microfoon uitgeschakeld en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

De audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine zet die om naar tekst, net als bij [spraak invoeren](voice-input.md), koppelt de tekst aan de agenda-meeting waarmee de opname overlapt (alleen als er precies één is) en maakt meetingnotities en follow-up-to-do's. Als er geen overlappende meeting is, worden de notities als je eigen notities opgeslagen.

Zodra de notities klaar zijn, geven je telefoon en horloge **Notities klaar** weer. Een to-do met de naam **Notities van je opname van 14:02** (of **Notities van** gevolgd door de naam van de meeting) bevat de volledige samenvatting. Met **Notities lezen** open je die. Een vervolgstap waar niemand anders mee aan de slag is gegaan, wordt aan jou toegewezen.

Zodra je Machine bevestigt dat een fragment is ontvangen, wordt de audio ervan verwijderd van zowel het horloge als de telefoon. Er wordt niets gedeeld met derden buiten de AI-provider die op je Machine is ingesteld.

## De hele dag luisteren

Dit is een experiment dat standaard uitstaat. Je kunt het zelf inschakelen met `"wear_listen_all_day": true` in je Machine's `config.json`. Het is nergens anders beschikbaar. Daarna staat **De hele dag luisteren** op het hoofdscherm van je horloge.

Terwijl het horloge luistert, staat **De hele dag luisteren** bovenaan het hoofdscherm, met een rode stip. Ook toont de wijzerplaat het pictogram voor een actieve opname. Tik één keer om het luisteren te pauzeren en de microfoon uit te schakelen. Met **Stoppen met luisteren** beëindig je het luisteren.

Het horloge bewaart alleen stemmen: geluid met de toonhoogte van iemand die praat en een toonhoogte die verandert zoals die van een stem. Elk spraakfragment, dat eindigt na een minuut stilte of na 10 minuten, wordt naar je Machine gestuurd. Valt een fragment tijdens een agenda-meeting, dan wordt het aan de notities van die meeting toegevoegd.

De rest wordt stilletjes bewaard als gesprekken. Fragmenten die een paar minuten of minder uit elkaar liggen, worden samengevoegd tot één gesprek met één transcriptie en één set notities. Ze zijn doorzoekbaar en worden toegevoegd aan je Graph en geheugen, net als je andere bronnen. Ze maken geen to-do ‘Notities van je opname’ aan. Alleen een echte vervolgstap wordt een to-do, bijvoorbeeld iets wat je hebt beloofd of wat iemand je heeft gevraagd. Het gesprek is dan de bron.

Stilte, geluid zoals geritsel, voetstappen of verkeer, een constant gezoem zoals van een ventilator of koelkast en korte geluiden verlaten het horloge nooit. Dat geldt ook voor fragmenten met slechts een beetje stemgeluid. Zodra je Machine een fragment heeft, wordt de audio ervan van het horloge en de telefoon verwijderd.

Na een app-update, een herstart van het horloge of wanneer het horloge stopt om geheugen te sparen, staat Android niet toe dat een app de microfoon zelf weer inschakelt. Op de wijzerplaat en bij meldingen toont het horloge dan **Luisteren gestopt na een update** (of na een herstart). Tik één keer om weer te luisteren. Als je het luisteren zelf hebt gepauzeerd of gestopt, blijft dat zo en wordt er niets getoond.

Een ingeschakelde microfoon kost batterij. Daarom luistert het horloge in stilte alleen korte momenten: elke 2,5 seconden een halve seconde, met de microfoon tussendoor uit. Zodra het geluid hoort dat een stem kan zijn, blijft de microfoon aan tot het spraakfragment eindigt. Daardoor wordt meestal ongeveer de eerste seconde van een gesprek gemist, en soms een paar seconden. Korte opmerkingen werden sowieso niet bewaard.

De microfoon wordt ook automatisch uitgeschakeld als het horloge niet om je pols zit, in bedtijdmodus staat of in theatermodus staat. Het hoofdscherm toont dan **Niet om de pols: microfoon uit** of **Bedtijd: microfoon uit**. Zodra het horloge weer om je pols zit, wordt het luisteren automatisch hervat. Niet elk horloge laat apps weten wanneer het wordt afgedaan.

Om minder data te versturen, comprimeert het horloge de audio tot ongeveer een tiende van de oorspronkelijke grootte (met een bijgewerkte telefoon-app). Het verstuurt de audio om de paar minuten in batches in plaats van elke 30 seconden, of meteen als het horloge wordt opgeladen. Daarom zijn de notities een paar minuten later klaar.

Onder **Stoppen met luisteren** toont het horloge na 15 minuten het batterijverbruik per uur. Daarna toont het hoeveel batterij er was toen het luisteren begon en hoeveel er nu over is. De tijd aan de oplader telt niet mee. De meting begint opnieuw zodra je het horloge van de oplader haalt. Nadat je stopt, blijft de laatste meting staan. Vertel de mensen om je heen wanneer het luisteren aanstaat.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont het horloge **Telefoon niet verbonden**. Live **Praten** heeft je telefoon nodig en start pas zodra de verbinding is hersteld. Acties zoals **To-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingfragmenten blijven privé in de wachtrij op het horloge staan. Ze worden automatisch verstuurd zodra je telefoon weer verbinding maakt. Als je Machine niet bereikbaar is, blijven ze in de wachtrij staan en wordt het opnieuw geprobeerd.

Een opname die nog niet verstuurd is, wordt nooit automatisch verwijderd. Onder **Meeting opnemen** staat de opname met **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Als je telefoon nu is ingelogd op een andere Machine, verwijdert het horloge de items en laat het dat weten. Het verstuurt ze niet naar die andere Machine.
