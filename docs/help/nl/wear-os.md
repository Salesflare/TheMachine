---
title: Wear OS-watchapp
area: getting-started
summary: Praat met The Machine, beheer je belangrijkste to-do's en maak meetingnotities op een Wear OS-watch.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: b9344e7aafa97fc2
---
De Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login op je gekoppelde Android-telefoon. Je hoeft je watch niet apart te koppelen of in te loggen.

Je Machine-adres, cookies en inloggegevens worden nooit op de watch opgeslagen. Elk verzoek gaat via de Wearable Data Layer van Google van de watch naar de telefoonapp. De telefoon communiceert met je Machine.

## Instellen

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-watch en installeer The Machine onder Apps op je telefoon.
3. Open The Machine één keer op de watch. Je to-do's verschijnen vanzelf vanaf je telefoon.
4. Optioneel: voeg de tegel **Praten**, de tegel **To-do's** en de **To-do's**-complicatie aan je watchface toe.

## Live praten vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel The Machine in als de app voor de digitale assistent die je start door de knop op je watch ingedrukt te houden. Zo start je de volledige Praten-zijbalk. Die loopt **Voor jou** punt voor punt door, leest concepten voor en past ze aan, snoozet ze, markeert ze als gedaan, voegt to-do's toe, zoekt mensen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt 'doe het' en 'meld een bug'. Bekijk [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Praten tot je op **Praten** tikt.

Open een to-do op de watch en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Praten via de zijbalk duurt maximaal 30 minuten, met een aftelling in de laatste minuut).

De audio wordt opgenomen met de microfoon en luidspreker van de watch, of met verbonden Bluetooth-oordopjes als die beschikbaar zijn, en wordt via je gekoppelde Android-telefoon gestreamd. Praat erdoorheen om te onderbreken. De microfoon van de watch staat alleen aan als **Live** actief is en het geluid niet gedempt is. Audio wordt nooit opgeslagen. Een activiteit op de achtergrond houdt Praten actief als het scherm uitstaat. Zeg gedag om het gesprek te beëindigen.

Bij versturen met je stem gelden dezelfde regels als op je Machine: het volledige concept wordt hardop voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijke bevestiging verstuurt het, **Ongedaan maken** telt af op het scherm van de watch en met je stem, en concepten die te lang zijn, wachten tot je je telefoon of computer gebruikt.

## To-do's vanaf je pols

Voeg de complicatie **To-do's** aan je watchface toe om te zien hoeveel to-do's er klaarstaan in **Voor jou**. De tegel **To-do's** toont de titels van de 3 belangrijkste to-do's.

Tik op een to-do om de titel, samenvatting van één regel en deadline te lezen ('Morgen deadline', 'Deadline do'). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Je kunt niet rechtstreeks versturen vanaf de watch. Versturen kan alleen via het voorlezen en bevestigen in Praten, of op je telefoon of computer.

Om de batterij te sparen, controleert de watch niet op vaste tijden op updates. De telefoon stuurt nieuwe to-do's door wanneer er meldingen binnenkomen, na een actie en zolang er een watch is gekoppeld maximaal elke 15 minuten.

## Meetingnotities opnemen

Tik op de watch op **Meeting opnemen** (of op de tegel **Praten**). Op het scherm staat een herinnering om de mensen in de meeting te laten weten dat de opname aanstaat. De opname begint pas als je op **Opname starten** drukt.

Tijdens de opname toont de watch een timer die oploopt, een knop **Stoppen** en een indicator op de watchface. Opnemen kan maximaal 2 uur duren.

De audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine zet de audio om naar tekst, zoals bij [spraakinvoer](voice-input.md), koppelt die aan de meeting in de agenda waarmee de opname overlapt (alleen als dat precies één meeting is) en maakt meetingnotities en opvolgto-do's. Als er niet precies één overlappende meeting is, worden de notities als je eigen notities opgeslagen.

Zodra je Machine bevestigt dat een fragment is ontvangen, wordt de audio van zowel de watch als de telefoon verwijderd. Er wordt niets gedeeld met derden buiten de AI-provider die op je Machine is ingesteld.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont de watch **Telefoon niet verbonden**. Voor live **Praten** heb je je telefoon nodig. Praten start pas weer als de verbinding is hersteld. Acties zoals **Als gedaan markeren**, **Snoozen** en opgenomen meetingfragmenten blijven privé in de wachtrij op de watch staan en worden automatisch verstuurd zodra je telefoon weer verbinding maakt. Als je Machine niet bereikbaar is, blijven ze in de wachtrij staan en wordt het opnieuw geprobeerd.

Een opname die nog niet is verstuurd, wordt nooit vanzelf verwijderd. Bij **Meeting opnemen** staat die opname in de lijst met **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het aanmaakte. Is je telefoon nu ingelogd op een andere Machine, dan verwijdert de watch het en laat dat weten, in plaats van het daarheen te sturen.
