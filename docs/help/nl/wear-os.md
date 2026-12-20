---
title: Wear OS-app voor je horloge
area: getting-started
summary: Voeg met je stem to-do's toe, krijg direct antwoord, praat met The Machine, neem meetingnotities op en luister de hele dag (experiment) vanaf een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: bba8e55fd4e6ab49
---
De Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app werkt via de bestaande login op je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of erop in te loggen.

Je horloge bewaart nooit het adres, de cookies of de inloggegevens van je Machine. Elk verzoek gaat van je horloge via Google's Wearable Data Layer naar de telefoonapp. Je telefoon maakt verbinding met je Machine.

## Installeren

1. Installeer The Machine vanuit Google Play op je Android-telefoon en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do's verschijnen vanzelf op je horloge, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do's binnenkomen, staat er **Bijwerken…** op je horloge.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's** en de complicatie **To-do's** aan je wijzerplaat toe.

## Met je stem een to-do toevoegen

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft een eigen tegel. Druk erop en zeg wat er moet gebeuren. Je horloge luistert meteen. Zodra je stopt met praten, voegt je Machine het toe als to-do, net als bij **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Je kunt de to-do een paar minuten lang verwijderen met **Ongedaan maken**, alsof je hem nooit had toegevoegd. Wil je liever typen? Druk dan op **Toetsenbord**. De eerste keer vraagt je horloge om toegang tot de microfoon.

Is je telefoon niet in de buurt, dan bewaart je horloge de to-do. Zodra je telefoon weer in de buurt is, stuurt het horloge hem naar je Machine.

## Direct antwoord

Stel The Machine in als de digitale assistent-app van je horloge voor lang indrukken. Houd de knop ingedrukt en stel je vraag. Een paar veelgestelde vragen worden in ongeveer een seconde beantwoord op basis van de to-do's en meetings die al op je horloge staan, zonder AI-verzoek:

- 'Wat staat er op mijn lijst?': hoeveel to-do's er in **Voor jou** staan en de eerste drie.
- 'Wat is de volgende?': de bovenste to-do in **Voor jou**.
- 'Is er iets dringends?': to-do's met een deadline vandaag of een verstreken deadline.
- 'Wat is mijn volgende meeting?': de eerstvolgende meeting in de komende 24 uur en wanneer die is.
- 'Voeg … toe aan mijn lijst' of 'Herinner me eraan om …': voegt een to-do toe, net als **To-do toevoegen**.

Je horloge herkent deze vragen in de taal die erop is ingesteld. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te gaan. Alles wat je anders vraagt, opent meteen **Praten**. Stel je vraag daar opnieuw. Als je dezelfde vragen stelt via **To-do toevoegen**, krijg je antwoord in plaats van dat er een to-do wordt gemaakt.

## Praat live vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel de digitale assistent voor lang indrukken een andere vraag om de volledige zijbalkfunctie Praten te starten. Die gaat één voor één door **Voor jou**, leest concepten voor en past ze aan, snoozet ze, markeert ze als gedaan, voegt to-do's toe, zoekt mensen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt 'doe het' en 'meld een bug'. Bekijk [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Praten tot je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Praten in de zijbalk duurt maximaal 30 minuten, met een aftelling in de laatste minuut).

Je horloge gebruikt de microfoon en luidspreker, of verbonden Bluetooth-oordopjes als die beschikbaar zijn. De audio wordt via je gekoppelde Android-telefoon gestreamd. Praat erdoorheen om te onderbreken. De microfoon van je horloge staat alleen aan als **Live** actief is en het geluid niet gedempt is. Audio wordt nooit opgeslagen. Een actieve sessie houdt Praten gaande als het scherm uit is. Zeg gedag om de sessie te beëindigen.

Als de verbinding met je telefoon even wegvalt, toont je horloge **Opnieuw verbinden…** en wordt dezelfde sessie Praten hervat. Als Praten al openstaat op je computer, biedt je horloge **Beëindigen en hier starten** aan.

Versturen met je stem volgt dezelfde regels als op je Machine: het volledige concept wordt hardop voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk ja verstuurt het, **Ongedaan maken** telt af op het horlogescherm en met je stem, en te lange concepten wachten tot je je telefoonscherm of computerscherm gebruikt.

Je horloge toont geen concepten en markeert ze niet als gelezen. Je kunt concepten zelf lezen op je telefoon of computer.

## To-do's om je pols

Voeg de complicatie **To-do's** aan je wijzerplaat toe om te zien hoeveel to-do's er in **Voor jou** staan. Dat is hetzelfde aantal als in de app bij **Voor jou**. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de titels van de eerste 3 to-do's. In de horloge-app staan alle to-do's uit **Voor jou**, in dezelfde volgorde als in de app. Verzoeken uit je Fleet en to-do's na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, een samenvatting van één regel en de deadline te lezen ('Deadline morgen', 'Deadline do'). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Je horloge heeft geen knop **Versturen**. Versturen kan alleen via het voorlezen en bevestigen in Praten, of op je telefoon of computer.

Om de batterij te sparen, controleert je horloge niet op vaste tijden op updates. Je telefoon stuurt nieuwe to-do's door wanneer je Machine een update stuurt, na een actie en elke 15 minuten zolang er een horloge is gekoppeld, zelfs als de telefoonapp gesloten is. Als je de horloge-app, de tegel of de complicatie opent terwijl de to-do's ouder zijn, vraagt je horloge om nieuwe to-do's aan je telefoon.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge of op de tegel **Praten**. Op het scherm staat een herinnering om de mensen in de meeting te laten weten dat de opname aanstaat. De opname begint pas als je op **Opname starten** drukt.

Tijdens de opname toont je horloge een live timer, de knoppen **Pauzeren** en **Stoppen**, en een actieve indicator op de wijzerplaat. Je kunt maximaal 2 uur opnemen. **Pauzeren** zet de microfoon uit en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

De audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine zet de audio om in tekst, net als bij [spraakinvoer](voice-input.md), koppelt die aan de meeting in je agenda waarmee de opname overlapt (alleen als er precies één is) en maakt meetingnotities en opvolg-to-do's. Als er geen meeting overlapt, worden de notities opgeslagen als je eigen notities.

Als de notities klaar zijn, tonen je telefoon en horloge **Notities klaar**. Er wordt een to-do aangemaakt met de titel **Notities van je opname om 14:02** (of **Notities van** gevolgd door de naam van de meeting), met de volledige samenvatting. Tik op **Notities lezen** om de notities te openen. Een vervolgstap waar niemand anders zich over ontfermt, komt bij jou terecht.

De audio wordt van je horloge en telefoon verwijderd zodra je Machine bevestigt dat het elk fragment heeft ontvangen. Er gaat niets naar externe partijen, behalve naar de AI-provider die voor je Machine is ingesteld.

## De hele dag luisteren

Dit is een experiment dat uitstaat, tenzij je het zelf aanzet met `"wear_listen_all_day": true` in de `config.json` van je Machine. Het wordt nergens anders aangeboden. Daarna staat **De hele dag luisteren** op het hoofdscherm van je horloge.

Als de functie luistert, staat **De hele dag aan het luisteren** bovenaan het hoofdscherm, met een rode stip. Ook toont de wijzerplaat het actieve pictogram. Tik één keer om te pauzeren en de microfoon uit te zetten. Tik op **Stoppen met luisteren** om te stoppen.

Je horloge bewaart alleen stemmen: geluid met de toonhoogte van iemand die praat, waarbij de toonhoogte verandert zoals bij een stem. Elk spraakfragment wordt naar je Machine gestuurd zodra er een minuut stilte is of het fragment 10 minuten duurt. Valt een fragment tijdens een meeting in je agenda, dan wordt het aan de notities van die meeting toegevoegd.

De rest wordt ongemerkt bewaard als gesprekken. Fragmenten die een paar minuten of minder uit elkaar liggen, worden samengevoegd tot één gesprek met één transcriptie en één set notities. Ze worden gebruikt voor zoekopdrachten, je Graph en je geheugen, net als je andere bronnen, maar maken geen to-do met de titel 'Notities van je opname'. Alleen een echte vervolgstap wordt een to-do, bijvoorbeeld iets wat je hebt beloofd of wat iemand je heeft gevraagd, met het gesprek als bron.

Stilte, geluiden zoals geritsel, voetstappen of verkeer, een constant gezoem zoals van een ventilator of koelkast en korte geluiden verlaten je horloge nooit. Dat geldt ook voor fragmenten met maar weinig stemgeluid en muziek met nauwelijks pauzes, zoals veel popmuziek. Gesprekken op tv of met zachte achtergrondmuziek worden wel bewaard. Gesprekken boven muziek die bijna even hard staat, worden mogelijk niet bewaard. De audio van elk fragment wordt van je horloge en telefoon verwijderd zodra je Machine het heeft ontvangen.

Na een app-update, een herstart van je horloge of als je horloge de functie stopt om geheugen vrij te maken, kan Android een app de microfoon niet vanzelf weer laten inschakelen. Je horloge toont dan **Luisteren gestopt na een update** (of na een herstart) op de wijzerplaat en bij de meldingen. Tik één keer om het luisteren te hervatten. Als je zelf hebt gepauzeerd of gestopt, blijft dat zo en verschijnt er geen melding.

Een open microfoon kost batterij. Daarom neemt je horloge tijdens stilte alleen af en toe geluid op: een halve seconde luisteren, elke 5 seconden, met de microfoon uit en het horloge tussendoor in slaapstand. Zodra het iets hoort dat op een stem kan lijken, blijft de microfoon aan tot het spraakfragment eindigt. Daardoor mis je meestal de eerste 2 of 3 seconden van een gesprek, en soms wel 5 seconden. Korte opmerkingen werden toch al niet bewaard.

De microfoon gaat ook vanzelf uit als je het horloge niet om je pols hebt, in bedtijdmodus of in theatermodus. Het hoofdscherm toont dan **Niet om de pols: microfoon uit** of **Bedtijd: microfoon uit**. Zodra je het horloge weer omdoet, gaat het luisteren vanzelf verder. Niet elk horloge laat apps weten wanneer je het afdoet.

Om minder data te versturen, comprimeert je horloge de audio tot ongeveer een tiende van de oorspronkelijke grootte (met een bijgewerkte telefoonapp). Het stuurt de audio in batches om de paar minuten in plaats van elke 30 seconden, en meteen zodra het horloge wordt opgeladen. Daardoor komen de notities een paar minuten later binnen.

Onder **Stoppen met luisteren** toont je horloge het batterijverbruik per uur zodra er 15 minuten zijn verstreken. Daarna toont het het batterijniveau bij het begin van het luisteren en nu. De tijd aan de oplader telt niet mee: de meting begint opnieuw zodra je het horloge van de oplader haalt. Als je stopt, bewaart je horloge de laatste meting. Vertel de mensen om je heen wanneer het luisteren aanstaat.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont je horloge **Telefoon niet verbonden**. Live **Praten** heeft je telefoon nodig en start pas weer zodra de verbinding is hersteld. Acties zoals **To-do toevoegen**, **Als gedaan markeren** en **Snoozen**, en opgenomen meetingfragmenten, blijven privé in de wachtrij op je horloge staan. Ze worden automatisch verstuurd zodra je telefoon weer verbinding maakt. Als je Machine niet bereikbaar is, blijven ze in de wachtrij en wordt het opnieuw geprobeerd.

Een opname die nog moet worden verstuurd, wordt nooit vanzelf verwijderd. **Meeting opnemen** toont de opname met de opties **Nu versturen** en **Weggooien**.

Alles in de wachtrij hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Is je telefoon nu ingelogd op een andere Machine, dan verwijdert je horloge het uit de wachtrij en laat het je dat weten, in plaats van het naar die Machine te sturen.
