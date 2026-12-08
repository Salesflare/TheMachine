---
title: Wear OS-watchapp
area: getting-started
summary: Voeg een to-do toe met je stem, praat met The Machine, beheer je to-do's en neem meetingnotities op met een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 1d880e7630d95f5a
---
De Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login op je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of in te loggen.

Je Machine-adres, cookies en inloggegevens worden nooit op het horloge opgeslagen. Elk verzoek gaat via Google's Wearable Data Layer van het horloge naar de telefoonapp. De telefoon maakt verbinding met je Machine.

## Installeren

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do's komen vanzelf binnen vanaf je telefoon, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do's binnenkomen, staat er **Bijwerken…** op het horloge.
4. Optioneel: voeg de tegels **To-do toevoegen**, **Praten** en **To-do's** toe, en de complicatie **To-do's** op je wijzerplaat.

## Een to-do toevoegen met je stem

**To-do toevoegen** is de eerste knop op het hoofdscherm van het horloge en heeft ook een eigen tegel. Druk erop en zeg wat er moet gebeuren. Het horloge luistert meteen. Zodra je stopt met praten, voegt je Machine het toe als to-do, net zoals **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Je kunt de to-do een paar minuten lang met **Ongedaan maken** verwijderen, alsof je hem nooit had toegevoegd. Wil je liever typen? Druk dan op **Toetsenbord**. De eerste keer vraagt het horloge om toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart het horloge de to-do. Je Machine ontvangt hem zodra je telefoon weer in de buurt is.

## Live praten om je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel The Machine in als de digitale assistent die start als je de knop op je horloge ingedrukt houdt. Zo start je Praten in de zijbalk. De assistent werkt de items onder **Voor jou** één voor één af, leest concepten voor en past ze aan, snoozet ze, markeert ze als gedaan en voegt to-do's toe. Ook zoekt hij mensen, projecten, meetings en beloftes op, onthoudt hij eerdere gesprekken en kun je opdrachten geven zoals "doe het" en "meld een bug". Bekijk [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Praten tot je op **Praten** tikt.

Open een to-do op het horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Praten in de zijbalk duurt maximaal 30 minuten en toont in de laatste minuut een aftelling).

Je gebruikt de microfoon en luidspreker van het horloge, of verbonden Bluetooth-oordopjes als die aanwezig zijn. Het geluid wordt gestreamd via je gekoppelde Android-telefoon. Praat erdoorheen om te onderbreken. De microfoon van het horloge staat alleen aan als **Live** actief is en het geluid niet gedempt is. Audio wordt nooit opgeslagen. Een activiteit op de achtergrond houdt Praten actief als het scherm uit is. Zeg je gedag, dan wordt de sessie beëindigd.

Als de verbinding met je telefoon even wegvalt, toont het horloge **Opnieuw verbinden…** en wordt dezelfde sessie hervat. Als Praten al openstaat op je computer, biedt het horloge de optie **Beëindigen en hier starten**.

Bij versturen met je stem gelden dezelfde regels als op je Machine: het volledige concept wordt hardop voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijke bevestiging verstuurt het bericht, **Ongedaan maken** telt af op het horlogescherm en via spraak, en te lange concepten wachten tot je het scherm van je telefoon of computer gebruikt.

## To-do's om je pols

Voeg de complicatie **To-do's** toe aan je wijzerplaat om te zien hoeveel to-do's er onder **Voor jou** staan. Dat is hetzelfde aantal als in de app. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de titels van de eerste 3 to-do's. De horloge-app toont alle to-do's onder **Voor jou**, in dezelfde volgorde als in de app. Verzoeken van je Fleet en to-do's na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, een samenvatting van één regel en de deadline te lezen ("Deadline morgen", "Deadline do"). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Er is geen directe knop **Versturen** op het horloge. Versturen kan alleen via het voorlezen en bevestigen in Praten, of via je telefoon of computer.

Om de batterij te sparen, controleert het horloge niet periodiek op nieuwe to-do's. Je telefoon stuurt nieuwe to-do's door wanneer je Machine een update verstuurt, na een actie en elke 15 minuten zolang er een horloge gekoppeld is, zelfs als de telefoonapp gesloten is. Als je de horloge-app, tegel of complicatie opent terwijl de to-do's ouder zijn, vraagt het horloge je telefoon om nieuwe op te halen.

## Meetingnotities opnemen

Tik op het horloge op **Meeting opnemen** (of op de tegel **Praten**). Op het scherm staat een herinnering om de mensen in de meeting te vertellen dat de opname aanstaat. De opname start pas als je op **Opname starten** drukt.

Tijdens het opnemen toont het horloge een live timer, een knop **Stoppen** en een indicator op de wijzerplaat. Opnemen kan maximaal 2 uur duren.

De audio wordt in clips van 30 seconden naar je telefoon gestreamd. Je Machine zet de audio om naar tekst, net als bij [spraakinput](voice-input.md), koppelt de opname aan de agenda-afspraak waarmee die overlapt (alleen als dat precies één afspraak is) en schrijft meetingnotities en vervolg-to-do's. Als er geen overlappende afspraak is, worden de notities als persoonlijke notities opgeslagen.

Als de notities klaar zijn, tonen je telefoon en horloge **Notities klaar**. Er wordt een to-do **Notities van je opname van 14:02** (of **Notities van** de naam van de meeting) aangemaakt waarmee je ze kunt openen. Een volgende stap waar niemand anders mee aan de slag is gegaan, wordt aan jou toegewezen.

De audio wordt meteen van zowel het horloge als de telefoon verwijderd zodra je Machine bevestigt dat elke clip is ontvangen. Er wordt niets naar derden gestuurd, behalve naar de AI-provider die voor je Machine is ingesteld.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont het horloge **Telefoon niet verbonden**. Live **Praten** vereist een verbinding met je telefoon en start pas zodra die verbinding is hersteld. Acties zoals **To-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingclips blijven privé in de wachtrij op het horloge staan. Ze worden automatisch verstuurd zodra je telefoon weer verbinding maakt. Als je Machine niet bereikbaar is, blijven ze in de wachtrij staan en probeert het horloge het opnieuw.

Een opname die nog verstuurd moet worden, wordt nooit vanzelf verwijderd. Onder **Meeting opnemen** staat de opname met de opties **Nu versturen** en **Weggooien**.

Alles in de wachtrij hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Als je telefoon nu op een andere Machine is ingelogd, verwijdert het horloge de items en meldt het dat, in plaats van ze naar die Machine te versturen.
