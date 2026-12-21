---
title: Wear OS-app voor je horloge
area: getting-started
summary: Voeg met je stem to-do's toe, krijg direct antwoord, praat met The Machine, neem meetingnotities op en luister de hele dag (een experiment) vanaf een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 80e4443b71158df6
---
De Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login van je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of erop in te loggen.

Je Machine-adres, cookies en inloggegevens worden nooit op het horloge bewaard. Elk verzoek gaat via Google's Wearable Data Layer van het horloge naar de telefoonapp, en de telefoon maakt verbinding met je Machine.

## Instellen

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do's verschijnen vanzelf op je horloge, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do's binnenkomen, zie je **Bijwerken…**.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's** en de complicatie **To-do's** aan je wijzerplaat toe.

## Met je stem een to-do toevoegen

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft een eigen tegel. Druk erop en zeg wat er moet gebeuren. Het horloge luistert meteen. Zodra je stopt met praten, voegt je Machine het toe als to-do, net als **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Je kunt de to-do een paar minuten lang met **Ongedaan maken** verwijderen, alsof je hem nooit hebt toegevoegd. Wil je liever typen, druk dan op **Toetsenbord**. De eerste keer vraagt het horloge om toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart het horloge de to-do. Zodra je telefoon weer in de buurt is, wordt de to-do naar je Machine gestuurd.

## Direct antwoord

Stel The Machine in als de digitale assistent-app van je horloge en houd de knop lang ingedrukt om iets te vragen. Een paar veelgestelde vragen krijgen binnen ongeveer een seconde antwoord, op basis van de to-do's en meetings die al op je horloge staan. Daarvoor is geen AI-aanroep nodig:

- 'Wat staat er op mijn lijst?': hoeveel to-do's er bij **Voor jou** staan en de eerste drie.
- 'Wat komt hierna?': de bovenste to-do bij **Voor jou**.
- 'Is er iets dringends?': to-do's met een deadline vandaag of een verstreken deadline.
- 'Wat is mijn volgende meeting?': de volgende meeting in de komende 24 uur en wanneer die plaatsvindt.
- 'Voeg … toe aan mijn lijst' of 'Herinner me eraan om …': voegt een to-do toe, net als **To-do toevoegen**.

Het horloge herkent deze vragen in de taal die op het horloge is ingesteld. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te gaan. Alles wat je anders vraagt, opent meteen **Praten**. Stel je vraag daar opnieuw. Als je dezelfde vragen stelt via **To-do toevoegen**, krijg je antwoord in plaats van dat er een to-do wordt gemaakt.

## Praat live vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel de assistent die je opent door de knop lang ingedrukt te houden een andere vraag. Zo start je de volledige Talk in de zijbalk. Die loopt **Voor jou** stap voor stap door, leest concepten voor en past ze aan, snoozet ze, markeert ze als gedaan, voegt to-do's toe, zoekt mensen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt 'doe het' en 'meld een bug'. Bekijk [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Talk tot je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Talk in de zijbalk duurt maximaal 30 minuten en toont een aftelling in de laatste minuut).

Audio wordt opgenomen met de microfoon en luidspreker van je horloge, of met verbonden Bluetooth-oordopjes als die zijn aangesloten. De audio wordt via je gekoppelde Android-telefoon gestreamd. Praat eroverheen om te onderbreken. De microfoon van je horloge staat alleen aan als **Live** actief is en het geluid niet is gedempt. Audio wordt nooit opgeslagen. Een actieve activiteit houdt Talk gaande als het scherm uitstaat. Zeg gedag om Talk te beëindigen.

Als de verbinding met je telefoon even wegvalt, toont het horloge **Opnieuw verbinden…** en pakt het hetzelfde Talk-gesprek weer op. Als Talk al openstaat op je computer, biedt het horloge **Beëindigen en hier starten** aan.

Bij versturen met je stem gelden dezelfde regels als op je Machine: het volledige concept wordt voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk ja verstuurt het, **Ongedaan maken** telt af op het horlogescherm en via je stem, en te lange concepten wachten tot je het scherm van je telefoon of computer gebruikt.

Het horloge toont geen concepten en markeert ze niet als gelezen. Je kunt concepten zelf lezen op je telefoon of computer.

## To-do's om je pols

Voeg de complicatie **To-do's** toe aan je wijzerplaat om te zien hoeveel to-do's er bij **Voor jou** staan. Het is hetzelfde aantal als bij **Voor jou** in de app. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de titels van de eerste 3 to-do's. In de horloge-app staan alle to-do's van **Voor jou**, in dezelfde volgorde als in de app. Vragen vanuit je Fleet en to-do's na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, samenvatting van één regel en deadline te lezen ('Morgen deadline', 'Deadline do'). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Er is geen knop om rechtstreeks vanaf het horloge iets te versturen. Versturen kan alleen via het voorlezen en bevestigen in Talk, of op je telefoon of computer.

Om de batterij te sparen, controleert het horloge niet op vaste tijden op updates. Je telefoon stuurt nieuwe to-do's door zodra je Machine een update verstuurt, na een actie en elke 15 minuten als er een horloge is gekoppeld, ook als de telefoonapp gesloten is. Open je de horloge-app, de tegel of de complicatie terwijl de to-do's ouder zijn dan dat, dan vraagt het horloge je telefoon om nieuwe to-do's.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge of op de tegel **Praten**. Op het scherm staat een herinnering om de mensen bij de meeting te vertellen dat de opname is gestart. De opname begint pas als je op **Opname starten** drukt.

Tijdens het opnemen toont het horloge een live timer, de knoppen **Pauzeren** en **Stoppen**, en een indicator op de wijzerplaat. Je kunt maximaal 2 uur opnemen. Met **Pauzeren** zet je de microfoon uit en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

Audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine zet die om in tekst, net als bij [spraak invoeren](voice-input.md), koppelt ze aan de meeting in je agenda waarmee ze overlappen (alleen als er precies één is) en maakt meetingnotities en vervolgto-do's. Als er geen meeting mee overlapt, worden de notities als je eigen notities opgeslagen.

Als de notities klaar zijn, toont je telefoon en horloge **Notities klaar**. Er verschijnt een to-do **Notities van je opname om 14:02** (of **Notities van** gevolgd door de naam van de meeting), met de volledige samenvatting. Tik op **Notities lezen** om ze te openen. Een vervolgstap die niemand anders op zich heeft genomen, is voor jou.

Audio wordt van zowel het horloge als de telefoon verwijderd zodra je Machine bevestigt dat het elk fragment heeft ontvangen. Er gaat niets naar derden buiten de AI-provider die je voor je Machine hebt ingesteld.

## De hele dag luisteren

Dit is een experiment dat standaard uitstaat. Je kunt het zelf inschakelen met `"wear_listen_all_day": true` in je Machine `config.json`. Je vindt deze functie nergens anders. Daarna staat **De hele dag luisteren** op het hoofdscherm van je horloge.

Als het horloge luistert, staat **De hele dag luisteren** bovenaan het hoofdscherm, met een rode stip. Ook toont de wijzerplaat het bijbehorende actieve pictogram. Met één tik pauzeer je het luisteren en zet je de microfoon uit. Met **Stoppen met luisteren** beëindig je het.

Het horloge bewaart alleen stemmen: geluid met de toonhoogte van iemand die praat, waarbij de toonhoogte verandert zoals bij een stem. Elk spraakfragment, dat eindigt na een minuut stilte of na 10 minuten, wordt naar je Machine gestuurd. Valt een fragment tijdens een meeting in je agenda, dan wordt het aan de meetingnotities toegevoegd.

De rest wordt ongemerkt bewaard als gesprekken. Fragmenten die een paar minuten of minder uit elkaar liggen, worden samengevoegd tot één gesprek met één transcriptie en één set notities. Ze zijn doorzoekbaar en worden toegevoegd aan je Graph en geheugen, net als je andere bronnen, maar maken geen to-do 'Notities van je opname' aan. Alleen een echte vervolgactie wordt een to-do, bijvoorbeeld iets wat je hebt beloofd of wat iemand je heeft gevraagd. Het gesprek wordt als bron toegevoegd.

Stilte, geluiden zoals geritsel, voetstappen of verkeer, een gelijkmatig gezoem zoals van een ventilator of koelkast, en korte geluiden verlaten het horloge nooit. Hetzelfde geldt voor fragmenten met maar een beetje stemgeluid en muziek met nauwelijks pauzes, zoals veel popmuziek. Gesprekken op tv of gesprekken met zachte muziek op de achtergrond worden wel bewaard. Gesprekken boven muziek die bijna even hard staat, worden mogelijk niet bewaard. Elk fragment wordt van het horloge en de telefoon verwijderd zodra je Machine het heeft ontvangen.

Na een app-update, het opnieuw opstarten van het horloge of als het horloge de app stopt om geheugen vrij te maken, kan Android een app niet toestaan de microfoon vanzelf weer aan te zetten. Het horloge toont dan **Luisteren gestopt na een update** (of na het opnieuw opstarten) op de wijzerplaat en in meldingen. Met één tik start je het luisteren opnieuw. Als je het hebt gepauzeerd of gestopt, blijft dat zo en verschijnt er niets.

Een microfoon die aanstaat kost batterij. Daarom neemt het horloge alleen af en toe geluid op als het stil is: elke 5 seconden luistert het een halve seconde, met de microfoon uit en het horloge in slaapstand tussendoor. Zodra het iets hoort dat een stem kan zijn, blijft de microfoon aan tot het spraakfragment is afgelopen. Daardoor mis je meestal de eerste 2 of 3 seconden van een gesprek, en soms wel 5 seconden. Korte opmerkingen werden toch al niet bewaard.

De microfoon gaat ook vanzelf uit als je het horloge niet om hebt, de bedtijdmodus aanstaat of de theatermodus actief is. Op het hoofdscherm staat dan **Niet om je pols: microfoon uit** of **Bedtijd: microfoon uit**. Zodra je het horloge weer omdoet, wordt het luisteren vanzelf hervat. Niet elk horloge laat apps weten wanneer je het afdoet.

Om minder data te versturen, verkleint het horloge de audio tot ongeveer een tiende van de oorspronkelijke grootte (met een bijgewerkte telefoonapp). Het verstuurt de audio in batches om de paar minuten in plaats van elke 30 seconden, en meteen als het horloge wordt opgeladen. De notities verschijnen daardoor een paar minuten later.

Een tweede experiment erbovenop, `"listen_richer_notes": true`, maakt de notities uitgebreider. Een fragment wordt alleen gekoppeld aan een meeting waar je naartoe gaat: nooit aan een meeting die je hebt afgewezen, aan een meeting van een collega op een gedeelde agenda waar jij niet aan deelneemt, of aan een focusblok. Heeft die meeting een eigen transcriptie van Google Meet, Zoom of een andere meeting-app, dan worden de notities na afloop van de meeting op basis daarvan geschreven.

Als dit aanstaat, krijgt een gesprek buiten een meeting een korte titel die vertelt waar het over ging, in plaats van 'Gesprek'.

Onder **Stoppen met luisteren** toont het horloge na 15 minuten het batterijverbruik per uur en daarna het batterijniveau bij de start en nu. De tijd op de oplader telt niet mee. De meting begint opnieuw zodra je het horloge van de oplader haalt. Als je stopt, bewaart het horloge de laatste meting. Vertel de mensen om je heen wanneer het aanstaat.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont het horloge **Telefoon niet verbonden**. Voor live **Praten** heb je je telefoon nodig. Het start pas weer zodra de verbinding is hersteld. Acties zoals **To-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingfragmenten blijven privé in de wachtrij op je horloge en worden automatisch verstuurd zodra je telefoon weer verbinding heeft. Als je Machine niet bereikbaar is, blijven ze in de wachtrij staan en wordt het opnieuw geprobeerd.

Een opname die nog moet worden verstuurd, wordt nooit automatisch verwijderd. Bij **Meeting opnemen** staat de opname met **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Als je telefoon nu op een andere Machine is ingelogd, verwijdert het horloge de items en laat het je dat weten, in plaats van ze daarheen te sturen.
